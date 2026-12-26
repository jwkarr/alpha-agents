"""noise_band — Volatility-scaled band breakout around prior close.

Source: Chuk (SSRN 2026) "Noise-band Intraday Momentum in Nasdaq-100 Futures"
        Zarattini, Aziz & Barbon (SSRN 2024) "Beat the Market: An Effective Intraday
        Momentum Strategy for SPY"

Compute a "noise band" around the prior session's close using trailing realized
volatility. If price breaks above the upper band, go LONG. If below the lower band,
go SHORT. This filters noise and only enters when the intraday move is statistically
significant.

Documented results: NQ micro futures (2020-2026): +$10.26/day net of costs, daily
Sharpe 1.14, positive in all 7 calendar years. SPY version: Sharpe 1.33.

MECHANISM:
  band_center = prior_day_close
  band_width  = k * trailing_N_day_realized_vol * sqrt(1/252)
  upper_band  = band_center + band_width
  lower_band  = band_center - band_width
  LONG  when close > upper_band (first break only)
  SHORT when close < lower_band (first break only)
  EXIT  at session close (flat-EOD)

The band adapts to market conditions — wider in high vol, tighter in low vol.
Only one entry per session (first break wins, like ORB).

No look-ahead: prior close and trailing vol are known at session open. Flat-by-close.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import indicators as ind
from ._spec import Param, StrategySpec


def signal(
    df: pd.DataFrame,
    band_mult: float = 0.5,
    vol_lookback: int = 10,
    min_bars_after_open: int = 3,
    stop_mult: float = 1.0,
) -> pd.Series:
    """Noise-band breakout strategy.

    Args:
        band_mult: Multiplier for volatility band width (k)
        vol_lookback: Days of trailing volatility to compute band
        min_bars_after_open: Wait this many bars after open before allowing entry
        stop_mult: Stop at opposite band * this multiplier (0 = no stop, run to EOD)
    """
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Compute daily OHLC for volatility calculation
    daily_data = {}
    cur_date = None
    for i in range(n):
        d = day_dates[i]
        if d != cur_date:
            cur_date = d
            daily_data[d] = {"open": close[i], "high": high[i], "low": low[i],
                             "close": close[i], "bars": 0}
        daily_data[d]["high"] = max(daily_data[d]["high"], high[i])
        daily_data[d]["low"] = min(daily_data[d]["low"], low[i])
        daily_data[d]["close"] = close[i]
        daily_data[d]["bars"] += 1

    sorted_days = sorted(daily_data.keys())

    # Compute trailing realized vol for each day
    daily_closes = np.array([daily_data[d]["close"] for d in sorted_days])
    daily_returns = np.diff(daily_closes) / daily_closes[:-1]

    day_vol = {}  # realized vol available at the OPEN of each day
    for idx in range(1, len(sorted_days)):
        lookback_start = max(0, idx - vol_lookback)
        window = daily_returns[lookback_start:idx]
        if len(window) >= 3:
            day_vol[sorted_days[idx]] = np.std(window) * np.sqrt(252)
        else:
            day_vol[sorted_days[idx]] = 0.01  # default

    # Walk through bars and apply band logic
    cur_date = None
    side = 0
    traded = False
    prior_close_val = np.nan
    band_width = np.nan
    live_stop = np.nan

    for i in range(n):
        d = day_dates[i]

        if d != cur_date:
            # New session
            cur_date = d
            side = 0
            traded = False
            live_stop = np.nan

            # Get prior day close and vol
            day_idx = sorted_days.index(d) if d in sorted_days else -1
            if day_idx > 0:
                prior_close_val = daily_data[sorted_days[day_idx - 1]]["close"]
                vol = day_vol.get(d, 0.01)
                # Daily vol -> intraday band width
                band_width = prior_close_val * vol / np.sqrt(252) * band_mult
            else:
                prior_close_val = np.nan
                band_width = np.nan

        if np.isnan(prior_close_val) or np.isnan(band_width):
            continue

        bars_into_session = i - np.searchsorted(day_dates, d)

        upper = prior_close_val + band_width
        lower = prior_close_val - band_width

        # Check stop if in a trade
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
                pos[i] = 0
                continue
            elif side == -1 and high[i] >= live_stop:
                side = 0
                pos[i] = 0
                continue

        # Entry logic (one trade per session, after min_bars)
        if not traded and bars_into_session >= min_bars_after_open:
            if close[i] > upper:
                side = 1
                traded = True
                live_stop = lower * stop_mult if stop_mult > 0 else np.nan
            elif close[i] < lower:
                side = -1
                traded = True
                live_stop = upper * (2 - stop_mult) if stop_mult > 0 else np.nan

        pos[i] = side

    result = pd.Series(pos, index=df.index)
    return ind.flatten_eod(result, df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"band_mult": 0.5, "vol_lookback": 10, "min_bars_after_open": 3, "stop_mult": 1.0},
    params=[
        Param("--band-mult", "band_mult", float, "Band width multiplier (default 0.5)"),
        Param("--vol-lookback", "vol_lookback", int, "Days of trailing vol (default 10)"),
        Param("--min-bars-open", "min_bars_after_open", int, "Wait N bars after open"),
        Param("--noise-stop", "stop_mult", float, "Stop at opposite band * mult (0=no stop)"),
    ],
)
