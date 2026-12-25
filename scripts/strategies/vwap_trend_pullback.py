"""vwap_trend_pullback — buy the first pullback that tags & holds session VWAP, in a
VWAP-trend context (SPEC BATCH 7).

Rule:
  * Above-VWAP bias (Close > vwap): go LONG on a bar that PULLS BACK to tag VWAP yet HOLDS
    above it — ``Low <= vwap < Close``. Stop below the pullback bar's low (the swing the
    pullback defends). Exit when price loses VWAP on a close (Close < vwap), on the stop,
    or at EOD.
  * Below-VWAP bias (Close < vwap): mirror SHORT on a bar that rallies to tag VWAP yet
    HOLDS below — ``High >= vwap > Close``. Stop above the pullback bar's high.

The take-profit is "ride the trend until VWAP is lost / EOD" rather than a fixed price
target — so, like vwap_meanrev, exits are SIGNAL/stop/EOD based and same-bar wins are 0 by
construction (entry fills next-open; the earliest VWAP-loss exit is a later bar's open).
A fixed ``target-mult × risk`` target is a possible v2 once the engine's intrabar target
mechanic (Phase 0b) is wired through a 3-tuple return; v1 deliberately stays on the
2-tuple ``(position, stop)`` path to keep the fill model simple and same-bar-safe.

Flat-EOD: state resets at each session boundary and the position is wrapped in
``flatten_eod``. No look-ahead: raw position + stop returned; the engine shifts once.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def vwap_trend_pullback(
    df: pd.DataFrame,
    stop_buffer: float = 0.0,
    warmup: int = 2,
) -> tuple[pd.Series, pd.Series]:
    """Trend pullback to VWAP. Returns ``(position, stop)``.

    ``stop_buffer`` (price points) widens the stop a touch beyond the pullback extreme.
    ``warmup`` skips the first N session bars where VWAP is barely seeded.
    """
    vwap = ind.vwap_session(df).to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    dates = pd.to_datetime(df["Date"]).dt.date.to_numpy()
    sb = pd.Series(dates).groupby(pd.Series(dates), sort=False).cumcount().to_numpy()
    warm = int(warmup)
    buf = float(stop_buffer)

    n = len(df)
    pos = np.zeros(n, dtype=int)
    stop = np.full(n, np.nan)
    state = 0

    for i in range(n):
        if i > 0 and dates[i] != dates[i - 1]:
            state = 0
        valid = sb[i] >= warm and np.isfinite(vwap[i])
        if state == 0 and valid:
            # LONG: above-VWAP bias, pullback tags VWAP and holds above it.
            if close[i] > vwap[i] and low[i] <= vwap[i]:
                state = 1
                stop[i] = low[i] - buf
            # SHORT: below-VWAP bias, rally tags VWAP and holds below it.
            elif close[i] < vwap[i] and high[i] >= vwap[i]:
                state = -1
                stop[i] = high[i] + buf
        elif state == 1:
            if np.isfinite(vwap[i]) and close[i] < vwap[i]:
                state = 0  # lost VWAP -> exit long
        elif state == -1:
            if np.isfinite(vwap[i]) and close[i] > vwap[i]:
                state = 0  # reclaimed VWAP -> exit short
        pos[i] = state

    position = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return position, pd.Series(stop, index=df.index)


SPEC = StrategySpec(
    fn=vwap_trend_pullback,
    defaults={"stop_buffer": 0.0, "warmup": 2},
    params=[
        Param("--stop-buffer", "stop_buffer", float, "vwap_trend_pullback / vwap_rejection: extra points beyond the pullback/rejection extreme for the stop."),
        Param("--warmup", "warmup", int, "vwap family: skip the first N session bars (degenerate early-session bands)."),
    ],
)
