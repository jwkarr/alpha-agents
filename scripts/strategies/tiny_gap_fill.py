"""tiny_gap_fill — the DEFINITIVE gap-fill study (SUPERSEDES the basic gap_fill).

Empirical NQ 2015-2025 (and reproduced on our 2024-2026 RTH data — see
``research/intraday_backtests/tiny_gap_base_rates.py``): TINY gaps (< 0.3xATR) fill ~78% of
the time; adding "the first 15 min moves TOWARD the fill" lifts that to ~93%. LARGE gaps
(> 1.2xATR) fill only ~8% — you NEVER fade them.

The idea: at the RTH open, measure the gap vs the prior-day close, scaled by the PRIOR
14-day daily ATR. If the gap is TINY, fade it back toward the prior-day close (gap-up ->
SHORT to PDC, gap-down -> LONG to PDC); the profit TARGET is the prior-day close itself.
LARGE gaps are left alone (no trade). MID gaps (0.3-1.2xATR) are also left alone — the edge
lives in the tails of the distribution.

Returns the SANCTIONED intraday 3-tuple ``(position, stop, target)`` (CONVENTIONS / SPEC 0b):
  * position = +1/-1/0, FLAT-EOD via ``ind.flatten_eod`` (no overnight risk).
  * target   = ``prior_day_close`` (a pre-computed level; the engine fires it intrabar).
  * stop     = ``stop_mult x ATR`` beyond the RTH open on the LOSING side.

Because it needs the engine's optional ``target`` argument, run it through the dedicated
harness ``research/intraday_backtests/run_tiny_gap_fill.py`` (which calls ``simulate(...,
target=...)``), NOT the bare 2-tuple CLI.

No look-ahead: gap, PDC and the prior-day ATR are all known at/ before the RTH open; the
``--confirm`` net-move is measured over the first three 5-min bars and only ACTED ON from the
third bar onward (the engine's central shift(1) then fills at the next open). ATR is derived
from the intraday bars aggregated to daily and shifted one session (verified identical to the
daily RTH file, max abs diff 0.0).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def _prior_daily_atr(df: pd.DataFrame, period: int) -> pd.Series:
    """PRIOR n-day daily ATR, broadcast to every intraday bar of its session.

    Aggregate the intraday bars to daily RTH O/H/L/C, take ``ind.atr`` (SMA of True Range),
    then ``shift(1)`` so a session is scaled ONLY by completed prior days. Verified bit-for-bit
    against ``NQ_1d_2024_2026_ET_RTH.parquet`` (so the strategy stays self-contained — no
    external daily-file dependency)."""
    dates = pd.to_datetime(df["Date"]).dt.date
    daily = df.groupby(dates).agg(High=("High", "max"), Low=("Low", "min"), Close=("Close", "last"))
    daily_atr = ind.atr(daily["High"], daily["Low"], daily["Close"], int(period)).shift(1)
    return dates.map(daily_atr).astype(float)


def tiny_gap_fill(
    df: pd.DataFrame,
    tiny_mult: float = 0.3,
    large_mult: float = 1.2,
    atr_period: int = 14,
    confirm: int = 0,
    stop_mult: float = 0.5,
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """Fade TINY opening gaps back to the prior-day close; ignore MID and LARGE gaps.

    Params:
      * ``tiny_mult`` (0.3): a gap is "tiny" when ``|gap| < tiny_mult x ATR``.
      * ``large_mult`` (1.2): the never-fade boundary (documented; the primary rule trades
        ONLY tiny, so MID and LARGE are both no-trade).
      * ``atr_period`` (14): days in the prior daily ATR scaling unit.
      * ``confirm`` (0/1): when 1, require the first 15 min (3x 5-min bars) NET move to be
        TOWARD the fill before entering (the ~78% -> ~93% lift); entry then fills ~09:45.
        When 0, fade from the open (entry fills ~09:35).
      * ``stop_mult`` (0.5): stop = ``stop_mult x ATR`` beyond the RTH open on the losing side.
    """
    n = len(df)
    dates = pd.to_datetime(df["Date"]).dt.date
    mso = ind.minutes_since_open(df)

    atr = _prior_daily_atr(df, atr_period)
    pdc = ind.prior_day_close(df)
    rth_open = df.groupby(dates)["Open"].transform("first").astype(float)

    gap = rth_open - pdc
    gap_over_atr = gap.abs() / atr
    is_tiny = (gap_over_atr < float(tiny_mult)).to_numpy()

    # Fade direction: gap UP -> short to PDC (-1); gap DOWN -> long to PDC (+1).
    direction = np.where(gap.to_numpy() > 0, -1, np.where(gap.to_numpy() < 0, 1, 0))

    # --- confirmation: first-15-min net move TOWARD the fill (opposite sign to the gap) ---
    # The 3rd 5-min bar (mso == 10, the 09:40 bar) closes the [0,15) window; its Close minus
    # the 09:30 open is the net move. Broadcast that single per-day value to the session.
    third_close = df["Close"].where((mso == 10).to_numpy()).groupby(dates).transform("max")
    net_15 = third_close - rth_open
    confirm_ok = ((net_15 * gap) < 0).to_numpy()  # net move opposite the gap == toward fill

    # --- when is the trade allowed to be ON? ---
    if int(confirm):
        # Decide on the 3rd bar (mso==10), where net_15 is known; engine fills next open (~09:45).
        active = (mso.to_numpy() >= 10) & is_tiny & confirm_ok & (direction != 0)
    else:
        # Fade from the open; signal on the 09:30 bar, engine fills next open (~09:35).
        active = (mso.to_numpy() >= 0) & is_tiny & (direction != 0)

    pos = np.where(active, direction, 0).astype(int)

    # Stop on the LOSING side, stop_mult x ATR beyond the RTH open (a pre-computed level).
    atr_np, open_np = atr.to_numpy(), rth_open.to_numpy()
    stop_lvl = np.where(
        direction < 0, open_np + float(stop_mult) * atr_np,      # short -> stop ABOVE
        np.where(direction > 0, open_np - float(stop_mult) * atr_np, np.nan),  # long -> stop BELOW
    )
    stop = np.where(active, stop_lvl, np.nan)
    target = np.where(active, pdc.to_numpy(), np.nan)   # the fill objective = prior-day close

    pos_s = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    stop_s = pd.Series(stop, index=df.index)
    target_s = pd.Series(target, index=df.index)
    return pos_s, stop_s, target_s


SPEC = StrategySpec(
    fn=tiny_gap_fill,
    defaults={"tiny_mult": 0.3, "large_mult": 1.2, "atr_period": 14, "confirm": 0, "stop_mult": 0.5},
    params=[
        Param("--tiny-mult", "tiny_mult", float, "tiny_gap_fill: |gap|<tiny_mult x ATR => fade (default 0.3)."),
        Param("--large-mult", "large_mult", float, "tiny_gap_fill: never-fade boundary (default 1.2)."),
        Param("--atr-period", "atr_period", int, "tiny_gap_fill: prior daily ATR period (default 14)."),
        Param("--confirm", "confirm", int, "tiny_gap_fill: 1 = require first-15-min move toward fill (default 0)."),
        Param("--stop-mult", "stop_mult", float, "tiny_gap_fill: stop = stop_mult x ATR beyond RTH open (default 0.5)."),
    ],
)
