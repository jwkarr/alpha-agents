"""nq_es_spread — NQ/ES intraday spread mean reversion.

Track the intraday NQ%-ES% return differential (the "tech premium"). When NQ
outperforms ES by >X% intraday, the spread tends to compress. This is a pure
relative-value signal.

Since we can only trade one instrument at a time in the backtest engine, this
strategy uses the spread as a DIRECTIONAL SIGNAL on NQ:
  - When NQ is outperforming ES too much -> SHORT NQ (expect NQ to underperform)
  - When NQ is underperforming ES too much -> LONG NQ (expect NQ to catch up)

Requires both NQ and ES data files to exist.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import indicators as ind
from ._spec import Param, StrategySpec

def signal(df: pd.DataFrame, spread_threshold_pct: float = 0.4,
           hold_bars: int = 12, es_data_path: str = "data/intraday/ES_5m.parquet") -> pd.Series:
    dates = pd.to_datetime(df["Date"])
    close = df["Close"].to_numpy(dtype=float)
    day_dates = dates.dt.date.to_numpy()

    n = len(df)
    pos = np.zeros(n, dtype=int)

    # Try to load ES data for spread calculation
    try:
        es_df = pd.read_parquet(es_data_path)
        es_df["Date"] = pd.to_datetime(es_df["Date"])
    except FileNotFoundError:
        return pd.Series(pos, index=df.index)  # no ES data, no trades

    # Build ES lookup by datetime
    es_close = dict(zip(es_df["Date"], es_df["Close"]))

    cur_date = None
    nq_open = es_open = np.nan
    side = 0
    entry_bar = -1
    traded = False
    session_start = 0

    for i in range(n):
        d = day_dates[i]
        dt = dates.iloc[i]

        if d != cur_date:
            cur_date = d
            nq_open = close[i]
            es_price = es_close.get(dt, np.nan)
            es_open = es_price if not np.isnan(es_price) else np.nan
            side = 0
            entry_bar = -1
            traded = False
            session_start = i

        bars_into = i - session_start

        # Exit after hold_bars
        if side != 0 and i - entry_bar >= hold_bars:
            side = 0

        if np.isnan(nq_open) or np.isnan(es_open) or bars_into < 3:
            pos[i] = side
            continue

        # Get current ES price
        es_price = es_close.get(dt, np.nan)
        if np.isnan(es_price):
            pos[i] = side
            continue

        # Compute spread: NQ return - ES return
        nq_ret = (close[i] - nq_open) / nq_open * 100
        es_ret = (es_price - es_open) / es_open * 100
        spread = nq_ret - es_ret

        # Entry: fade the spread when it's extended
        if not traded and side == 0 and bars_into >= 6:
            if spread > spread_threshold_pct:
                side = -1  # NQ over-extended vs ES, short NQ
                entry_bar = i
                traded = True
            elif spread < -spread_threshold_pct:
                side = 1   # NQ lagging ES, long NQ to catch up
                entry_bar = i
                traded = True

        pos[i] = side

    return ind.flatten_eod(pd.Series(pos, index=df.index), df)

SPEC = StrategySpec(
    fn=signal,
    defaults={"spread_threshold_pct": 0.4, "hold_bars": 12,
              "es_data_path": "data/intraday/ES_5m.parquet"},
    params=[
        Param("--spread-threshold", "spread_threshold_pct", float, "Spread threshold pct"),
        Param("--spread-hold", "hold_bars", int, "Bars to hold"),
    ],
)
