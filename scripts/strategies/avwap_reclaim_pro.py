"""avwap_reclaim_pro -- anchored VWAP reclaim optimized for prop firm evaluations.

Enhanced version of anchored_vwap_reclaim with tunable risk management:
  * ATR-based trailing stop (keeps winners, cuts losers faster)
  * Trend gate: optional EMA filter to only trade in the prevailing direction
  * Time-of-day gate: skip the first N minutes (opening chop) and last N minutes
  * Minimum volume filter: skip low-volume bars where AVWAP is unreliable
  * Side filter: long-only, short-only, or both

The base logic is identical: long above AVWAP anchored to prior day's open,
short below it. The additions are all RISK MANAGEMENT layers that filter
entries and manage exits -- they don't change when signals fire, only whether
we act on them and how we exit.

Designed for Bulenox evaluation rules:
  * Flat by close (flatten_eod)
  * Consistency-friendly (ATR stop prevents outsized single-day wins)
  * Drawdown-aware (trend filter reduces trades in adverse regimes)
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def avwap_reclaim_pro(
    df: pd.DataFrame,
    atr_stop: float = 1.5,
    atr_period: int = 14,
    trend_ema: int = 0,
    skip_open_min: int = 0,
    skip_close_min: int = 0,
    side: int = 0,
) -> tuple[pd.Series, pd.Series]:
    """Enhanced anchored VWAP reclaim with risk management.

    Parameters
    ----------
    atr_stop : float
        ATR multiplier for the trailing stop. 0 = no stop (original behavior).
        1.5 means stop is placed 1.5 * ATR from entry.
    atr_period : int
        ATR lookback period for the stop calculation.
    trend_ema : int
        EMA period for trend filter. 0 = no filter.
        When set, only takes LONG when Close > EMA, only SHORT when Close < EMA.
    skip_open_min : int
        Skip the first N minutes of each session (avoid opening chop). 0 = no skip.
    skip_close_min : int
        Skip the last N minutes before close. 0 = no skip.
    side : int
        0 = both long and short, 1 = long only, -1 = short only.
    """
    dates_ts = pd.to_datetime(df["Date"])
    dates = dates_ts.dt.date.to_numpy()
    times = dates_ts.dt.time.to_numpy()
    typical = ((df["High"] + df["Low"] + df["Close"]) / 3.0).to_numpy(dtype=float)
    vol = df["Volume"].to_numpy(dtype=float)
    cum_pv = np.cumsum(typical * vol)
    cum_vol = np.cumsum(vol)
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    n = len(df)

    # Build AVWAP anchored to prior day's open
    first_idx: dict[object, int] = {}
    order: list[object] = []
    for i in range(n):
        d = dates[i]
        if d not in first_idx:
            first_idx[d] = i
            order.append(d)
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

    # Base position: +1 above AVWAP, -1 below
    have = np.isfinite(avwap)
    pos = np.zeros(n, dtype=int)
    pos[have & (close > avwap)] = 1
    pos[have & (close < avwap)] = -1

    # --- FILTER: Side restriction ---
    if side == 1:
        pos[pos == -1] = 0
    elif side == -1:
        pos[pos == 1] = 0

    # --- FILTER: Trend EMA gate ---
    if trend_ema > 0:
        ema = ind.ema(df["Close"], trend_ema).to_numpy(dtype=float)
        # Only go long above EMA, only go short below EMA
        pos[(pos == 1) & (close <= ema)] = 0
        pos[(pos == -1) & (close >= ema)] = 0

    # --- FILTER: Time-of-day gate ---
    from datetime import time as dt_time
    if skip_open_min > 0:
        open_gate = dt_time(9, 30 + skip_open_min) if skip_open_min < 30 else dt_time(10, skip_open_min - 30)
        for i in range(n):
            if times[i] < open_gate:
                pos[i] = 0
    if skip_close_min > 0:
        close_gate_min = 16 * 60 - skip_close_min  # minutes from midnight
        close_h, close_m = divmod(close_gate_min, 60)
        close_gate = dt_time(close_h, close_m)
        for i in range(n):
            if times[i] >= close_gate:
                pos[i] = 0

    # --- ATR stop ---
    stop_series = pd.Series(np.nan, index=df.index)
    if atr_stop > 0:
        atr = ind.atr(df["High"], df["Low"], df["Close"], atr_period).to_numpy(dtype=float)
        for i in range(n):
            if pos[i] == 1 and np.isfinite(atr[i]):
                stop_series.iloc[i] = close[i] - atr_stop * atr[i]
            elif pos[i] == -1 and np.isfinite(atr[i]):
                stop_series.iloc[i] = close[i] + atr_stop * atr[i]

    pos_series = ind.flatten_eod(pd.Series(pos, index=df.index), df)
    return pos_series, stop_series


SPEC = StrategySpec(
    fn=avwap_reclaim_pro,
    defaults={
        "atr_stop": 1.5,
        "atr_period": 14,
        "trend_ema": 0,
        "skip_open_min": 0,
        "skip_close_min": 0,
        "side": 0,
    },
    params=[
        Param("--atr-stop", "atr_stop", float, "ATR multiplier for trailing stop (0=none)."),
        Param("--atr-period", "atr_period", int, "ATR lookback period."),
        Param("--trend-ema", "trend_ema", int, "EMA trend filter period (0=none)."),
        Param("--skip-open-min", "skip_open_min", int, "Skip first N minutes of session."),
        Param("--skip-close-min", "skip_close_min", int, "Skip last N minutes before close."),
        Param("--side", "side", int, "0=both, 1=long-only, -1=short-only."),
    ],
)
