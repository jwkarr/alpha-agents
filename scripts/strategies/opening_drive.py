"""opening_drive — First 5-min candle momentum continuation.

Simple momentum: if the first 5-min bar is strongly bullish (close near high,
large range), go long for the morning session. If strongly bearish, go short.
Exit after N bars or at a fixed time. Captures the opening institutional order
flow direction.

Based on the empirical observation that the first 5-min bar's direction predicts
the next 30-60 minutes of price action with ~55-60% accuracy on index futures.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, hold_bars: int = 6, min_range_atr: float = 0.3,
           bar_quality: float = 0.6) -> pd.Series:
    """
    Args:
        hold_bars: Bars to hold after entry (6 = 30 min on 5-min bars)
        min_range_atr: Min first-bar range as fraction of ATR to trigger
        bar_quality: Min (close-low)/(high-low) for bullish, or max for bearish
    """
    dates = pd.to_datetime(df["Date"])
    open_ = df["Open"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    direction = 0
    entry_bar = -1
    traded = False

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            direction = 0
            entry_bar = -1
            traded = False

        bars_into_session = i - np.searchsorted(day_dates, cur_date)

        # First bar of the session: evaluate quality
        if bars_into_session == 0 and not traded:
            bar_range = high[i] - low[i]
            atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else bar_range

            if bar_range < min_range_atr * atr_val:
                continue  # too small, skip

            ibs = (close[i] - low[i]) / bar_range if bar_range > 0 else 0.5

            if ibs >= bar_quality and close[i] > open_[i]:
                direction = 1   # bullish drive
                entry_bar = i
                traded = True
            elif ibs <= (1 - bar_quality) and close[i] < open_[i]:
                direction = -1  # bearish drive
                entry_bar = i
                traded = True

        # Hold for N bars
        if direction != 0 and entry_bar >= 0:
            if i - entry_bar <= hold_bars:
                pos[i] = direction
            else:
                direction = 0

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"hold_bars": 6, "min_range_atr": 0.3, "bar_quality": 0.6},
    params=[
        Param("--drive-hold", "hold_bars", int, "Bars to hold (default 6 = 30 min)"),
        Param("--drive-range", "min_range_atr", float, "Min bar range as ATR fraction"),
        Param("--drive-quality", "bar_quality", float, "Min IBS for bullish (default 0.6)"),
    ],
)
