"""volume_spike_fade — Fade extreme volume spikes.

When a 5-min bar has volume 3x+ above its 20-bar average AND closes near its
extreme (IBS > 0.8 or < 0.2), the move tends to reverse as the liquidity event
exhausts itself. Enter counter-trend, target the VWAP, stop beyond the spike bar.

Mechanism: institutional block orders or stop runs create temporary dislocations.
The spike bar is the climax; the reversion happens over the next 15-30 minutes.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, vol_mult: float = 3.0, vol_ma_period: int = 20,
           ibs_threshold: float = 0.2, hold_bars: int = 6,
           max_trades_per_day: int = 2) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    volume = df["Volume"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)
    vol_ma = pd.Series(volume).rolling(vol_ma_period).mean().to_numpy()

    cur_date = None
    side = 0
    entry_bar = -1
    trades_today = 0

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            side = 0
            entry_bar = -1
            trades_today = 0

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        # Look for volume spike
        if (side == 0 and trades_today < max_trades_per_day
                and not np.isnan(vol_ma[i]) and vol_ma[i] > 0):
            bar_range = high[i] - low[i]
            if bar_range <= 0:
                pos[i] = side
                continue

            ibs = (close[i] - low[i]) / bar_range
            vol_ratio = volume[i] / vol_ma[i]

            if vol_ratio >= vol_mult:
                if ibs >= (1 - ibs_threshold):  # closed near high on volume = fade short
                    side = -1
                    entry_bar = i
                    trades_today += 1
                elif ibs <= ibs_threshold:  # closed near low on volume = fade long
                    side = 1
                    entry_bar = i
                    trades_today += 1

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"vol_mult": 3.0, "vol_ma_period": 20, "ibs_threshold": 0.2,
              "hold_bars": 6, "max_trades_per_day": 2},
    params=[
        Param("--vol-spike-mult", "vol_mult", float, "Volume spike multiplier (default 3x)"),
        Param("--vol-spike-hold", "hold_bars", int, "Bars to hold (default 6 = 30 min)"),
    ],
)
