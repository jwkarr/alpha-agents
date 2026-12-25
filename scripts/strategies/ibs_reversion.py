"""ibs_reversion — Internal Bar Strength mean-reversion (a NEW strategy, not a variant of the
existing trend/breakout/RSI/Bollinger set).

IBS = (Close - Low) / (High - Low): where the close sits inside the bar's own range.
A close near the LOW (IBS ~0) is an intraday-weak bar that, on mean-reverting instruments
(broad-index / sector ETFs especially), tends to bounce; a close near the HIGH (IBS ~1) is
exhausted. This is a well-documented ETF anomaly and is DISTINCT from rsi_reversion
(momentum-of-close oscillator) and bollinger_meanrev (price-vs-band): IBS uses only the
single bar's own High/Low/Close, no lookback average.

Rules (long-only, stateful):
  Entry  — go long when a completed bar's IBS < ``buy_below`` (weak-close bar).
  Exit   — go flat when IBS > ``sell_above`` (strong-close bar) OR after ``max_hold`` bars.
  Optional regime gate — if ``trend_filter`` is set, only enter when Close > SMA(``trend_len``)
    (buy weakness only inside an uptrend); set trend_filter=0 to disable (pure IBS).

Returns the bare POSITION Series (no stop) — the engine applies the single central shift(1)
and fills at the next bar's open, so there is no look-ahead. IBS reads only the current bar's
H/L/C (and an optional trailing SMA of closes), all <= the signal bar.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def ibs_reversion(
    df: pd.DataFrame,
    buy_below: float = 0.15,
    sell_above: float = 0.85,
    max_hold: int = 10,
    trend_filter: int = 1,
    trend_len: int = 200,
) -> pd.Series:
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)

    rng = high - low
    # Flat bar (High == Low) -> neutral 0.5 so it neither triggers entry nor exit.
    ibs = np.where(rng > 0, (close - low) / np.where(rng > 0, rng, 1.0), 0.5)

    if int(trend_filter):
        sma_t = ind.sma(df["Close"], int(trend_len)).to_numpy()
    else:
        sma_t = np.full(len(df), -np.inf)  # always "in uptrend" -> gate disabled

    pos = np.zeros(len(df), dtype=int)
    holding = False
    bars_held = 0
    for i in range(len(df)):
        if np.isnan(ibs[i]) or np.isnan(sma_t[i]):
            holding, bars_held = False, 0
            pos[i] = 0
            continue
        if not holding:
            if ibs[i] < float(buy_below) and close[i] > sma_t[i]:
                holding, bars_held = True, 0
        else:
            bars_held += 1
            if ibs[i] > float(sell_above) or bars_held >= int(max_hold):
                holding = False
        pos[i] = 1 if holding else 0

    return pd.Series(pos, index=df.index)


SPEC = StrategySpec(
    fn=ibs_reversion,
    defaults={"buy_below": 0.15, "sell_above": 0.85, "max_hold": 10, "trend_filter": 1, "trend_len": 200},
    params=[
        Param("--buy-below", "buy_below", float, "ibs_reversion: enter long when IBS below this (0-1)."),
        Param("--sell-above", "sell_above", float, "ibs_reversion: exit when IBS above this (0-1)."),
        Param("--max-hold", "max_hold", int, "ibs_reversion: max bars to hold before time-stop exit."),
        Param("--trend-filter", "trend_filter", int, "ibs_reversion: 1=only buy above SMA(trend_len), 0=pure IBS."),
        Param("--trend-len", "trend_len", int, "ibs_reversion: SMA length for the optional trend gate."),
    ],
)
