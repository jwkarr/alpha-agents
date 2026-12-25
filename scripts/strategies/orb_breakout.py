"""orb_breakout — Opening-Range Breakout, one trade per session, flat-EOD (SPEC #1 + #3).

The opening range (OR) is the high/low of the first ``or_minutes`` of the session. Go LONG on
the first close ABOVE ``or_high``; go SHORT on the first close BELOW ``or_low`` — at most ONE
entry per session, in whichever direction breaks first. The stop sits at (or near) the opposite
OR extreme; an optional profit target sits ``target_mult × OR_width`` beyond the breakout level.
With ``--or-minutes 60`` this IS the Initial-Balance breakout (idea #3) — same file, just sweep
the OR length.

WHY THIS RETURNS A *PURE* POSITION SERIES (no engine stop/target tuple):
A day-trading ORB must take ONE trade per session. The engine's intrabar stop/target, combined
with a held position, re-enters on the very bar it exits (the exit and the same-bar re-entry both
read the same ``shift(1)``-ed signal), producing many trades per session. So this strategy encodes
the ENTIRE single trade in the position series itself: it walks the session, opens the position at
the breakout, and CLOSES it (returns to 0 for the rest of the day) the first time price touches the
stop or target intrabar. The engine then just executes that position with next-open fills — so the
realized exit fills at the OPEN of the bar AFTER the touch (a small, unbiased slippage on 5-min
bars; conservative, and it sidesteps the same-bar entry+target ambiguity, CONVENTIONS §5/§6). The
companion ``core`` returns the per-bar stop level so a runner can score R against the real
entry-to-stop risk. Always wrapped in ``flatten_eod`` as a belt-and-suspenders flat-EOD guard.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def core(
    df: pd.DataFrame,
    or_minutes: int = 15,
    target_mult: float = 0.0,
    stop_mult: float = 1.0,
) -> tuple[pd.Series, pd.Series, int]:
    """Compute the ORB position plus its per-bar stop level and the ambiguous-bar count.

    Returns ``(position, stop_px, ambiguous_bars)``:
      * ``position``  — +1 long / -1 short / 0 flat, ONE trade per session, flat-EOD.
      * ``stop_px``   — the stop PRICE held while the trade is live (NaN when flat); a runner
                        scores R as ``pnl_per_share / |entry - stop|`` against this.
      * ``ambiguous_bars`` — count of exit bars whose range contained BOTH the stop and the
                        target (CONVENTIONS §6). The realized exit is next-open either way, so
                        this is reported for transparency, not used to bias a fill.

    Long breakout level = ``or_high``; stop = ``or_high - stop_mult·width`` (``stop_mult=1`` -> the
    opposite extreme ``or_low``); target = ``or_high + target_mult·width`` (``target_mult=0`` -> no
    target, run to EOD). Short is the mirror. No look-ahead: the OR is NaN until its window closes,
    so no entry can fire before the range is known.
    """
    or_minutes = int(or_minutes)
    target_mult = float(target_mult)
    stop_mult = float(stop_mult)

    or_high, or_low = ind.opening_range(df, or_minutes)
    width = (or_high - or_low).to_numpy()
    orh = or_high.to_numpy()
    orl = or_low.to_numpy()
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    dates = pd.to_datetime(df["Date"]).dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)
    stop_px = np.full(n, np.nan)
    ambiguous = 0

    cur_date = None
    side = 0                 # 0 flat / +1 long / -1 short for the live trade
    traded = False           # one trade per session: don't re-arm after an exit
    live_stop = np.nan
    live_target = np.nan

    for i in range(n):
        if dates[i] != cur_date:                      # new session: reset everything
            cur_date, side, traded = dates[i], 0, False
            live_stop = live_target = np.nan

        if np.isnan(orh[i]):                            # OR not formed yet -> must be flat
            pos[i] = 0
            continue

        if side == 0 and not traded:                   # arm the single entry on the first break
            if close[i] > orh[i]:
                side = 1
                live_stop = orh[i] - stop_mult * width[i]
                live_target = orh[i] + target_mult * width[i] if target_mult > 0 else np.nan
                traded = True
            elif close[i] < orl[i]:
                side = -1
                live_stop = orl[i] + stop_mult * width[i]
                live_target = orl[i] - target_mult * width[i] if target_mult > 0 else np.nan
                traded = True
        elif side != 0:                                # in a trade: first intrabar touch closes it
            if side > 0:
                hit_stop = low[i] <= live_stop
                hit_target = (not np.isnan(live_target)) and high[i] >= live_target
            else:
                hit_stop = high[i] >= live_stop
                hit_target = (not np.isnan(live_target)) and low[i] <= live_target
            if hit_stop and hit_target:
                ambiguous += 1                         # both in one bar (next-open exit resolves it)
            if hit_stop or hit_target:
                side = 0                               # flat for the rest of the session (no re-entry)

        pos[i] = side
        if side != 0:
            stop_px[i] = live_stop

    position = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return position, pd.Series(stop_px, index=df.index), ambiguous


def orb_breakout(
    df: pd.DataFrame,
    or_minutes: int = 15,
    target_mult: float = 0.0,
    stop_mult: float = 1.0,
) -> pd.Series:
    """Registered strategy entry point: the ORB position Series (see ``core`` for the mechanics)."""
    return core(df, or_minutes, target_mult, stop_mult)[0]


SPEC = StrategySpec(
    fn=orb_breakout,
    defaults={"or_minutes": 15, "target_mult": 0.0, "stop_mult": 1.0},
    params=[
        Param("--or-minutes", "or_minutes", int, "orb_breakout: opening-range length in minutes (5/15/30/60; 60 = Initial Balance)."),
        Param("--target-mult", "target_mult", float, "orb_breakout: profit target = target_mult x OR width beyond the breakout level (0 = none, run to EOD)."),
        Param("--stop-mult", "stop_mult", float, "orb_breakout: stop distance in OR widths from the breakout level (1 = opposite OR extreme)."),
    ],
)
