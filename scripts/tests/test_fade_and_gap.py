"""orb_fade (#2), gap_fill (#4), gap_and_go (#5): single-trade-per-session, flat-EOD.

All three encode the whole trade in a pure position series (entry next-open, in-strategy
intrabar-touch exit next-open). Gap strategies need a PRIOR session for the prior-day close.
"""
import pandas as pd

from backtest import simulate
from strategies.orb_fade import orb_fade, core as fade_core
from strategies.gap_fill import gap_fill
from strategies.gap_and_go import gap_and_go


def _bars(sessions):
    """sessions = list of (date, [(t,O,H,L,C), ...]); Volume defaults to 1000."""
    recs = []
    for date, rows in sessions:
        for t, o, h, l, c in rows:
            recs.append({"Date": pd.Timestamp(f"{date} {t}"), "Open": float(o), "High": float(h),
                         "Low": float(l), "Close": float(c), "Volume": 1000.0})
    return pd.DataFrame(recs, columns=["Date", "Open", "High", "Low", "Close", "Volume"])


def _same_day(t):
    return pd.Timestamp(t["entry_date"]).date() == pd.Timestamp(t["exit_date"]).date()


# --------------------------------------------------------------------------- #
# orb_fade — failed break ABOVE the OR -> short fade back into the range.
# --------------------------------------------------------------------------- #


def test_orb_fade_short_on_failed_break_above():
    rows = [
        ("09:30", 100, 101, 99, 100),     # OR (minutes 5): orh 101 / orl 99
        ("09:35", 100, 100.5, 99.5, 100),
        ("09:40", 100, 102, 99.9, 100.5),  # high 102 > orh 101 but close 100.5 inside -> FAILED break
        ("09:45", 100.5, 100.8, 99.8, 100),  # entry next open 100.5 (short); target 100 (Low 99.8 hits)
        ("09:50", 99.9, 100, 99.5, 99.7),    # exit next open 99.9
        ("09:55", 99.7, 99.8, 99.5, 99.6),
        ("16:00", 99.6, 99.7, 99.5, 99.5),
    ]
    df = _bars([("2024-02-01", rows)])
    pos = orb_fade(df, or_minutes=5, target_mult=0.5, stop_buffer=0.0)
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1
    t = res["trades"][0]
    assert t["entry_index"] == 3 and t["entry_price"] == 100.5
    assert t["return_pct"] > 0          # short into a falling tape -> profit
    assert _same_day(t)


def test_orb_fade_core_exposes_stop_for_R():
    rows = [
        ("09:30", 100, 101, 99, 100),
        ("09:35", 100, 100.5, 99.5, 100),
        ("09:40", 100, 102, 99.9, 100.5),  # short fade; stop = poke high 102
        ("09:45", 100.5, 100.8, 99.8, 100),
        ("09:50", 99.9, 100, 99.5, 99.7),
        ("16:00", 99.7, 99.8, 99.5, 99.6),
    ]
    df = _bars([("2024-02-01", rows)])
    pos, stop_px, ambiguous = fade_core(df, or_minutes=5, target_mult=0.5, stop_buffer=0.0)
    live = stop_px[pos.to_numpy() != 0].dropna()
    assert (live == 102.0).all() and isinstance(ambiguous, int)


# --------------------------------------------------------------------------- #
# gap_fill — gap UP fades SHORT toward the prior-day close.
# --------------------------------------------------------------------------- #


def test_gap_fill_short_gap_up_to_pdc():
    day1 = ("2024-02-01", [
        ("09:30", 100, 100.5, 99.5, 100),
        ("16:00", 100, 100.2, 99.8, 100),   # day-1 close = PDC = 100
    ])
    day2 = ("2024-02-02", [
        ("09:30", 101, 101.2, 100.8, 101),   # gap up 1% -> arm short, target PDC 100
        ("09:35", 101, 101, 99.9, 100),      # entry next open 101; target 100 (Low 99.9 hits)
        ("09:40", 100, 100.2, 99.8, 100),    # exit next open 100
        ("09:55", 100, 100.1, 99.9, 100),
        ("16:00", 100, 100.1, 99.9, 100),
    ])
    df = _bars([day1, day2])
    pos = gap_fill(df, min_gap=0.1, max_gap=2.0, stop_mult=1.0)
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1          # day 1 has no PDC -> no trade
    t = res["trades"][0]
    assert t["return_pct"] > 0 and _same_day(t)


def test_gap_fill_skips_gap_outside_bucket():
    day1 = ("2024-02-01", [("09:30", 100, 100.5, 99.5, 100), ("16:00", 100, 100.2, 99.8, 100)])
    day2 = ("2024-02-02", [   # gap up 5% -> outside [0.1, 2.0] -> NO trade (treated as news)
        ("09:30", 105, 105.2, 104.8, 105),
        ("09:35", 105, 105, 103, 104),
        ("16:00", 104, 104.2, 103.8, 104),
    ])
    df = _bars([day1, day2])
    res = simulate(df, gap_fill(df, min_gap=0.1, max_gap=2.0, stop_mult=1.0), 100_000.0)
    assert len(res["trades"]) == 0


# --------------------------------------------------------------------------- #
# gap_and_go — large gap UP that holds GREEN -> long continuation.
# --------------------------------------------------------------------------- #


def test_gap_and_go_long_on_held_gap_up():
    day1 = ("2024-02-01", [("09:30", 100, 100.5, 99.5, 100), ("16:00", 100, 100.2, 99.8, 100)])
    day2 = ("2024-02-02", [
        ("09:30", 102, 103, 101.5, 102.8),   # gap up 2% AND first bar green -> long continuation
        ("09:35", 102.8, 104, 102.5, 103.5),  # entry next open 102.8
        ("09:40", 103.5, 104, 103, 103.8),
        ("09:55", 103.8, 104, 103.5, 103.7),
        ("16:00", 103.7, 103.9, 103.5, 103.6),
    ])
    df = _bars([day1, day2])
    pos = gap_and_go(df, min_gap=0.3, target_mult=0.0, rvol=0.0)
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1
    t = res["trades"][0]
    assert t["entry_index"] == 3 and t["entry_price"] == 102.8   # next open after the held first bar
    assert _same_day(t)


def test_gap_and_go_skips_red_first_bar():
    day1 = ("2024-02-01", [("09:30", 100, 100.5, 99.5, 100), ("16:00", 100, 100.2, 99.8, 100)])
    day2 = ("2024-02-02", [   # gap up but first bar closes RED -> no continuation
        ("09:30", 102, 102.5, 101, 101.5),
        ("09:35", 101.5, 102, 101, 101.2),
        ("16:00", 101.2, 101.5, 101, 101.1),
    ])
    df = _bars([day1, day2])
    res = simulate(df, gap_and_go(df, min_gap=0.3, target_mult=0.0, rvol=0.0), 100_000.0)
    assert len(res["trades"]) == 0
