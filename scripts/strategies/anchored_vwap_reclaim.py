"""anchored_vwap_reclaim — trade reclaim/loss of an AVWAP anchored to the PRIOR DAY's open
(SPEC BATCH 9).

The anchor is the first bar of the PREVIOUS RTH session — a point fully in the past, so its
value (and the running anchored-VWAP built from it) is knowable at every bar with NO
look-ahead. (Anchoring to today's intraday high/low would be a leak; anchoring to the prior
session's open is not.) The AVWAP accumulates volume-weighted typical price from that anchor
bar through the current bar.

Rule:
  * LONG while Close is ABOVE the anchored VWAP (a "reclaim" of the prior-day cost basis).
  * SHORT while Close is BELOW it (a "loss").
  * Flat before the anchor exists (first session) and wherever AVWAP is undefined.

This is a stateless directional read (no per-bar hold-state needed): the sign flips when
price crosses the AVWAP. ``flatten_eod`` forces flat into each close so nothing is carried
overnight; because the anchor is the prior session, each new day re-enters fresh at the
open rather than inheriting yesterday's side. No look-ahead: the raw +1/-1/0 position is
returned and the engine applies the single central ``shift(1)`` (cross seen at a bar's
close acts at the next bar's open).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def anchored_vwap_reclaim(df: pd.DataFrame) -> pd.Series:
    """Long above / short below an AVWAP anchored to the prior session's open."""
    dates = pd.to_datetime(df["Date"]).dt.date.to_numpy()
    typical = ((df["High"] + df["Low"] + df["Close"]) / 3.0).to_numpy(dtype=float)
    vol = df["Volume"].to_numpy(dtype=float)
    cum_pv = np.cumsum(typical * vol)
    cum_vol = np.cumsum(vol)
    close = df["Close"].to_numpy(dtype=float)
    n = len(df)

    # First-bar index of each calendar date, in chronological order.
    first_idx: dict[object, int] = {}
    order: list[object] = []
    for i in range(n):
        d = dates[i]
        if d not in first_idx:
            first_idx[d] = i
            order.append(d)
    # Anchor for each date = the first bar index of the PRIOR date (None for day 1).
    prior_anchor: dict[object, int | None] = {order[0]: None}
    for k in range(1, len(order)):
        prior_anchor[order[k]] = first_idx[order[k - 1]]

    avwap = np.full(n, np.nan)
    for i in range(n):
        a = prior_anchor[dates[i]]
        if a is None:
            continue
        base_pv = cum_pv[a - 1] if a > 0 else 0.0
        base_vol = cum_vol[a - 1] if a > 0 else 0.0
        denom = cum_vol[i] - base_vol
        if denom > 0:
            avwap[i] = (cum_pv[i] - base_pv) / denom

    have = np.isfinite(avwap)
    pos = np.zeros(n, dtype=int)
    pos[have & (close > avwap)] = 1
    pos[have & (close < avwap)] = -1

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=anchored_vwap_reclaim,
    defaults={},
    params=[],
)
