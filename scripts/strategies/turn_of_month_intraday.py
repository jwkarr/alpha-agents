"""turn_of_month_intraday — Monthly rebalancing flow drift.

Source: Quantpedia "Turn of Month in Equity Indexes"

Equity indices drift upward during the last 1-2 trading days of the month through
the first 2-3 trading days of the next month due to pension fund inflows and
institutional rebalancing. 70%+ bullish consistency over 50+ years.

Intraday version: go LONG during the turn-of-month window (last 2 trading days +
first 3 trading days). Flat outside this window. Simple calendar-based signal.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, days_before_eom: int = 2,
           days_after_bom: int = 3) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    day_dates = dates.dt.date.to_numpy()
    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Get unique trading days and determine month boundaries
    unique_days = sorted(set(day_dates))

    # For each trading day, determine if it's in the turn-of-month window
    tom_days = set()
    prev_month = None
    month_days = []

    for d in unique_days:
        month_key = (d.year, d.month)
        if month_key != prev_month and prev_month is not None:
            # End of previous month: last N trading days
            for td in month_days[-days_before_eom:]:
                tom_days.add(td)
            # Start of new month: first N trading days
            month_days = [d]
        else:
            month_days.append(d)
        prev_month = month_key

    # Mark first N days of each month
    prev_month = None
    month_count = 0
    for d in unique_days:
        month_key = (d.year, d.month)
        if month_key != prev_month:
            month_count = 0
            prev_month = month_key
        month_count += 1
        if month_count <= days_after_bom:
            tom_days.add(d)

    # Apply signal
    for i in range(n):
        if day_dates[i] in tom_days:
            pos[i] = 1  # long bias during turn-of-month

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"days_before_eom": 2, "days_after_bom": 3},
    params=[
        Param("--tom-before", "days_before_eom", int, "Trading days before month-end"),
        Param("--tom-after", "days_after_bom", int, "Trading days after month-start"),
    ],
)
