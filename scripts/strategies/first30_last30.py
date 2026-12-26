"""first30_last30 — Market Intraday Momentum: first 30 min predicts last 30 min.

Source: Gao, Han, Li & Zhou (JFE 2018) "Market Intraday Momentum"
        Baltussen, Da, Lammers & Martens (2021) "Hedging Demand and Market Intraday Momentum"

The return in the first 30 minutes of the session positively predicts the return in the
last 30 minutes, driven by gamma hedging demand from options market makers and leveraged
ETF rebalancers who must trade in the same direction near the close.

MECHANISM: Measure cumulative return 9:30-10:00 ET. If positive, go LONG at 15:30 and
exit at 15:55 (last bar before close). If negative, go SHORT. Flat outside these windows.

No look-ahead: the first-30-min return is fully known by 10:00; the position is taken at
15:30, well after the signal forms. Flat-by-close via flatten_eod.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def signal(
    df: pd.DataFrame,
    signal_minutes: int = 30,
    entry_minutes_before_close: int = 30,
    min_move_pct: float = 0.0,
) -> pd.Series:
    """First-30/Last-30 intraday momentum.

    Args:
        signal_minutes: Minutes from open to measure signal (default 30 = 9:30-10:00)
        entry_minutes_before_close: Enter this many minutes before close (default 30 = 15:30)
        min_move_pct: Minimum absolute return in signal window to trigger (0 = any move)
    """
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Group bars by session
    cur_date = None
    session_start_idx = 0
    session_open_price = np.nan
    signal_direction = 0  # +1 or -1 from first 30 min

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            session_start_idx = i
            session_open_price = close[i]  # first bar's close ~ open price
            signal_direction = 0

        minutes_into_session = (i - session_start_idx) * 5  # 5-min bars

        # At the end of the signal window, determine direction
        if minutes_into_session == signal_minutes and not np.isnan(session_open_price):
            ret = (close[i] - session_open_price) / session_open_price * 100
            if abs(ret) >= min_move_pct:
                signal_direction = 1 if ret > 0 else -1

        # Entry window: last N minutes of session (330 min total in RTH = 9:30-15:55)
        entry_start = 390 - entry_minutes_before_close  # 390 min = 6.5 hours RTH
        if entry_start <= minutes_into_session <= 385:  # 385 = 15:55, last bar
            pos[i] = signal_direction

    result = pd.Series(pos, index=df.index)
    return ind.flatten_eod(result, df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"signal_minutes": 30, "entry_minutes_before_close": 30, "min_move_pct": 0.0},
    params=[
        Param("--signal-minutes", "signal_minutes", int, "Minutes from open to measure signal (default 30)"),
        Param("--entry-before-close", "entry_minutes_before_close", int, "Enter this many min before close"),
        Param("--min-move", "min_move_pct", float, "Minimum signal move in percent"),
    ],
)
