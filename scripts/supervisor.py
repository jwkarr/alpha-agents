#!/usr/bin/env python3
"""Supervisor agent: grades every trade setup before it fires.

Takes a backtest result file, re-reads the underlying price data, and for each
trade the strategy would have taken, computes a multi-factor GRADE (1-5). Only
trades above a threshold grade are kept. The filtered trade list is then re-run
through the prop firm simulator.

This is the pattern from the v2-open training: a prior-day-high breakout algorithm
went from blowing a prop account to passing with 92% win rate by adding a supervisor
that grades each setup.

GRADING FACTORS (all computed with no look-ahead — data up to entry bar only):

1. TREND ALIGNMENT (0-1): Is the entry direction aligned with the higher-timeframe
   trend? EMA(50) slope, price vs EMA(200).

2. MOMENTUM QUALITY (0-1): Is momentum accelerating or decelerating into the entry?
   RSI position, MACD histogram direction.

3. VOLATILITY REGIME (0-1): Is volatility in a favorable regime? Not too compressed
   (no energy), not too expanded (chasing). ATR percentile rank.

4. VOLUME CONFIRMATION (0-1): Is volume above average? Institutional participation
   signal.

5. LEVEL QUALITY (0-1): Is the entry near a significant level (prior day high/low,
   VWAP, round number)? Confluence increases probability.

6. TIME OF DAY (0-1): Is the trade in a high-probability time window? First 90 min
   and last 60 min score higher than midday chop.

GRADE = weighted sum scaled to 1-5.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import indicators as ind


def grade_setup(df: pd.DataFrame, entry_idx: int, direction: int) -> dict:
    """Grade a single trade setup using data available at entry time only.

    Args:
        df: Full price DataFrame
        entry_idx: Index of the entry bar (all data up to and including this bar is usable)
        direction: +1 for long, -1 for short

    Returns:
        dict with factor scores and final grade
    """
    # Slice data up to entry (no look-ahead)
    lookback = df.iloc[max(0, entry_idx - 500):entry_idx + 1].copy()

    if len(lookback) < 50:
        return {"grade": 1, "factors": {}, "reason": "insufficient lookback"}

    close = lookback["Close"]
    high = lookback["High"]
    low = lookback["Low"]
    volume = lookback["Volume"]
    dates = pd.to_datetime(lookback["Date"])

    # --- Factor 1: TREND ALIGNMENT ---
    ema50 = ind.ema(close, 50)
    ema200 = ind.ema(close, 200) if len(close) >= 200 else ind.ema(close, min(len(close), 100))

    # Slope of EMA50 (last 10 bars)
    if len(ema50) >= 10:
        slope = (ema50.iloc[-1] - ema50.iloc[-10]) / ema50.iloc[-10] * 100
    else:
        slope = 0

    price_vs_ema200 = 1.0 if close.iloc[-1] > ema200.iloc[-1] else 0.0

    if direction == 1:  # long
        trend_score = min(1.0, max(0.0, (slope + 0.5) / 1.0))  # positive slope = good for longs
        trend_score = trend_score * 0.6 + price_vs_ema200 * 0.4
    else:  # short
        trend_score = min(1.0, max(0.0, (-slope + 0.5) / 1.0))
        trend_score = trend_score * 0.6 + (1.0 - price_vs_ema200) * 0.4

    # --- Factor 2: MOMENTUM QUALITY ---
    rsi = ind.rsi(close, 14)
    rsi_val = rsi.iloc[-1] if not np.isnan(rsi.iloc[-1]) else 50

    if direction == 1:
        # Long: RSI 40-65 is sweet spot (not overbought, has room)
        if 40 <= rsi_val <= 65:
            momentum_score = 1.0
        elif 30 <= rsi_val < 40 or 65 < rsi_val <= 75:
            momentum_score = 0.6
        else:
            momentum_score = 0.2
    else:
        # Short: RSI 35-60 is sweet spot
        if 35 <= rsi_val <= 60:
            momentum_score = 1.0
        elif 25 <= rsi_val < 35 or 60 < rsi_val <= 70:
            momentum_score = 0.6
        else:
            momentum_score = 0.2

    # --- Factor 3: VOLATILITY REGIME ---
    atr = ind.atr(high, low, close, 14)
    if len(atr.dropna()) >= 50:
        atr_pctile = (atr.dropna().rank(pct=True)).iloc[-1]
    else:
        atr_pctile = 0.5

    # Sweet spot: 30th-70th percentile (not dead, not overextended)
    if 0.3 <= atr_pctile <= 0.7:
        vol_score = 1.0
    elif 0.2 <= atr_pctile < 0.3 or 0.7 < atr_pctile <= 0.85:
        vol_score = 0.6
    else:
        vol_score = 0.2

    # --- Factor 4: VOLUME CONFIRMATION ---
    if len(volume) >= 20:
        vol_ma = volume.rolling(20).mean()
        vol_ratio = volume.iloc[-1] / vol_ma.iloc[-1] if vol_ma.iloc[-1] > 0 else 1.0
        volume_score = min(1.0, max(0.0, (vol_ratio - 0.5) / 1.0))
    else:
        volume_score = 0.5

    # --- Factor 5: LEVEL QUALITY ---
    # Check proximity to prior day high/low
    today = dates.iloc[-1].date()
    prior_bars = lookback[dates.dt.date < today]
    if len(prior_bars) > 0:
        pdh = prior_bars["High"].max()
        pdl = prior_bars["Low"].min()
        pdc = prior_bars["Close"].iloc[-1]
        price = close.iloc[-1]
        atr_val = atr.iloc[-1] if not np.isnan(atr.iloc[-1]) else abs(pdh - pdl)

        # Distance to nearest level as fraction of ATR
        dist_to_level = min(
            abs(price - pdh),
            abs(price - pdl),
            abs(price - pdc),
        )
        level_proximity = max(0, 1.0 - dist_to_level / (atr_val * 2)) if atr_val > 0 else 0.5
        level_score = level_proximity
    else:
        level_score = 0.5

    # --- Factor 6: TIME OF DAY ---
    entry_time = dates.iloc[-1]
    hour = entry_time.hour
    minute = entry_time.minute
    minutes_since_open = (hour - 9) * 60 + (minute - 30)

    if minutes_since_open < 0:
        minutes_since_open = 0

    # First 90 min and last 60 min are prime time
    if minutes_since_open <= 90:
        time_score = 1.0
    elif minutes_since_open >= 330:  # last 60 min (5:30 to 6:30 hours = 330-390 min)
        time_score = 0.8
    elif minutes_since_open <= 150:
        time_score = 0.5
    else:
        time_score = 0.3  # midday chop

    # --- FINAL GRADE ---
    weights = {
        "trend": 0.25,
        "momentum": 0.20,
        "volatility": 0.15,
        "volume": 0.15,
        "level": 0.15,
        "time": 0.10,
    }

    weighted_sum = (
        trend_score * weights["trend"] +
        momentum_score * weights["momentum"] +
        vol_score * weights["volatility"] +
        volume_score * weights["volume"] +
        level_score * weights["level"] +
        time_score * weights["time"]
    )

    # Scale to 1-5
    grade = 1 + weighted_sum * 4  # 0.0 -> grade 1, 1.0 -> grade 5

    factors = {
        "trend": round(trend_score, 2),
        "momentum": round(momentum_score, 2),
        "volatility": round(vol_score, 2),
        "volume": round(volume_score, 2),
        "level": round(level_score, 2),
        "time": round(time_score, 2),
    }

    return {
        "grade": round(grade, 1),
        "weighted_score": round(weighted_sum, 3),
        "factors": factors,
    }


def filter_trades(data_path: str, result_path: str, min_grade: float = 4.0) -> dict:
    """Grade all trades and return only those above min_grade.

    Returns a modified result dict with the filtered trades and new stats.
    """
    df = pd.read_parquet(data_path)
    df["Date"] = pd.to_datetime(df["Date"])

    result = json.load(open(result_path))
    trades = result["trades"]
    capital = result.get("starting_capital", 100_000)

    graded_trades = []
    kept_trades = []
    skipped_trades = []

    for trade in trades:
        entry_date = pd.to_datetime(trade["entry_date"])

        # Find the entry bar index
        idx_matches = df.index[df["Date"] == entry_date]
        if len(idx_matches) == 0:
            # Try matching just the date
            idx_matches = df.index[df["Date"].dt.date == entry_date.date()]
            if len(idx_matches) == 0:
                graded_trades.append({**trade, "grade": 0, "status": "no_match"})
                skipped_trades.append(trade)
                continue
        entry_idx = idx_matches[0]

        direction = trade.get("direction", 1)
        if trade.get("return_pct", 0) != 0:
            # Infer direction from side field or default to long
            direction = 1 if trade.get("side", "long") == "long" else -1

        grading = grade_setup(df, entry_idx, direction)
        grade = grading["grade"]

        trade_with_grade = {**trade, **grading}
        graded_trades.append(trade_with_grade)

        if grade >= min_grade:
            kept_trades.append(trade_with_grade)
        else:
            skipped_trades.append(trade_with_grade)

    # Compute filtered stats
    if kept_trades:
        returns = [t["return_pct"] for t in kept_trades]
        wins = sum(1 for r in returns if r > 0)
        total_r = sum(t.get("r_multiple", t["return_pct"] / 100) for t in kept_trades)
    else:
        returns = []
        wins = 0
        total_r = 0

    # Grade distribution
    all_grades = [t.get("grade", 0) for t in graded_trades if t.get("grade", 0) > 0]
    grade_dist = {}
    for g in range(1, 6):
        grade_dist[f"grade_{g}"] = sum(1 for x in all_grades if g <= x < g + 1)

    # Win rate by grade bucket
    grade_performance = {}
    for g in range(1, 6):
        bucket = [t for t in graded_trades if g <= t.get("grade", 0) < g + 1]
        if bucket:
            bucket_wins = sum(1 for t in bucket if t.get("return_pct", 0) > 0)
            bucket_r = sum(t.get("r_multiple", t["return_pct"] / 100) for t in bucket)
            grade_performance[f"grade_{g}"] = {
                "count": len(bucket),
                "win_rate": round(bucket_wins / len(bucket) * 100, 1),
                "total_r": round(bucket_r, 1),
                "avg_r": round(bucket_r / len(bucket), 3),
            }

    summary = {
        "strategy": result.get("strategy", "unknown"),
        "min_grade": min_grade,
        "original_trades": len(trades),
        "kept_trades": len(kept_trades),
        "skipped_trades": len(skipped_trades),
        "filter_rate": round(len(kept_trades) / len(trades) * 100, 1) if trades else 0,
        "original_win_rate": round(sum(1 for t in trades if t.get("return_pct", 0) > 0) / len(trades) * 100, 1) if trades else 0,
        "filtered_win_rate": round(wins / len(kept_trades) * 100, 1) if kept_trades else 0,
        "original_total_r": round(sum(t.get("r_multiple", t["return_pct"] / 100) for t in trades), 1),
        "filtered_total_r": round(total_r, 1),
        "grade_distribution": grade_dist,
        "grade_performance": grade_performance,
    }

    return summary


def main():
    strategies = [
        ("data/intraday/NQ_5m.parquet", "results/NQ_5m_orb_breakout_full.json", "NQ orb_breakout"),
        ("data/intraday/NQ_5m.parquet", "results/NQ_5m_gap_fill_full.json", "NQ gap_fill"),
    ]

    print("=" * 90)
    print("  SUPERVISOR AGENT — TRADE GRADING ANALYSIS")
    print("=" * 90)

    for data_path, result_path, label in strategies:
        print(f"\n  {label}")
        print(f"  {'-' * 70}")

        for min_grade in [3.0, 3.5, 4.0, 4.5]:
            summary = filter_trades(data_path, result_path, min_grade=min_grade)

            print(f"\n  Min Grade >= {min_grade}:")
            print(f"    Trades: {summary['original_trades']} -> {summary['kept_trades']} "
                  f"({summary['filter_rate']}% kept)")
            print(f"    Win Rate: {summary['original_win_rate']}% -> {summary['filtered_win_rate']}%")
            print(f"    Total R: {summary['original_total_r']} -> {summary['filtered_total_r']}")

        # Full grade breakdown
        summary = filter_trades(data_path, result_path, min_grade=1.0)
        print(f"\n  Grade Performance Breakdown:")
        for grade_key, perf in sorted(summary["grade_performance"].items()):
            g = grade_key.replace("grade_", "")
            print(f"    Grade {g}: {perf['count']} trades | WR {perf['win_rate']}% | "
                  f"Avg R {perf['avg_r']:.3f} | Total R {perf['total_r']}")

        # Save full graded analysis
        full_analysis = filter_trades(data_path, result_path, min_grade=4.0)
        out_file = Path("results") / f"supervisor_{label.replace(' ', '_')}.json"
        with open(out_file, "w") as f:
            json.dump(full_analysis, f, indent=2)

    print(f"\n{'=' * 90}")


if __name__ == "__main__":
    main()
