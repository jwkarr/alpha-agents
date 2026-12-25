"""orb_breakout (SPEC Batch #1 + #3): single-trade-per-session opening-range breakout.

Entry on the first close beyond the OR (filled next-open); exit on the first intrabar
touch of the stop or target (filled next-open); flat-EOD; NO re-entry within a session.
Executed as a PURE position series (no engine stop/target) so the engine never re-enters.
"""
import numpy as np
import pandas as pd

import indicators as ind
from backtest import simulate
from strategies.orb_breakout import orb_breakout, core


def _bars(rows, date="2024-02-01"):
    recs = []
    for t, o, h, l, c in rows:
        recs.append({"Date": pd.Timestamp(f"{date} {t}"), "Open": float(o), "High": float(h),
                     "Low": float(l), "Close": float(c), "Volume": 1000.0})
    return pd.DataFrame(recs, columns=["Date", "Open", "High", "Low", "Close", "Volume"])


# A clean long-breakout session. OR (minutes=5) = the 09:30 bar only: orh=101, orl=99, width=2.
LONG_SESSION = [
    ("09:30", 100, 101, 99, 100),     # OR bar (orh 101 / orl 99). OR not known yet -> flat.
    ("09:35", 100, 100.5, 99.5, 100),  # OR known; close 100 < orh -> no breakout.
    ("09:40", 100, 102, 99.8, 101.5),  # close 101.5 > orh 101 -> LONG signal here.
    ("09:45", 101.5, 103.5, 101, 103), # engine ENTERS at this open (101.5); High 103.5 >= target 103.
    ("09:50", 102.8, 103, 102, 102.5), # exit fills at THIS open (102.8) — next-open after the touch.
    ("09:55", 102.5, 102.6, 102, 102.2),
    ("16:00", 102.2, 102.3, 102, 102.1),
]


def test_long_breakout_single_trade_next_open_fills():
    df = _bars(LONG_SESSION)
    # target_mult=1.0 -> target 101+2=103; stop_mult=1.0 -> stop = orl = 99.
    pos = orb_breakout(df, or_minutes=5, target_mult=1.0, stop_mult=1.0)
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1
    t = res["trades"][0]
    assert t["entry_index"] == 3 and t["entry_price"] == 101.5   # next open after the breakout close
    assert t["exit_index"] == 4 and t["exit_price"] == 102.8     # next open after the target touch
    # flat-EOD: entry and exit on the same calendar day.
    assert pd.Timestamp(t["entry_date"]).date() == pd.Timestamp(t["exit_date"]).date()


def test_no_target_runs_to_eod():
    df = _bars(LONG_SESSION)
    pos = orb_breakout(df, or_minutes=5, target_mult=0.0, stop_mult=1.0)  # no target -> hold to EOD
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1
    t = res["trades"][0]
    assert t["entry_index"] == 3
    # No target -> held until flat-EOD zeros the last 2 bars (a next-open "signal" exit at the
    # flatten boundary, index 6 of a 7-bar session). Never overnight.
    assert t["exit_index"] == 6
    assert pd.Timestamp(t["entry_date"]).date() == pd.Timestamp(t["exit_date"]).date()


def test_short_breakout():
    rows = [
        ("09:30", 100, 101, 99, 100),     # OR orh 101 / orl 99
        ("09:35", 100, 100.5, 99.5, 100),
        ("09:40", 100, 100.2, 98, 98.5),  # close 98.5 < orl 99 -> SHORT
        ("09:45", 98.5, 99, 96.5, 97),    # entry next open 98.5; target = 99-2 = 97 -> Low 96.5 <= 97
        ("09:50", 97.2, 98, 97, 97.5),    # exit next open 97.2
        ("09:55", 97.5, 97.6, 97, 97.2),
        ("16:00", 97.2, 97.3, 97, 97.1),
    ]
    df = _bars(rows)
    pos = orb_breakout(df, or_minutes=5, target_mult=1.0, stop_mult=1.0)
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1
    t = res["trades"][0]
    assert t["entry_index"] == 3 and t["entry_price"] == 98.5
    # short position marks a gain as price falls; realized return should be positive here.
    assert t["return_pct"] > 0


def test_no_reentry_after_exit_same_session():
    # Price breaks out, hits target, then breaks out AGAIN later the same day -> still ONE trade.
    rows = [
        ("09:30", 100, 101, 99, 100),
        ("09:35", 100, 100.5, 99.5, 100),
        ("09:40", 100, 102, 99.8, 101.5),  # breakout 1 -> long
        ("09:45", 101.5, 103.5, 101, 103), # entry
        ("09:50", 102.8, 103, 102, 100),   # target touched -> exit decided; close back to 100
        ("09:55", 100, 100.2, 99.9, 100),  # back inside OR
        ("10:00", 100, 103, 99.9, 102),    # would re-break orh — must NOT re-enter
        ("10:05", 102, 103, 101.5, 102.5),
        ("16:00", 102.5, 102.6, 102, 102.1),
    ]
    df = _bars(rows)
    pos = orb_breakout(df, or_minutes=5, target_mult=1.0, stop_mult=1.0)
    res = simulate(df, pos, 100_000.0)
    assert len(res["trades"]) == 1   # exactly one trade despite the second breakout


def test_core_returns_stop_levels_for_R():
    df = _bars(LONG_SESSION)
    pos, stop_px, ambiguous = core(df, or_minutes=5, target_mult=1.0, stop_mult=1.0)
    # The stop captured while the trade is live is the long stop (orl = 99).
    live = stop_px[pos.to_numpy() != 0].dropna()
    assert len(live) > 0 and (live == 99.0).all()
    assert isinstance(ambiguous, int)
