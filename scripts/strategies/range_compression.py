"""range_compression — Narrow range day breakout.

When yesterday's range (H-L) is the narrowest of the last N days, today is likely
to see expansion. Enter on the first breakout beyond yesterday's high or low.

Based on Toby Crabel's "Day Trading with Short Term Price Patterns" and the NR4/NR7
pattern widely used by institutional futures traders.

Mechanism: compressed volatility -> energy builds -> breakout. The direction of the
breakout (above PDH or below PDL) determines the trade. Stop at opposite extreme.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, lookback_days: int = 4,
           stop_opposite: bool = True) -> pd.Series:
    """
    Args:
        lookback_days: How many prior days to check for narrow range (4 = NR4, 7 = NR7)
        stop_opposite: Stop at opposite PDH/PDL
    """
    dates = pd.to_datetime(df["Date"])
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Build daily ranges
    daily_data = {}
    cur_date = None
    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
            daily_data[d] = {"high": high[i], "low": low[i]}
        daily_data[d]["high"] = max(daily_data[d]["high"], high[i])
        daily_data[d]["low"] = min(daily_data[d]["low"], low[i])

    sorted_days = sorted(daily_data.keys())
    daily_ranges = {d: daily_data[d]["high"] - daily_data[d]["low"] for d in sorted_days}

    # Determine NR days (narrow range = smallest of last N)
    nr_days = set()
    for idx in range(lookback_days, len(sorted_days)):
        today_range = daily_ranges[sorted_days[idx - 1]]  # yesterday's range
        lookback_ranges = [daily_ranges[sorted_days[idx - j]] for j in range(1, lookback_days + 1)
                          if idx - j >= 0]
        if lookback_ranges and today_range <= min(lookback_ranges):
            nr_days.add(sorted_days[idx])  # today follows a narrow range day

    # Walk bars: on NR days, trade the breakout of yesterday's range
    cur_date = None
    side = 0
    traded = False
    pdh = pdl = np.nan
    live_stop = np.nan

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            traded = False
            live_stop = np.nan

            day_idx = sorted_days.index(d) if d in sorted_days else -1
            if day_idx > 0:
                pdh = daily_data[sorted_days[day_idx - 1]]["high"]
                pdl = daily_data[sorted_days[day_idx - 1]]["low"]
            else:
                pdh = pdl = np.nan

        if np.isnan(pdh) or d not in nr_days:
            continue

        # Check stop
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0

        # Entry
        if not traded and side == 0:
            if close[i] > pdh:
                side = 1
                traded = True
                live_stop = pdl if stop_opposite else pdh - (pdh - pdl) * 0.5
            elif close[i] < pdl:
                side = -1
                traded = True
                live_stop = pdh if stop_opposite else pdl + (pdh - pdl) * 0.5

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"lookback_days": 4, "stop_opposite": True},
    params=[
        Param("--nr-lookback", "lookback_days", int, "NR lookback (4=NR4, 7=NR7)"),
    ],
)
