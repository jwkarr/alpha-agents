"""Signal engine — runs all strategies on live/delayed data and generates trade signals.

This is the brain. It:
1. Fetches the latest 5-min bars for each instrument (from Yahoo Finance or the bridge)
2. Runs each assigned strategy to get the current position intent
3. Compares intent vs actual position
4. Generates orders when the position needs to change
5. Applies the supervisor grade filter
6. Respects risk limits
"""
from __future__ import annotations

import sys
import json
from datetime import datetime, time as dtime
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np

# Add scripts to path for strategy imports
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import backtest as bt
from supervisor import grade_setup

from config import STRATEGIES, INSTRUMENTS, RISK, StrategyConfig, Instrument
from bridge import NTBridge, SimBridge, Order


class SignalEngine:
    """Runs strategies and generates trading signals."""

    def __init__(self, bridge: NTBridge, paper: bool = True):
        self.bridge = bridge
        self.paper = paper
        self._signals_today: list[dict] = []
        self._trades_today: int = 0
        self._daily_pnl: float = 0.0

    def run_cycle(self, bar_data: dict[str, pd.DataFrame]) -> list[dict]:
        """Run one signal cycle across all strategies.

        Args:
            bar_data: dict mapping instrument root ("NQ", "GC", "RTY") to
                      DataFrame of recent 5-min bars (at least 200 bars for indicators)

        Returns:
            List of signal dicts with actions taken
        """
        signals = []
        now = datetime.now()

        for strat_config in STRATEGIES:
            if not strat_config.enabled:
                continue

            inst_root = strat_config.instrument
            inst = INSTRUMENTS.get(inst_root)
            if not inst or inst_root not in bar_data:
                continue

            df = bar_data[inst_root]
            if len(df) < 50:
                continue

            # Check time-of-day constraints
            if self._should_flatten(inst, now):
                self._flatten_instrument(inst, strat_config.name)
                continue

            # Run the strategy
            try:
                signal = self._run_strategy(strat_config, df, inst)
                signals.append(signal)
            except Exception as e:
                signals.append({
                    "strategy": strat_config.name,
                    "instrument": inst_root,
                    "error": str(e),
                    "timestamp": now.isoformat(),
                })

        self._signals_today.extend(signals)
        return signals

    def _run_strategy(self, config: StrategyConfig, df: pd.DataFrame,
                      inst: Instrument) -> dict:
        """Run one strategy and generate order if position change needed."""
        spec = bt.STRATEGIES[config.name]
        params = {**spec.defaults, **config.params}

        # Get strategy's position intent on the latest bar
        raw = spec.fn(df, **params)
        if isinstance(raw, tuple):
            position = raw[0]
        else:
            position = raw
        if position.dtype == bool:
            position = position.astype(int)

        # Current intent: last bar's position
        intent = int(position.iloc[-1])

        # Apply supervisor grading
        grade = 0
        if config.supervisor_grade > 0 and intent != 0:
            entry_idx = len(df) - 1
            direction = 1 if intent > 0 else -1
            grading = grade_setup(df, entry_idx, direction)
            grade = grading.get("grade", 0)

            if grade < config.supervisor_grade:
                intent = 0  # supervisor blocked the trade

        # Get current actual position
        current_pos = self.bridge.get_position(inst.symbol)
        current_qty = current_pos.quantity if current_pos else 0

        # Determine action needed
        action = None
        if intent > 0 and current_qty <= 0:
            # Want long, currently flat or short
            if self._check_risk_limits(config):
                action = "BUY"
                qty = config.max_contracts + abs(current_qty)  # close short + go long
        elif intent < 0 and current_qty >= 0:
            # Want short, currently flat or long
            if self._check_risk_limits(config):
                action = "SELL"
                qty = config.max_contracts + abs(current_qty)
        elif intent == 0 and current_qty != 0:
            # Want flat, currently in a position
            action = "FLATTEN"
            qty = 0

        # Execute
        order_id = None
        if action:
            if action == "FLATTEN":
                order_id = self.bridge.flatten(inst.symbol)
            elif action == "BUY":
                order_id = self.bridge.buy(inst.symbol, qty, strategy=config.name)
            elif action == "SELL":
                order_id = self.bridge.sell(inst.symbol, qty, strategy=config.name)
            self._trades_today += 1

        return {
            "strategy": config.name,
            "instrument": inst.root,
            "intent": intent,
            "current_position": current_qty,
            "action": action,
            "order_id": order_id,
            "supervisor_grade": round(grade, 1) if grade else None,
            "supervisor_blocked": grade > 0 and grade < config.supervisor_grade,
            "timestamp": datetime.now().isoformat(),
        }

    def _should_flatten(self, inst: Instrument, now: datetime) -> bool:
        """Check if we should flatten for EOD."""
        flatten_time = datetime.strptime(inst.flatten_by, "%H:%M").time()
        return now.time() >= flatten_time

    def _flatten_instrument(self, inst: Instrument, strategy: str):
        """Flatten positions on an instrument."""
        pos = self.bridge.get_position(inst.symbol)
        if pos and pos.quantity != 0:
            self.bridge.flatten(inst.symbol)

    def _check_risk_limits(self, config: StrategyConfig) -> bool:
        """Check if a new trade would violate risk limits."""
        if self._trades_today >= RISK.max_trades_per_day:
            return False
        # Could add more checks: daily loss, max positions, etc.
        return True

    def get_daily_summary(self) -> dict:
        """Return summary of today's signals and trades."""
        actions = [s for s in self._signals_today if s.get("action")]
        blocked = [s for s in self._signals_today if s.get("supervisor_blocked")]

        return {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "total_signals": len(self._signals_today),
            "trades_executed": len(actions),
            "supervisor_blocked": len(blocked),
            "trades_today": self._trades_today,
            "signals": self._signals_today,
        }

    def reset_daily(self):
        """Reset daily counters (call at session start)."""
        self._signals_today = []
        self._trades_today = 0
        self._daily_pnl = 0.0
