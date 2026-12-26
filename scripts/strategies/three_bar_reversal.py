"""three_bar_reversal — Exhaustion pattern: 3 consecutive directional bars then fade.

When 3+ consecutive 5-min bars all close in the same direction (all up or all down),
the move is often exhausted. Enter counter-trend on the 4th bar. This captures
micro-trend exhaustion and short-term mean reversion.

Add a minimum cumulative move threshold (ATR-scaled) to filter noise.
Stop beyond the extreme of the 3-bar run. Target = reversion to the start of the run.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, consecutive: int = 3, min_move_atr: float = 0.5,
           hold_bars: int = 4, max_trades_per_day: int = 3) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    open_ = df["Open"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    side = 0
    entry_bar = -1
    trades_today = 0
    up_count = 0
    down_count = 0
    run_start_price = np.nan

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            side = 0
            entry_bar = -1
            trades_today = 0
            up_count = 0
            down_count = 0
            run_start_price = np.nan

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        # Track consecutive bars
        if close[i] > open_[i]:  # bullish bar
            if up_count == 0:
                run_start_price = open_[i]
            up_count += 1
            down_count = 0
        elif close[i] < open_[i]:  # bearish bar
            if down_count == 0:
                run_start_price = open_[i]
            down_count += 1
            up_count = 0
        else:
            up_count = 0
            down_count = 0

        atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else 1

        # Check for exhaustion pattern
        if side == 0 and trades_today < max_trades_per_day:
            if up_count >= consecutive and not np.isnan(run_start_price):
                move = close[i] - run_start_price
                if move >= min_move_atr * atr_val:
                    side = -1  # fade the up run
                    entry_bar = i
                    trades_today += 1
                    up_count = 0

            elif down_count >= consecutive and not np.isnan(run_start_price):
                move = run_start_price - close[i]
                if move >= min_move_atr * atr_val:
                    side = 1  # fade the down run
                    entry_bar = i
                    trades_today += 1
                    down_count = 0

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"consecutive": 3, "min_move_atr": 0.5, "hold_bars": 4,
              "max_trades_per_day": 3},
    params=[
        Param("--3bar-consec", "consecutive", int, "Consecutive bars to trigger (default 3)"),
        Param("--3bar-move", "min_move_atr", float, "Min move in ATR (default 0.5)"),
        Param("--3bar-hold", "hold_bars", int, "Bars to hold (default 4)"),
    ],
)
