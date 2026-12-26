"""pivot_bounce — Classic floor-trader pivot point strategy.

Computes daily pivot levels from prior session OHLC:
  Pivot = (H + L + C) / 3
  R1 = 2*Pivot - L
  S1 = 2*Pivot - H
  R2 = Pivot + (H - L)
  S2 = Pivot - (H - L)

Goes LONG when price touches S1 from above (bounce off support).
Goes SHORT when price touches R1 from below (rejection at resistance).
Target = pivot point. Stop = beyond S2/R2.

Pivot levels are pre-computed from prior day — no look-ahead.
Flat by close. One trade per level per session.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, level: str = "s1r1",
           stop_at_s2r2: bool = True, target_pivot: bool = True) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    open_ = df["Open"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Compute prior-day OHLC
    daily_data = {}
    cur_date = None
    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
            daily_data[d] = {"high": high[i], "low": low[i], "close": close[i]}
        daily_data[d]["high"] = max(daily_data[d]["high"], high[i])
        daily_data[d]["low"] = min(daily_data[d]["low"], low[i])
        daily_data[d]["close"] = close[i]

    sorted_days = sorted(daily_data.keys())

    # Walk sessions
    cur_date = None
    side = 0
    traded_long = False
    traded_short = False
    live_stop = np.nan
    live_target = np.nan

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            traded_long = False
            traded_short = False
            live_stop = np.nan
            live_target = np.nan

            # Get prior day's levels
            day_idx = sorted_days.index(d) if d in sorted_days else -1
            if day_idx > 0:
                pd_data = daily_data[sorted_days[day_idx - 1]]
                pdh = pd_data["high"]
                pdl = pd_data["low"]
                pdc = pd_data["close"]
                pivot = (pdh + pdl + pdc) / 3
                r1 = 2 * pivot - pdl
                s1 = 2 * pivot - pdh
                r2 = pivot + (pdh - pdl)
                s2 = pivot - (pdh - pdl)
            else:
                pivot = r1 = s1 = r2 = s2 = np.nan

        if np.isnan(pivot):
            continue

        # Check exits
        if side != 0:
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0
            elif side == 1 and high[i] >= live_target:
                side = 0
            elif side == -1 and low[i] <= live_target:
                side = 0

        # Entry: bounce off S1 (long) or rejection at R1 (short)
        if side == 0:
            if not traded_long and low[i] <= s1 and close[i] > s1:
                # Price touched S1 and bounced — go long
                side = 1
                traded_long = True
                live_stop = s2 if stop_at_s2r2 else s1 - (pivot - s1)
                live_target = pivot if target_pivot else r1

            elif not traded_short and high[i] >= r1 and close[i] < r1:
                # Price touched R1 and rejected — go short
                side = -1
                traded_short = True
                live_stop = r2 if stop_at_s2r2 else r1 + (r1 - pivot)
                live_target = pivot if target_pivot else s1

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"level": "s1r1", "stop_at_s2r2": True, "target_pivot": True},
    params=[],
)
