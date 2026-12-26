"""event_spike_fade — Fade large intraday spikes (CPI/FOMC-style moves).

Source: AlgoIndex "FOMC/CPI Impact on ES Futures"

When price makes a sharp move (>1.5 ATR in a single 5-min bar), the initial
reaction often retraces 50%+ before establishing the true direction. This
captures the algo-driven initial spike that overshoots before human traders
assess the data.

Enter counter-trend after a spike bar, targeting 50% retracement. Stop beyond
the spike extreme. Works on any instrument, any time — but strongest around
scheduled data releases.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, spike_atr_mult: float = 1.5,
           retrace_target_pct: float = 50.0, hold_bars: int = 6,
           max_trades_per_day: int = 2) -> pd.Series:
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
    live_stop = np.nan
    live_target = np.nan

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            side = 0
            entry_bar = -1
            trades_today = 0
            live_stop = np.nan
            live_target = np.nan

        atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else abs(high[i] - low[i])
        bar_range = high[i] - low[i]
        bar_move = close[i] - open_[i]

        # Check exits
        if side != 0:
            if i - entry_bar >= hold_bars:
                side = 0
            elif side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0
            elif side == 1 and high[i] >= live_target:
                side = 0
            elif side == -1 and low[i] <= live_target:
                side = 0

        # Detect spike: bar range > spike_atr_mult * ATR with strong close
        if (side == 0 and trades_today < max_trades_per_day
                and bar_range >= spike_atr_mult * atr_val):
            retrace = bar_range * retrace_target_pct / 100

            if bar_move > 0 and close[i] > open_[i]:  # bullish spike -> fade short
                side = -1
                entry_bar = i
                trades_today += 1
                live_stop = high[i] + 0.25 * atr_val
                live_target = close[i] - retrace

            elif bar_move < 0 and close[i] < open_[i]:  # bearish spike -> fade long
                side = 1
                entry_bar = i
                trades_today += 1
                live_stop = low[i] - 0.25 * atr_val
                live_target = close[i] + retrace

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"spike_atr_mult": 1.5, "retrace_target_pct": 50.0, "hold_bars": 6,
              "max_trades_per_day": 2},
    params=[
        Param("--spike-mult", "spike_atr_mult", float, "Spike threshold in ATR (default 1.5)"),
        Param("--spike-retrace", "retrace_target_pct", float, "Retrace target pct (default 50)"),
        Param("--spike-hold", "hold_bars", int, "Max bars to hold"),
    ],
)
