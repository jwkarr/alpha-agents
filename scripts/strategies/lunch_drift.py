"""lunch_drift — Midday upward drift from reduced selling pressure (11:00-14:00 ET).

Source: Vojtko & Dujava (SSRN 2024) "Lunch Effect in the U.S. Stock Market Indices"

U.S. equity markets drift upward 11:00-14:00 ET as human traders step out and
selling pressure drops. Enter long at 11:00, exit at 14:00. Pure time-of-day
seasonality, not a price-pattern signal.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, entry_hour: int = 11, exit_hour: int = 14,
           trend_filter: bool = False) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    n = len(df)
    pos = np.zeros(n, dtype=int)

    ema50 = ind.ema(df["Close"], 50).to_numpy() if trend_filter else None

    for i in range(n):
        h = dates.iloc[i].hour
        m = dates.iloc[i].minute
        t = h * 60 + m
        entry_t = entry_hour * 60
        exit_t = exit_hour * 60

        if entry_t <= t < exit_t:
            if trend_filter and ema50 is not None and i >= 50:
                pos[i] = 1 if close[i] > ema50[i] else -1
            else:
                pos[i] = 1  # long-only bias

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"entry_hour": 11, "exit_hour": 14, "trend_filter": False},
    params=[
        Param("--lunch-entry", "entry_hour", int, "Entry hour ET (default 11)"),
        Param("--lunch-exit", "exit_hour", int, "Exit hour ET (default 14)"),
    ],
)
