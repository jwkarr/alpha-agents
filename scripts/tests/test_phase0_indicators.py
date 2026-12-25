"""Phase-0 indicator helpers (SPEC.md 0a + 0c): flatten_eod, minutes_since_open,
opening_range, prior_day_high/low/close. No look-ahead; data-keyed (holiday-proof)."""
import numpy as np
import pandas as pd

import indicators as ind


def _bars(rows):
    """rows = list of (date_str, time_str, O, H, L, C). Volume defaults to 1000."""
    recs = []
    for d, t, o, h, l, c in rows:
        recs.append(
            {
                "Date": pd.Timestamp(f"{d} {t}"),
                "Open": float(o),
                "High": float(h),
                "Low": float(l),
                "Close": float(c),
                "Volume": 1000.0,
            }
        )
    return pd.DataFrame(recs, columns=["Date", "Open", "High", "Low", "Close", "Volume"])


def _session(date, times, base=100.0):
    """A session of 5-min bars at the given HH:MM times, flat-ish OHLC around base."""
    rows = []
    for i, t in enumerate(times):
        c = base + i
        rows.append((date, t, c, c + 0.5, c - 0.5, c))
    return rows


# --------------------------------------------------------------------------- #
# 0a. flatten_eod — zero the last_n bars before each session's SCHEDULED close.
# --------------------------------------------------------------------------- #


def test_flatten_eod_zeros_last_n_bars_before_scheduled_close():
    # Day 1: a normal day, close 16:00. Day 2: 2024-02-19 (Presidents' Day), an
    # early-close day in the calendar, close 13:00.
    rows = _session("2024-02-01", ["09:30", "09:35", "15:45", "15:50", "15:55"])
    rows += _session("2024-02-19", ["09:30", "09:35", "12:45", "12:50", "12:55"])
    df = _bars(rows)
    pos = pd.Series(np.ones(len(df), dtype=int), index=df.index)

    out = ind.flatten_eod(pos, df, last_n=2)

    # last 2 bars before each scheduled close forced flat; everything else untouched.
    assert list(out) == [1, 1, 1, 0, 0, 1, 1, 1, 0, 0]


def test_flatten_eod_does_not_read_future_bars():
    # Cut a normal day at 10:40. Counting back from where the data ends would flatten
    # 10:35-10:40 as if they were the close; the scheduled close is still 16:00.
    times = ["09:30", "09:35", "09:40", "09:45", "09:50", "09:55",
             "10:00", "10:05", "10:10", "10:15", "10:20", "10:25", "10:30", "10:35", "10:40"]
    df = _bars(_session("2024-02-01", times))
    pos = pd.Series(np.ones(len(df), dtype=int), index=df.index)
    out = ind.flatten_eod(pos, df, last_n=2)
    assert (out == 1).all()


def test_early_close_calendar_known_dates():
    # Published NYSE schedule: holidays + half-days end at 13:00 (futures) / have no bars (stocks).
    got = {str(d) for d in ind.early_close_dates(2024)}
    for day in ["2024-01-15", "2024-02-19", "2024-03-29", "2024-05-27", "2024-06-19",
                "2024-07-03", "2024-07-04", "2024-09-02", "2024-11-28", "2024-11-29",
                "2024-12-24", "2024-12-25"]:
        assert day in got, day
    assert "2024-07-05" not in got and "2024-11-27" not in got


def test_bars_to_close_counts_down_to_zero():
    df = _bars(_session("2024-02-01", ["15:45", "15:50", "15:55"]))
    assert list(ind.bars_to_close(df)) == [2, 1, 0]


def test_flatten_eod_does_not_mutate_input():
    rows = _session("2024-02-01", ["09:30", "09:35", "09:40"])
    df = _bars(rows)
    pos = pd.Series(np.ones(len(df), dtype=int), index=df.index)
    _ = ind.flatten_eod(pos, df, last_n=2)
    assert list(pos) == [1, 1, 1]  # original is unchanged


# --------------------------------------------------------------------------- #
# 0c. minutes_since_open — integer minutes since 09:30 ET, per bar.
# --------------------------------------------------------------------------- #


def test_minutes_since_open():
    rows = [
        ("2024-02-01", "09:30", 100, 100, 100, 100),
        ("2024-02-01", "09:45", 100, 100, 100, 100),
        ("2024-02-01", "10:30", 100, 100, 100, 100),
        ("2024-02-01", "16:00", 100, 100, 100, 100),
    ]
    df = _bars(rows)
    mso = ind.minutes_since_open(df)
    assert list(mso) == [0, 15, 60, 390]


# --------------------------------------------------------------------------- #
# 0c. opening_range — per session high/low of the first `minutes`; NaN until the
# window closes (no look-ahead); constant for the rest of the session.
# --------------------------------------------------------------------------- #


def test_opening_range_nan_until_window_closes_then_constant():
    # 5-min bars; a 15-min OR uses bars at 09:30/09:35/09:40 (mso 0/5/10).
    rows = [
        ("2024-02-01", "09:30", 100, 101, 99, 100),   # in OR window
        ("2024-02-01", "09:35", 100, 103, 98, 100),   # in OR window (high 103, low 98)
        ("2024-02-01", "09:40", 100, 102, 99, 100),   # in OR window
        ("2024-02-01", "09:45", 100, 105, 95, 100),   # first bar AFTER window -> known
        ("2024-02-01", "09:50", 100, 110, 90, 100),   # OR must stay constant (no leak)
    ]
    df = _bars(rows)
    or_high, or_low = ind.opening_range(df, minutes=15)

    # Bars forming the range (mso < 15) are NaN — the range isn't known yet.
    assert np.isnan(or_high.iloc[0]) and np.isnan(or_high.iloc[1]) and np.isnan(or_high.iloc[2])
    assert np.isnan(or_low.iloc[0])
    # From 09:45 on, OR = high/low of the first three bars (103 / 98), held constant.
    assert or_high.iloc[3] == 103 and or_high.iloc[4] == 103
    assert or_low.iloc[3] == 98 and or_low.iloc[4] == 98


def test_opening_range_resets_each_session():
    rows = [
        ("2024-02-01", "09:30", 100, 101, 99, 100),
        ("2024-02-01", "09:35", 100, 100, 100, 100),  # mso 5 -> known after this? no: minutes=5
        ("2024-02-02", "09:30", 200, 205, 195, 200),
        ("2024-02-02", "09:35", 200, 200, 200, 200),
    ]
    df = _bars(rows)
    or_high, or_low = ind.opening_range(df, minutes=5)
    # minutes=5: window is just the 09:30 bar; known from 09:35 on.
    assert np.isnan(or_high.iloc[0])
    assert or_high.iloc[1] == 101 and or_low.iloc[1] == 99      # day 1 OR
    assert np.isnan(or_high.iloc[2])
    assert or_high.iloc[3] == 205 and or_low.iloc[3] == 195     # day 2 OR (reset)


# --------------------------------------------------------------------------- #
# 0c. prior_day_high/low/close — the PRIOR RTH session's level, broadcast to every
# bar of the current day. First day = NaN.
# --------------------------------------------------------------------------- #


def test_prior_day_levels_broadcast_and_first_day_nan():
    rows = [
        ("2024-02-01", "09:30", 100, 110, 90, 101),
        ("2024-02-01", "15:55", 101, 105, 99, 104),   # day-1 close = 104, high 110, low 90
        ("2024-02-02", "09:30", 104, 120, 80, 105),
        ("2024-02-02", "15:55", 105, 115, 100, 108),
    ]
    df = _bars(rows)
    pdh = ind.prior_day_high(df)
    pdl = ind.prior_day_low(df)
    pdc = ind.prior_day_close(df)

    assert np.isnan(pdh.iloc[0]) and np.isnan(pdl.iloc[0]) and np.isnan(pdc.iloc[0])
    # Day 2 bars see day 1's H/L/Close.
    assert pdh.iloc[2] == 110 and pdh.iloc[3] == 110
    assert pdl.iloc[2] == 90 and pdl.iloc[3] == 90
    assert pdc.iloc[2] == 104 and pdc.iloc[3] == 104
