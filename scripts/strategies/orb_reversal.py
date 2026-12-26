"""orb_reversal — Opening-Range Reversal: fade breakout failures.

Source: Ladia (SSRN 2026) "Opening-Range Reversal in Dow Jones Futures:
        Evidence Consistent with 0DTE Hedging Pressure"

When price breaks the opening range, 0DTE options dealers must delta-hedge in the same
direction, creating temporary overshoot. The reversal back captures this hedging-induced
overshoot. 59.79% win rate with 0.196R per trade (194 trades, Jan 2023 - Mar 2026).

MECHANISM:
  1. Compute the opening range (first N minutes high/low)
  2. Wait for a breakout (close beyond OR)
  3. If the breakout FAILS (price reverses back inside the OR within M bars):
     - Enter COUNTER-TREND: short if the failed break was above, long if below
     - Target = OR midpoint (or VWAP)
     - Stop = beyond the failed breakout extreme

This is the natural COMPLEMENT to orb_breakout — it trades the opposite days.
When ORB continuation works, this doesn't trigger. When ORB fails, this captures
the reversal.

No look-ahead: OR is known after the opening window. The failure is confirmed by
subsequent price action. Flat-by-close via flatten_eod.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def signal(
    df: pd.DataFrame,
    or_minutes: int = 15,
    confirm_bars: int = 3,
    overshoot_atr_mult: float = 0.3,
    target_type: str = "midpoint",
) -> pd.Series:
    """ORB reversal (fade failed breakouts).

    Args:
        or_minutes: Opening range window in minutes
        confirm_bars: Bars beyond OR the breakout must fail within to trigger reversal
        overshoot_atr_mult: Min overshoot beyond OR (as ATR fraction) before reversal
        target_type: "midpoint" (OR midpoint) or "opposite" (opposite OR extreme)
    """
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    or_high_s, or_low_s = ind.opening_range(df, or_minutes)
    orh = or_high_s.to_numpy()
    orl = or_low_s.to_numpy()

    # ATR for overshoot threshold
    atr = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    side = 0
    traded = False
    breakout_side = 0  # +1 = broke above, -1 = broke below
    breakout_bar = -1
    breakout_extreme = np.nan
    live_stop = np.nan
    live_target = np.nan

    for i in range(n):
        if day_dates[i] != cur_date:
            # New session
            cur_date = day_dates[i]
            side = 0
            traded = False
            breakout_side = 0
            breakout_bar = -1
            breakout_extreme = np.nan
            live_stop = np.nan
            live_target = np.nan

        if np.isnan(orh[i]) or np.isnan(orl[i]):
            continue  # OR not yet formed

        or_width = orh[i] - orl[i]
        or_mid = (orh[i] + orl[i]) / 2
        atr_val = atr[i] if not np.isnan(atr[i]) else or_width

        # --- State machine ---

        # State: waiting for a breakout
        if not traded and breakout_side == 0:
            if close[i] > orh[i]:
                breakout_side = 1  # broke above
                breakout_bar = i
                breakout_extreme = high[i]
            elif close[i] < orl[i]:
                breakout_side = -1  # broke below
                breakout_bar = i
                breakout_extreme = low[i]

        # State: breakout happened, tracking for failure
        elif not traded and breakout_side != 0 and side == 0:
            # Update extreme
            if breakout_side == 1:
                breakout_extreme = max(breakout_extreme, high[i])
            else:
                breakout_extreme = min(breakout_extreme, low[i])

            bars_since_break = i - breakout_bar

            # Check if breakout failed (price came back inside OR)
            if breakout_side == 1 and close[i] < orh[i]:
                # Failed upside breakout — check overshoot was meaningful
                overshoot = breakout_extreme - orh[i]
                if overshoot >= overshoot_atr_mult * atr_val:
                    # Enter SHORT (fade the failed breakout)
                    side = -1
                    traded = True
                    live_stop = breakout_extreme + 0.25 * atr_val  # stop above the extreme
                    if target_type == "midpoint":
                        live_target = or_mid
                    else:
                        live_target = orl[i]
                else:
                    breakout_side = 0  # overshoot too small, reset

            elif breakout_side == -1 and close[i] > orl[i]:
                # Failed downside breakout
                overshoot = orl[i] - breakout_extreme
                if overshoot >= overshoot_atr_mult * atr_val:
                    # Enter LONG (fade the failed breakout)
                    side = 1
                    traded = True
                    live_stop = breakout_extreme - 0.25 * atr_val
                    if target_type == "midpoint":
                        live_target = or_mid
                    else:
                        live_target = orh[i]
                else:
                    breakout_side = 0

            # Timeout: if breakout extends too long, it's real, not a fake
            elif bars_since_break > confirm_bars:
                breakout_side = 0  # give up, breakout was real

        # State: in a reversal trade
        elif side != 0:
            # Check stop
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0
            # Check target
            elif side == 1 and high[i] >= live_target:
                side = 0
            elif side == -1 and low[i] <= live_target:
                side = 0

        pos[i] = side

    result = pd.Series(pos, index=df.index)
    return ind.flatten_eod(result, df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"or_minutes": 15, "confirm_bars": 3, "overshoot_atr_mult": 0.3,
              "target_type": "midpoint"},
    params=[
        Param("--or-minutes", "or_minutes", int, "Opening range window in minutes"),
        Param("--confirm-bars", "confirm_bars", int, "Bars to confirm breakout failure"),
        Param("--overshoot-mult", "overshoot_atr_mult", float, "Min overshoot as ATR fraction"),
    ],
)
