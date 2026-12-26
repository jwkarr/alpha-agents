"""power_hour — Last-hour momentum/mean-reversion based on intraday trend strength.

Source: Baltussen, Da & Soebhag (SSRN 2024) "End-of-Day Reversal"
        Xu & Zhu (SSRN 2022) "Morning Momentum, Afternoon Reversal"

Two modes:
  "momentum": If the day's cumulative return is positive at 15:00, go LONG for
              the last hour. Captures late-day institutional buying / gamma hedging.
  "reversal": If the day's cumulative return exceeds a threshold, FADE it.
              Captures end-of-day mean reversion on extreme days.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, mode: str = "momentum",
           entry_minutes_before_close: int = 60,
           threshold_pct: float = 0.0) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    session_open = np.nan

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            session_open = close[i]

        minutes_into_session = (i - np.searchsorted(day_dates, cur_date)) * 5
        entry_start = 390 - entry_minutes_before_close

        if minutes_into_session >= entry_start and not np.isnan(session_open):
            day_return = (close[i] - session_open) / session_open * 100

            if mode == "momentum":
                if day_return > threshold_pct:
                    pos[i] = 1
                elif day_return < -threshold_pct:
                    pos[i] = -1
            elif mode == "reversal":
                if day_return > threshold_pct and threshold_pct > 0:
                    pos[i] = -1  # fade the up move
                elif day_return < -threshold_pct and threshold_pct > 0:
                    pos[i] = 1   # fade the down move
                elif threshold_pct == 0:
                    # No threshold in reversal mode: fade any move
                    pos[i] = -1 if day_return > 0 else 1

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"mode": "momentum", "entry_minutes_before_close": 60, "threshold_pct": 0.0},
    params=[
        Param("--ph-entry", "entry_minutes_before_close", int, "Enter N min before close"),
        Param("--ph-threshold", "threshold_pct", float, "Min day return pct to trigger"),
    ],
)
