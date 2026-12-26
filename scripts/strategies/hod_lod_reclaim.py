"""hod_lod_reclaim — High/Low of Day reclaim after pullback.

When price sets a new High of Day, pulls back, then reclaims that HOD level,
it signals strong buyers defending the level. Go LONG on the reclaim.
Mirror for LOD: new low, bounce, break below again = SHORT.

This is a "failed pullback" pattern — the initial breakout, the test, and
the confirmation. Active traders watch HOD/LOD closely, so reclaims attract
momentum.

Requires at least 30 minutes into the session (6 bars) before looking for
reclaims to avoid noise from the opening rotation.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, pullback_bars: int = 3, min_bars_into_session: int = 6,
           hold_bars: int = 12, atr_stop_mult: float = 1.0) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    side = 0
    entry_bar = -1
    session_high = -np.inf
    session_low = np.inf
    hod_bar = -1
    lod_bar = -1
    hod_pulled_back = False
    lod_pulled_back = False
    traded_long = False
    traded_short = False
    live_stop = np.nan
    session_start = 0

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            cur_date = d
            side = 0
            entry_bar = -1
            session_high = high[i]
            session_low = low[i]
            hod_bar = i
            lod_bar = i
            hod_pulled_back = False
            lod_pulled_back = False
            traded_long = False
            traded_short = False
            live_stop = np.nan
            session_start = i

        bars_into = i - session_start

        # Track session highs/lows — only update when NOT in a trade
        if side == 0:
            if high[i] > session_high:
                session_high = high[i]
                hod_bar = i
                hod_pulled_back = False
            if low[i] < session_low:
                session_low = low[i]
                lod_bar = i
                lod_pulled_back = False

        # Check for pullback from HOD (close pulls back below HOD)
        if not hod_pulled_back and hod_bar >= 0 and i > hod_bar:
            pullback_depth = session_high - low[i]
            bar_range = session_high - session_low if session_high > session_low else 1
            if pullback_depth / bar_range > 0.2:  # pulled back at least 20% of range
                hod_pulled_back = True

        # Check for pullback from LOD
        if not lod_pulled_back and lod_bar >= 0 and i > lod_bar:
            pullback_depth = high[i] - session_low
            bar_range = session_high - session_low if session_high > session_low else 1
            if pullback_depth / bar_range > 0.2:
                lod_pulled_back = True

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        # Check stop
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0

        atr_val = atr[i] if not np.isnan(atr[i]) and atr[i] > 0 else (session_high - session_low) if session_high > session_low else 1

        # Reclaim entry (only after min bars into session)
        if side == 0 and bars_into >= min_bars_into_session:
            # Long: price was at HOD, pulled back, now closing back at/above HOD
            if (hod_pulled_back and not traded_long
                    and close[i] >= session_high - 0.1 * atr_val):
                side = 1
                entry_bar = i
                traded_long = True
                live_stop = close[i] - atr_stop_mult * atr_val
                session_high = high[i]  # update after entry

            # Short: price was at LOD, bounced, now closing back at/below LOD
            elif (lod_pulled_back and not traded_short
                  and close[i] <= session_low + 0.1 * atr_val):
                side = -1
                entry_bar = i
                traded_short = True
                live_stop = close[i] + atr_stop_mult * atr_val
                session_low = low[i]

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"pullback_bars": 2, "min_bars_into_session": 4, "hold_bars": 12,
              "atr_stop_mult": 1.0},
    params=[
        Param("--hod-pullback", "pullback_bars", int, "Bars for pullback confirmation"),
        Param("--hod-hold", "hold_bars", int, "Bars to hold (default 12 = 60 min)"),
        Param("--hod-stop", "atr_stop_mult", float, "Stop distance in ATR"),
    ],
)
