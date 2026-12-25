"""The truncation gate passes a causal detector and fails one that reads the future."""
import pandas as pd

from conformance import strategy_gate, truncation_gate


def _rows():
    return [{"t": i, "x": v} for i, v in enumerate([1, 5, 2, 9, 3, 8, 4, 7, 6, 10, 2, 1])]


def _frame():
    close = [float(i) for i in range(80)]
    s = pd.Series(close, dtype=float)
    return pd.DataFrame({
        "Date": pd.date_range("2024-01-01", periods=len(close), freq="D"),
        "Open": s, "High": s + 1, "Low": s - 1, "Close": s, "Volume": 1.0,
    })


def test_causal_detector_passes():
    def detect(rows):
        out, total, n = [], 0.0, 0
        for r in rows:
            total += r["x"]
            n += 1
            if r["x"] > total / n:
                out.append({"t": r["t"], "sig": 1})
        return out

    gate = truncation_gate(detect, _rows(), cutoffs=[3, 6, 9])
    assert gate["n_mismatch"] == 0, gate


def test_leaky_detector_fails():
    def detect(rows):
        if not rows:
            return []
        thr = 0.5 * max(r["x"] for r in rows)
        return [{"t": r["t"], "sig": 1} for r in rows if r["x"] > thr]

    gate = truncation_gate(detect, _rows(), cutoffs=[3, 6, 9])
    assert gate["n_mismatch"] > 0


def test_causal_position_passes():
    gate = strategy_gate(lambda df: df["Close"] > df["Close"].shift(1), _frame(), fractions=(0.5, 0.75))
    assert gate["ok"], gate


def test_whole_sample_mean_fails():
    gate = strategy_gate(lambda df: df["Close"] > df["Close"].mean(), _frame(), fractions=(0.5, 0.75))
    assert gate["n_mismatch"] and gate["n_mismatch"] > 0, gate
