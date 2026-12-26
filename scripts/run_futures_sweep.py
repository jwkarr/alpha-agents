#!/usr/bin/env python3
"""Futures intraday strategy sweep: 90-day IS / remaining OOS on NQ and ES.

Runs every intraday strategy against NQ_5m and ES_5m data with a strict
90-trading-day in-sample window and the remaining ~418 days as out-of-sample.
Writes results to results/ and results/oos/ for the dashboard to pick up.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from datetime import timedelta

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backtest as bt

# ---------------------------------------------------------------------------
# Intraday strategies (flat-by-close designs)
# ---------------------------------------------------------------------------
INTRADAY_STRATEGIES = [
    "orb_breakout",
    "orb_fade",
    "vwap_meanrev",
    "vwap_rejection",
    "vwap_trend_pullback",
    "gap_fill",
    "gap_and_go",
    "tiny_gap_fill",
    "market_intraday_momentum",
    "anchored_vwap_reclaim",
    "anchored_vwap_trend",
    "avwap_reclaim_pro",
]

# Futures data files
FUTURES_DATA = {
    "NQ": "data/intraday/NQ_5m.parquet",
    "ES": "data/intraday/ES_5m.parquet",
    "YM": "data/intraday/YM_5m.parquet",
    "RTY": "data/intraday/RTY_5m.parquet",
    "GC": "data/intraday/GC_5m.parquet",
    "CL": "data/intraday/CL_5m.parquet",
}

IS_DAYS = 90  # trading days for in-sample


def run_sweep(is_days: int = IS_DAYS, instruments: dict | None = None,
              strategies: list[str] | None = None):
    """Run all intraday strategies on futures with IS/OOS split."""

    instruments = instruments or FUTURES_DATA
    strategies = strategies or INTRADAY_STRATEGIES

    results_dir = Path("results")
    oos_dir = results_dir / "oos"
    results_dir.mkdir(exist_ok=True)
    oos_dir.mkdir(exist_ok=True)

    summary = []

    for ticker, data_path in instruments.items():
        path = Path(data_path)
        if not path.exists():
            print(f"SKIP {ticker}: {data_path} not found")
            continue

        df_full = pd.read_parquet(path)
        df_full["Date"] = pd.to_datetime(df_full["Date"])

        # Determine IS/OOS split by trading days
        trading_dates = sorted(df_full["Date"].dt.date.unique())
        total_days = len(trading_dates)

        if total_days <= is_days:
            print(f"SKIP {ticker}: only {total_days} trading days, need >{is_days}")
            continue

        is_cutoff_date = trading_dates[is_days - 1]
        oos_start_date = trading_dates[is_days]

        df_is = df_full[df_full["Date"].dt.date <= is_cutoff_date].reset_index(drop=True)
        df_oos = df_full[df_full["Date"].dt.date >= oos_start_date].reset_index(drop=True)

        is_trading_days = df_is["Date"].dt.date.nunique()
        oos_trading_days = df_oos["Date"].dt.date.nunique()

        print(f"\n{'='*70}")
        print(f"  {ticker} | IS: {df_is.Date.min().date()} to {is_cutoff_date} ({is_trading_days}d)")
        print(f"  {ticker} | OOS: {oos_start_date} to {trading_dates[-1]} ({oos_trading_days}d)")
        print(f"{'='*70}")

        for strat_name in strategies:
            # Load strategy
            try:
                spec = bt.STRATEGIES[strat_name]
            except KeyError:
                print(f"  SKIP {strat_name}: not found in registry")
                continue

            params = spec.defaults.copy()

            # --- IN-SAMPLE ---
            try:
                is_result = _run_one(df_is, strat_name, spec, params, ticker, "IS")
                is_file = results_dir / f"{ticker}_5m_{strat_name}.json"
                with open(is_file, "w") as f:
                    json.dump(is_result, f, indent=2, default=str)
            except Exception as e:
                print(f"  {strat_name} IS FAILED: {e}")
                is_result = None

            # --- OUT-OF-SAMPLE ---
            try:
                oos_result = _run_one(df_oos, strat_name, spec, params, ticker, "OOS")
                oos_file = oos_dir / f"{ticker}_5m_{strat_name}.json"
                with open(oos_file, "w") as f:
                    json.dump(oos_result, f, indent=2, default=str)
            except Exception as e:
                print(f"  {strat_name} OOS FAILED: {e}")
                oos_result = None

            # Summary row
            if is_result and oos_result:
                is_sharpe = is_result.get("sharpe", 0)
                oos_sharpe = oos_result.get("sharpe", 0)
                is_trades = is_result.get("num_trades", 0)
                oos_trades = oos_result.get("num_trades", 0)
                is_avg_r = is_result.get("avg_r", 0)
                oos_avg_r = oos_result.get("avg_r", 0)
                is_total_r = is_result.get("total_r", 0)
                oos_total_r = oos_result.get("total_r", 0)
                is_max_dd = is_result.get("max_drawdown_pct", 0)
                oos_max_dd = oos_result.get("max_drawdown_pct", 0)
                is_winrate = is_result.get("win_rate", 0)
                oos_winrate = oos_result.get("win_rate", 0)

                efficiency = oos_sharpe / is_sharpe if is_sharpe and is_sharpe > 0 else 0

                summary.append({
                    "ticker": ticker,
                    "strategy": strat_name,
                    "is_sharpe": round(is_sharpe, 2),
                    "oos_sharpe": round(oos_sharpe, 2),
                    "efficiency": round(efficiency, 2),
                    "is_trades": is_trades,
                    "oos_trades": oos_trades,
                    "is_avg_r": round(is_avg_r, 3),
                    "oos_avg_r": round(oos_avg_r, 3),
                    "is_total_r": round(is_total_r, 1),
                    "oos_total_r": round(oos_total_r, 1),
                    "is_max_dd": round(is_max_dd, 1),
                    "oos_max_dd": round(oos_max_dd, 1),
                    "is_winrate": round(is_winrate, 1),
                    "oos_winrate": round(oos_winrate, 1),
                })

    # Print summary table
    if summary:
        print(f"\n{'='*120}")
        print(f"  FUTURES SWEEP SUMMARY — {is_days}-day IS / remaining OOS")
        print(f"{'='*120}")
        print(f"{'Ticker':<6} {'Strategy':<28} {'IS Sharpe':>10} {'OOS Sharpe':>11} {'Eff':>6} "
              f"{'IS Trades':>10} {'OOS Trades':>11} {'IS AvgR':>8} {'OOS AvgR':>9} "
              f"{'IS TotR':>8} {'OOS TotR':>9} {'IS WR%':>7} {'OOS WR%':>8}")
        print("-" * 120)

        # Sort by OOS Sharpe descending
        summary.sort(key=lambda x: x["oos_sharpe"], reverse=True)

        for row in summary:
            flag = ""
            if row["oos_sharpe"] > 0 and row["oos_trades"] >= 30:
                flag = " ***"
            elif row["oos_sharpe"] > 0:
                flag = " *"
            print(f"{row['ticker']:<6} {row['strategy']:<28} {row['is_sharpe']:>10.2f} "
                  f"{row['oos_sharpe']:>11.2f} {row['efficiency']:>6.2f} "
                  f"{row['is_trades']:>10} {row['oos_trades']:>11} "
                  f"{row['is_avg_r']:>8.3f} {row['oos_avg_r']:>9.3f} "
                  f"{row['is_total_r']:>8.1f} {row['oos_total_r']:>9.1f} "
                  f"{row['is_winrate']:>7.1f} {row['oos_winrate']:>8.1f}{flag}")

        print("-" * 120)
        positive_oos = [r for r in summary if r["oos_sharpe"] > 0 and r["oos_trades"] >= 30]
        print(f"\n  {len(positive_oos)} strategies with positive OOS Sharpe and 30+ trades (marked ***)")
        print(f"  {len(summary)} total strategy-instrument combinations tested")

        # Save summary
        summary_file = results_dir / "futures_sweep_summary.json"
        with open(summary_file, "w") as f:
            json.dump(summary, f, indent=2)
        print(f"\n  Summary saved to {summary_file}")

    return summary


def _run_one(df: pd.DataFrame, strat_name: str, spec, params: dict,
             ticker: str, label: str) -> dict:
    """Run one strategy on one dataframe slice, return stats dict."""
    # Call the strategy function
    raw = spec.fn(df, **params)

    # Handle (signal, stop) or (signal, stop, target) tuples
    target = None
    if isinstance(raw, tuple):
        if len(raw) == 3:
            position, stop, target = raw
        else:
            position, stop = raw
    else:
        position, stop = raw, None

    # Convert bool to int
    if position.dtype == bool:
        position = position.astype(int)

    # Run simulation with $100k starting capital
    capital = 100_000.0
    result = bt.simulate(df, position, capital=capital, stop=stop, target=target)

    # Compute stats
    stats = bt.compute_stats(result, capital)

    # Add metadata
    stats["ticker"] = ticker
    stats["strategy"] = strat_name
    stats["params"] = params
    stats["label"] = label
    stats["bars"] = len(df)
    stats["date_start"] = str(df["Date"].iloc[0])
    stats["date_end"] = str(df["Date"].iloc[-1])

    trades = stats.get("num_trades", 0)
    sharpe = stats.get("sharpe_daily", 0) or 0
    avg_r = stats.get("avg_r_multiple", 0) or 0
    total_r = avg_r * trades
    wr = stats.get("win_rate_pct", 0) or 0
    stats["sharpe"] = sharpe
    stats["avg_r"] = avg_r
    stats["total_r"] = total_r
    stats["win_rate"] = wr
    stats["max_drawdown_pct"] = stats.get("max_drawdown_pct", 0) or 0

    status = "OK" if trades > 0 else "NO TRADES"
    print(f"  {strat_name:<28} {label:<4} {status:<10} trades={trades:<5} "
          f"sharpe={sharpe:>7.2f}  avgR={avg_r:>7.3f}  totR={total_r:>8.1f}  WR={wr:>5.1f}%")

    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Futures intraday strategy sweep")
    parser.add_argument("--is-days", type=int, default=IS_DAYS,
                        help=f"Trading days for in-sample (default: {IS_DAYS})")
    parser.add_argument("--instruments", type=str, default=None,
                        help="Comma-separated instrument list (default: NQ,ES)")
    parser.add_argument("--strategies", type=str, default=None,
                        help="Comma-separated strategy list (default: all intraday)")
    args = parser.parse_args()

    instruments = FUTURES_DATA
    if args.instruments:
        keys = [k.strip() for k in args.instruments.split(",")]
        instruments = {k: FUTURES_DATA[k] for k in keys if k in FUTURES_DATA}

    strategies = INTRADAY_STRATEGIES
    if args.strategies:
        strategies = [s.strip() for s in args.strategies.split(",")]

    run_sweep(is_days=args.is_days, instruments=instruments, strategies=strategies)
