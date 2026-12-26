"""pdc_magnet — Prior Day Close as a price magnet.

Price tends to revisit the prior day's closing price during the current session.
If the session opens away from PDC, trade toward it. This is different from gap_fill
which targets the gap size — PDC magnet targets the level itself regardless of gap.

Enter when price is > 0.5 ATR away from PDC in the first hour, direction = toward PDC.
Exit when price touches PDC or at EOD. Stop beyond the session extreme.

Based on market microstructure: PDC is the last consensus price, and intraday traders
anchor to it. The gravitational pull is strongest in the first 2 hours.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, min_distance_atr: float = 0.5,
           entry_window_bars: int = 12, atr_stop_mult: float = 1.5) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    daily_data = {}
    cur_date = None
    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
            daily_data[d] = {"close": close[i]}
        daily_data[d]["close"] = close[i]
    sorted_days = sorted(daily_data.keys())

    cur_date = None
    side = 0
    traded = False
    pdc = np.nan
    live_stop = np.nan
    session_start = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            traded = False
            live_stop = np.nan
            session_start = i

            day_idx = sorted_days.index(d) if d in sorted_days else -1
            if day_idx > 0:
                pdc = daily_data[sorted_days[day_idx - 1]]["close"]
            else:
                pdc = np.nan

        if np.isnan(pdc):
            continue

        bars_into = i - session_start
        atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else abs(close[i] - pdc)

        # Check if target hit (touched PDC)
        if side == 1 and high[i] >= pdc:
            side = 0
        elif side == -1 and low[i] <= pdc:
            side = 0

        # Check stop
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0

        # Entry: within first N bars, price away from PDC
        if not traded and side == 0 and bars_into <= entry_window_bars:
            distance = close[i] - pdc
            if abs(distance) >= min_distance_atr * atr_val:
                if distance > 0:  # price above PDC, trade short toward it
                    side = -1
                    traded = True
                    live_stop = close[i] + atr_stop_mult * atr_val
                else:  # price below PDC, trade long toward it
                    side = 1
                    traded = True
                    live_stop = close[i] - atr_stop_mult * atr_val

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"min_distance_atr": 0.5, "entry_window_bars": 12, "atr_stop_mult": 1.5},
    params=[
        Param("--pdc-distance", "min_distance_atr", float, "Min distance from PDC in ATR"),
        Param("--pdc-window", "entry_window_bars", int, "Entry window in bars from open"),
        Param("--pdc-stop", "atr_stop_mult", float, "Stop distance in ATR"),
    ],
)
