"""rsi_intraday_fade — Intraday RSI mean-reversion on 5-min bars.

When 14-period RSI on 5-min bars drops below 20 (oversold), go LONG.
When RSI rises above 80 (overbought), go SHORT. Exit when RSI crosses 50
(mean reversion complete) or at EOD.

This captures intraday overextensions on index futures, particularly effective
during high-volume sessions with institutional order flow imbalances.
Add an ATR-based stop to control risk on trending days.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec


def signal(df: pd.DataFrame, rsi_period: int = 14,
           oversold: float = 20.0, overbought: float = 80.0,
           exit_level: float = 50.0, atr_stop_mult: float = 1.5,
           max_trades_per_day: int = 3) -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    high = df["High"].to_numpy(dtype=float)
    low = df["Low"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    rsi_vals = ind.rsi(df["Close"], rsi_period).to_numpy()
    atr_vals = ind.atr(df["High"], df["Low"], df["Close"], 14).to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    cur_date = None
    side = 0
    trades_today = 0
    live_stop = np.nan
    entry_price = np.nan

    for i in range(n):
        if day_dates[i] != cur_date:
            cur_date = day_dates[i]
            side = 0
            trades_today = 0
            live_stop = np.nan
            entry_price = np.nan

        if np.isnan(rsi_vals[i]):
            continue

        atr_val = atr_vals[i] if not np.isnan(atr_vals[i]) else 0

        # Check stop
        if side != 0 and not np.isnan(live_stop):
            if side == 1 and low[i] <= live_stop:
                side = 0
            elif side == -1 and high[i] >= live_stop:
                side = 0

        # Check RSI exit (mean reversion complete)
        if side == 1 and rsi_vals[i] >= exit_level:
            side = 0
        elif side == -1 and rsi_vals[i] <= exit_level:
            side = 0

        # Entry
        if side == 0 and trades_today < max_trades_per_day:
            if rsi_vals[i] <= oversold:
                side = 1
                trades_today += 1
                entry_price = close[i]
                live_stop = entry_price - atr_stop_mult * atr_val if atr_val > 0 else np.nan
            elif rsi_vals[i] >= overbought:
                side = -1
                trades_today += 1
                entry_price = close[i]
                live_stop = entry_price + atr_stop_mult * atr_val if atr_val > 0 else np.nan

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)


SPEC = StrategySpec(
    fn=signal,
    defaults={"rsi_period": 14, "oversold": 20.0, "overbought": 80.0,
              "exit_level": 50.0, "atr_stop_mult": 1.5, "max_trades_per_day": 3},
    params=[
        Param("--rsi-intra-period", "rsi_period", int, "RSI period (default 14)"),
        Param("--rsi-oversold", "oversold", float, "Oversold threshold (default 20)"),
        Param("--rsi-overbought", "overbought", float, "Overbought threshold (default 80)"),
        Param("--rsi-exit", "exit_level", float, "RSI exit level (default 50)"),
        Param("--rsi-atr-stop", "atr_stop_mult", float, "ATR stop multiplier"),
    ],
)
