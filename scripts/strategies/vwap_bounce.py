"""vwap_bounce — Buy pullbacks to VWAP in an uptrend, sell rallies to VWAP in downtrend.

VWAP is the institutional benchmark. When price pulls back to VWAP and bounces,
it signals that institutions are still accumulating at fair value. Go LONG on the
bounce. The trend is determined by whether price is generally above or below VWAP.

Entry: price touches VWAP (within tolerance) AND the prior bar was moving toward VWAP
       AND the current bar bounces away from it.
Stop: below VWAP by ATR. Target: prior swing high or hold for N bars.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, touch_tolerance_atr: float = 0.15,
           hold_bars: int = 12, atr_stop_mult: float = 0.75,
           min_bars_into_session: int = 6,
           max_trades_per_day: int = 2) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    volume = df["Volume"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    # Compute session VWAP
    typical = (high + low + close) / 3
    n = len(df)
    vwap = np.full(n, np.nan)
    cum_tp_vol = 0.0
    cum_vol = 0.0
    cur_date = None

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            cum_tp_vol = 0.0
            cum_vol = 0.0
        cum_tp_vol += typical[i] * volume[i]
        cum_vol += volume[i]
        vwap[i] = cum_tp_vol / cum_vol if cum_vol > 0 else typical[i]

    pos = np.zeros(n, dtype=int)
    cur_date = None
    side = 0
    entry_bar = -1
    trades_today = 0
    live_stop = np.nan
    session_start = 0

    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
            side = 0
            entry_bar = -1
            trades_today = 0
            live_stop = np.nan
            session_start = i

        bars_into = i - session_start
        if bars_into < min_bars_into_session or np.isnan(vwap[i]):
            pos[i] = side
            continue

        atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else abs(high[i] - low[i])
        tolerance = touch_tolerance_atr * atr_val

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        # Check stop
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0

        # Look for VWAP bounce
        if side == 0 and trades_today < max_trades_per_day and i > 0:
            # Long bounce: price was above VWAP, pulled back to touch it, bouncing up
            if (close[i - 1] > vwap[i - 1]  # was above VWAP
                    and low[i] <= vwap[i] + tolerance  # touched VWAP
                    and close[i] > vwap[i]  # bouncing back above
                    and close[i] > close[i - 1]):  # green bar
                side = 1
                entry_bar = i
                trades_today += 1
                live_stop = vwap[i] - atr_stop_mult * atr_val

            # Short bounce: price was below VWAP, rallied to touch it, rejected
            elif (close[i - 1] < vwap[i - 1]
                  and high[i] >= vwap[i] - tolerance
                  and close[i] < vwap[i]
                  and close[i] < close[i - 1]):
                side = -1
                entry_bar = i
                trades_today += 1
                live_stop = vwap[i] + atr_stop_mult * atr_val

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"touch_tolerance_atr": 0.15, "hold_bars": 12, "atr_stop_mult": 0.75,
              "min_bars_into_session": 6, "max_trades_per_day": 2},
    params=[
        Param("--vwap-tol", "touch_tolerance_atr", float, "VWAP touch tolerance in ATR"),
        Param("--vwap-hold", "hold_bars", int, "Bars to hold (default 12)"),
        Param("--vwap-stop", "atr_stop_mult", float, "Stop distance below VWAP in ATR"),
    ],
)
