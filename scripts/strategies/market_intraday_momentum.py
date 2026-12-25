"""market_intraday_momentum — the first half-hour predicts the last half-hour.

Gao, Han, Li & Zhou, *Journal of Financial Economics* (2018), "Market Intraday Momentum":
the sign of the FIRST half-hour return predicts the sign of the LAST half-hour return.

Implementation on NQ 5-min RTH bars (start-of-bar labels, naive ET, 09:30-16:00):
    r_open  = first ``open_min`` minutes return = Close(last open-window bar) / Open(first
              session bar) - 1. The 6 bars 09:30..09:55 span 09:30->10:00 exactly.
    At the START of the last ``close_min`` minutes, take position = sign(r_open) and hold
    into the close. r_open is fully known by 10:00, so reading it at 15:30 is not look-ahead.

Engine timing (the load-bearing nuance — the engine applies ONE central shift(1) and fills
at the next bar's open, and flatten_eod zeros the last 2 bars of each session):
    We emit the position on the entry-window bars EXCEPT the last two, anchored to each
    session's SCHEDULED end via ind.bars_to_close (16:00, or 13:00 on early-close days). With shift(1) that fills the entry at the
    FIRST close-window bar's open (15:30) and exits at the last bar's open (15:55).
    => actual held window = 15:30 open -> 15:55 open (~25 min of the 30-min last window;
       the engine cannot exit at the 16:00 close print without leaking the 15:55 bar
       overnight, so 15:55-open is the honest exit). Everything is anchored to the session's
       scheduled close, so half-days (13:00 close) are handled without reading future bars.

Filters / sweeps:
    --min-ropen : only trade days where |r_open| >= this (fractional return). The effect is
                  STRONGER on high-magnitude / high-vol days (see the JFE paper and the raw
                  hit-rate study in research/intraday_backtests/analyze_intraday_momentum_hitrate.py),
                  so a magnitude gate is the primary filter. 0.0 = trade every day.
    --open-min / --close-min : window lengths in minutes (defaults 30 / 30 = the paper).

Direction is in the conditions (long if r_open>0, short if r_open<0); no engine flag.
Flat-EOD via flatten_eod (mandatory for every intraday strategy).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec

BAR_MIN = 5


def _r_open(df: pd.DataFrame, n_open: int) -> pd.Series:
    """Per-session first-window return, broadcast to every bar of that session.

    Known the moment the opening window closes (~10:00) — used only to size the LAST-30-min
    trade, so it is in the past at entry. NaN until the window closes is irrelevant here
    because we only read r_open on the close-window bars (late in the session).
    """
    dates = pd.to_datetime(df["Date"]).dt.date
    g = df.groupby(dates, sort=False)
    rank_start = g.cumcount()
    # Open of the first session bar, broadcast across the session.
    open_first = df["Open"].where(rank_start == 0)
    open_first = open_first.groupby(dates).transform("max")
    # Close of the last opening-window bar (rank_start == n_open-1), broadcast.
    close_win = df["Close"].where(rank_start == n_open - 1)
    close_win = close_win.groupby(dates).transform("max")
    return close_win / open_first - 1.0


def market_intraday_momentum(
    df: pd.DataFrame,
    open_min: int = 30,
    close_min: int = 30,
    min_ropen: float = 0.0,
) -> pd.Series:
    """Long the last ``close_min`` min if the first ``open_min`` min was up; short if down."""
    open_min, close_min = int(open_min), int(close_min)
    n_open = open_min // BAR_MIN
    n_close = close_min // BAR_MIN

    r_open = _r_open(df, n_open)
    side = np.sign(r_open).fillna(0.0)
    if float(min_ropen) > 0.0:
        side = side.where(r_open.abs() >= float(min_ropen), 0.0)

    # Entry window keyed to the SCHEDULED session end (half-day proof). With the engine's
    # shift(1) this fills the entry at the first close-window bar's open (rank n_close-1,
    # e.g. 15:30) and exits at the last bar's open (rank 0, e.g. 15:55); rank 0/1 stay flat
    # so the trade never leaks past the close. Emit on ranks [2 .. n_close]; flatten_eod
    # re-zeros 0/1.
    rank_end = ind.bars_to_close(df)
    in_window = (rank_end >= 2) & (rank_end <= n_close)

    pos = pd.Series(0, index=df.index, dtype=int)
    pos[in_window.to_numpy()] = side[in_window.to_numpy()].astype(int)
    return ind.flatten_eod(pos, df)


SPEC = StrategySpec(
    fn=market_intraday_momentum,
    defaults={"open_min": 30, "close_min": 30, "min_ropen": 0.0},
    params=[
        Param("--open-min", "open_min", int,
              "market_intraday_momentum: opening-window length in minutes (default 30)."),
        Param("--close-min", "close_min", int,
              "market_intraday_momentum: closing/entry-window length in minutes (default 30)."),
        Param("--min-ropen", "min_ropen", float,
              "market_intraday_momentum: only trade days with |r_open| >= this fractional "
              "return (magnitude gate; the effect is stronger on high-magnitude days). "
              "0 = trade every day."),
    ],
)
