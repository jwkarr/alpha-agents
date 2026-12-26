"""ib_extension — Initial Balance extension breakout.

The Initial Balance (IB) is the high-low range of the first 60 minutes (9:30-10:30).
Market Profile theory says price spends ~70% of the day within 1x IB extension and
~95% within 2x IB extension. When price breaks beyond 1x IB extension, it signals
strong directional conviction.

Enter LONG when price exceeds IB_High + 0.5*IB_Width (1.5x extension).
Enter SHORT when price drops below IB_Low - 0.5*IB_Width.
Stop at IB midpoint. Target at 2x extension or EOD.

This differs from ORB (which uses 15-min range) in both timeframe and mechanism:
IB extension is about Market Profile value area expansion, not momentum breakout.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, ib_minutes: int = 60,
           extension_mult: float = 0.5, target_mult: float = 1.5) -> pd.Series:
    """
    Args:
        ib_minutes: Initial balance window (default 60 = first hour)
        extension_mult: Entry at IB_extreme + mult*IB_width (0.5 = 1.5x extension)
        target_mult: Target at IB_extreme + mult*IB_width (1.5 = 2.5x extension)
    """
    dates = pd.to_datetime(df["Date"])
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    ib_high = ib_low = ib_mid = np.nan
    ib_width = 0
    ib_formed = False
    side = 0
    traded = False
    live_stop = np.nan
    live_target = np.nan
    session_start = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            ib_high = high[i]
            ib_low = low[i]
            ib_formed = False
            side = 0
            traded = False
            live_stop = np.nan
            live_target = np.nan
            session_start = i

        bars_into_session = (i - session_start) * 5  # 5-min bars
        ib_bars = ib_minutes // 5

        # Build IB during first N minutes
        if not ib_formed:
            ib_high = max(ib_high, high[i])
            ib_low = min(ib_low, low[i])

            if i - session_start >= ib_bars - 1:
                ib_formed = True
                ib_width = ib_high - ib_low
                ib_mid = (ib_high + ib_low) / 2
            continue

        if ib_width <= 0:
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

        # Entry: IB extension breakout
        entry_long = ib_high + extension_mult * ib_width
        entry_short = ib_low - extension_mult * ib_width

        if not traded and side == 0:
            if close[i] > entry_long:
                side = 1
                traded = True
                live_stop = ib_mid
                live_target = ib_high + target_mult * ib_width
            elif close[i] < entry_short:
                side = -1
                traded = True
                live_stop = ib_mid
                live_target = ib_low - target_mult * ib_width

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"ib_minutes": 60, "extension_mult": 0.5, "target_mult": 1.5},
    params=[
        Param("--ib-minutes", "ib_minutes", int, "Initial balance window in minutes"),
        Param("--ib-ext", "extension_mult", float, "Extension multiplier for entry"),
        Param("--ib-target", "target_mult", float, "Extension multiplier for target"),
    ],
)
