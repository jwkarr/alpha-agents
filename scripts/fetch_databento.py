#!/usr/bin/env python3
"""Download intraday futures bars from Databento into the kit schema.

Sign up at https://databento.com. A new account includes free credits. Put the
key in a .env file in the folder you run this from:

    DATA_BENTO_KEY=your_key_here

The script asks Databento what the pull costs (that quote is free) and will not
download if the cost is above --max-cost.

Continuous symbols such as NQ.c.0 are the front-month contract, spliced at each
roll. An intraday strategy that is flat by the session close never holds across
that splice, so the roll gap is not a trade. Do not use this file for a strategy
that holds overnight.

    python scripts/fetch_databento.py --symbol NQ.c.0 --start 2024-06-03 --end 2024-06-14
    python scripts/fetch_databento.py --symbol ES.c.0 --start 2024-06-03 --end 2024-06-07 --interval 5m

Writes ./data/intraday/<ROOT>_<interval>.parquet (NQ_5m.parquet). Timestamps are
naive Eastern Time, which is what the kit's intraday strategies expect.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import pandas as pd

SCHEMA = ["Date", "Open", "High", "Low", "Close", "Volume"]
INTERVALS = {"1m": "1min", "5m": "5min", "15m": "15min"}
DATASET = "GLBX.MDP3"
RTH_OPEN = 9 * 60 + 30
RTH_CLOSE = 16 * 60


def load_env(path: Path = Path(".env")) -> None:
    """Read KEY=value lines into the environment. Does not override existing vars."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def _et_index(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    if index.tz is None:
        index = index.tz_localize("UTC")
    return index.tz_convert("America/New_York").tz_localize(None)


def _in_rth(dates: pd.Series) -> pd.Series:
    minutes = dates.dt.hour * 60 + dates.dt.minute
    return (minutes >= RTH_OPEN) & (minutes < RTH_CLOSE)


def bars_to_contract(raw: pd.DataFrame, interval: str, session: str) -> pd.DataFrame:
    """Turn a Databento OHLCV frame into the kit schema.

    ``raw`` has a UTC timestamp index (or a tz-aware one) and open/high/low/close/volume
    columns in any case. ``session`` is ``rth`` (09:30-16:00 ET) or ``all``.
    """
    if interval not in INTERVALS:
        raise ValueError(f"interval must be one of {sorted(INTERVALS)}")
    df = raw.copy()
    df.columns = [str(c).lower() for c in df.columns]
    if not isinstance(df.index, pd.DatetimeIndex):
        if "ts_event" not in df.columns:
            raise ValueError("bars have no timestamp index and no ts_event column")
        df = df.set_index("ts_event")
    df.index = _et_index(pd.DatetimeIndex(df.index))
    missing = [c for c in ("open", "high", "low", "close", "volume") if c not in df.columns]
    if missing:
        raise ValueError(f"bars missing columns: {missing}")
    df = df.rename(columns={"open": "Open", "high": "High", "low": "Low", "close": "Close", "volume": "Volume"})
    df = df[["Open", "High", "Low", "Close", "Volume"]].sort_index()
    df = df[~df.index.duplicated(keep="last")]
    if session == "rth":
        df = df[_in_rth(pd.Series(df.index, index=df.index))]
    if df.empty:
        raise ValueError("no bars left after the session filter")
    rule = INTERVALS[interval]
    if rule != "1min":
        df = df.resample(rule, label="left", closed="left").agg(
            {"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}
        )
        df = df.dropna(subset=["Open"])
    out = df.reset_index()
    out = out.rename(columns={out.columns[0]: "Date"})
    out = out[SCHEMA]
    out["Date"] = out["Date"].astype("datetime64[ms]")
    for col in SCHEMA[1:]:
        out[col] = out[col].astype("float64")
    out.index = pd.RangeIndex(len(out))
    return out


def _stype(symbol: str) -> str:
    parts = symbol.split(".")
    if len(parts) == 3 and parts[1] in {"c", "v", "n"}:
        return "continuous"
    return "raw_symbol"


def _root(symbol: str) -> str:
    return symbol.split(".")[0].upper()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Download Databento futures bars into ./data/intraday.")
    parser.add_argument("--symbol", default="NQ.c.0", help="Databento symbol. NQ.c.0 is the continuous Nasdaq future.")
    parser.add_argument("--start", required=True, help="Start date YYYY-MM-DD (inclusive).")
    parser.add_argument("--end", required=True, help="End date YYYY-MM-DD (exclusive).")
    parser.add_argument("--interval", default="5m", choices=sorted(INTERVALS), help="Bar size to save.")
    parser.add_argument("--session", default="rth", choices=("rth", "all"),
                        help="rth keeps 09:30-16:00 ET. all keeps the overnight session too.")
    parser.add_argument("--max-cost", type=float, default=5.0, help="Refuse to download if the quote is above this many dollars.")
    parser.add_argument("--outdir", default="data", help="Output directory, relative to the current folder.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    load_env()
    key = os.environ.get("DATA_BENTO_KEY")
    if not key:
        print("DATA_BENTO_KEY is not set. Sign up at https://databento.com (a new account includes free credits),")
        print("then put DATA_BENTO_KEY=... in a .env file in this folder.")
        return 1
    try:
        import databento as db
    except ImportError:
        print("databento is not installed. Run: python -m pip install databento")
        return 1

    params = dict(
        dataset=DATASET,
        symbols=[args.symbol],
        schema="ohlcv-1m",
        stype_in=_stype(args.symbol),
        start=args.start,
        end=args.end,
    )
    client = db.Historical(key)
    cost = float(client.metadata.get_cost(**params))
    print(f"This pull costs ${cost:.4f} of your Databento credits ({args.symbol} {args.start} to {args.end}, 1-minute bars).")
    if cost > args.max_cost:
        print(f"That is above --max-cost {args.max_cost:.2f}. Shorten the dates, or pass a higher --max-cost.")
        return 1

    raw = client.timeseries.get_range(**params).to_df()
    try:
        out = bars_to_contract(raw, args.interval, args.session)
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 1
    dest = Path(args.outdir) / "intraday" / f"{_root(args.symbol)}_{args.interval}.parquet"
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.to_parquet(dest, index=False)
    print(f"Wrote {len(out)} {args.interval} bars -> {dest}")
    print(f"  {out['Date'].iloc[0]}  ->  {out['Date'].iloc[-1]}  (Eastern Time, no timezone)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
