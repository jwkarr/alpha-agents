"""day_of_week — Day-of-week seasonality on futures.

Academic research shows persistent day-of-week effects:
  - Monday: historically weak (weekend risk aversion)
  - Tuesday: bounce from Monday weakness
  - Wednesday: volatile (mid-week positioning, often FOMC)
  - Thursday: trend continuation
  - Friday: position squaring before weekend

This strategy trades the strongest empirical pattern: LONG on Tuesday/Wednesday,
SHORT (or flat) on Monday/Friday. Can be configured for different day biases.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, long_days: str = "1,2,3",
           short_days: str = "", trend_filter: bool = True) -> pd.Series:
    """
    Args:
        long_days: Comma-separated day numbers to go long (0=Mon, 1=Tue, ..., 4=Fri)
        short_days: Comma-separated day numbers to go short
        trend_filter: If True, only go long above EMA(50), short below
    """
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    day_of_week = dates.dt.dayofweek.to_numpy()

    long_set = set(int(x) for x in long_days.split(",") if x.strip()) if long_days else set()
    short_set = set(int(x) for x in short_days.split(",") if x.strip()) if short_days else set()

    ema50 = ind.ema(df["Close"], 50).to_numpy() if trend_filter else None

    n = len(df)
    pos = np.zeros(n, dtype=int)

    for i in range(n):
        dow = day_of_week[i]

        if dow in long_set:
            if trend_filter and ema50 is not None and not np.isnan(ema50[i]):
                pos[i] = 1 if close[i] > ema50[i] else 0
            else:
                pos[i] = 1
        elif dow in short_set:
            if trend_filter and ema50 is not None and not np.isnan(ema50[i]):
                pos[i] = -1 if close[i] < ema50[i] else 0
            else:
                pos[i] = -1

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"long_days": "1,2,3", "short_days": "", "trend_filter": True},
    params=[
        Param("--dow-long", "long_days", str, "Long days (0=Mon..4=Fri, comma-sep)"),
        Param("--dow-short", "short_days", str, "Short days (0=Mon..4=Fri, comma-sep)"),
    ],
)
