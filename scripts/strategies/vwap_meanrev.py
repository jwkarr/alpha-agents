"""vwap_meanrev — fade session-VWAP band extensions back to VWAP (intraday mean reversion).

Rule (SPEC BATCH 6):
  * LONG  when a bar CLOSES below the lower band; exit when price returns to VWAP
    (Close >= vwap).
  * SHORT when a bar CLOSES above the upper band; exit when price returns to VWAP
    (Close <= vwap).
  * Stop sits ``stop_mult`` band-half-widths BEYOND the entry trigger — i.e. beyond the
    close that pierced the band — into the extension (half-width = ``num_std × σ`` = the
    VWAP-to-band distance). NOTE the deviation from a literal "beyond the BAND edge" stop:
    this is a close-BELOW/ABOVE-band CONFIRMATION entry, so by the time we act price has
    already overshot the band; a band-edge-anchored stop would land on the WRONG side of
    the entry (engine skips it as inverted) whenever the overshoot exceeds the stop width —
    common with tight early-session bands. Anchoring to the trigger close keeps the stop
    valid and preserves the intended "one band-width of extra room beyond entry."

Why the exit is SIGNAL-based, not a fixed intrabar target: the take-profit here is the
session VWAP, which MOVES every bar — it cannot be a price captured at entry. Exiting on
the close that reaches VWAP (next-bar-open fill) structurally avoids the same-bar
entry+target trap that silently kills naive intraday mean-reversion backtests
(CONVENTIONS §5/§7): an entry fills at the next bar's open and the earliest VWAP-touch
exit is a still-later bar's open, so every trade has ``bars_held >= 1`` and same-bar wins
are 0 by construction.

Flat-EOD: the position is force-reset at each session boundary (never carried overnight)
and wrapped in ``flatten_eod`` so the last bars of every session are flat. No look-ahead:
the strategy returns the raw per-bar position + stop; the engine applies the single central
``shift(1)`` and fills at the next bar's open.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def vwap_meanrev(
    df: pd.DataFrame,
    num_std: float = 2.0,
    stop_mult: float = 1.0,
    warmup: int = 2,
) -> tuple[pd.Series, pd.Series]:
    """Fade VWAP-band extensions back to session VWAP. Returns ``(position, stop)``.

    ``num_std`` sets the band width (sweep 1, 2). ``stop_mult`` sets the stop distance in
    band-half-widths beyond the band. ``warmup`` skips the first N bars of each session,
    where the running σ is still ~0 and the bands are degenerate (collapsed onto VWAP).
    """
    vwap = ind.vwap_session(df).to_numpy(dtype=float)
    upper, lower = ind.vwap_bands(df, float(num_std))
    upper = upper.to_numpy(dtype=float)
    lower = lower.to_numpy(dtype=float)
    half = upper - vwap  # one band-half-width = num_std × σ

    close = df["Close"].to_numpy(dtype=float)
    dates = pd.to_datetime(df["Date"]).dt.date.to_numpy()
    sb = pd.Series(dates).groupby(pd.Series(dates), sort=False).cumcount().to_numpy()
    warm = int(warmup)

    n = len(df)
    pos = np.zeros(n, dtype=int)
    stop = np.full(n, np.nan)
    state = 0  # current intended side: +1 long, -1 short, 0 flat

    for i in range(n):
        if i > 0 and dates[i] != dates[i - 1]:
            state = 0  # never carry a position across a session boundary
        valid = sb[i] >= warm and np.isfinite(lower[i]) and half[i] > 0
        if state == 0:
            if valid and close[i] < lower[i]:
                state = 1
                stop[i] = close[i] - float(stop_mult) * half[i]  # below the trigger close
            elif valid and close[i] > upper[i]:
                state = -1
                stop[i] = close[i] + float(stop_mult) * half[i]  # above the trigger close
        elif state == 1:
            if np.isfinite(vwap[i]) and close[i] >= vwap[i]:
                state = 0  # mean reverted to VWAP -> exit long
        elif state == -1:
            if np.isfinite(vwap[i]) and close[i] <= vwap[i]:
                state = 0  # mean reverted to VWAP -> exit short
        pos[i] = state

    position = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return position, pd.Series(stop, index=df.index)


SPEC = StrategySpec(
    fn=vwap_meanrev,
    defaults={"num_std": 2.0, "stop_mult": 1.0, "warmup": 2},
    params=[
        Param("--num-std", "num_std", float, "vwap bands: standard-deviation multiple for the bands (sweep 1, 2)."),
        Param("--stop-mult", "stop_mult", float, "vwap_meanrev: stop = stop_mult band-half-widths beyond the band."),
        Param("--warmup", "warmup", int, "vwap family: skip the first N session bars (degenerate early-session bands)."),
    ],
)
