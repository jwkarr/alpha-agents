#!/usr/bin/env python3
"""Conformance / truncation gate — prove a strategy does not read the future.

This is the backtest lab's truncation gate (honest-backtesting.md section 3,
tools/backtest/conformance.py). A decision at time T must not change when every
row after T is deleted. Run the detector on the full series, run it again on
the series cut at T, and require the decisions at or before T to be identical.

truncation_gate is that function, unchanged in contract. strategy_gate adapts
it to this kit: a strategy returns a position Series (and an optional stop or
target), not a list of decision dicts.

The gate proves the TIME axis only. A wrong assumption that lives inside one
bar (which extreme came first) agrees on both runs and stays invisible here.

    python scripts/conformance.py --self-test
    python scripts/conformance.py --data data/AAPL.parquet --strategy sma_crossover
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import pandas as pd

_OUTCOME = {"outcome", "r", "R", "exit", "reason", "pnl"}


def _dt(d):
    return d["t"]


def _rt(r):
    return r["t"] if isinstance(r, dict) and "t" in r else r


def truncation_gate(detect_fn, rows, cutoffs, key=None):
    """Return {n_cutoffs, n_mismatch, mismatches}. n_mismatch == 0 means causal.

    key(decision) is the identity that must match. The default drops outcome
    fields: the outcome may walk forward; only the decision must be causal.
    """
    if key is None:
        key = lambda d: tuple(sorted((k, v) for k, v in d.items() if k not in _OUTCOME))
    full = detect_fn(rows)
    mism = []
    for T in cutoffs:
        full_upto = sorted(key(d) for d in full if _dt(d) <= T)
        trunc = sorted(key(d) for d in detect_fn([r for r in rows if _rt(r) <= T]) if _dt(d) <= T)
        if full_upto != trunc:
            mism.append({"cutoff": T, "full": len(full_upto), "trunc": len(trunc)})
    return {"n_cutoffs": len(cutoffs), "n_mismatch": len(mism), "mismatches": mism}


def _frozen(value):
    """A value that compares equal to itself, including missing data."""
    if value is None:
        return None
    if hasattr(value, "item") and not isinstance(value, (str, bytes)):
        try:
            value = value.item()
        except (ValueError, AttributeError):
            pass
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
        return None
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, (int, float)):
        return round(float(value), 6)
    return value


def _cutoffs(n: int, fractions: tuple[float, ...]) -> list[int]:
    """Bar indexes that leave a past (warmup) and a future (something to delete)."""
    cuts = []
    for frac in fractions:
        t = int(n * frac) - 1
        if 20 <= t <= n - 6:
            cuts.append(t)
    return sorted(set(cuts))


def _decisions(signal_fn, params: dict, columns: list[str], subset: list[dict]):
    import backtest as bt

    built = pd.DataFrame([{c: row[c] for c in columns} for row in subset], columns=columns)
    signal, stop, target = bt.split_signal_stop(signal_fn(built, **params))
    if len(signal) != len(built):
        raise RuntimeError(f"signal length {len(signal)} != {len(built)} bars")
    pos = pd.to_numeric(signal, errors="coerce")
    stop_s = None if stop is None else pd.to_numeric(stop, errors="coerce")
    target_s = None if target is None else pd.to_numeric(target, errors="coerce")
    out = []
    for i, row in enumerate(subset):
        decision = {"t": int(row["t"]), "pos": _frozen(pos.iloc[i])}
        if stop_s is not None:
            decision["stop"] = _frozen(stop_s.iloc[i])
        if target_s is not None:
            decision["target"] = _frozen(target_s.iloc[i])
        out.append(decision)
    return out


def strategy_gate(signal_fn, df: pd.DataFrame, params: dict | None = None,
                  fractions: tuple[float, ...] = (0.5, 0.7, 0.9)) -> dict:
    """Run truncation_gate on a trading-floor strategy.

    signal_fn(df, **params) is the strategy. Cutoffs are 50/70/90 percent
    through the bars. ok is true only when every cutoff matches.
    """
    params = dict(params or {})
    columns = list(df.columns)
    rows = []
    for i, rec in enumerate(df.to_dict("records")):
        row = dict(rec)
        row["t"] = i
        rows.append(row)
    cuts = _cutoffs(len(df), fractions)
    if not cuts:
        return {
            "ok": False,
            "n_cutoffs": 0,
            "n_mismatch": None,
            "mismatches": [],
            "summary": "series too short to truncate — need a past and a future to delete",
        }

    def detect(subset):
        return _decisions(signal_fn, params, columns, subset)

    def decision_key(d):
        # None (a missing stop) and a float must not be compared during the sort.
        items = []
        for k in sorted(d):
            if k in _OUTCOME:
                continue
            v = d[k]
            if v is None:
                items.append((k, 0, 0.0))
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                items.append((k, 1, float(v)))
            else:
                items.append((k, 2, str(v)))
        return tuple(items)

    try:
        report = truncation_gate(detect, rows, cuts, key=decision_key)
    except (RuntimeError, TypeError, ValueError, KeyError) as exc:
        return {
            "ok": False,
            "n_cutoffs": len(cuts),
            "n_mismatch": None,
            "mismatches": [],
            "summary": f"gate could not run: {exc}",
        }
    ok = report["n_mismatch"] == 0
    if ok:
        summary = (
            f"PASS — {report['n_cutoffs']} cutoffs, decisions at or before each cut "
            "were identical. Proves the time axis only; same-bar fill assumptions are not checked."
        )
    else:
        summary = (
            f"FAIL — {report['n_mismatch']} of {report['n_cutoffs']} cutoffs changed a past "
            "decision. This strategy reads data from after the decision."
        )
    report["ok"] = ok
    report["summary"] = summary
    return report


def _self_test() -> int:
    """The lab's planted-leak fixture, plus the same idea on a position series."""
    rows = [{"t": i, "x": v} for i, v in enumerate([1, 5, 2, 9, 3, 8, 4, 7, 6, 10, 2, 1])]
    long = [{"t": i, "x": float(i)} for i in range(80)]

    def causal(rs):
        out, total, n = [], 0.0, 0
        for r in rs:
            total += r["x"]
            n += 1
            if r["x"] > total / n:
                out.append({"t": r["t"], "sig": 1})
        return out

    def leaky(rs):
        if not rs:
            return []
        thr = 0.5 * max(r["x"] for r in rs)
        return [{"t": r["t"], "sig": 1} for r in rs if r["x"] > thr]

    cuts = [3, 6, 9]
    causal_gate = truncation_gate(causal, rows, cuts)
    leaky_gate = truncation_gate(leaky, rows, cuts)
    if causal_gate["n_mismatch"] != 0:
        print("SELF-TEST FAIL: a causal detector was flagged", causal_gate)
        return 1
    if leaky_gate["n_mismatch"] == 0:
        print("SELF-TEST FAIL: a whole-sample threshold was not flagged", leaky_gate)
        return 1

    close = pd.Series([r["x"] for r in long], dtype=float)
    frame = pd.DataFrame({
        "Date": pd.date_range("2024-01-01", periods=len(long), freq="D"),
        "Open": close, "High": close + 1, "Low": close - 1, "Close": close, "Volume": 1.0,
    })

    def causal_pos(df):
        return df["Close"] > df["Close"].shift(1)

    def leaky_pos(df):
        return df["Close"] > df["Close"].mean()

    causal_s = strategy_gate(causal_pos, frame, fractions=(0.5, 0.75))
    leaky_s = strategy_gate(leaky_pos, frame, fractions=(0.5, 0.75))
    if not causal_s["ok"]:
        print("SELF-TEST FAIL: a causal position series was flagged", causal_s)
        return 1
    if leaky_s["ok"]:
        print("SELF-TEST FAIL: a whole-sample mean position was not flagged", leaky_s)
        return 1
    print("self-test PASS — causal detectors stay green, look-ahead detectors go red")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Truncation conformance gate for one strategy.")
    parser.add_argument("--self-test", action="store_true", help="Run the planted-leak fixture.")
    parser.add_argument("--data", help="Parquet file in the kit schema.")
    parser.add_argument("--strategy", default="sma_crossover", help="Registered strategy name.")
    args = parser.parse_args(argv)
    if args.self_test or not args.data:
        return _self_test()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import backtest as bt

    path = Path(args.data)
    if not path.exists():
        print(f"ERROR: data file not found: {path}")
        return 1
    if args.strategy not in bt.STRATEGIES:
        print(f"ERROR: unknown strategy {args.strategy}. Known: {sorted(bt.STRATEGIES)}")
        return 1
    df = pd.read_parquet(path)
    spec = bt.STRATEGIES[args.strategy]
    gate = strategy_gate(spec.fn, df, spec.defaults)
    print(gate["summary"])
    if gate["mismatches"]:
        for row in gate["mismatches"]:
            print(f"  cutoff bar {row['cutoff']}: full {row['full']} decisions, truncated {row['trunc']}")
    return 0 if gate["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
