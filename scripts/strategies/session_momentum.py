"""session_momentum — Trend continuation based on cumulative session return.

If the session has trended strongly in one direction (cumulative return > threshold),
join the trend. This captures the "trend days" that move in one direction all day.
Only enters after confirming the trend has persisted for N bars.

Different from ORB (which trades the opening range break) and EMA cross (which uses
moving averages). This uses raw cumulative session return as the signal — the simplest
possible momentum measure.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, threshold_pct: float = 0.3,
           confirm_bars: int = 12, min_bars_into_session: int = 12) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    session_open = np.nan
    session_start = 0
    confirmed_direction = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            session_open = close[i]
            session_start = i
            confirmed_direction = 0

        bars_into = i - session_start
        if np.isnan(session_open) or bars_into < min_bars_into_session:
            continue

        session_return = (close[i] - session_open) / session_open * 100

        # Confirm direction: return must exceed threshold for N consecutive bars
        if abs(session_return) >= threshold_pct:
            # Check if the last confirm_bars all had same-sign session return
            all_same = True
            if bars_into >= confirm_bars:
                for j in range(max(0, i - confirm_bars + 1), i + 1):
                    ret_j = (close[j] - session_open) / session_open * 100
                    if session_return > 0 and ret_j < threshold_pct * 0.5:
                        all_same = False
                        break
                    elif session_return < 0 and ret_j > -threshold_pct * 0.5:
                        all_same = False
                        break

            if all_same:
                confirmed_direction = 1 if session_return > 0 else -1

        pos[i] = confirmed_direction

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"threshold_pct": 0.3, "confirm_bars": 12, "min_bars_into_session": 12},
    params=[
        Param("--sess-threshold", "threshold_pct", float, "Session return threshold pct"),
        Param("--sess-confirm", "confirm_bars", int, "Bars to confirm trend"),
    ],
)
