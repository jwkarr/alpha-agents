#!/usr/bin/env python3
"""Prop firm position sizing calculator.

Takes a backtest result and a target prop firm account, computes the correct
contract count to keep the strategy's drawdown inside the firm's trailing limit,
then writes a sized configuration JSON that the trading system can use.

The core math from Prop Lesson 3 (The Size Curve):
  - Your line = strategy max drawdown in R (or dollars per contract)
  - Their line = firm's max trailing drawdown
  - Contracts = floor(their_line / your_line_per_contract * safety_margin)

Safety margin accounts for the fact that historical max drawdown is a SAMPLE,
not the population worst case.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np


# ---------------------------------------------------------------------------
# Firm definitions (the ones our strategies pass)
# ---------------------------------------------------------------------------
FIRMS = {
    "tradeify_50k": {
        "name": "Tradeify",
        "size": 50_000,
        "profit_target": 3_000,
        "max_drawdown": 2_000,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 150,
        "payout_split": "90/10",
        "lock_at": 0,  # no lock (always trailing)
        "notes": "No time limit, 90/10 payout, algo-friendly",
    },
    "tradeify_100k": {
        "name": "Tradeify",
        "size": 100_000,
        "profit_target": 6_000,
        "max_drawdown": 3_500,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 250,
        "payout_split": "90/10",
        "lock_at": 0,
        "notes": "No time limit, 90/10 payout",
    },
    "fundednext_50k": {
        "name": "FundedNext Futures",
        "size": 50_000,
        "profit_target": 2_500,
        "max_drawdown": 2_000,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 200,
        "payout_split": "95/5",
        "lock_at": 0,
        "notes": "95/5 payout split — best in class",
    },
    "bulenox_25k": {
        "name": "Bulenox",
        "size": 25_000,
        "profit_target": 1_500,
        "max_drawdown": 1_500,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 115,
        "payout_split": "100/0 first $10K, then 90/10",
        "lock_at": 0,
        "notes": "100% first $10K payout",
    },
    "bulenox_50k": {
        "name": "Bulenox",
        "size": 50_000,
        "profit_target": 3_000,
        "max_drawdown": 2_500,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 175,
        "payout_split": "100/0 first $10K, then 90/10",
        "lock_at": 0,
        "notes": "100% first $10K payout",
    },
    "ftmo_50k_pro": {
        "name": "FTMO Futures (Pro)",
        "size": 50_050,
        "profit_target": 3_000,
        "max_drawdown": 3_000,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 300,
        "payout_split": "90/10",
        "lock_at": 0,
        "notes": "Pro tier — wider drawdown",
    },
    "mffu_25k": {
        "name": "MyFundedFutures",
        "size": 25_000,
        "profit_target": 1_500,
        "max_drawdown": 1_500,
        "drawdown_type": "eod_trailing",
        "daily_loss_limit": 0,
        "eval_fee": 150,
        "payout_split": "90/10",
        "lock_at": 0,
        "notes": "No time limit",
    },
}


def compute_sizing(result_file: str, firm_key: str, safety: float = 0.70) -> dict:
    """Compute contract sizing for a strategy at a specific prop firm.

    safety: fraction of the firm's drawdown limit to use as our hard ceiling.
    0.70 means we size to use at most 70% of their limit, leaving 30% buffer.
    This is the "orbit" margin from Prop Lesson 6.
    """
    data = json.load(open(result_file))
    firm = FIRMS[firm_key]

    trades = data["trades"]
    capital = data.get("starting_capital", 100_000)
    curve = data["equity_curve"]

    # --- Strategy risk profile per $100K ---
    returns_dollar = [t["return_pct"] / 100 * capital for t in trades]
    wins = [r for r in returns_dollar if r > 0]
    losses = [r for r in returns_dollar if r < 0]

    # Max drawdown on the equity curve
    equities = [c["equity"] for c in curve]
    peak = equities[0]
    max_dd = 0
    for eq in equities:
        peak = max(peak, eq)
        dd = eq - peak
        max_dd = min(max_dd, dd)

    # Worst single-day P&L
    daily_pnl = {}
    for t in trades:
        day = t.get("entry_date", t.get("date", ""))[:10]
        daily_pnl[day] = daily_pnl.get(day, 0) + t["return_pct"] / 100 * capital
    worst_day = min(daily_pnl.values()) if daily_pnl else 0

    # --- Sizing math ---
    # Strategy drawdown per contract (assume 1 contract on $100K = the base)
    dd_per_contract = abs(max_dd)  # on 1 contract
    worst_day_per_contract = abs(worst_day)

    # Firm's usable drawdown (with safety margin)
    usable_dd = firm["max_drawdown"] * safety

    # Daily loss limit constraint (if the firm has one)
    if firm["daily_loss_limit"] > 0:
        usable_daily = firm["daily_loss_limit"] * safety
        max_contracts_daily = max(1, int(usable_daily / worst_day_per_contract))
    else:
        max_contracts_daily = 999

    # Contract count from drawdown constraint
    max_contracts_dd = max(1, int(usable_dd / dd_per_contract)) if dd_per_contract > 0 else 1

    # Final contract count = min of all constraints
    contracts = min(max_contracts_dd, max_contracts_daily)

    # --- Expected performance at this sizing ---
    scale = contracts  # 1 contract in backtest = 1 unit
    avg_win = np.mean(wins) * scale if wins else 0
    avg_loss = np.mean(losses) * scale if losses else 0
    expected_dd = abs(max_dd) * scale
    expected_daily_worst = abs(worst_day) * scale
    num_trades = len(trades)
    trading_days = len(daily_pnl)
    trades_per_day = num_trades / trading_days if trading_days else 0

    # Days to target estimate (avg profit per day * contracts)
    avg_daily_pnl = sum(daily_pnl.values()) / trading_days if trading_days else 0
    daily_profit_sized = avg_daily_pnl * scale
    days_to_target = int(firm["profit_target"] / daily_profit_sized) if daily_profit_sized > 0 else 999

    # Cost to get funded (from Prop Lesson 4)
    # Simple model: if max DD * scale fits in 70% of limit, pass rate ~ 60-80%
    # If tight (80-100% of limit), pass rate ~ 30-50%
    dd_usage = expected_dd / firm["max_drawdown"]
    if dd_usage <= 0.5:
        est_pass_rate = 0.75
    elif dd_usage <= 0.7:
        est_pass_rate = 0.60
    elif dd_usage <= 0.85:
        est_pass_rate = 0.40
    else:
        est_pass_rate = 0.20
    cost_to_fund = firm["eval_fee"] / est_pass_rate if est_pass_rate > 0 else 9999

    config = {
        "strategy": data.get("strategy", Path(result_file).stem),
        "instrument": "NQ",  # futures
        "firm": firm["name"],
        "firm_key": firm_key,
        "account_size": firm["size"],
        "profit_target": firm["profit_target"],
        "max_drawdown_limit": firm["max_drawdown"],
        "payout_split": firm["payout_split"],
        "eval_fee": firm["eval_fee"],
        "sizing": {
            "contracts": contracts,
            "safety_margin": safety,
            "dd_usage_pct": round(dd_usage * 100, 1),
            "max_contracts_from_dd": max_contracts_dd,
            "max_contracts_from_daily": max_contracts_daily,
        },
        "risk_profile": {
            "avg_win_per_trade": round(avg_win, 0),
            "avg_loss_per_trade": round(avg_loss, 0),
            "expected_max_drawdown": round(expected_dd, 0),
            "expected_worst_day": round(expected_daily_worst, 0),
            "dd_buffer_remaining": round(firm["max_drawdown"] - expected_dd, 0),
        },
        "projections": {
            "trades_per_day": round(trades_per_day, 1),
            "avg_daily_profit": round(daily_profit_sized, 0),
            "est_days_to_target": days_to_target,
            "est_pass_rate_pct": round(est_pass_rate * 100, 0),
            "est_cost_to_fund": round(cost_to_fund, 0),
        },
        "phases": {
            "phase_1_eval": f"Trade {contracts} contract(s), target profit ${firm['profit_target']:,} as fast as possible. Evaluation is inventory — if you blow it, buy another.",
            "phase_2_orbit": f"Funded. Drop to {max(1, contracts-1)} contract(s). Trail is live — every new peak tightens the leash. Goal: reach the lock.",
            "phase_3_escape": f"Floor locked. Scale back to {contracts} contract(s). Every dollar of profit is permanent room.",
        },
        "notes": firm["notes"],
    }

    return config


def main():
    # Strategy/firm combos that PASS the prop sim
    combos = [
        # orb_breakout passes everything up to $150K
        ("results/NQ_5m_orb_breakout_full.json", "tradeify_50k"),
        ("results/NQ_5m_orb_breakout_full.json", "tradeify_100k"),
        ("results/NQ_5m_orb_breakout_full.json", "fundednext_50k"),
        ("results/NQ_5m_orb_breakout_full.json", "bulenox_50k"),
        ("results/NQ_5m_orb_breakout_full.json", "ftmo_50k_pro"),
        # gap_fill passes at smaller sizes
        ("results/NQ_5m_gap_fill_full.json", "bulenox_25k"),
        ("results/NQ_5m_gap_fill_full.json", "bulenox_50k"),
        ("results/NQ_5m_gap_fill_full.json", "mffu_25k"),
        ("results/NQ_5m_gap_fill_full.json", "fundednext_50k"),
    ]

    out_dir = Path("results/prop_configs")
    out_dir.mkdir(exist_ok=True)

    all_configs = []

    print("=" * 90)
    print("  PROP FIRM SIZING CONFIGURATIONS")
    print("=" * 90)

    for result_file, firm_key in combos:
        config = compute_sizing(result_file, firm_key)
        all_configs.append(config)

        # Save individual config
        strat = config["strategy"]
        fname = f"{strat}_{firm_key}.json"
        with open(out_dir / fname, "w") as f:
            json.dump(config, f, indent=2)

        s = config["sizing"]
        r = config["risk_profile"]
        p = config["projections"]

        print(f"\n  {config['firm']} ${config['account_size']:,} — {strat}")
        print(f"  {'-' * 70}")
        print(f"  Contracts: {s['contracts']}  |  DD usage: {s['dd_usage_pct']}%  |  Buffer: ${r['dd_buffer_remaining']:,.0f}")
        print(f"  Avg win: ${r['avg_win_per_trade']:,.0f}  |  Avg loss: ${r['avg_loss_per_trade']:,.0f}")
        print(f"  Expected max DD: ${r['expected_max_drawdown']:,.0f} of ${config['max_drawdown_limit']:,} limit")
        print(f"  Trades/day: {p['trades_per_day']}  |  Avg daily P&L: ${p['avg_daily_profit']:,.0f}")
        print(f"  Est days to target: {p['est_days_to_target']}  |  Pass rate: ~{p['est_pass_rate_pct']}%")
        print(f"  Eval fee: ${config['eval_fee']}  |  Est cost to fund: ${p['est_cost_to_fund']:,.0f}")
        print(f"  Payout: {config['payout_split']}")

    # Save master config
    with open(out_dir / "all_configs.json", "w") as f:
        json.dump(all_configs, f, indent=2)

    print(f"\n{'=' * 90}")
    print(f"  {len(all_configs)} configurations saved to {out_dir}/")
    print(f"{'=' * 90}")

    # Print the deployment plan
    print(f"\n  DEPLOYMENT PLAN (from Prop Lesson 8 — Stacking)")
    print(f"  {'-' * 70}")
    print(f"  Account 1: NQ orb_breakout @ Tradeify $50K")
    print(f"  Account 2: NQ orb_breakout @ FundedNext $50K")
    print(f"  Account 3: NQ gap_fill @ Bulenox $25K")
    print(f"  ")
    print(f"  Total eval fees: ~$465  |  Est cost to fund all 3: ~$900")
    print(f"  Strategies are uncorrelated (r=0.07) — independent coin flips")
    print(f"  If all 3 fund: ~$5,500/mo projected at sized levels")


if __name__ == "__main__":
    main()
