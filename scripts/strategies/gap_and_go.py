"""gap_and_go — trade gap CONTINUATION when the first bar holds, one trade/session (SPEC #5).

The opposite bet to gap_fill: a large gap that the market DEFENDS tends to keep going. When the
gap is at least ``min_gap`` (% of prior-day close) AND the first session bar closes in the gap's
direction (gap up: first bar closes green / above its open), go WITH the gap — LONG on a held gap
up, SHORT on a held gap down. An optional relative-volume gate (``rvol``) requires the opening bar
to trade at least ``rvol ×`` its recent average first-bar volume (conviction). Stop = the first
bar's OPPOSITE extreme; target = ``target_mult ×`` the gap (0 = none, run to EOD). One trade/session.

Same single-trade-per-session, pure-position design as orb_breakout (see that header). The first
bar's close decides the trade and the engine FILLS at the next open (no look-ahead); the rvol
average uses only PRIOR sessions. First session = no PDC = no trade.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def core(
    df: pd.DataFrame,
    min_gap: float = 0.3,
    target_mult: float = 0.0,
    rvol: float = 0.0,
    rvol_lookback: int = 20,
) -> tuple[pd.Series, pd.Series, int]:
    """gap_and_go position + per-bar stop level + ambiguous-bar count (see module header).

    ``min_gap`` is the minimum gap as a PERCENT of PDC. ``target_mult`` scales the target in
    gap-widths beyond the open (0 = no target, run to EOD). ``rvol`` (>0 to enable) requires the
    opening bar's volume >= ``rvol ×`` the mean opening-bar volume over the prior ``rvol_lookback``
    sessions. Stop = first-bar opposite extreme.
    """
    min_gap = float(min_gap)
    target_mult = float(target_mult)
    rvol = float(rvol)
    rvol_lookback = int(rvol_lookback)

    pdc = ind.prior_day_close(df).to_numpy()
    mso = ind.minutes_since_open(df).to_numpy()
    dates_s = pd.to_datetime(df["Date"]).dt.date
    dates = dates_s.to_numpy()
    open_px = df["Open"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    close = df["Close"].to_numpy(dtype=float)
    volume = df["Volume"].to_numpy(dtype=float)

    # Mean opening-bar volume over the PRIOR rvol_lookback sessions (broadcast to each bar).
    first_mask = mso == 0
    fb_vol_by_date = pd.Series(volume[first_mask], index=dates_s[first_mask].to_numpy())
    avg_fb = fb_vol_by_date.rolling(rvol_lookback).mean().shift(1)
    avg_fb_map = dates_s.map(avg_fb).to_numpy(dtype=float)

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

        if side == 0 and not traded and mso[i] == 0 and not np.isnan(pdc[i]):
            traded = True
            gap = open_px[i] - pdc[i]
            gap_pct = abs(gap) / pdc[i] * 100.0
            rvol_ok = True
            if rvol > 0:
                rvol_ok = (not np.isnan(avg_fb_map[i])) and avg_fb_map[i] > 0 and \
                    volume[i] >= rvol * avg_fb_map[i]
            if gap_pct >= min_gap and rvol_ok:
                if gap > 0 and close[i] > open_px[i]:          # gap up held green -> long continuation
                    side = 1
                    live_stop = low[i]                          # first-bar low
                    live_target = open_px[i] + target_mult * gap if target_mult > 0 else np.nan
                elif gap < 0 and close[i] < open_px[i]:        # gap down held red -> short continuation
                    side = -1
                    live_stop = high[i]                         # first-bar high
                    live_target = open_px[i] + target_mult * gap if target_mult > 0 else np.nan
        elif side != 0:
            if side > 0:
                hit_stop = low[i] <= live_stop
                hit_target = (not np.isnan(live_target)) and high[i] >= live_target
            else:
                hit_stop = high[i] >= live_stop
                hit_target = (not np.isnan(live_target)) and low[i] <= live_target
            if hit_stop and hit_target:
                ambiguous += 1
            if hit_stop or hit_target:
                side = 0

        pos[i] = side
        if side != 0:
            stop_px[i] = live_stop

    position = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return position, pd.Series(stop_px, index=df.index), ambiguous


def gap_and_go(df: pd.DataFrame, min_gap: float = 0.3, target_mult: float = 0.0,
               rvol: float = 0.0, rvol_lookback: int = 20) -> pd.Series:
    """Registered strategy entry point: the gap-and-go position Series (mechanics in ``core``)."""
    return core(df, min_gap, target_mult, rvol, rvol_lookback)[0]


SPEC = StrategySpec(
    fn=gap_and_go,
    defaults={"min_gap": 0.3, "target_mult": 0.0, "rvol": 0.0, "rvol_lookback": 20},
    params=[
        Param("--min-gap", "min_gap", float, "gap_fill / gap_and_go: minimum gap size as %% of prior-day close."),
        Param("--target-mult", "target_mult", float, "gap_and_go: continuation target in gap-widths beyond the open (0 = none, run to EOD)."),
        Param("--rvol", "rvol", float, "gap_and_go: require opening-bar volume >= rvol x recent average (0 = off)."),
        Param("--rvol-lookback", "rvol_lookback", int, "gap_and_go: sessions for the opening-bar volume average."),
    ],
)
