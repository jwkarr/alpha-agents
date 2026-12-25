"""turn_of_month — calendar turn-of-month seasonality (a NEW strategy, distinct from the
trend/breakout/RSI/Bollinger/IBS set; it uses NO price indicator at all, only the date).

Documented anomaly: equity-index returns cluster around the month boundary. Go LONG from the
last ``pre_days`` trading days of a month through the first ``post_days`` trading days of the
next month; be FLAT the rest of the month.

The trading days of a month come from the calendar (weekdays), which is knowable before the
month starts. They are NOT counted off the bars loaded in this frame — that count changes
when later bars are deleted, which is look-ahead. The engine still applies its central
shift(1) and fills at the next bar's open. Requires a 'Date' column.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ._spec import Param, StrategySpec


def turn_of_month(df: pd.DataFrame, pre_days: int = 1, post_days: int = 3) -> pd.Series:
    if "Date" not in df.columns:
        raise ValueError("turn_of_month needs a 'Date' column")
    dt = pd.to_datetime(df["Date"]).dt.normalize().reset_index(drop=True)
    n = len(df)
    pos = np.zeros(n, dtype=int)
    pre, post = int(pre_days), int(post_days)

    # One calendar per month, built from the date alone. Truncating the frame cannot
    # change which weekday is the last weekday of that month.
    for month, idx in dt.groupby(dt.dt.to_period("M")).groups.items():
        start = month.to_timestamp()
        end = (month + 1).to_timestamp() - pd.Timedelta(days=1)
        bdays = pd.bdate_range(start, end)
        loc = {ts: i for i, ts in enumerate(bdays)}
        last = len(bdays) - 1
        for i in idx:
            j = loc.get(dt.iloc[i])
            if j is None:
                continue
            if (last - j) < pre or j < post:
                pos[i] = 1

    return pd.Series(pos, index=df.index)


SPEC = StrategySpec(
    fn=turn_of_month,
    defaults={"pre_days": 1, "post_days": 3},
    params=[
        Param("--pre-days", "pre_days", int, "turn_of_month: # of trading days before month-end to be long."),
        Param("--post-days", "post_days", int, "turn_of_month: # of trading days after month-start to be long."),
    ],
)
