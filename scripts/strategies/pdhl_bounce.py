"""pdhl_bounce — Prior Day High/Low bounce and breakout.

Two modes:
  "bounce": Buy at prior day low support, sell at prior day high resistance.
            Mean-reversion: price oscillates between yesterday's extremes.
  "breakout": Buy on break above PDH, sell on break below PDL.
              Trend continuation beyond yesterday's range.

The prior day levels are significant because institutional traders and algos
anchor to them. PDH/PDL are among the most watched intraday levels.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, mode: str = "bounce",
           atr_buffer_pct: float = 0.1, stop_atr_mult: float = 1.0) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Build prior day data
    daily_data = {}
    cur_date = None
    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
            daily_data[d] = {"high": high[i], "low": low[i], "close": close[i]}
        daily_data[d]["high"] = max(daily_data[d]["high"], high[i])
        daily_data[d]["low"] = min(daily_data[d]["low"], low[i])
        daily_data[d]["close"] = close[i]

    sorted_days = sorted(daily_data.keys())

    cur_date = None
    side = 0
    traded_long = False
    traded_short = False
    pdh = pdl = np.nan
    live_stop = np.nan

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            traded_long = False
            traded_short = False
            live_stop = np.nan

            day_idx = sorted_days.index(d) if d in sorted_days else -1
            if day_idx > 0:
                pdh = daily_data[sorted_days[day_idx - 1]]["high"]
                pdl = daily_data[sorted_days[day_idx - 1]]["low"]
            else:
                pdh = pdl = np.nan

        if np.isnan(pdh):
            continue

        atr_val = atr[i] if not np.isnan(atr[i]) else (pdh - pdl)
        buffer = atr_buffer_pct * atr_val

        # Check stop
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0

        if mode == "bounce":
            # Long on touch of PDL, short on touch of PDH
            if not traded_long and side == 0 and low[i] <= pdl + buffer and close[i] > pdl:
                side = 1
                traded_long = True
                live_stop = pdl - stop_atr_mult * atr_val

            elif not traded_short and side == 0 and high[i] >= pdh - buffer and close[i] < pdh:
                side = -1
                traded_short = True
                live_stop = pdh + stop_atr_mult * atr_val

        elif mode == "breakout":
            # Long on break above PDH, short on break below PDL
            if not traded_long and side == 0 and close[i] > pdh + buffer:
                side = 1
                traded_long = True
                live_stop = pdh - stop_atr_mult * atr_val

            elif not traded_short and side == 0 and close[i] < pdl - buffer:
                side = -1
                traded_short = True
                live_stop = pdl + stop_atr_mult * atr_val

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"mode": "bounce", "atr_buffer_pct": 0.1, "stop_atr_mult": 1.0},
    params=[
        Param("--pdhl-buffer", "atr_buffer_pct", float, "ATR buffer for touch detection"),
        Param("--pdhl-stop", "stop_atr_mult", float, "Stop distance in ATR multiples"),
    ],
)
