#!/usr/bin/env python3
"""Paper trading runner — the main loop that runs every 5 minutes.

Usage:
    # Paper trading mode (simulated fills, no NT8 needed):
    python live/runner.py --paper

    # Live mode (requires NT8 running with bridge):
    python live/runner.py --live

    # Single run (check signals once and exit):
    python live/runner.py --paper --once

    # Specific strategies only:
    python live/runner.py --paper --strategies opening_drive,pivot_bounce
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from config import STRATEGIES, INSTRUMENTS
from bridge import NTBridge, SimBridge
from signal_engine import SignalEngine


def fetch_bars(instrument_root: str, bars: int = 500) -> pd.DataFrame:
    """Fetch recent 5-min bars for an instrument.

    For paper trading: reads from the parquet data files.
    For live: would fetch from NT8 bridge or data API.
    """
    data_path = Path(__file__).parent.parent / f"data/intraday/{instrument_root}_5m.parquet"
    if not data_path.exists():
        return pd.DataFrame()

    df = pd.read_parquet(data_path)
    df["Date"] = pd.to_datetime(df["Date"])

    # Return the last N bars (simulates "current" data)
    return df.tail(bars).reset_index(drop=True)


def fetch_live_bars(instrument_root: str, bridge_dir: Path, bars: int = 500) -> pd.DataFrame:
    """Fetch bars from NT8 bridge directory (for live trading).

    NT8 writes bar data to bridge_io/bars/<INSTRUMENT>.json
    """
    bar_file = bridge_dir / "bars" / f"{instrument_root}.json"
    if not bar_file.exists():
        # Fall back to parquet
        return fetch_bars(instrument_root, bars)

    try:
        data = json.load(open(bar_file))
        df = pd.DataFrame(data)
        df["Date"] = pd.to_datetime(df["Date"])
        return df.tail(bars).reset_index(drop=True)
    except Exception:
        return fetch_bars(instrument_root, bars)


def run_once(engine: SignalEngine, live: bool = False) -> list[dict]:
    """Run one signal cycle."""
    # Determine which instruments we need data for
    needed_instruments = set()
    for strat in STRATEGIES:
        if strat.enabled:
            needed_instruments.add(strat.instrument)

    # Fetch bar data
    bar_data = {}
    for inst_root in needed_instruments:
        if live:
            df = fetch_live_bars(inst_root, engine.bridge.bridge_dir)
        else:
            df = fetch_bars(inst_root)

        if len(df) > 0:
            bar_data[inst_root] = df

    if not bar_data:
        print("No bar data available. Skipping cycle.")
        return []

    # Run the signal engine
    signals = engine.run_cycle(bar_data)

    # Print results
    now = datetime.now().strftime("%H:%M:%S")
    actions = [s for s in signals if s.get("action")]
    blocked = [s for s in signals if s.get("supervisor_blocked")]

    if actions:
        print(f"\n[{now}] === SIGNALS ===")
        for s in actions:
            grade_str = f" (grade {s['supervisor_grade']})" if s.get('supervisor_grade') else ""
            print(f"  {s['action']:<8} {s['instrument']:<4} [{s['strategy']}]{grade_str}")
    elif blocked:
        print(f"[{now}] {len(blocked)} signals blocked by supervisor")
    else:
        print(f"[{now}] No position changes")

    return signals


def run_loop(engine: SignalEngine, interval_seconds: int = 300, live: bool = False):
    """Main loop — runs every interval_seconds."""
    print(f"\n{'=' * 60}")
    print(f"  ALPHA AGENTS PAPER TRADING {'(LIVE)' if live else '(SIM)'}")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Interval: {interval_seconds}s")
    print(f"  Strategies: {sum(1 for s in STRATEGIES if s.enabled)}")
    print(f"  Instruments: {sorted(set(s.instrument for s in STRATEGIES if s.enabled))}")
    print(f"{'=' * 60}\n")

    cycle = 0
    while True:
        try:
            cycle += 1
            now = datetime.now()

            # Check if market hours (simple check)
            if now.hour < 9 or (now.hour == 9 and now.minute < 25):
                print(f"[{now.strftime('%H:%M')}] Pre-market. Waiting...")
                time.sleep(60)
                continue
            if now.hour >= 16 and now.minute > 5:
                # End of day — print summary and wait for next session
                summary = engine.get_daily_summary()
                print(f"\n{'=' * 60}")
                print(f"  END OF DAY SUMMARY — {summary['date']}")
                print(f"  Signals: {summary['total_signals']}")
                print(f"  Trades: {summary['trades_executed']}")
                print(f"  Supervisor blocked: {summary['supervisor_blocked']}")
                print(f"{'=' * 60}")

                # Save daily log
                log_dir = engine.bridge.bridge_dir / "logs"
                log_dir.mkdir(parents=True, exist_ok=True)
                log_file = log_dir / f"signals_{summary['date']}.json"
                with open(log_file, "w") as f:
                    json.dump(summary, f, indent=2, default=str)

                engine.reset_daily()
                # Sleep until next morning
                print("Sleeping until next session...")
                time.sleep(3600)
                continue

            # Run signal cycle
            signals = run_once(engine, live=live)

            # Sleep until next cycle
            time.sleep(interval_seconds)

        except KeyboardInterrupt:
            print("\nShutting down...")
            # Flatten everything on shutdown
            engine.bridge.flatten_all()
            summary = engine.get_daily_summary()
            print(f"Final: {summary['trades_executed']} trades, "
                  f"{summary['supervisor_blocked']} blocked")
            break
        except Exception as e:
            print(f"ERROR in cycle {cycle}: {e}")
            time.sleep(30)


def main():
    parser = argparse.ArgumentParser(description="Alpha Agents Paper Trading Runner")
    parser.add_argument("--paper", action="store_true", default=True,
                        help="Paper trading mode (simulated fills)")
    parser.add_argument("--live", action="store_true",
                        help="Live mode (requires NT8 bridge)")
    parser.add_argument("--once", action="store_true",
                        help="Run once and exit (no loop)")
    parser.add_argument("--interval", type=int, default=300,
                        help="Seconds between cycles (default 300 = 5 min)")
    parser.add_argument("--strategies", type=str, default=None,
                        help="Comma-separated strategy names to enable (default: all)")
    args = parser.parse_args()

    # Configure strategies
    if args.strategies:
        enabled = set(s.strip() for s in args.strategies.split(","))
        for strat in STRATEGIES:
            strat.enabled = strat.name in enabled

    # Create bridge
    if args.live:
        bridge = NTBridge()
        print("LIVE MODE — connecting to NinjaTrader bridge")
    else:
        bridge = SimBridge()
        print("PAPER MODE — simulated fills")

    engine = SignalEngine(bridge, paper=not args.live)

    if args.once:
        run_once(engine, live=args.live)
    else:
        run_loop(engine, interval_seconds=args.interval, live=args.live)


if __name__ == "__main__":
    main()
