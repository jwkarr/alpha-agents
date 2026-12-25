"""orb_fade — failed-opening-range-break reversion, one trade per session, flat-EOD (SPEC #2).

The mirror of orb_breakout: instead of trading the break, fade the FAILED break. When a bar
POKES above ``or_high`` (its high exceeds the OR high) but CLOSES back inside the range, the
breakout failed — go SHORT toward the OR midpoint/low. Mirror for a failed break below
``or_low`` -> go LONG. The rejection close is the confirmation, and because the signal fires on
the poke bar's CLOSE the engine enters on the NEXT open — so we never enter on the poke bar
itself (SPEC: "don't enter on the poke bar"). One fade per session.

Same single-trade-per-session, pure-position design as orb_breakout (see that file's header for
why we don't hand the engine a stop/target): the whole trade is encoded in the position, the
exit is the first intrabar touch of the stop or target (filled next-open), and ``flatten_eod``
guards the close. Stop sits just BEYOND the poke extreme; target is ``target_mult × OR_width``
back into the range (0.5 = OR midpoint, 1.0 = opposite extreme).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def core(
    df: pd.DataFrame,
    or_minutes: int = 15,
    target_mult: float = 0.5,
    stop_buffer: float = 0.0,
) -> tuple[pd.Series, pd.Series, int]:
    """ORB-fade position + per-bar stop level + ambiguous-bar count (see module header).

    Long fade (failed break below ``or_low``): enter on the close of a bar whose Low < or_low
    but whose Close is back >= or_low; stop = poke Low - ``stop_buffer × width`` (below entry);
    target = or_low + ``target_mult × width``. Short fade is the mirror. ``target_mult`` 0.5 = OR
    midpoint, 1.0 = opposite extreme. No look-ahead: OR is NaN until its window closes; the
    rejection close is used for a NEXT-open entry.
    """
    or_minutes = int(or_minutes)
    target_mult = float(target_mult)
    stop_buffer = float(stop_buffer)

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
    side = 0
    traded = False
    live_stop = np.nan
    live_target = np.nan

    for i in range(n):
        if dates[i] != cur_date:
            cur_date, side, traded = dates[i], 0, False
            live_stop = live_target = np.nan

        if np.isnan(orh[i]):
            pos[i] = 0
            continue

        if side == 0 and not traded:
            if high[i] > orh[i] and close[i] <= orh[i]:          # failed break ABOVE -> short fade
                side = -1
                live_stop = high[i] + stop_buffer * width[i]      # just beyond the poke high
                live_target = orh[i] - target_mult * width[i]
                traded = True
            elif low[i] < orl[i] and close[i] >= orl[i]:          # failed break BELOW -> long fade
                side = 1
                live_stop = low[i] - stop_buffer * width[i]        # just beyond the poke low
                live_target = orl[i] + target_mult * width[i]
                traded = True
        elif side != 0:
            if side > 0:
                hit_stop = low[i] <= live_stop
                hit_target = high[i] >= live_target
            else:
                hit_stop = high[i] >= live_stop
                hit_target = low[i] <= live_target
            if hit_stop and hit_target:
                ambiguous += 1
            if hit_stop or hit_target:
                side = 0

        pos[i] = side
        if side != 0:
            stop_px[i] = live_stop

    position = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return position, pd.Series(stop_px, index=df.index), ambiguous


def orb_fade(df: pd.DataFrame, or_minutes: int = 15, target_mult: float = 0.5,
             stop_buffer: float = 0.0) -> pd.Series:
    """Registered strategy entry point: the ORB-fade position Series (mechanics in ``core``)."""
    return core(df, or_minutes, target_mult, stop_buffer)[0]


SPEC = StrategySpec(
    fn=orb_fade,
    defaults={"or_minutes": 15, "target_mult": 0.5, "stop_buffer": 0.0},
    params=[
        Param("--or-minutes", "or_minutes", int, "orb_fade: opening-range length in minutes."),
        Param("--target-mult", "target_mult", float, "orb_fade: fade target in OR widths back into the range (0.5 = midpoint, 1.0 = opposite extreme)."),
        Param("--stop-buffer", "stop_buffer", float, "orb_fade: stop buffer beyond the poke extreme, in OR widths."),
    ],
)
