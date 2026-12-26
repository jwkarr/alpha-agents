"""bollinger_squeeze — Intraday Bollinger Band squeeze breakout.

When Bollinger Band width contracts to a multi-bar low (squeeze), volatility is
coiling for a breakout. Enter on the first close outside the bands after a squeeze.

Mechanism: low volatility -> energy builds -> explosive move. The squeeze detects
the coil; the band break detects the direction.

Different from noise_band (which uses daily vol) — this uses intraday 5-min vol.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, bb_period: int = 20, num_std: float = 2.0,
           squeeze_lookback: int = 60, squeeze_percentile: float = 20.0,
           hold_bars: int = 12) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    # Compute Bollinger Bands
    sma = pd.Series(close).rolling(bb_period).mean().to_numpy()
    std = pd.Series(close).rolling(bb_period).std().to_numpy()
    upper = sma + num_std * std
    lower = sma - num_std * std
    bb_width = (upper - lower) / sma  # normalized band width

    # Band width percentile rank (rolling)
    bb_pctile = pd.Series(bb_width).rolling(squeeze_lookback).rank(pct=True).to_numpy() * 100

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    side = 0
    entry_bar = -1
    traded = False
    in_squeeze = False
    session_start = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            entry_bar = -1
            traded = False
            in_squeeze = False
            session_start = i

        if np.isnan(bb_pctile[i]) or np.isnan(upper[i]):
            pos[i] = side
            continue

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        # Detect squeeze (band width in bottom percentile)
        if bb_pctile[i] <= squeeze_percentile:
            in_squeeze = True

        # Breakout from squeeze
        if in_squeeze and not traded and side == 0:
            if close[i] > upper[i]:
                side = 1
                entry_bar = i
                traded = True
                in_squeeze = False
            elif close[i] < lower[i]:
                side = -1
                entry_bar = i
                traded = True
                in_squeeze = False

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"bb_period": 20, "num_std": 2.0, "squeeze_lookback": 60,
              "squeeze_percentile": 20.0, "hold_bars": 12},
    params=[
        Param("--bb-squeeze-period", "bb_period", int, "Bollinger period (default 20)"),
        Param("--bb-squeeze-std", "num_std", float, "Num standard deviations (default 2.0)"),
        Param("--bb-squeeze-hold", "hold_bars", int, "Bars to hold after breakout"),
    ],
)
