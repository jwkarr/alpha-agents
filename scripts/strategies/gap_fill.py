"""gap_fill — fade the opening gap back to the prior-day close, one trade/session (SPEC #4).

The gap is ``today's RTH open − prior_day_close`` (PDC). A gap is statistically prone to "fill"
(retrace to PDC), so we FADE it: gap UP (open > PDC) -> SHORT toward PDC; gap DOWN -> LONG toward
PDC. We only take gaps whose size (as a % of PDC) falls in ``[min_gap, max_gap]`` — tiny gaps are
noise, huge gaps are often real news (a continuation, not a fill). Target = PDC; stop sits beyond
the open by ``stop_mult ×`` the gap. One trade per session.

Same single-trade-per-session, pure-position design as orb_breakout (see that header). The gap is
known at the first bar's open and PDC is the prior completed session, so the fade is decided on
the first bar and FILLED at the next open (no look-ahead). First session of the file = no PDC =
no trade.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def core(
    df: pd.DataFrame,
    min_gap: float = 0.1,
    max_gap: float = 2.0,
    stop_mult: float = 1.0,
) -> tuple[pd.Series, pd.Series, int]:
    """gap_fill position + per-bar stop level + ambiguous-bar count (see module header).

    ``min_gap``/``max_gap`` are gap size as a PERCENT of PDC. ``stop_mult`` scales the stop
    distance beyond the open in gap-widths (1.0 = one gap beyond the open). Target = PDC. The
    ambiguous counter flags exit bars whose range held both the stop and PDC target.
    """
    min_gap = float(min_gap)
    max_gap = float(max_gap)
    stop_mult = float(stop_mult)

    pdc = ind.prior_day_close(df).to_numpy()
    mso = ind.minutes_since_open(df).to_numpy()
    open_px = df["Open"].to_numpy(dtype=float)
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

        # Arm the fade on the FIRST bar of the session (gap known at the open).
        if side == 0 and not traded and mso[i] == 0 and not np.isnan(pdc[i]):
            traded = True
            gap = open_px[i] - pdc[i]
            gap_pct = abs(gap) / pdc[i] * 100.0
            if min_gap <= gap_pct <= max_gap:
                if gap > 0:                                   # gap up -> short back to PDC
                    side = -1
                    live_stop = open_px[i] + stop_mult * gap
                else:                                         # gap down -> long back to PDC
                    side = 1
                    live_stop = open_px[i] + stop_mult * gap   # gap < 0 -> stop below open
                live_target = pdc[i]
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


def gap_fill(df: pd.DataFrame, min_gap: float = 0.1, max_gap: float = 2.0,
             stop_mult: float = 1.0) -> pd.Series:
    """Registered strategy entry point: the gap-fill position Series (mechanics in ``core``)."""
    return core(df, min_gap, max_gap, stop_mult)[0]


SPEC = StrategySpec(
    fn=gap_fill,
    defaults={"min_gap": 0.1, "max_gap": 2.0, "stop_mult": 1.0},
    params=[
        Param("--min-gap", "min_gap", float, "gap_fill / gap_and_go: minimum gap size as %% of prior-day close."),
        Param("--max-gap", "max_gap", float, "gap_fill: maximum gap size as %% of prior-day close (above this is treated as news, not a fill)."),
        Param("--stop-mult", "stop_mult", float, "gap_fill: stop distance beyond the open in gap-widths."),
    ],
)
