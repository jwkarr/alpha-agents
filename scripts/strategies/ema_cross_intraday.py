"""ema_cross_intraday — Fast/slow EMA crossover on 5-min bars, flat-by-close.

Classic trend-following on the intraday timeframe. When the fast EMA crosses above
the slow EMA, go LONG. When below, go SHORT. Flat at EOD.

Simple but effective on trending instruments like NQ/ES. The key parameter is
the speed — too fast = whipsaw, too slow = miss the move. Default 8/21 is a
common scalper setup.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, fast_period: int = 8, slow_period: int = 21,
           min_bars_into_session: int = 3) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    ema_fast = ind.ema(df["Close"], fast_period).to_numpy()
    ema_slow = ind.ema(df["Close"], slow_period).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    session_start = 0

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            session_start = i

        if i - session_start < min_bars_into_session:
            continue

        if np.isnan(ema_fast[i]) or np.isnan(ema_slow[i]):
            continue

        if ema_fast[i] > ema_slow[i]:
            pos[i] = 1
        elif ema_fast[i] < ema_slow[i]:
            pos[i] = -1

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"fast_period": 8, "slow_period": 21, "min_bars_into_session": 3},
    params=[
        Param("--ema-intra-fast", "fast_period", int, "Fast EMA period (default 8)"),
        Param("--ema-intra-slow", "slow_period", int, "Slow EMA period (default 21)"),
    ],
)
