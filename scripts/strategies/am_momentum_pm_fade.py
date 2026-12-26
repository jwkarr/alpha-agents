"""am_momentum_pm_fade — Morning momentum, afternoon mean-reversion.

Source: Xu & Zhu (SSRN 2022) "A Tale of One Day: Morning Momentum, Afternoon Reversal"

Cross-sectional momentum is entirely driven by morning price movement (9:30-12:00),
while afternoon moves (12:00-16:00) tend to reverse. For index futures:

AM leg (9:30-12:00): Follow the trend. If price breaks above the first 15-min high,
go LONG and hold until noon. If below the low, go SHORT.

PM leg (12:00-15:55): Fade the morning direction. If the morning was bullish (price
above open by >X%), go SHORT for the afternoon. And vice versa.

Two independent sub-strategies in one, trading different time windows with
different logic.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, am_or_minutes: int = 15,
           pm_min_move_pct: float = 0.1, pm_only: bool = False) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    session_start = 0
    session_open = np.nan
    or_high = -np.inf
    or_low = np.inf
    or_formed = False
    am_direction = 0
    morning_return = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            session_start = i
            session_open = close[i]
            or_high = high[i]
            or_low = low[i]
            or_formed = False
            am_direction = 0
            morning_return = 0

        bars_into = i - session_start
        minutes = bars_into * 5
        or_bars = am_or_minutes // 5

        # Build AM opening range
        if bars_into < or_bars:
            or_high = max(or_high, high[i])
            or_low = min(or_low, low[i])
            if bars_into == or_bars - 1:
                or_formed = True
            continue

        h = dates.iloc[i].hour
        m = dates.iloc[i].minute
        time_minutes = h * 60 + m

        # AM SESSION (until noon): momentum — follow the OR breakout
        if not pm_only and time_minutes < 720 and or_formed:  # 720 = 12:00
            if am_direction == 0:
                if close[i] > or_high:
                    am_direction = 1
                elif close[i] < or_low:
                    am_direction = -1
            pos[i] = am_direction

        # At noon, record the morning return
        if time_minutes == 720 and not np.isnan(session_open):
            morning_return = (close[i] - session_open) / session_open * 100

        # PM SESSION (12:00-15:55): fade the morning direction
        if 720 <= time_minutes <= 955:  # 955 = 15:55
            if abs(morning_return) >= pm_min_move_pct:
                pos[i] = -1 if morning_return > 0 else 1  # fade

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"am_or_minutes": 15, "pm_min_move_pct": 0.1, "pm_only": False},
    params=[
        Param("--am-or-min", "am_or_minutes", int, "AM opening range minutes"),
        Param("--pm-threshold", "pm_min_move_pct", float, "PM min morning return pct to fade"),
    ],
)
