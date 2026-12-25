"""The Databento frame lands in the kit schema, in Eastern Time, RTH only by default."""
import pandas as pd

from fetch_databento import bars_to_contract


def _raw():
    # Two RTH minutes and one overnight minute, stamped in UTC.
    # 13:30 UTC = 09:30 ET in June (EDT). 22:00 UTC = 18:00 ET.
    idx = pd.to_datetime([
        "2024-06-03 13:30:00",
        "2024-06-03 13:31:00",
        "2024-06-03 22:00:00",
    ], utc=True)
    return pd.DataFrame(
        {"open": [100.0, 101.0, 90.0], "high": [102.0, 103.0, 91.0],
         "low": [99.0, 100.0, 89.0], "close": [101.0, 102.0, 90.5],
         "volume": [10, 20, 5]},
        index=idx,
    )


def test_rth_drops_the_overnight_bar_and_matches_the_schema():
    out = bars_to_contract(_raw(), "1m", "rth")
    assert list(out.columns) == ["Date", "Open", "High", "Low", "Close", "Volume"]
    assert out["Date"].dt.tz is None
    assert len(out) == 2
    assert out["Date"].iloc[0] == pd.Timestamp("2024-06-03 09:30:00")
    assert out["Volume"].tolist() == [10.0, 20.0]
    assert isinstance(out.index, pd.RangeIndex)


def test_all_keeps_the_overnight_bar():
    out = bars_to_contract(_raw(), "1m", "all")
    assert len(out) == 3


def test_resample_to_five_minutes():
    idx = pd.date_range("2024-06-03 13:30", periods=5, freq="1min", tz="UTC")
    raw = pd.DataFrame(
        {"open": [1, 2, 3, 4, 5], "high": [2, 3, 4, 5, 6],
         "low": [0, 1, 2, 3, 4], "close": [1.5, 2.5, 3.5, 4.5, 5.5],
         "volume": [1, 1, 1, 1, 1]},
        index=idx,
    )
    out = bars_to_contract(raw, "5m", "rth")
    assert len(out) == 1
    assert out["Open"].iloc[0] == 1.0
    assert out["High"].iloc[0] == 6.0
    assert out["Close"].iloc[0] == 5.5
    assert out["Volume"].iloc[0] == 5.0
