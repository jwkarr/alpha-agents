"""Phase-0 engine change (SPEC.md 0b): optional intrabar profit TARGET in
``simulate``, symmetric to the stop. Same-bar stop+target resolves as the STOP
(worse) and is counted; ``target=None`` is byte-identical to the prior engine."""
import numpy as np
import pandas as pd

from backtest import simulate

CAP = 10_000.0


def _bars(rows):
    """rows = list of (O, H, L, C); single 5-min session on 2024-02-01."""
    recs = []
    t0 = pd.Timestamp("2024-02-01 09:30")
    for i, (o, h, l, c) in enumerate(rows):
        recs.append(
            {
                "Date": t0 + pd.Timedelta(minutes=5 * i),
                "Open": float(o),
                "High": float(h),
                "Low": float(l),
                "Close": float(c),
                "Volume": 1000.0,
            }
        )
    return pd.DataFrame(recs, columns=["Date", "Open", "High", "Low", "Close", "Volume"])


def _pos(vals, idx):
    return pd.Series(vals, index=idx)


def _const(level, idx):
    return pd.Series(float(level), index=idx)


# --------------------------------------------------------------------------- #
# Long target.
# --------------------------------------------------------------------------- #


def test_long_target_fills_at_level():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY at open 100
        (100, 102, 99.5, 101),
        (104, 106, 103, 105),    # target 105 hit (High 106); gap is small -> fill at 105
        (105, 105.5, 104, 105),
    ])
    # Signal stays long, so after the target exit the engine legitimately re-enters; the
    # first trade is the one under test (its target fill), so assert on trades[0].
    pos = _pos([1, 1, 1, 1, 1], df.index)
    res = simulate(df, pos, CAP, target=_const(105, df.index))
    t = res["trades"][0]
    assert t["entry_index"] == 1 and t["entry_price"] == 100.0
    assert t["exit_index"] == 3 and t["exit_price"] == 105.0
    assert t["exit_reason"] == "target"


def test_long_target_gap_up_fills_at_better_open():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY at open 100
        (100, 102, 99.5, 101),
        (107, 108, 106, 107),    # gap OPENS above the 105 target -> fill the better 107
        (107, 107.5, 106, 107),
    ])
    pos = _pos([1, 1, 1, 1, 1], df.index)
    res = simulate(df, pos, CAP, target=_const(105, df.index))
    t = res["trades"][0]
    assert t["exit_price"] == 107.0  # max(target, open), never worse than the level
    assert t["exit_reason"] == "target"


# --------------------------------------------------------------------------- #
# Short target.
# --------------------------------------------------------------------------- #


def test_short_target_fills_at_level():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY short at open 100
        (100, 100.5, 98, 99),
        (96, 97, 94, 95),        # target 95 hit (Low 94); fill min(95, 96) = 95
        (95, 95.5, 94, 95),
    ])
    pos = _pos([-1, -1, -1, -1, -1], df.index)
    res = simulate(df, pos, CAP, target=_const(95, df.index))
    t = res["trades"][0]
    assert t["exit_index"] == 3 and t["exit_price"] == 95.0
    assert t["exit_reason"] == "target"


# --------------------------------------------------------------------------- #
# Wrong-side target is skipped (never a fake win), mirroring the inverted-stop rule.
# --------------------------------------------------------------------------- #


def test_wrong_side_long_target_is_skipped():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY long at 100; target 98 is BELOW entry -> invalid
        (100, 102, 99.5, 101),
        (100, 103, 99, 102),
        (102, 103, 101, 103),
    ])
    pos = _pos([1, 1, 1, 1, 1], df.index)
    res = simulate(df, pos, CAP, target=_const(98, df.index))
    assert res["inverted_target_skips"] == 1
    assert all(t["exit_reason"] != "target" for t in res["trades"])
    assert res["trades"][0]["exit_reason"] == "eod"


# --------------------------------------------------------------------------- #
# Same bar hits BOTH stop and target -> STOP (worse) wins and is counted.
# --------------------------------------------------------------------------- #


def test_same_bar_stop_and_target_takes_stop():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY long at 100, stop 97, target 105
        (100, 102, 98, 100),     # neither hit
        (99, 106, 96, 100),      # BOTH: High 106>=105 and Low 96<=97 -> take stop
        (100, 101, 99, 100),
    ])
    pos = _pos([1, 1, 1, 1, 1], df.index)
    res = simulate(df, pos, CAP, stop=_const(97, df.index), target=_const(105, df.index))
    t = res["trades"][0]
    assert t["exit_reason"] == "stop"
    assert t["exit_price"] == 97.0          # min(stop, open) = min(97, 99)
    assert res["ambiguous_stop_target_bars"] == 1


# --------------------------------------------------------------------------- #
# Target vs a same-bar side change -> the target is the realized exit.
# --------------------------------------------------------------------------- #


def test_target_beats_same_bar_side_change():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY long at 100
        (100, 102, 99, 101),
        (104, 106, 103, 105),    # target 105 hit AND signal turns flat this bar
        (105, 105.5, 104, 105),
    ])
    # signal -> shift -> target_pos = [0,1,1,0,0]: long from bar1, side-change wants bar3.
    pos = _pos([1, 1, 0, 0, 0], df.index)
    res = simulate(df, pos, CAP, target=_const(105, df.index))
    t = res["trades"][0]
    assert t["exit_index"] == 3
    assert t["exit_reason"] == "target"     # target wins over the signal exit
    assert t["exit_price"] == 105.0


# --------------------------------------------------------------------------- #
# target=None is byte-identical to the prior engine (no behavior change, new
# counters present and zero).
# --------------------------------------------------------------------------- #


def test_target_none_is_unchanged():
    df = _bars([
        (100, 100.5, 99.5, 100),
        (100, 101, 99, 100),     # ENTRY at 100
        (100, 102, 99.5, 101),
        (104, 106, 103, 105),
        (105, 105.5, 104, 105),  # runs to EOD; last close 105
    ])
    pos = _pos([1, 1, 1, 1, 1], df.index)
    res = simulate(df, pos, CAP, target=None)
    t = res["trades"][0]
    assert t["exit_reason"] == "eod"
    assert t["exit_index"] == 4 and t["exit_price"] == 105.0
    assert res["ambiguous_stop_target_bars"] == 0
    assert res["inverted_target_skips"] == 0


def test_result_dict_exposes_new_target_counters():
    df = _bars([(100, 101, 99, 100)] * 5)
    pos = _pos([1, 1, 1, 1, 1], df.index)
    res = simulate(df, pos, CAP)  # target omitted entirely
    assert "ambiguous_stop_target_bars" in res
    assert "inverted_target_skips" in res
