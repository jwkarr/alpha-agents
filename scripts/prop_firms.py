#!/usr/bin/env python3
"""Prop firm evaluation simulator for the AI Trading Floor toolkit.

Runs a backtest's equity curve through a prop firm's evaluation rules -- EOD trailing
drawdown, daily loss limits, consistency rules, contract caps, flatten-by-time -- and
reports whether the strategy would have PASSED or FAILED the evaluation, day by day.

Usage:
    # Single firm, single result:
    python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm bulenox --size 50000

    # All algo-friendly firms at once:
    python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm all --size 50000

    # List all firms and account sizes:
    python scripts/prop_firms.py --list

    # Custom starting capital (the backtest result is RESCALED to the account size):
    python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm bulenox --size 150000

    # Scan: try every firm x every size and show which pass:
    python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --scan
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Drawdown type enum
# ---------------------------------------------------------------------------
DRAWDOWN_EOD_TRAILING = "eod_trailing"       # floor moves up at session close only
DRAWDOWN_INTRADAY_TRAILING = "intra_trailing" # floor moves up on every new equity peak
DRAWDOWN_STATIC = "static"                    # fixed from starting balance


# ---------------------------------------------------------------------------
# Account definition
# ---------------------------------------------------------------------------
@dataclass
class AccountTier:
    """One account size at one firm."""
    size: int                    # nominal account size ($)
    profit_target: float         # $ to pass the evaluation
    max_drawdown: float          # $ max trailing drawdown
    drawdown_type: str           # eod_trailing | intra_trailing | static
    daily_loss_limit: float = 0  # $ max single-day loss (0 = none)
    max_contracts_mini: int = 0  # max mini contracts (ES/NQ)
    max_contracts_micro: int = 0 # max micro contracts (MES/MNQ)
    consistency_pct: float = 0   # max % of total profit from one day (0 = none)
    consistency_soft: bool = False  # True = raises target instead of failing
    min_trading_days: int = 0    # minimum days you must trade
    flatten_time_ct: str = ""    # e.g. "15:10" = 3:10 PM CT (Central Time)
    flatten_time_et: str = ""    # e.g. "16:45" = 4:45 PM ET (Eastern Time)
    fee: float = 0               # evaluation fee ($)
    fee_type: str = "one_time"   # one_time | monthly
    news_banned: bool = False    # True = news trading banned on funded
    overnight_allowed: bool = False


# ---------------------------------------------------------------------------
# Firm definition
# ---------------------------------------------------------------------------
@dataclass
class PropFirm:
    """A prop firm with its evaluation rules and account tiers."""
    name: str
    slug: str                    # short id for CLI
    algo_allowed: bool = True
    payout_split: str = "90/10"  # trader/firm
    payout_notes: str = ""
    tiers: list[AccountTier] = field(default_factory=list)

    def tier(self, size: int) -> AccountTier | None:
        """Find the tier closest to the requested size."""
        for t in self.tiers:
            if t.size == size:
                return t
        # Find closest
        closest = min(self.tiers, key=lambda t: abs(t.size - size), default=None)
        return closest

    def tier_sizes(self) -> list[int]:
        return sorted(t.size for t in self.tiers)


# ---------------------------------------------------------------------------
# FIRM DEFINITIONS -- all algo-friendly futures prop firms
# ---------------------------------------------------------------------------

BULENOX = PropFirm(
    name="Bulenox",
    slug="bulenox",
    payout_split="100% first $10K, then 90/10",
    payout_notes="10 trading days per payout cycle. Min $1,000/request.",
    tiers=[
        AccountTier(size=10000,  profit_target=1000,  max_drawdown=1000,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=2, max_contracts_micro=20,
                    consistency_pct=40, flatten_time_ct="15:59", fee=99, fee_type="one_time"),
        AccountTier(size=25000,  profit_target=1500,  max_drawdown=1500,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=3, max_contracts_micro=30,
                    consistency_pct=40, flatten_time_ct="15:59", fee=125, fee_type="one_time"),
        AccountTier(size=50000,  profit_target=3000,  max_drawdown=2500,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=7, max_contracts_micro=70,
                    consistency_pct=40, flatten_time_ct="15:59", fee=175, fee_type="one_time"),
        AccountTier(size=100000, profit_target=5500,  max_drawdown=3000,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=12, max_contracts_micro=120,
                    consistency_pct=40, flatten_time_ct="15:59", fee=300, fee_type="one_time"),
        AccountTier(size=150000, profit_target=9000,  max_drawdown=4500,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=40, flatten_time_ct="15:59", fee=535, fee_type="one_time"),
        AccountTier(size=250000, profit_target=15000, max_drawdown=5500,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=25, max_contracts_micro=250,
                    consistency_pct=40, flatten_time_ct="15:59", fee=875, fee_type="one_time"),
    ],
)

FUNDEDNEXT = PropFirm(
    name="FundedNext Futures",
    slug="fundednext",
    payout_split="95/5",
    payout_notes="Best payout split in the industry. Soft consistency: breaching raises target, doesn't fail.",
    tiers=[
        AccountTier(size=25000,  profit_target=1500, max_drawdown=1500, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=3, max_contracts_micro=30,
                    consistency_pct=40, consistency_soft=True,
                    flatten_time_ct="15:10", fee=160, fee_type="one_time"),
        AccountTier(size=50000,  profit_target=2500, max_drawdown=2000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=5, max_contracts_micro=50,
                    consistency_pct=40, consistency_soft=True,
                    flatten_time_ct="15:10", fee=260, fee_type="one_time"),
        AccountTier(size=100000, profit_target=5000, max_drawdown=3000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=40, consistency_soft=True,
                    flatten_time_ct="15:10", fee=400, fee_type="one_time"),
        AccountTier(size=150000, profit_target=8000, max_drawdown=4000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=40, consistency_soft=True,
                    flatten_time_ct="15:10", fee=550, fee_type="one_time"),
        AccountTier(size=200000, profit_target=10000, max_drawdown=5000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=20, max_contracts_micro=200,
                    consistency_pct=40, consistency_soft=True,
                    flatten_time_ct="15:10", fee=700, fee_type="one_time"),
    ],
)

MFFU = PropFirm(
    name="MyFundedFutures",
    slug="mffu",
    payout_split="90/10",
    payout_notes="Daily payouts. No consistency once funded. News banned on funded (Tier 1, +/-2 min).",
    tiers=[
        AccountTier(size=25000,  profit_target=1500, max_drawdown=1500, drawdown_type=DRAWDOWN_INTRADAY_TRAILING,
                    max_contracts_mini=2, max_contracts_micro=20,
                    consistency_pct=50, min_trading_days=1,
                    news_banned=True, fee=150, fee_type="one_time"),
        AccountTier(size=50000,  profit_target=3000, max_drawdown=2000, drawdown_type=DRAWDOWN_INTRADAY_TRAILING,
                    max_contracts_mini=5, max_contracts_micro=50,
                    consistency_pct=50, min_trading_days=1,
                    news_banned=True, fee=200, fee_type="one_time"),
        AccountTier(size=100000, profit_target=6000, max_drawdown=3500, drawdown_type=DRAWDOWN_INTRADAY_TRAILING,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=50, min_trading_days=1,
                    news_banned=True, fee=350, fee_type="one_time"),
        AccountTier(size=150000, profit_target=9000, max_drawdown=5000, drawdown_type=DRAWDOWN_INTRADAY_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=50, min_trading_days=1,
                    news_banned=True, fee=500, fee_type="one_time"),
    ],
)

TRADEIFY = PropFirm(
    name="Tradeify",
    slug="tradeify",
    payout_split="90/10",
    payout_notes="Daily payouts. Growth plan: no consistency. Must prove sole ownership of algo.",
    tiers=[
        # Growth plan (most popular for algos -- no consistency rule)
        AccountTier(size=25000,  profit_target=1500, max_drawdown=1000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    daily_loss_limit=625,
                    max_contracts_mini=1, max_contracts_micro=10,
                    consistency_pct=0, min_trading_days=1,
                    flatten_time_et="16:45", fee=99, fee_type="one_time"),
        AccountTier(size=50000,  profit_target=3000, max_drawdown=2000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    daily_loss_limit=1250,
                    max_contracts_mini=4, max_contracts_micro=40,
                    consistency_pct=0, min_trading_days=1,
                    flatten_time_et="16:45", fee=145, fee_type="one_time"),
        AccountTier(size=100000, profit_target=6000, max_drawdown=3500, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    daily_loss_limit=2500,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=0, min_trading_days=1,
                    flatten_time_et="16:45", fee=255, fee_type="one_time"),
        AccountTier(size=150000, profit_target=9000, max_drawdown=5000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    daily_loss_limit=3750,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=0, min_trading_days=1,
                    flatten_time_et="16:45", fee=369, fee_type="one_time"),
    ],
)

FTMO = PropFirm(
    name="FTMO Futures",
    slug="ftmo",
    payout_split="90/10",
    payout_notes="Scaling plan: 10% growth over 4 months + 2 payouts = double contracts, up to $2M.",
    tiers=[
        # Growth plans (tighter drawdown, cheaper)
        AccountTier(size=50000,  profit_target=3000, max_drawdown=2000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=5, max_contracts_micro=50,
                    consistency_pct=40, flatten_time_et="16:10",
                    fee=119, fee_type="monthly"),
        AccountTier(size=100000, profit_target=6000, max_drawdown=3000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=40, flatten_time_et="16:10",
                    fee=179, fee_type="monthly"),
        AccountTier(size=150000, profit_target=9000, max_drawdown=4500, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=40, flatten_time_et="16:10",
                    fee=229, fee_type="monthly"),
        # Pro plans (wider drawdown, more expensive)
        AccountTier(size=50050,  profit_target=3000, max_drawdown=3000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=5, max_contracts_micro=50,
                    consistency_pct=50, flatten_time_et="16:10",
                    fee=139, fee_type="monthly"),  # size=50050 to distinguish from Growth
        AccountTier(size=100100, profit_target=6000, max_drawdown=4500, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=50, flatten_time_et="16:10",
                    fee=209, fee_type="monthly"),
        AccountTier(size=150150, profit_target=9000, max_drawdown=6000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=50, flatten_time_et="16:10",
                    fee=269, fee_type="monthly"),
    ],
)

TOPSTEP = PropFirm(
    name="Topstep",
    slug="topstep",
    payout_split="90/10",
    payout_notes="First $10K at 100%. Algo only in eval/Express Funded, NOT Live Funded. VPS banned.",
    tiers=[
        AccountTier(size=50000,  profit_target=3000, max_drawdown=2000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=5, max_contracts_micro=50,
                    consistency_pct=55, flatten_time_ct="15:10",
                    fee=49, fee_type="monthly"),
        AccountTier(size=100000, profit_target=6000, max_drawdown=3000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=55, flatten_time_ct="15:10",
                    fee=99, fee_type="monthly"),
        AccountTier(size=150000, profit_target=9000, max_drawdown=4500, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=55, flatten_time_ct="15:10",
                    fee=199, fee_type="monthly"),
    ],
)

TRADEDAY = PropFirm(
    name="TradeDay",
    slug="tradeday",
    payout_split="80/50 (Quick Pay) or 90/10 (Fast Pass)",
    payout_notes="Self-built algos only, no third-party bots. 200 trades/day limit.",
    tiers=[
        # Quick Pay (most common -- no consistency once funded)
        AccountTier(size=10000,  profit_target=600,  max_drawdown=500,  drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=1, max_contracts_micro=10,
                    consistency_pct=30, fee=65, fee_type="one_time"),
        AccountTier(size=25000,  profit_target=1500, max_drawdown=1000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=3, max_contracts_micro=30,
                    consistency_pct=30, fee=99, fee_type="one_time"),
        AccountTier(size=50000,  profit_target=3000, max_drawdown=2000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=5, max_contracts_micro=50,
                    consistency_pct=30, fee=124, fee_type="one_time"),
        AccountTier(size=100000, profit_target=6000, max_drawdown=3000, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=10, max_contracts_micro=100,
                    consistency_pct=30, fee=248, fee_type="one_time"),
        AccountTier(size=150000, profit_target=9000, max_drawdown=4500, drawdown_type=DRAWDOWN_EOD_TRAILING,
                    max_contracts_mini=15, max_contracts_micro=150,
                    consistency_pct=30, fee=398, fee_type="one_time"),
    ],
)

# ---------------------------------------------------------------------------
# Registry
# ---------------------------------------------------------------------------
ALL_FIRMS: dict[str, PropFirm] = {
    f.slug: f
    for f in [BULENOX, FUNDEDNEXT, MFFU, TRADEIFY, FTMO, TOPSTEP, TRADEDAY]
}


def get_firm(slug: str) -> PropFirm:
    slug = slug.lower().strip()
    if slug not in ALL_FIRMS:
        raise ValueError(f"Unknown firm '{slug}'. Available: {', '.join(ALL_FIRMS)}")
    return ALL_FIRMS[slug]


# ---------------------------------------------------------------------------
# Simulation engine
# ---------------------------------------------------------------------------
@dataclass
class DayResult:
    """P&L tracking for a single trading day."""
    date: str
    starting_equity: float
    ending_equity: float
    day_pnl: float
    cumulative_pnl: float
    high_water_mark: float
    trailing_floor: float
    drawdown_from_hwm: float
    passed: bool = False         # True once profit target is hit
    failed: bool = False         # True if any rule is breached
    fail_reason: str = ""


@dataclass
class SimResult:
    """Full evaluation simulation result."""
    firm: str
    firm_name: str
    account_size: int
    profit_target: float
    max_drawdown: float
    drawdown_type: str
    daily_loss_limit: float
    consistency_pct: float
    consistency_soft: bool
    fee: float
    fee_type: str

    # Outcomes
    passed: bool = False
    failed: bool = False
    fail_reason: str = ""
    days_to_pass: int = 0
    days_traded: int = 0
    total_pnl: float = 0
    best_day_pnl: float = 0
    worst_day_pnl: float = 0
    max_drawdown_hit: float = 0
    consistency_violated: bool = False
    consistency_adjusted_target: float = 0  # for soft consistency
    margin_to_pass: float = 0    # how close to target (negative = passed beyond it)
    margin_to_fail: float = 0    # how close to drawdown breach (positive = safe)
    daily_log: list[DayResult] = field(default_factory=list)


def simulate_evaluation(
    equity_curve: list[dict],
    tier: AccountTier,
    firm: PropFirm,
    capital: float | None = None,
) -> SimResult:
    """Run a backtest's equity curve through a prop firm evaluation.

    The equity curve from the backtest is RESCALED to the firm's account size.
    Each bar's equity is converted to a P&L relative to the starting capital,
    then applied to the firm's account size.

    Parameters
    ----------
    equity_curve : list of {"date": str, "equity": float}
        From the backtest results JSON.
    tier : AccountTier
        The firm's account tier to simulate against.
    firm : PropFirm
        The firm definition (for metadata).
    capital : float, optional
        The backtest's starting capital (read from the results JSON).
        If None, uses the first equity curve value.
    """
    if not equity_curve:
        raise ValueError("Empty equity curve")

    # Parse equity curve into daily aggregates
    df = pd.DataFrame(equity_curve)
    df["date"] = pd.to_datetime(df["date"])
    df["day"] = df["date"].dt.normalize()

    # Starting capital from the backtest
    bt_capital = capital or df["equity"].iloc[0]

    # Rescale factor: convert backtest equity to firm account returns
    scale = tier.size / bt_capital

    # Aggregate to daily: use last equity value of each day
    daily = df.groupby("day").agg(
        open_equity=("equity", "first"),
        close_equity=("equity", "last"),
        high_equity=("equity", "max"),
        low_equity=("equity", "min"),
    ).reset_index()

    # Rescaled values
    daily["open_eq"] = daily["open_equity"] * scale
    daily["close_eq"] = daily["close_equity"] * scale
    daily["high_eq"] = daily["high_equity"] * scale
    daily["low_eq"] = daily["low_equity"] * scale
    daily["day_pnl"] = daily["close_eq"] - daily["open_eq"]

    # Initialize simulation state
    account = tier.size  # starting balance
    high_water_mark = tier.size
    trailing_floor = tier.size - tier.max_drawdown
    cumulative_pnl = 0.0
    best_day = 0.0
    worst_day = 0.0
    max_dd_hit = 0.0
    day_results: list[DayResult] = []
    passed = False
    failed = False
    fail_reason = ""
    days_to_pass = 0
    consistency_violated = False

    for i, row in daily.iterrows():
        if passed or failed:
            break

        # Day's P&L (rescaled)
        day_pnl = float(row["day_pnl"])
        intraday_low = float(row["low_eq"])
        intraday_high = float(row["high_eq"])

        # Track cumulative
        prev_account = account
        account += day_pnl
        cumulative_pnl += day_pnl

        # Update best/worst day
        if day_pnl > best_day:
            best_day = day_pnl
        if day_pnl < worst_day:
            worst_day = day_pnl

        # --- RULE 1: Daily loss limit ---
        if tier.daily_loss_limit > 0 and day_pnl < -tier.daily_loss_limit:
            failed = True
            fail_reason = f"Daily loss ${day_pnl:,.0f} exceeded limit ${-tier.daily_loss_limit:,.0f}"

        # --- RULE 2: Drawdown check ---
        if tier.drawdown_type == DRAWDOWN_EOD_TRAILING:
            # Floor moves up based on end-of-day balance
            if account > high_water_mark:
                high_water_mark = account
                trailing_floor = high_water_mark - tier.max_drawdown
        elif tier.drawdown_type == DRAWDOWN_INTRADAY_TRAILING:
            # Floor moves up on intraday peak
            intraday_peak = prev_account + (intraday_high - float(row["open_eq"]))
            if intraday_peak > high_water_mark:
                high_water_mark = intraday_peak
                trailing_floor = high_water_mark - tier.max_drawdown
        elif tier.drawdown_type == DRAWDOWN_STATIC:
            trailing_floor = tier.size - tier.max_drawdown

        dd_from_hwm = high_water_mark - account
        if dd_from_hwm > max_dd_hit:
            max_dd_hit = dd_from_hwm

        if account <= trailing_floor:
            failed = True
            fail_reason = (f"Trailing drawdown breached: account ${account:,.0f} "
                          f"<= floor ${trailing_floor:,.0f} "
                          f"(HWM ${high_water_mark:,.0f} - ${tier.max_drawdown:,.0f})")

        # For intraday trailing, also check if the intraday low breached
        if tier.drawdown_type == DRAWDOWN_INTRADAY_TRAILING:
            intraday_account = prev_account + (intraday_low - float(row["open_eq"]))
            if intraday_account <= trailing_floor:
                failed = True
                fail_reason = (f"Intraday drawdown breached: intraday low ${intraday_account:,.0f} "
                              f"<= floor ${trailing_floor:,.0f}")

        # --- RULE 3: Profit target check ---
        effective_target = tier.profit_target
        if not failed and cumulative_pnl >= effective_target:
            # Check consistency BEFORE declaring pass
            if tier.consistency_pct > 0 and cumulative_pnl > 0:
                if best_day > (tier.consistency_pct / 100.0) * cumulative_pnl:
                    consistency_violated = True
                    if tier.consistency_soft:
                        # Raise the target: best_day / consistency_pct
                        effective_target = best_day / (tier.consistency_pct / 100.0)
                        if cumulative_pnl < effective_target:
                            # Haven't hit the adjusted target yet -- keep going
                            pass
                        else:
                            passed = True
                            days_to_pass = len(day_results) + 1
                    else:
                        # Hard consistency -- still passes but flagged
                        # (most firms just block payout, not fail the eval)
                        passed = True
                        days_to_pass = len(day_results) + 1
                else:
                    passed = True
                    days_to_pass = len(day_results) + 1
            else:
                passed = True
                days_to_pass = len(day_results) + 1

        day_results.append(DayResult(
            date=str(row["day"].date()),
            starting_equity=round(prev_account, 2),
            ending_equity=round(account, 2),
            day_pnl=round(day_pnl, 2),
            cumulative_pnl=round(cumulative_pnl, 2),
            high_water_mark=round(high_water_mark, 2),
            trailing_floor=round(trailing_floor, 2),
            drawdown_from_hwm=round(dd_from_hwm, 2),
            passed=passed,
            failed=failed,
            fail_reason=fail_reason,
        ))

    # Check minimum trading days
    if passed and tier.min_trading_days > 0 and len(day_results) < tier.min_trading_days:
        # Still technically passed the target but needs more days
        pass  # We report days_to_pass; the user can see if min_days is met

    # If we ran out of days without passing or failing
    if not passed and not failed:
        fail_reason = f"Ran out of data: {cumulative_pnl:+,.0f} of {tier.profit_target:+,.0f} target"

    return SimResult(
        firm=firm.slug,
        firm_name=firm.name,
        account_size=tier.size,
        profit_target=tier.profit_target,
        max_drawdown=tier.max_drawdown,
        drawdown_type=tier.drawdown_type,
        daily_loss_limit=tier.daily_loss_limit,
        consistency_pct=tier.consistency_pct,
        consistency_soft=tier.consistency_soft,
        fee=tier.fee,
        fee_type=tier.fee_type,
        passed=passed,
        failed=failed,
        fail_reason=fail_reason,
        days_to_pass=days_to_pass,
        days_traded=len(day_results),
        total_pnl=round(cumulative_pnl, 2),
        best_day_pnl=round(best_day, 2),
        worst_day_pnl=round(worst_day, 2),
        max_drawdown_hit=round(max_dd_hit, 2),
        consistency_violated=consistency_violated,
        consistency_adjusted_target=round(
            best_day / (tier.consistency_pct / 100.0) if tier.consistency_soft and consistency_violated else tier.profit_target, 2
        ),
        margin_to_pass=round(tier.profit_target - cumulative_pnl, 2),
        margin_to_fail=round(tier.max_drawdown - max_dd_hit, 2),
        daily_log=day_results,
    )


# ---------------------------------------------------------------------------
# Multi-firm evaluation
# ---------------------------------------------------------------------------

def evaluate_all_firms(
    equity_curve: list[dict],
    capital: float,
    target_size: int | None = None,
) -> list[SimResult]:
    """Run one backtest result against every algo-friendly firm."""
    results = []
    for slug, firm in ALL_FIRMS.items():
        for tier in firm.tiers:
            if target_size and tier.size != target_size:
                continue
            try:
                r = simulate_evaluation(equity_curve, tier, firm, capital)
                results.append(r)
            except Exception as e:
                print(f"  [skip] {firm.name} ${tier.size:,}: {e}", file=sys.stderr)
    return results


def scan_all(
    equity_curve: list[dict],
    capital: float,
) -> list[SimResult]:
    """Try every firm x every size, return all results."""
    return evaluate_all_firms(equity_curve, capital, target_size=None)


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

def format_result(r: SimResult, verbose: bool = False) -> str:
    """Format a single simulation result as a readable string."""
    lines = []
    status = "PASS" if r.passed else ("FAIL" if r.failed else "INCOMPLETE")
    icon = "[PASS]" if r.passed else ("[FAIL]" if r.failed else "[...]")

    lines.append(f"\n{'='*70}")
    lines.append(f"{icon}  {r.firm_name} -- ${r.account_size:,} Account  [{status}]")
    lines.append(f"{'='*70}")

    lines.append(f"  Profit target     : ${r.profit_target:,.0f}")
    lines.append(f"  Max drawdown      : ${r.max_drawdown:,.0f} ({r.drawdown_type})")
    if r.daily_loss_limit:
        lines.append(f"  Daily loss limit  : ${r.daily_loss_limit:,.0f}")
    if r.consistency_pct:
        soft = " (soft -- raises target)" if r.consistency_soft else ""
        lines.append(f"  Consistency rule  : {r.consistency_pct:.0f}%{soft}")
    lines.append(f"  Eval fee          : ${r.fee:,.0f} ({r.fee_type})")
    lines.append(f"  {'-'*50}")

    if r.passed:
        lines.append(f"  >>> PASSED in {r.days_to_pass} trading days")
        lines.append(f"  Total P&L         : ${r.total_pnl:+,.2f}")
        lines.append(f"  Best day          : ${r.best_day_pnl:+,.2f}")
        lines.append(f"  Worst day         : ${r.worst_day_pnl:+,.2f}")
        lines.append(f"  Max DD hit        : ${r.max_drawdown_hit:,.2f} of ${r.max_drawdown:,.0f} allowed")
        lines.append(f"  Safety margin     : ${r.margin_to_fail:,.2f} from failure")
        if r.consistency_violated:
            if r.consistency_soft:
                lines.append(f"  WARNING: Consistency: best day was >{r.consistency_pct:.0f}% -- target raised to ${r.consistency_adjusted_target:,.0f}")
            else:
                lines.append(f"  WARNING: Consistency: best day was >{r.consistency_pct:.0f}% of profit -- may block payout")
    elif r.failed:
        lines.append(f"  >>> FAILED on day {r.days_traded}")
        lines.append(f"  Reason            : {r.fail_reason}")
        lines.append(f"  Total P&L at fail : ${r.total_pnl:+,.2f}")
        lines.append(f"  Max DD hit        : ${r.max_drawdown_hit:,.2f} of ${r.max_drawdown:,.0f} allowed")
    else:
        lines.append(f"  ... INCOMPLETE -- ran {r.days_traded} days")
        lines.append(f"  Total P&L         : ${r.total_pnl:+,.2f} of ${r.profit_target:,.0f} target ({r.total_pnl/r.profit_target*100:.0f}%)")
        lines.append(f"  Remaining         : ${r.margin_to_pass:,.2f} to pass")
        lines.append(f"  Max DD hit        : ${r.max_drawdown_hit:,.2f} of ${r.max_drawdown:,.0f} allowed")

    if verbose and r.daily_log:
        lines.append(f"\n  {'Day':<12} {'P&L':>10} {'Cumul':>10} {'Account':>12} {'HWM':>12} {'Floor':>12} {'DD':>8} {'Status'}")
        lines.append(f"  {'-'*86}")
        for d in r.daily_log:
            status_str = "PASS" if d.passed else ("FAIL" if d.failed else "")
            lines.append(
                f"  {d.date:<12} {d.day_pnl:>+10,.2f} {d.cumulative_pnl:>+10,.2f} "
                f"${d.ending_equity:>11,.2f} ${d.high_water_mark:>11,.2f} "
                f"${d.trailing_floor:>11,.2f} {d.drawdown_from_hwm:>7,.0f}  {status_str}"
            )

    return "\n".join(lines)


def format_scan_summary(results: list[SimResult]) -> str:
    """Format a compact multi-firm comparison table."""
    lines = []
    lines.append(f"\n{'='*95}")
    lines.append(f"  PROP FIRM EVALUATION SCAN -- {len(results)} configurations tested")
    lines.append(f"{'='*95}")
    lines.append(f"  {'Firm':<20} {'Size':>8} {'Target':>8} {'MaxDD':>8} {'P&L':>10} {'Days':>5} {'Status':>10} {'Margin':>10}")
    lines.append(f"  {'-'*89}")

    # Sort: passed first (by days), then incomplete (by progress), then failed
    def sort_key(r):
        if r.passed:
            return (0, r.days_to_pass)
        if not r.failed:
            return (1, -r.total_pnl)
        return (2, r.days_traded)

    for r in sorted(results, key=sort_key):
        status = "PASS" if r.passed else ("FAIL" if r.failed else "...")
        margin = f"${r.margin_to_fail:,.0f} safe" if r.passed else (
            f"${r.margin_to_pass:,.0f} left" if not r.failed else "breached"
        )
        days = str(r.days_to_pass) if r.passed else str(r.days_traded)
        lines.append(
            f"  {r.firm_name:<20} ${r.account_size:>7,} ${r.profit_target:>7,} "
            f"${r.max_drawdown:>7,} ${r.total_pnl:>+9,.0f} {days:>5} {status:>10}  {margin}"
        )

    passed = [r for r in results if r.passed]
    failed = [r for r in results if r.failed]
    incomplete = [r for r in results if not r.passed and not r.failed]
    lines.append(f"\n  Summary: {len(passed)} passed, {len(failed)} failed, {len(incomplete)} incomplete")

    if passed:
        fastest = min(passed, key=lambda r: r.days_to_pass)
        best_split = max(passed, key=lambda r: float(
            ALL_FIRMS[r.firm].payout_split.split("/")[0].replace("%", "").split(" ")[-1]
            if "/" in ALL_FIRMS[r.firm].payout_split else "0"
        ))
        lines.append(f"  Fastest pass      : {fastest.firm_name} ${fastest.account_size:,} in {fastest.days_to_pass} days")
        lines.append(f"  Best payout       : {best_split.firm_name} ({ALL_FIRMS[best_split.firm].payout_split})")

    return "\n".join(lines)


def save_results(results: list[SimResult], out_path: Path) -> None:
    """Save simulation results to JSON."""
    payload = []
    for r in results:
        d = asdict(r)
        # Don't include the full daily log in the saved file by default
        d["daily_log"] = [asdict(day) for day in r.daily_log[:5]]  # first 5 days as preview
        d["daily_log_truncated"] = len(r.daily_log) > 5
        d["daily_log_full_length"] = len(r.daily_log)
        payload.append(d)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def list_firms():
    """Print all firms and their account sizes."""
    print("\n  ALGO-FRIENDLY PROP FIRMS")
    print("  " + "=" * 70)
    for slug, firm in ALL_FIRMS.items():
        sizes = ", ".join(f"${s:,}" for s in firm.tier_sizes())
        print(f"\n  {firm.name} (--firm {slug})")
        print(f"    Algo allowed  : {'Yes' if firm.algo_allowed else 'No'}")
        print(f"    Payout        : {firm.payout_split}")
        print(f"    Account sizes : {sizes}")
        for t in firm.tiers:
            dd_type = {"eod_trailing": "EOD trail", "intra_trailing": "Intra trail", "static": "Static"}[t.drawdown_type]
            cons = f"{t.consistency_pct:.0f}%" + (" soft" if t.consistency_soft else "") if t.consistency_pct else "none"
            daily = f" DLL=${t.daily_loss_limit:,.0f}" if t.daily_loss_limit else ""
            fee = f"${t.fee:,.0f}/{t.fee_type.replace('one_time','once').replace('monthly','mo')}"
            print(f"      ${t.size:>7,}  target=${t.profit_target:>6,}  dd=${t.max_drawdown:>5,} ({dd_type})"
                  f"  contracts={t.max_contracts_mini}m/{t.max_contracts_micro}mic  cons={cons}{daily}  fee={fee}")


def main():
    parser = argparse.ArgumentParser(
        description="Prop Firm Evaluation Simulator -- test your strategies against real prop firm rules",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/prop_firms.py --list
  python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm bulenox --size 50000
  python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm all --size 50000
  python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --scan
  python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --scan --verbose
        """,
    )
    parser.add_argument("--results", type=str, help="Path to backtest results JSON")
    parser.add_argument("--firm", type=str, default="all",
                       help="Firm slug (bulenox, fundednext, mffu, tradeify, ftmo, topstep, tradeday) or 'all'")
    parser.add_argument("--size", type=int, default=0,
                       help="Account size to simulate (e.g. 50000). 0 = use each firm's closest match.")
    parser.add_argument("--scan", action="store_true",
                       help="Try every firm x every account size")
    parser.add_argument("--list", action="store_true", help="List all firms and account tiers")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show day-by-day log")
    parser.add_argument("--out", type=str, help="Save results to this JSON file")
    args = parser.parse_args()

    if args.list:
        list_firms()
        return

    if not args.results:
        parser.error("--results is required (unless using --list)")

    # Load backtest results
    results_path = Path(args.results)
    if not results_path.exists():
        print(f"Error: {results_path} not found", file=sys.stderr)
        sys.exit(1)

    with open(results_path, encoding="utf-8") as f:
        data = json.load(f)

    equity_curve = data["equity_curve"]
    capital = data.get("stats", {}).get("starting_capital", equity_curve[0]["equity"])

    print(f"\n  Source: {results_path.name}")
    print(f"  Strategy: {data.get('strategy', '?')} on {data.get('ticker', '?')} ({data.get('bar', '?')})")
    print(f"  Backtest capital: ${capital:,.0f}  |  Bars: {data.get('bars', '?')}")
    print(f"  Date range: {data.get('date_range', ['?','?'])[0][:10]} -> {data.get('date_range', ['?','?'])[1][:10]}")

    if args.scan:
        results = scan_all(equity_curve, capital)
        print(format_scan_summary(results))
        for r in results:
            if args.verbose:
                print(format_result(r, verbose=True))
    elif args.firm.lower() == "all":
        results = evaluate_all_firms(equity_curve, capital, args.size or None)
        print(format_scan_summary(results))
        if args.verbose:
            for r in results:
                print(format_result(r, verbose=True))
    else:
        firm = get_firm(args.firm)
        tier = None
        if args.size:
            tier = firm.tier(args.size)
        else:
            # Default to $50K
            tier = firm.tier(50000) or firm.tiers[0]

        if not tier:
            print(f"Error: no matching tier for ${args.size:,} at {firm.name}", file=sys.stderr)
            sys.exit(1)

        r = simulate_evaluation(equity_curve, tier, firm, capital)
        results = [r]
        print(format_result(r, verbose=args.verbose))

    # Save if requested
    if args.out:
        out_path = Path(args.out)
        save_results(results, out_path)
        print(f"\n  Results saved to {out_path}")


if __name__ == "__main__":
    main()
