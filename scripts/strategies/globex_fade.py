"""globex_fade — Fade the overnight (Globex) session move in the first 30 min of RTH.

Source: Iwanaga & Sakemoto (SSRN 2025) "Overnight Return Predicts First Half-Hour"

When the overnight move (prior RTH close to current RTH open) is strongly directional,
the first 30 minutes of RTH tend to reverse. This is driven by thin overnight liquidity
causing overshoot that corrects when RTH depth arrives.

Different from gap_fill: this keys on overnight return MAGNITUDE, not gap size relative
to PDC. Active on days with large overnight moves regardless of gap.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, min_overnight_pct: float = 0.3,
           hold_bars: int = 6, atr_stop_mult: float = 1.5) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Get prior day close
    daily_close = {}
    cur_date = None
    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
        daily_close[d] = close[i]
    sorted_days = sorted(daily_close.keys())

    cur_date = None
    side = 0
    entry_bar = -1
    traded = False
    session_start = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            entry_bar = -1
            traded = False
            session_start = i

            day_idx = sorted_days.index(d) if d in sorted_days else -1
            if day_idx > 0:
                prior_close = daily_close[sorted_days[day_idx - 1]]
                overnight_ret = (close[i] - prior_close) / prior_close * 100
            else:
                overnight_ret = 0

        bars_into = i - session_start

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        # Entry: fade the overnight move in first 6 bars (30 min)
        if not traded and side == 0 and bars_into <= 1:
            if abs(overnight_ret) >= min_overnight_pct:
                atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else abs(close[i] * 0.01)
                if overnight_ret > 0:
                    side = -1  # fade the overnight rally
                    traded = True
                    entry_bar = i
                else:
                    side = 1   # fade the overnight drop
                    traded = True
                    entry_bar = i

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"min_overnight_pct": 0.3, "hold_bars": 6, "atr_stop_mult": 1.5},
    params=[
        Param("--globex-min", "min_overnight_pct", float, "Min overnight return pct to fade"),
        Param("--globex-hold", "hold_bars", int, "Bars to hold (default 6 = 30 min)"),
    ],
)
