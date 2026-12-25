"""vwap_rejection — fade a retest that REJECTS session VWAP, with a VWAP-slope filter
(SPEC BATCH 8).

Distinct from ``vwap_trend_pullback``: this one demands the VWAP itself be SLOPING in the
trade direction over the last ``slope_lookback`` bars — it shorts retests of a falling
VWAP and longs retests of a rising VWAP, i.e. it fades failed reclaims of a trending VWAP
rather than buying pullbacks in a flat-bias context.

Rule:
  * Down context (Close < vwap AND vwap sloping DOWN): SHORT the retest that pokes up into
    VWAP but closes back below — ``High >= vwap > Close``. Stop above the rejection bar's
    high (the rejection extreme). Exit on a close back above VWAP, the stop, or EOD.
  * Up context (Close > vwap AND vwap sloping UP): mirror LONG on ``Low <= vwap < Close``;
    stop below the rejection bar's low.

Exits are SIGNAL/stop/EOD based (the "target" is continuation away from VWAP, not a fixed
price), so same-bar wins are 0 by construction. Flat-EOD via per-session state reset +
``flatten_eod``. No look-ahead: raw position + stop; the engine shifts once. The slope test
``vwap[i] < vwap[i-slope_lookback]`` only looks at PAST bars in the same session (guarded by
``sb[i] >= slope_lookback``).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def vwap_rejection(
    df: pd.DataFrame,
    slope_lookback: int = 5,
    stop_buffer: float = 0.0,
    warmup: int = 5,
) -> tuple[pd.Series, pd.Series]:
    """Fade VWAP rejections in a sloping-VWAP context. Returns ``(position, stop)``.

    ``slope_lookback`` = bars over which VWAP must be falling (shorts) / rising (longs).
    ``warmup`` should be >= ``slope_lookback`` so the slope window is fully in-session.
    """
    vwap = ind.vwap_session(df).to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    dates = pd.to_datetime(df["Date"]).dt.date.to_numpy()
    sb = pd.Series(dates).groupby(pd.Series(dates), sort=False).cumcount().to_numpy()
    lb = int(slope_lookback)
    warm = max(int(warmup), lb)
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
            slope_down = sb[i] >= lb and np.isfinite(vwap[i - lb]) and vwap[i] < vwap[i - lb]
            slope_up = sb[i] >= lb and np.isfinite(vwap[i - lb]) and vwap[i] > vwap[i - lb]
            # SHORT: down context, retest pokes up to VWAP and is rejected.
            if slope_down and close[i] < vwap[i] and high[i] >= vwap[i]:
                state = -1
                stop[i] = high[i] + buf
            # LONG: up context, retest dips to VWAP and is rejected (held above).
            elif slope_up and close[i] > vwap[i] and low[i] <= vwap[i]:
                state = 1
                stop[i] = low[i] - buf
        elif state == -1:
            if np.isfinite(vwap[i]) and close[i] > vwap[i]:
                state = 0
        elif state == 1:
            if np.isfinite(vwap[i]) and close[i] < vwap[i]:
                state = 0
        pos[i] = state

    position = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return position, pd.Series(stop, index=df.index)


SPEC = StrategySpec(
    fn=vwap_rejection,
    defaults={"slope_lookback": 5, "stop_buffer": 0.0, "warmup": 5},
    params=[
        Param("--slope-lookback", "slope_lookback", int, "vwap_rejection: bars over which VWAP must slope in the trade direction."),
        Param("--stop-buffer", "stop_buffer", float, "vwap_trend_pullback / vwap_rejection: extra points beyond the pullback/rejection extreme for the stop."),
        Param("--warmup", "warmup", int, "vwap family: skip the first N session bars (degenerate early-session bands)."),
    ],
)
