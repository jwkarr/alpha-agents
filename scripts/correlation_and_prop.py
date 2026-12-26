#!/usr/bin/env python3
"""Re-run the top 5 OOS futures strategies to get full equity curves + trades,
then compute pairwise correlation of daily returns and suggest stacking combos.

Also saves full results (with equity_curve + trades) to results/full/ so
prop_firms.py can consume them.

Usage:
    python scripts/correlation_and_prop.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from itertools import combinations

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backtest as bt

# ---------------------------------------------------------------------------
# Configuration: the 5 OOS winners
# ---------------------------------------------------------------------------
STRATEGIES = [
    {"ticker": "NQ", "strategy": "orb_breakout",        "params": {"or_minutes": 15, "target_mult": 0.0, "stop_mult": 1.0}},
    {"ticker": "NQ", "strategy": "gap_fill",             "params": {"min_gap": 0.1, "max_gap": 2.0, "stop_mult": 1.0}},
    {"ticker": "NQ", "strategy": "anchored_vwap_trend",  "params": {"swing_lookback": 10, "trend_sma": 50}},
    {"ticker": "ES", "strategy": "orb_breakout",         "params": {"or_minutes": 15, "target_mult": 0.0, "stop_mult": 1.0}},
    {"ticker": "ES", "strategy": "anchored_vwap_trend",  "params": {"swing_lookback": 10, "trend_sma": 50}},
]

DATA_FILES = {
    "NQ": Path("data/intraday/NQ_5m.parquet"),
    "ES": Path("data/intraday/ES_5m.parquet"),
}

IS_DAYS = 90  # must match run_futures_sweep


def label(s: dict) -> str:
    return f"{s['ticker']}_{s['strategy']}"


def run_backtests() -> dict:
    """Re-run each strategy on its OOS slice, return {label: full_result}."""
    results = {}

    for ticker, data_path in DATA_FILES.items():
        df_full = pd.read_parquet(data_path)
        df_full["Date"] = pd.to_datetime(df_full["Date"])
        trading_dates = sorted(df_full["Date"].dt.date.unique())
        oos_start_date = trading_dates[IS_DAYS]
        is_cutoff_date = trading_dates[IS_DAYS - 1]

        df_is = df_full[df_full["Date"].dt.date <= is_cutoff_date].reset_index(drop=True)
        df_oos = df_full[df_full["Date"].dt.date >= oos_start_date].reset_index(drop=True)

        for s in STRATEGIES:
            if s["ticker"] != ticker:
                continue

            spec = bt.STRATEGIES[s["strategy"]]
            params = s["params"]
            lbl = label(s)

            # --- OOS run (for correlation analysis) ---
            print(f"  Running OOS: {lbl} ...")
            raw = spec.fn(df_oos, **params)
            target = None
            if isinstance(raw, tuple):
                if len(raw) == 3:
                    position, stop, target = raw
                else:
                    position, stop = raw
            else:
                position, stop = raw, None
            if hasattr(position, 'dtype') and position.dtype == bool:
                position = position.astype(int)

            oos_result = bt.simulate(df_oos, position, capital=100_000.0, stop=stop, target=target)
            oos_stats = bt.compute_stats(oos_result, 100_000.0)
            oos_result["stats"] = oos_stats
            oos_result["strategy"] = s["strategy"]
            oos_result["ticker"] = ticker
            oos_result["params"] = params
            oos_result["label"] = "OOS"
            oos_result["bar"] = "5m"
            oos_result["date_range"] = [
                str(df_oos["Date"].iloc[0]),
                str(df_oos["Date"].iloc[-1])
            ]
            results[lbl] = oos_result

            trades = len(oos_result["trades"])
            ec = oos_result["equity_curve"]
            sharpe = oos_stats.get("sharpe_daily", 0)
            print(f"    -> {trades} trades, {len(ec)} equity points, Sharpe={sharpe:.3f}")

            # --- IS run (for prop firm sim -- needs full trade list) ---
            print(f"  Running IS:  {lbl} ...")
            raw_is = spec.fn(df_is, **params)
            target_is = None
            if isinstance(raw_is, tuple):
                if len(raw_is) == 3:
                    pos_is, stop_is, target_is = raw_is
                else:
                    pos_is, stop_is = raw_is
            else:
                pos_is, stop_is = raw_is, None
            if hasattr(pos_is, 'dtype') and pos_is.dtype == bool:
                pos_is = pos_is.astype(int)

            is_result = bt.simulate(df_is, pos_is, capital=100_000.0, stop=stop_is, target=target_is)
            is_stats = bt.compute_stats(is_result, 100_000.0)
            is_result["stats"] = is_stats
            is_result["strategy"] = s["strategy"]
            is_result["ticker"] = ticker
            is_result["params"] = params
            is_result["label"] = "IS"
            is_result["bar"] = "5m"
            is_result["date_range"] = [
                str(df_is["Date"].iloc[0]),
                str(df_is["Date"].iloc[-1])
            ]
            results[f"{lbl}_IS"] = is_result

            is_trades = len(is_result["trades"])
            print(f"    -> {is_trades} trades, Sharpe={is_stats.get('sharpe_daily', 0):.3f}")

    return results


def build_daily_returns(results: dict) -> pd.DataFrame:
    """Build a DataFrame of daily returns from OOS equity curves."""
    daily_rets = {}

    for s in STRATEGIES:
        lbl = label(s)
        ec = results[lbl]["equity_curve"]
        if not ec:
            print(f"  WARNING: {lbl} has empty equity curve!")
            continue
        ser = pd.Series(
            [pt["equity"] for pt in ec],
            index=pd.to_datetime([pt["date"] for pt in ec])
        )
        # Resample to daily (last value each day)
        daily = ser.resample("1D").last().dropna()
        daily_rets[lbl] = daily.pct_change().dropna()

    return pd.DataFrame(daily_rets).dropna()


def correlation_analysis(df_rets: pd.DataFrame) -> dict:
    """Compute correlation matrix, find uncorrelated pairs, suggest stacking combos."""
    corr = df_rets.corr()
    strats = list(corr.columns)

    print("\n" + "=" * 80)
    print("  PAIRWISE CORRELATION MATRIX (daily returns)")
    print("=" * 80)

    # Print matrix
    header = f"{'':>28} " + " ".join(f"{s:>14}" for s in strats)
    print(header)
    for r in strats:
        row = f"{r:>28} " + " ".join(f"{corr.loc[r, c]:>14.3f}" for c in strats)
        print(row)

    # Uncorrelated pairs (|corr| < 0.3)
    print("\n  UNCORRELATED PAIRS (|corr| < 0.3):")
    pairs = []
    for i, a in enumerate(strats):
        for j, b in enumerate(strats):
            if i < j:
                c = corr.loc[a, b]
                pairs.append((a, b, c))
                if abs(c) < 0.3:
                    print(f"    {a} <-> {b}: {c:.3f}")

    if not any(abs(c) < 0.3 for _, _, c in pairs):
        print("    (none)")

    # Low-corr pairs (|corr| < 0.5) for context
    print("\n  LOW CORRELATION PAIRS (|corr| < 0.5):")
    for a, b, c in sorted(pairs, key=lambda x: abs(x[2])):
        if abs(c) < 0.5:
            print(f"    {a} <-> {b}: {c:.3f}")

    # Stacking combos: evaluate all 2-3 strategy combos
    print("\n" + "=" * 80)
    print("  STACKING COMBOS (equal-weight, ranked by portfolio Sharpe)")
    print("=" * 80)

    combos = []
    for size in [2, 3]:
        for combo in combinations(strats, size):
            sub = df_rets[list(combo)]
            port_ret = sub.mean(axis=1)
            if port_ret.std() > 0:
                sharpe = port_ret.mean() / port_ret.std() * np.sqrt(252)
                avg_corr = corr.loc[list(combo), list(combo)].values
                # Average off-diagonal correlation
                n = len(combo)
                off_diag = (avg_corr.sum() - n) / (n * (n - 1)) if n > 1 else 0
                total_ret = (1 + port_ret).prod() - 1
                max_dd = ((1 + port_ret).cumprod() / (1 + port_ret).cumprod().cummax() - 1).min()
                combos.append({
                    "strategies": list(combo),
                    "n": size,
                    "sharpe": round(sharpe, 3),
                    "avg_corr": round(off_diag, 3),
                    "total_return_pct": round(total_ret * 100, 2),
                    "max_dd_pct": round(max_dd * 100, 2),
                })

    combos.sort(key=lambda x: x["sharpe"], reverse=True)

    print(f"\n  {'Combo':>60} {'Sharpe':>8} {'AvgCorr':>8} {'TotRet%':>8} {'MaxDD%':>8}")
    print("  " + "-" * 96)
    for c in combos[:15]:
        name = " + ".join(c["strategies"])
        print(f"  {name:>60} {c['sharpe']:>8.3f} {c['avg_corr']:>8.3f} "
              f"{c['total_return_pct']:>8.2f} {c['max_dd_pct']:>8.2f}")

    return {
        "correlation_matrix": {r: {c2: round(float(corr.loc[r, c2]), 4) for c2 in strats} for r in strats},
        "pairs": [{"a": a, "b": b, "corr": round(c, 4)} for a, b, c in sorted(pairs, key=lambda x: abs(x[2]))],
        "top_combos": combos[:10],
    }


def save_full_results(results: dict):
    """Save full results (with equity curves + trades) for prop_firms.py."""
    full_dir = Path("results/full")
    full_dir.mkdir(parents=True, exist_ok=True)

    for s in STRATEGIES:
        lbl = label(s)
        # Save OOS
        oos = results[lbl]
        oos_path = full_dir / f"{s['ticker']}_5m_{s['strategy']}_oos.json"
        with open(oos_path, "w", encoding="utf-8") as f:
            json.dump(oos, f, indent=2, default=str)
        print(f"  Saved: {oos_path}")

        # Save IS
        is_key = f"{lbl}_IS"
        is_data = results[is_key]
        is_path = full_dir / f"{s['ticker']}_5m_{s['strategy']}_is.json"
        with open(is_path, "w", encoding="utf-8") as f:
            json.dump(is_data, f, indent=2, default=str)
        print(f"  Saved: {is_path}")


def main():
    print("=" * 80)
    print("  TASK 1: RE-RUNNING TOP 5 OOS STRATEGIES (full equity curves)")
    print("=" * 80)

    results = run_backtests()

    # Build daily returns and run correlation analysis
    df_rets = build_daily_returns(results)
    print(f"\n  Built daily return matrix: {df_rets.shape[0]} trading days x {df_rets.shape[1]} strategies")

    corr_report = correlation_analysis(df_rets)

    # Save correlation report
    corr_path = Path("results/futures_correlation.json")
    with open(corr_path, "w", encoding="utf-8") as f:
        json.dump(corr_report, f, indent=2)
    print(f"\n  Correlation report saved to {corr_path}")

    # Save full results for prop firm sim
    print("\n" + "=" * 80)
    print("  SAVING FULL RESULTS (equity curves + trades)")
    print("=" * 80)
    save_full_results(results)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
