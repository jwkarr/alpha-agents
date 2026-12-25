#!/usr/bin/env python3
"""Build ONE interactive, OFFLINE dashboard HTML for ALL backtests in ./results.

Aggregates every ``results/*.json`` (single-strategy backtests) AND every
``results/portfolio_*.json`` (combined portfolios) into a single self-contained
``reports/dashboard.html``:

- LEFT: a compressed, collapsible tree — Portfolios pinned on top, then
  single strategies grouped by ASSET CLASS -> TICKER -> strategy. Search + sort
  (Sharpe / Calmar / Return) keep it scannable at hundreds of strategies.
- RIGHT: stat cards (Sharpe + Calmar headline) and a chart with
  STRATEGY-SPECIFIC overlays (Bollinger bands, Donchian channels, RSI panel,
  realized-vol panel, SMAs) + entry/exit markers + the equity curve. Combined
  portfolios render their equity curve + constituent weights + correlation heatmap.

Plotly is embedded inline so the file is fully double-clickable OFFLINE. Price
series are embedded ONCE per ticker (shared map) so big parameter sweeps stay
small. No project imports; nothing reads or writes the repo.

Usage:
    python dashboard.py
    python dashboard.py --results-dir results --out reports/dashboard.html
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from plotly.offline import get_plotlyjs

sys.path.insert(0, str(Path(__file__).resolve().parent))
import indicators as ind  # noqa: E402  (intraday overlays use the strategies' own math)

# TradingView Lightweight Charts (Apache-2.0), vendored so the file stays offline. It draws
# the intraday price panel: all bars are embedded but only the visible range is rendered.
LWC_JS = Path(__file__).resolve().parent / "vendor" / "lightweight-charts.standalone.production.js"
LOGO = Path(__file__).resolve().parent / "assets" / "alpha-agents-logo.png"

SCHEMA_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]

# Map each universe ticker to an asset class (drives the sidebar grouping).
ASSET_CLASS = {
    **{t: "Equity Index" for t in ["SPY", "QQQ", "IWM", "DIA"]},
    **{t: "Sectors" for t in ["XLK", "XLE", "XLF", "XLV", "XLP", "XLU", "XLI", "XLB"]},
    **{t: "Stocks" for t in ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "JPM", "XOM",
                              "UNH", "JNJ", "PG", "KO", "CAT", "HD", "WMT", "V"]},
    **{t: "Bonds" for t in ["TLT", "IEF", "SHY"]},
    **{t: "Metals" for t in ["GLD", "SLV"]},
    **{t: "Commodities" for t in ["DBC"]},
    **{t: "FX / Dollar" for t in ["UUP"]},
    **{t: "Futures" for t in ["NQ", "ES", "MNQ", "MES", "YM", "RTY", "MYM", "M2K"]},
}
# Order asset-class sections appear in (Portfolios is always first, handled in JS).
CLASS_ORDER = ["Universe / Rotation", "Futures", "Equity Index", "Sectors", "Stocks", "Bonds",
               "Metals", "Commodities", "FX / Dollar", "Other"]


def _param_str(params: dict) -> str:
    if not params:
        return ""
    return " · ".join(f"{k} {v}" for k, v in params.items())


def _calmar(stats: dict) -> float:
    """Calmar = CAGR / |max drawdown| (both in %). 0 if drawdown is ~0."""
    cagr = stats.get("cagr_pct")
    mdd = stats.get("max_drawdown_pct")
    if cagr is None or not mdd:
        return 0.0
    return round(cagr / abs(mdd), 3)


def _is_intraday(df: pd.DataFrame) -> bool:
    return pd.to_datetime(df["Date"]).dt.date.value_counts().median() > 1


def _load_prices(data_file: str | None, ticker: str) -> pd.DataFrame | None:
    candidates = []
    if data_file:
        candidates.append(Path(data_file))
    candidates.append(Path("data") / f"{ticker}.parquet")
    for path in candidates:
        if path.exists():
            df = pd.read_parquet(path)
            if list(df.columns) == SCHEMA_COLUMNS:
                return df
    return None


def _series(values) -> list:
    """Round to 2dp and turn NaN into null for JSON."""
    arr = np.round(np.asarray(values, dtype=float), 2)
    return [None if np.isnan(v) else float(v) for v in arr]


def _intraday_payload(df: pd.DataFrame) -> dict:
    """Intraday bars for the Lightweight Charts panel.

    ``t`` is the naive-ET wall clock written as if it were UTC seconds, so the chart's
    time axis reads New York time without any timezone conversion in the browser.
    """
    t = (pd.to_datetime(df["Date"]) - pd.Timestamp("1970-01-01")) // pd.Timedelta(seconds=1)
    return {
        "intraday": True,
        "t": t.astype(int).tolist(),
        "open": _series(df["Open"]), "high": _series(df["High"]),
        "low": _series(df["Low"]), "close": _series(df["Close"]),
        "ov": {},
    }


def _intraday_overlays(strategy: str, params: dict) -> list[tuple[str, str, str, object]]:
    """(id, label, color, fn(df) -> Series) for the levels this strategy trades against.

    Computed with the same indicators.py functions the strategies call, so the lines on
    the chart are exactly the levels the backtest used.
    """
    out = []
    if strategy.startswith("vwap"):
        out.append(("vwap", "Session VWAP", "#ffc24b", ind.vwap_session))
        if strategy == "vwap_meanrev":
            k = float(params.get("num_std", 2.0))
            out.append((f"vwap_up_{k}", f"VWAP +{k:g}σ", "rgba(180,140,255,.8)",
                        lambda d, k=k: ind.vwap_bands(d, k)[0]))
            out.append((f"vwap_lo_{k}", f"VWAP −{k:g}σ", "rgba(180,140,255,.8)",
                        lambda d, k=k: ind.vwap_bands(d, k)[1]))
    elif strategy.startswith("orb"):
        m = int(params.get("or_minutes", 15))
        out.append((f"orh_{m}", f"Opening range high ({m}m)", "#4c9fff",
                    lambda d, m=m: ind.opening_range(d, m)[0]))
        out.append((f"orl_{m}", f"Opening range low ({m}m)", "#ff9f45",
                    lambda d, m=m: ind.opening_range(d, m)[1]))
    elif "gap" in strategy:
        out.append(("pdc", "Prior day close", "#ffc24b", ind.prior_day_close))
    return out


def _price_payload(df: pd.DataFrame) -> dict:
    """Candles for the chart: intraday bars for Lightweight Charts, daily for Plotly."""
    if _is_intraday(df):
        return _intraday_payload(df)
    dates = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")
    return {
        "dates": dates.tolist(),
        "open": df["Open"].round(2).tolist(),
        "high": df["High"].round(2).tolist(),
        "low": df["Low"].round(2).tolist(),
        "close": df["Close"].round(2).tolist(),
        "volume": df["Volume"].round(0).tolist(),
    }


def _equity(payload: dict) -> dict:
    curve = payload.get("equity_curve", [])
    if len({pt["date"][:10] for pt in curve}) < len(curve):
        # Intraday run: one point per session (the close) keeps the file small.
        last = {}
        for pt in curve:
            last[pt["date"][:10]] = pt
        curve = list(last.values())
    return {
        "dates": [pt["date"] for pt in curve],
        "values": [round(float(pt["equity"]), 2) for pt in curve],
    }


def _is_portfolio(payload: dict, path: Path) -> bool:
    return (path.name.startswith("portfolio_")
            or payload.get("type") == "portfolio"
            or "legs" in payload or "constituents" in payload)


def load_strategy(results_path: Path) -> dict | None:
    """Read one results.json into the compact dict the dashboard embeds."""
    try:
        with open(results_path, encoding="utf-8") as f:
            payload = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"  WARNING: skipping {results_path} ({exc})")
        return None
    if not payload.get("equity_curve"):
        return None  # batch summaries / manifests have no curve

    stats = dict(payload.get("stats", {}))
    stats["calmar"] = _calmar(stats)
    equity = _equity(payload)

    if _is_portfolio(payload, results_path):
        # Combined portfolio: stats live under "combined"; carry constituent detail.
        combined = payload.get("combined") or payload.get("stats") or {}
        stats = dict(combined)
        stats["calmar"] = _calmar(stats)

        # correlation_matrix is a nested {label:{label:val}} dict -> labels + matrix.
        corr = payload.get("correlation_matrix") or payload.get("correlation")
        corr_out = None
        if isinstance(corr, dict) and corr and isinstance(next(iter(corr.values())), dict):
            labels = list(corr.keys())
            corr_out = {"labels": labels,
                        "matrix": [[corr[r].get(c) for c in labels] for r in labels]}
        members = payload.get("members") or payload.get("legs") or payload.get("constituents") or []
        leg_labels = [m.get("label") if isinstance(m, dict) else m for m in members]
        details = {
            "legs": leg_labels,
            "weights": payload.get("avg_weight_distribution") or payload.get("weights"),
            "scheme": payload.get("scheme"),
            "correlation": corr_out,
            "beats_best_single": payload.get("beats_best_single"),
            "best_single": payload.get("best_single"),
        }
        sw = payload.get("shared_window") or {}
        date_range = payload.get("date_range") or (
            [sw.get("start"), sw.get("end")] if sw.get("start") else
            ([equity["dates"][0][:10], equity["dates"][-1][:10]] if equity["dates"] else []))
        name = payload.get("name") or results_path.stem.replace("portfolio_", "")
        toks = name.lower().replace("-", "_").split("_")
        window = ("out-of-sample" if "oos" in toks
                  else "in-sample" if "is" in toks else "")
        return {
            "kind": "portfolio",
            "id": f"portfolio::{name}",
            "name": name,
            "window": window,
            "asset_class": "Portfolios",
            "ticker": "",
            "strategy": "portfolio",
            "params": {},
            "param_str": payload.get("scheme", ""),
            "bars": combined.get("trading_days", len(equity["values"])),
            "date_range": date_range,
            "stats": stats,
            "sharpe": stats.get("sharpe_daily", 0.0),
            "calmar": stats.get("calmar", 0.0),
            "total_return_pct": stats.get("total_return_pct", 0.0),
            "equity": equity,
            "details": details,
        }

    ticker = payload.get("ticker", results_path.stem)
    strategy = payload.get("strategy", "strategy")
    params = payload.get("params", {})
    # Universe/rotation strategies trade many names — group them on their own.
    if ticker in ("PORT", "UNIV") or "rotation" in strategy:
        asset_class = "Universe / Rotation"
    else:
        asset_class = ASSET_CLASS.get(ticker, "Other")
    trades = [{
        "entry_date": t.get("entry_date"), "exit_date": t.get("exit_date"),
        "entry_price": t.get("entry_price"), "exit_price": t.get("exit_price"),
        "return_pct": t.get("return_pct"), "r_multiple": t.get("r_multiple"),
        "side": t.get("side", 1), "exit_reason": t.get("exit_reason"),
    } for t in payload.get("trades", [])]
    return {
        "kind": "strategy",
        "id": f"{ticker}_{payload.get('bar', '1d')}_{strategy}_{_param_str(params)}",
        "ticker": ticker,
        "bar": payload.get("bar", "1d"),
        "asset_class": asset_class,
        "strategy": strategy,
        "params": params,
        "param_str": _param_str(params),
        "bars": payload.get("bars", len(equity["values"])),
        "date_range": payload.get("date_range", []),
        "stats": stats,
        "sharpe": stats.get("sharpe_daily", 0.0),
        "calmar": stats.get("calmar", 0.0),
        "total_return_pct": stats.get("total_return_pct", 0.0),
        "equity": equity,
        "trades": trades,
        "oos": payload.get("oos"),
        "conformance_ok": (payload.get("conformance") or {}).get("ok"),
        "price_key": payload.get("data_file") or ticker,
        "_data_file": payload.get("data_file"),
    }


def _recover_portfolios(current: list[dict], args: argparse.Namespace) -> list[dict]:
    """Persist portfolios to a cache and restore any that are momentarily absent.

    Other tools (e.g. run_universe.py) regenerate the dashboard right after the
    single-strategy batch — a window where the Orchestrator's portfolio_*.json may
    not exist yet. Without this, the Combined Portfolios section flickers away.

    Fix: cache each portfolio (self-contained) and ACCUMULATE — a portfolio saved on a
    prior run keeps showing even after its live ``results/`` file is overwritten or a rerun
    blanks the folder, so good portfolios never disappear. Cached-only entries are tagged
    ``cached`` (the user curates them with the ★ Save / ✕ remove controls). We deliberately
    do NOT auto-prune; removing a portfolio is an explicit user action.
    """
    if args.results:  # explicit subset mode — don't inject the cache
        return []
    cache = Path(args.results_dir) / ".portfolio_cache"
    try:
        cache.mkdir(parents=True, exist_ok=True)
    except OSError:
        return []
    now = set()
    for p in current:  # refresh the cache copy of every live portfolio
        now.add(p["name"])
        try:
            (cache / f"{p['name']}.json").write_text(json.dumps(p), encoding="utf-8")
        except OSError:
            pass
    extra = []  # surface portfolios saved earlier that aren't in results/ right now
    for f in sorted(cache.glob("*.json")):
        if f.stem in now:
            continue
        try:
            p = json.loads(f.read_text(encoding="utf-8"))
            p["cached"] = True
            extra.append(p)
        except (OSError, json.JSONDecodeError):
            pass
    return extra


def _view_of(p: dict) -> dict:
    """The renderable slice of a per-window portfolio (stats/equity/details)."""
    return {
        "stats": p.get("stats", {}),
        "equity": p.get("equity", {}),
        "details": p.get("details", {}),
        "bars": p.get("bars", 0),
        "date_range": p.get("date_range", []),
    }


def _merge_portfolio_pairs(ports: list[dict]) -> list[dict]:
    """Collapse ``<base>_is`` and ``<base>_oos`` into ONE entry with both views.

    A single strategy is only tested in-sample; the IS/OOS split lives at the
    PORTFOLIO level. So each portfolio becomes one row carrying both an
    'in-sample' and 'out-of-sample' view that the UI toggles between.
    """
    groups: dict[str, dict[str, dict]] = {}
    for p in ports:
        base = re.sub(r"_(is|oos)$", "", p["name"], flags=re.IGNORECASE)
        win = p.get("window") or "in-sample"  # unlabeled portfolios = in-sample
        groups.setdefault(base, {})[win] = p

    merged = []
    for base, by_win in groups.items():
        is_p, oos_p = by_win.get("in-sample"), by_win.get("out-of-sample")
        views = {}
        if is_p:
            views["in-sample"] = _view_of(is_p)
        if oos_p:
            views["out-of-sample"] = _view_of(oos_p)
        if not views:
            continue
        primary = is_p or oos_p
        head = views.get("in-sample") or views.get("out-of-sample")
        merged.append({
            "kind": "portfolio",
            "id": f"portfolio::{base}",
            "name": base,
            "ticker": "",
            "strategy": "portfolio",
            "asset_class": "Portfolios",
            "param_str": primary.get("param_str", ""),
            "cached": bool((is_p and is_p.get("cached")) or (oos_p and oos_p.get("cached"))),
            # Sidebar/sort keys use the honest IN-SAMPLE numbers.
            "sharpe": head["stats"].get("sharpe_daily", 0.0),
            "calmar": head["stats"].get("calmar", 0.0),
            "total_return_pct": head["stats"].get("total_return_pct", 0.0),
            "is_sharpe": views["in-sample"]["stats"].get("sharpe_daily") if "in-sample" in views else None,
            "oos_sharpe": views["out-of-sample"]["stats"].get("sharpe_daily") if "out-of-sample" in views else None,
            "views": views,
        })
    return merged


def collect_strategies(args: argparse.Namespace) -> list[dict]:
    if args.results:
        paths = [Path(p) for p in args.results]
    else:
        paths = sorted(p for p in Path(args.results_dir).glob("*.json")
                       if not p.name.startswith("_"))
    out = []
    for path in paths:
        loaded = load_strategy(path)
        if loaded:
            out.append(loaded)
    # Keep portfolios from vanishing when another process regenerated us mid-rerun.
    out.extend(_recover_portfolios([s for s in out if s["kind"] == "portfolio"], args))
    # Merge each portfolio's IS + OOS files into one toggle-able entry.
    strat = [s for s in out if s["kind"] != "portfolio"]
    merged = _merge_portfolio_pairs([s for s in out if s["kind"] == "portfolio"])
    out = strat + merged
    out.sort(key=lambda s: s.get("sharpe", 0.0), reverse=True)
    return out


# ----------------------------------------------------------------------------- #
#  HTML template — placeholder tokens (NOT str.format) so JS braces stay single.
# ----------------------------------------------------------------------------- #
PAGE = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark"><meta name="theme-color" content="#0a0e14">
<title>Alpha Agents — Trading Floor</title>
<link rel="icon" type="image/png" href="__LOGO__">
<script>__PLOTLYJS__</script>
<script>__LWCJS__</script>
<style>
:root{
  --bg:#0a0e14;--panel:#10151e;--panel-2:#141b26;--raise:#19212e;
  --row-hover:#161d28;--line:#222b39;--line-soft:#1a2230;
  --txt:#e7edf4;--txt-2:#aeb9c7;--dim:#7e8a9a;--faint:#586273;
  --up:#2fd49d;--up-bg:rgba(47,212,157,.12);
  --down:#f26d78;--down-bg:rgba(242,109,120,.12);
  --blue:#4c9fff;--gold:#ffc24b;--radius:10px;
  --mono:ui-monospace,'SF Mono',SFMono-Regular,'JetBrains Mono',Menlo,Monaco,'Cascadia Code',Consolas,monospace;
  --sans:system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
html{color-scheme:dark}
body{margin:0;height:100vh;overflow:hidden;color:var(--txt);
  font-family:var(--sans);font-size:13px;line-height:1.45;
  font-variant-numeric:tabular-nums;-webkit-font-smoothing:antialiased;
  background:radial-gradient(1100px 560px at 82% -12%,#121a28 0%,transparent 58%),var(--bg)}

.top{display:flex;align-items:center;gap:14px;padding:0 18px;height:56px;
  background:linear-gradient(180deg,#121925,#0d121b);
  border-bottom:1px solid var(--line);position:relative;z-index:20}
.brand{display:flex;align-items:center;gap:10px;flex:none}
.brand .mark{width:30px;height:auto;display:block}
.top h1{font-size:14px;font-weight:650;margin:0;color:#fff;letter-spacing:.2px;white-space:nowrap}
.top h1 .accent{color:var(--faint);font-weight:400;margin:0 2px}
.top h1 .gold{color:#D4A843}
.meta{color:var(--dim);font-size:12px;font-family:var(--mono);letter-spacing:.2px;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.meta b{color:var(--txt-2);font-weight:600}
.spacer{margin-left:auto}
.search{background:var(--panel);border:1px solid var(--line);border-radius:8px;
  color:var(--txt);font:12px var(--mono);padding:6px 10px;width:190px;outline:none}
.search:focus{border-color:var(--blue)}
.sel{background:var(--panel);border:1px solid var(--line);border-radius:8px;
  color:var(--txt-2);font:600 12px var(--sans);padding:6px 8px;outline:none;cursor:pointer}
.filters{display:inline-flex;background:var(--panel);border:1px solid var(--line);
  border-radius:9px;padding:3px;gap:2px;flex:none}
.btn{background:transparent;color:var(--dim);border:0;border-radius:7px;
  padding:6px 12px;cursor:pointer;font:600 12px/1 var(--sans);letter-spacing:.2px;
  transition:background .18s,color .18s}
.btn:hover{color:var(--txt-2);background:var(--row-hover)}
.btn.on{background:var(--raise);color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.05)}
.btn:focus-visible,.tk-row:focus-visible,.srow:focus-visible{outline:2px solid var(--blue);outline-offset:-2px}

.wrap{display:flex;height:calc(100vh - 56px)}
.left{width:344px;min-width:344px;overflow-y:auto;
  background:linear-gradient(180deg,#0c1118,#0a0e14);border-right:1px solid var(--line)}
.right{flex:1;display:flex;flex-direction:column;padding:16px 18px 10px;overflow-y:auto}

.sec{padding:13px 16px 5px;font:700 10px/1 var(--sans);letter-spacing:.13em;
  text-transform:uppercase;color:var(--faint);position:sticky;top:0;
  background:linear-gradient(180deg,#0c1118,#0c1118f0);backdrop-filter:blur(4px);z-index:2}
.tk-row{display:flex;align-items:center;gap:9px;padding:9px 14px;cursor:pointer;
  border-bottom:1px solid var(--line-soft);transition:background .16s}
.tk-row:hover{background:var(--row-hover)}
.chev{color:var(--faint);font-size:9px;width:9px;transition:transform .16s;flex:none}
.tk-row.open .chev{transform:rotate(90deg)}
.tk-name{font:600 13px var(--mono);color:#fff;letter-spacing:.2px}
.tk-right{margin-left:auto;display:flex;align-items:center;gap:9px}
.tk-count{color:var(--faint);font:11px var(--mono)}
.spill{font:600 11px var(--mono);color:var(--dim)}
.children{display:none}
.children.open{display:block}
.srow{display:flex;align-items:center;gap:8px;padding:8px 14px 8px 32px;cursor:pointer;
  border-bottom:1px solid var(--line-soft);border-left:3px solid transparent;
  transition:background .14s,border-color .14s}
.srow:hover{background:var(--row-hover)}
.srow.sel{background:linear-gradient(90deg,rgba(76,159,255,.10),transparent 72%);border-left-color:var(--gold)}
.srow.port{padding-left:14px}
.srow .nm{font:600 12.5px var(--mono);color:var(--txt);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.srow .nm .strat{color:var(--blue);font-weight:500}
.srow .nm .bar{font:600 10px var(--mono);color:var(--dim);border:1px solid var(--line);border-radius:4px;padding:0 4px;margin-left:2px}
.srow .pm{color:var(--faint);font:11px var(--mono);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:2px}
.srow .info{min-width:0}
.srow .sp{margin-left:auto;display:flex;align-items:center;gap:7px;flex:none}
.ret{font:600 12px var(--mono);padding:3px 7px;border-radius:6px;white-space:nowrap}
.rpos{color:var(--up)} .rneg{color:var(--down)}
.ret.rpos{background:var(--up-bg)} .ret.rneg{background:var(--down-bg)}
.star{cursor:pointer;color:var(--faint);font-size:14px;line-height:1;flex:none;transition:color .15s,transform .15s}
.star:hover{color:var(--gold);transform:scale(1.18)}
.star.on{color:var(--gold)}

.hd{color:#fff;font:650 18px/1.3 var(--sans);padding:2px 2px 0;letter-spacing:.2px}
.hd .tk{font-family:var(--mono)} .hd .params{color:var(--dim);font-weight:400;font-size:13px;font-family:var(--mono)}
.sub{color:var(--dim);font-size:12px;font-family:var(--mono);padding:6px 2px 12px}
.vtog{display:inline-flex;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:2px;gap:2px;vertical-align:middle}
.vbtn{background:transparent;color:var(--dim);border:0;border-radius:6px;padding:4px 12px;cursor:pointer;font:600 11px var(--sans);letter-spacing:.2px;transition:background .15s,color .15s}
.vbtn:hover{color:var(--txt-2)} .vbtn.on{background:var(--raise);color:#fff}
.vbtn:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.cmp{margin-left:12px;font-family:var(--mono);color:var(--dim)}
.cmp b{color:var(--txt)} .cmp .gp{color:var(--up)} .cmp .gn{color:var(--down)}
.cmp .warn{color:var(--gold)}
.legsline{margin-top:7px;color:var(--faint);font-family:var(--mono);font-size:11px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:10px;padding:0 0 14px}
.card{position:relative;overflow:hidden;border-radius:var(--radius);
  background:linear-gradient(180deg,var(--panel-2),var(--panel));border:1px solid var(--line);
  padding:12px 14px;transition:border-color .18s,box-shadow .18s}
.card::before{content:'';position:absolute;left:0;top:0;width:100%;height:2px;
  background:linear-gradient(90deg,var(--blue),transparent);opacity:.55}
.card.hero::before{background:linear-gradient(90deg,var(--gold),transparent);opacity:.8}
.card:hover{border-color:#2c3a4e;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.card .k{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--dim);font-size:10.5px;font-weight:600;text-transform:uppercase;letter-spacing:.07em}
.card .v{font:650 19px/1.1 var(--mono);color:#fff;margin-top:6px;letter-spacing:.3px}
#chart{flex:1;min-height:560px;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:6px 8px}
.empty{color:var(--dim);padding:48px;text-align:center}
.badge{font:600 10.5px var(--mono);padding:2px 6px;border-radius:5px;margin-left:6px}
.badge.ok{color:var(--up);background:var(--up-bg)} .badge.bad{color:var(--down);background:var(--down-bg)}

.oos{background:linear-gradient(180deg,var(--panel-2),var(--panel));border:1px solid var(--line);
  border-radius:var(--radius);padding:10px 14px;margin:0 0 14px;display:flex;flex-wrap:wrap;gap:6px 22px;align-items:center}
.oos-h{font:700 10.5px var(--sans);letter-spacing:.07em;text-transform:uppercase;color:var(--dim);width:100%}
.oos-h span{font:11px var(--mono);letter-spacing:0;text-transform:none;color:var(--faint);margin-left:6px}
.oos table{border-collapse:collapse;font:12px var(--mono)}
.oos th{color:var(--faint);font-weight:600;text-align:right;padding:2px 10px 4px}
.oos th:first-child,.oos td:first-child{text-align:left;padding-left:0;color:var(--dim)}
.oos td{text-align:right;padding:2px 10px;color:var(--txt)}
.oos th.o,.oos td.o{background:rgba(255,194,75,.06)}
.oos-side{flex:1;min-width:220px}
.oos-v{font:600 12.5px var(--sans);color:var(--gold)}
.oos-v.good{color:var(--up)} .oos-v.bad{color:var(--down)}
.oos-w{margin-top:6px;font-size:11.5px;color:var(--gold)}
.oos-n{margin-top:6px;font-size:11px;color:var(--faint)}

#chart.intra{background:transparent;border:0;padding:0;display:flex;flex-direction:column;gap:10px;min-height:0}
.ibar{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
.ib{background:var(--panel);border:1px solid var(--line);border-radius:7px;color:var(--txt-2);
  font:600 12px var(--sans);padding:5px 10px;cursor:pointer}
.ib:hover{border-color:#2c3a4e;color:#fff}
.isep{width:8px}
.ileg{margin-left:auto;display:flex;gap:12px;flex-wrap:wrap;font:11px var(--mono);color:var(--dim)}
.ileg i{display:inline-block;width:14px;height:2px;vertical-align:middle;margin-right:5px}
#lwc{height:clamp(420px,58vh,760px);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;background:#0c121b}
#daytr{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:8px 12px;font:12px var(--mono)}
#daytr .dh{color:var(--dim);font:600 11px var(--sans);letter-spacing:.05em;text-transform:uppercase;margin-bottom:4px}
#daytr table{border-collapse:collapse;width:100%}
#daytr th{color:var(--faint);font-weight:600;text-align:left;padding:2px 8px 2px 0}
#daytr td{padding:2px 8px 2px 0;color:var(--txt)}
#eqplot{height:240px;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:4px 6px}
.attrib{font-size:10.5px;color:var(--faint);text-align:right}
.attrib a{color:var(--dim)}

.left::-webkit-scrollbar,.right::-webkit-scrollbar{width:10px}
.left::-webkit-scrollbar-thumb,.right::-webkit-scrollbar-thumb{
  background:#232d3c;border-radius:7px;border:2px solid transparent;background-clip:content-box}
.left::-webkit-scrollbar-thumb:hover,.right::-webkit-scrollbar-thumb:hover{background:#2f3c4f}
.left::-webkit-scrollbar-track,.right::-webkit-scrollbar-track{background:transparent}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style></head><body>
<div class="top">
<div class="brand">
<img class="mark" src="__LOGO__" alt="Alpha Agents" onerror="this.remove()">
<h1>Alpha<span class="gold">Agents</span> <span class="accent">/</span> Trading Floor</h1></div>
<span class="meta" id="summary"></span>
<span class="spacer"></span>
<input class="search" id="q" type="search" placeholder="filter ticker / strategy" aria-label="Filter">
<select class="sel" id="sortBy" aria-label="Sort by">
<option value="sharpe">Sort: Sharpe</option>
<option value="calmar">Sort: Calmar</option>
<option value="ret">Sort: Return</option>
</select>
<div class="filters" role="group" aria-label="Filter">
<button class="btn on" id="fAll" onclick="setF('all')">All</button>
<button class="btn" id="fWin" onclick="setF('win')">Profitable</button>
<button class="btn" id="fLose" onclick="setF('lose')">Losing</button>
</div></div>
<div class="wrap">
<div class="left"><div id="list"></div></div>
<div class="right">
<div class="hd" id="hd">Select a strategy</div>
<div class="sub" id="sub"></div>
<div class="cards" id="cards"></div>
<div id="oos"></div>
<div id="chart"></div>
</div></div>
<script>
const DATA = __DATA__;
const PRICES = __PRICES__;
const CLASS_ORDER = __CLASSORDER__;
const G="#26a69a",R="#ef5350",BLUE="#4c9fff",GOLD="#ffc24b",ORANGE="#ff9f45",
PURPLE="#b48cff",TXT="#aeb9c7",DIM="#7e8a9a",LINE="#222b39",PAPER="rgba(0,0,0,0)",PLOT="#0c121b",
MONO="ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace";
let filt="all", sortKey="sharpe", query="", selId=null, openTk=new Set(), portView={};
let saved=new Set();try{saved=new Set(JSON.parse(localStorage.getItem('aitf_saved')||'[]'));}catch(e){}
function toggleSave(name,ev){if(ev)ev.stopPropagation();
  saved.has(name)?saved.delete(name):saved.add(name);
  try{localStorage.setItem('aitf_saved',JSON.stringify([...saved]));}catch(e){}
  render();}

/* ---------- indicators (computed in-browser from shared price arrays) ------ */
function sma(v,p){const o=Array(v.length).fill(null);let s=0;for(let i=0;i<v.length;i++){s+=v[i];if(i>=p)s-=v[i-p];if(i>=p-1)o[i]=s/p;}return o;}
function ema(v,p){const o=Array(v.length).fill(null);const k=2/(p+1);let e=v[0];for(let i=0;i<v.length;i++){e=i?v[i]*k+e*(1-k):v[0];if(i>=p-1)o[i]=e;}return o;}
function rstd(v,p){const o=Array(v.length).fill(null);for(let i=p-1;i<v.length;i++){let m=0;for(let j=i-p+1;j<=i;j++)m+=v[j];m/=p;let s=0;for(let j=i-p+1;j<=i;j++)s+=(v[j]-m)**2;o[i]=Math.sqrt(s/(p-1));}return o;}
function priorHigh(h,p){const o=Array(h.length).fill(null);for(let i=p;i<h.length;i++){let m=-1e18;for(let j=i-p;j<i;j++)if(h[j]>m)m=h[j];o[i]=m;}return o;}
function priorLow(l,p){const o=Array(l.length).fill(null);for(let i=p;i<l.length;i++){let m=1e18;for(let j=i-p;j<i;j++)if(l[j]<m)m=l[j];o[i]=m;}return o;}
function rsi(c,p){const o=Array(c.length).fill(null);let g=0,l=0;for(let i=1;i<c.length;i++){const d=c[i]-c[i-1],u=Math.max(d,0),w=Math.max(-d,0);if(i<=p){g+=u;l+=w;if(i===p){g/=p;l/=p;o[i]=100-100/(1+(l?g/l:1e9));}}else{g=(g*(p-1)+u)/p;l=(l*(p-1)+w)/p;o[i]=100-100/(1+(l?g/l:1e9));}}return o;}
function realizedVol(c,p){const r=[null];for(let i=1;i<c.length;i++)r.push(c[i]/c[i-1]-1);const o=Array(c.length).fill(null);for(let i=p;i<c.length;i++){let m=0;for(let j=i-p+1;j<=i;j++)m+=r[j];m/=p;let s=0;for(let j=i-p+1;j<=i;j++)s+=(r[j]-m)**2;o[i]=Math.sqrt(s/(p-1))*Math.sqrt(252)*100;}return o;}
/* Anchored VWAP re-anchored to the most recent CONFIRMED swing-pivot low (mirrors
   backtest.py anchored_vwap_trend: pivot lower than `lb` bars each side, confirmed lb
   bars later; AVWAP = cumsum(((H+L+C)/3)*Vol)/cumsum(Vol) from the anchor forward). */
function avwapSwing(h,l,c,v,lb){const n=c.length,o=Array(n).fill(null);
  if(!v||v.length!==n)return o;
  const piv=[];
  for(let i=lb;i<n-lb;i++){const ci=l[i];let ok=true;
    for(let j=i-lb;j<i&&ok;j++)if(l[j]<=ci)ok=false;
    for(let j=i+1;j<=i+lb&&ok;j++)if(l[j]<=ci)ok=false;
    if(ok)piv.push(i);}
  const cf=piv.map(p=>[p+lb,p]).sort((a,b)=>a[0]-b[0]);
  const anc=Array(n).fill(-1);let cur=-1,k=0;
  for(let i=0;i<n;i++){while(k<cf.length&&cf[k][0]<=i){cur=cf[k][1];k++;}anc[i]=cur;}
  const cpv=Array(n),cv=Array(n);let spv=0,sv=0;
  for(let i=0;i<n;i++){const tp=(h[i]+l[i]+c[i])/3;spv+=tp*v[i];sv+=v[i];cpv[i]=spv;cv[i]=sv;}
  for(let i=0;i<n;i++){const a=anc[i];if(a<0)continue;const bpv=a>0?cpv[a-1]:0,bv=a>0?cv[a-1]:0,vv=cv[i]-bv;if(vv>0)o[i]=(cpv[i]-bpv)/vv;}
  return o;}

/* ---------- formatting ----------------------------------------------------- */
function fmt(n,d){d=d==null?2:d;return (n>=0?'+':'')+Number(n).toFixed(d);}
function num(n,d){d=d==null?2:d;return Number(n).toFixed(d);}
function pget(p,keys,def){for(const k of keys)if(p&&p[k]!=null)return p[k];return def;}
function shortLabel(l){ // "AAPL_vol_gate_trend" -> "AAPL·volgate"
  if(!l)return l;const i=l.indexOf('_');if(i<0)return l;
  const tk=l.slice(0,i),st=l.slice(i+1);
  const m={vol_gate_trend:'volgate',vol_target_trend:'voltgt',donchian_trend:'donch',
    bollinger_meanrev:'boll',sma_crossover:'sma',rsi_reversion:'rsi',breakout:'brk',
    rotation_dualmom:'rotate',dual_momentum:'dualmom',
    rotation_equity:'rot-eq',rotation_allasset:'rot-all',rotation_etf:'rot-etf'};
  return tk+'·'+(m[st]||st.replace(/_/g,''));
}
function metric(s){return sortKey==='ret'?s.total_return_pct:(sortKey==='calmar'?s.calmar:s.sharpe);}
function metricStr(s){return sortKey==='ret'?fmt(s.total_return_pct)+'%':num(metric(s))+(sortKey==='sharpe'?'':'');}

/* ---------- left tree ------------------------------------------------------ */
function passFilter(s){
  if(filt==='win'&&s.total_return_pct<=0)return false;
  if(filt==='lose'&&s.total_return_pct>0)return false;
  if(query){const h=(s.ticker+' '+s.strategy+' '+(s.name||'')+' '+s.param_str).toLowerCase();
    if(!h.includes(query))return false;}
  return true;
}
function render(){
  const L=document.getElementById('list');L.innerHTML='';
  const items=DATA.filter(passFilter);
  // group: portfolios first, then asset class -> ticker
  const ports=items.filter(s=>s.kind==='portfolio');
  const strat=items.filter(s=>s.kind!=='portfolio');
  if(ports.length){
    L.appendChild(sec('Combined Portfolios'));
    ports.sort((a,b)=>(saved.has(b.name)-saved.has(a.name))||metric(b)-metric(a))
      .forEach(p=>L.appendChild(stratRow(p,true)));
  }
  const byClass={};
  strat.forEach(s=>{(byClass[s.asset_class]=byClass[s.asset_class]||{});
    (byClass[s.asset_class][s.ticker]=byClass[s.asset_class][s.ticker]||[]).push(s);});
  const classes=Object.keys(byClass).sort((a,b)=>{
    const ia=CLASS_ORDER.indexOf(a),ib=CLASS_ORDER.indexOf(b);
    return (ia<0?99:ia)-(ib<0?99:ib);});
  classes.forEach(cls=>{
    L.appendChild(sec(cls));
    const tks=Object.keys(byClass[cls]).map(tk=>{
      const arr=byClass[cls][tk].slice().sort((a,b)=>metric(b)-metric(a));
      return {tk,arr,best:metric(arr[0])};
    }).sort((a,b)=>b.best-a.best);
    tks.forEach(({tk,arr})=>{
      const open=openTk.has(tk);
      const row=document.createElement('div');row.className='tk-row'+(open?' open':'');
      row.tabIndex=0;row.setAttribute('role','button');
      const best=arr[0];
      row.innerHTML=`<span class="chev">▶</span><span class="tk-name">${tk}</span>`+
        `<span class="tk-right"><span class="tk-count">${arr.length}</span>`+
        `<span class="spill">S ${num(best.sharpe)}</span>`+
        `<span class="ret ${best.total_return_pct>0?'rpos':'rneg'}">${fmt(best.total_return_pct)}%</span></span>`;
      const kids=document.createElement('div');kids.className='children'+(open?' open':'');
      arr.forEach(s=>kids.appendChild(stratRow(s,false)));
      const toggle=()=>{openTk.has(tk)?openTk.delete(tk):openTk.add(tk);
        row.classList.toggle('open');kids.classList.toggle('open');};
      row.onclick=toggle;
      row.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();toggle();}};
      L.appendChild(row);L.appendChild(kids);
    });
  });
  if(!items.length)L.innerHTML='<div class="empty">No matches.</div>';
}
function sec(t){const d=document.createElement('div');d.className='sec';d.textContent=t;return d;}
function stratRow(s,isPort){
  const e=document.createElement('div');e.className='srow'+(isPort?' port':'')+(s.id===selId?' sel':'');
  e.tabIndex=0;e.setAttribute('role','button');e.dataset.id=s.id;
  const label=isPort?`<span class="strat">⬡ ${s.name}</span>`
    :`${s.ticker} <span class="strat">${s.strategy}</span>${s.bar&&s.bar!=='1d'?` <span class="bar">${s.bar}</span>`:''}`;
  const oosCls=s.oos_sharpe==null?'':(s.oos_sharpe>=1?'rpos':(s.oos_sharpe<0?'rneg':''));
  const pm=isPort
    ? `IS S${s.is_sharpe!=null?num(s.is_sharpe):'—'} → `
      +`<span class="${oosCls}">OOS S${s.oos_sharpe!=null?num(s.oos_sharpe):'—'}</span>`
    : (s.oos ? `${s.param_str?s.param_str+' · ':''}IS S${num(s.oos.in_sample.sharpe_daily)} → `
        +`<span class="${shClass(s.oos.out_of_sample.sharpe_daily).replace('gp','rpos').replace('gn','rneg')}">OOS S${num(s.oos.out_of_sample.sharpe_daily)}</span>`
      : `${s.param_str||'&nbsp;'} · S ${num(s.sharpe)} · Cal ${num(s.calmar)}`);
  const star=isPort
    ? `<span class="star ${saved.has(s.name)?'on':''}" title="Save / lock this portfolio so it stays" `
      +`onclick="toggleSave('${s.name}',event)">${saved.has(s.name)?'★':'☆'}</span>`
    : '';
  e.innerHTML=`<div class="info"><div class="nm">${label}</div>`+
    `<div class="pm">${pm}</div></div>`+
    `<div class="sp">${star}<span class="ret ${s.total_return_pct>0?'rpos':'rneg'}">${fmt(s.total_return_pct)}%</span></div>`;
  const sel=()=>pick(s.id);
  e.onclick=sel;
  e.onkeydown=ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();sel();}};
  return e;
}

/* ---------- right pane ----------------------------------------------------- */
function card(k,v,cls,hero){return `<div class="card${hero?' hero':''}"><div class="k">${k}</div>`+
  `<div class="v ${cls||''}">${v}</div></div>`;}
function cardsHTML(st){
  const ret=st.total_return_pct||0, dd=st.max_drawdown_pct||0;
  return card('Sharpe',num(st.sharpe_daily||0),(st.sharpe_daily||0)>=1?'rpos':'',true)+
    card('Calmar',num(st.calmar||0),(st.calmar||0)>=1?'rpos':'',true)+
    card('Total Return',fmt(ret)+'%',ret>0?'rpos':'rneg')+
    card('CAGR',fmt(st.cagr_pct||0)+'%',(st.cagr_pct||0)>0?'rpos':'rneg')+
    card('Max DD',fmt(dd)+'%','rneg')+
    card('Win Rate',(st.win_rate_pct==null?'—':st.win_rate_pct+'%'))+
    card('Trades',st.num_trades==null?'—':st.num_trades)+
    card('Avg R',st.avg_r_multiple==null?'—':fmt(st.avg_r_multiple),(st.avg_r_multiple||0)>0?'rpos':'rneg');
}
function shClass(v){return v==null?'':(v>=1?'gp':(v<0?'gn':''));}
function portToggle(s,w){
  const mk=(win,lab)=> s.views[win]
    ? `<button class="vbtn${w===win?' on':''}" onclick="setPortView('${s.id}','${win}')">${lab}</button>`:'';
  return `<span class="vtog">${mk('in-sample','In-Sample')}${mk('out-of-sample','Out-of-Sample')}</span>`;
}
function setPortView(id,win){portView[id]=win;pick(id);}

function pick(id){
  selId=id;
  document.querySelectorAll('.srow').forEach(x=>x.classList.toggle('sel',x.dataset.id===id));
  const cur=document.querySelector('.srow.sel');if(cur)cur.scrollIntoView({block:'nearest'});
  const s=DATA.find(x=>x.id===id);if(!s)return;

  if(s.kind==='portfolio'){
    const wins=Object.keys(s.views||{});
    let w=portView[s.id]||(wins.includes('in-sample')?'in-sample':wins[0]);
    portView[s.id]=w;
    const view=s.views[w], st=view.stats||{};
    const rng=(view.date_range&&view.date_range.length===2)?`${view.date_range[0]} → ${view.date_range[1]}`:'';
    document.getElementById('hd').innerHTML=`⬡ <span class="tk">${s.name}</span> <span class="params">(combined portfolio${s.param_str?' · '+s.param_str:''})</span>`;
    const isSh=s.is_sharpe, oosSh=s.oos_sharpe;
    document.getElementById('sub').innerHTML=
      portToggle(s,w)+
      `<span class="cmp">IS Sharpe <b class="${shClass(isSh)}">${isSh!=null?num(isSh):'—'}</b>`+
      ` · OOS Sharpe <b class="${shClass(oosSh)}">${oosSh!=null?num(oosSh):'—'}</b></span>`+
      `<div class="legsline">${view.bars} bars · ${rng} · ${legsSummary(view)}`+
      (w==='out-of-sample'?' · <span class="cmp warn">⚠ single OOS window (wide CI)</span>':'')+
      (saved.has(s.name)?' · <span class="cmp" style="color:var(--gold)">★ saved</span>':
        (s.cached?' · saved copy (not in current results)':''))+`</div>`;
    document.getElementById('cards').innerHTML=cardsHTML(st);
    document.getElementById('oos').innerHTML='';
    resetChart();
    drawPortfolioView(view);
    return;
  }

  const st=s.stats||{};
  const rng=(s.date_range&&s.date_range.length===2)?`${s.date_range[0]} → ${s.date_range[1]}`:'';
  document.getElementById('hd').innerHTML=`<span class="tk">${s.ticker}</span>${s.bar&&s.bar!=='1d'?' '+s.bar:''} — ${s.strategy}`+
    (s.param_str?` <span class="params">(${s.param_str})</span>`:'');
  const px=PRICES[s.price_key]||PRICES[s.ticker]||{};
  const gate=s.conformance_ok==null?'':(s.conformance_ok
    ?'<span class="badge ok" title="Truncation gate: no decision changed when the future was deleted">look-ahead check PASS</span>'
    :'<span class="badge bad" title="A past decision changed when the future was deleted — do not trust these numbers">look-ahead check FAIL</span>');
  const held=(st.overnight_holds>0)
    ?`<span class="badge bad" title="An intraday strategy should be flat by the close. Check for an unscheduled early close.">${st.overnight_holds} held overnight</span>`:'';
  document.getElementById('sub').innerHTML=`${s.bars} bars${px.intraday?' (intraday)':''} · ${rng}${gate}${held}`;
  document.getElementById('cards').innerHTML=cardsHTML(st);
  document.getElementById('oos').innerHTML=oosHTML(s);
  resetChart();
  if(px.intraday)drawIntraday(s,px);else drawChart(s);
}

/* ---------- in-sample vs out-of-sample ------------------------------------- */
function oosHTML(s){
  const o=s.oos;if(!o)return '';
  const a=o.in_sample,b=o.out_of_sample;
  const row=(k,f)=>`<tr><td>${k}</td><td>${f(a)}</td><td class="o">${f(b)}</td></tr>`;
  const ret=x=>`<span class="${x.total_return_pct>0?'rpos':'rneg'}">${fmt(x.total_return_pct)}%</span>`;
  const v=o.verdict||'', cls=/^Held/.test(v)?'good':(/^(Did not|Weakened)/.test(v)?'bad':'');
  return `<div class="oos"><div class="oos-h">In-sample vs out-of-sample<span>split ${o.split_date} · `+
    `out-of-sample = the most recent days, held back</span></div>`+
    `<table><tr><th></th><th>In-sample</th><th class="o">Out-of-sample</th></tr>`+
    row('Dates',x=>(x.date_range||[])[0].slice(0,10)+' → '+(x.date_range||[])[1].slice(0,10))+
    row('Trades',x=>x.num_trades)+row('Return',ret)+
    row('Sharpe',x=>num(x.sharpe_daily))+row('Max DD',x=>fmt(x.max_drawdown_pct)+'%')+
    row('Win rate',x=>x.win_rate_pct+'%')+`</table>`+
    `<div class="oos-side"><div class="oos-v ${cls}">${v}</div>`+
    (o.efficiency!=null?`<div class="oos-n">Efficiency (OOS Sharpe ÷ IS Sharpe): ${num(o.efficiency)}. Around 0.5–1 is healthy.</div>`:'')+
    (o.settings_tried>1?`<div class="oos-w">⚠ ${o.settings_tried} different settings have been checked against this out-of-sample window, so it is no longer truly unseen. Choose settings from the in-sample column.</div>`:'')+
    `</div></div>`;
}
function oosShade(s,xEnd){ // shaded out-of-sample region + label, for any Plotly date axis
  const o=s.oos;if(!o||!xEnd)return {shapes:[],annotations:[]};
  return {shapes:[{type:'rect',xref:'x',yref:'paper',x0:o.split_date,x1:xEnd,y0:0,y1:1,
      fillcolor:'rgba(255,194,75,.07)',line:{width:0},layer:'below'},
    {type:'line',xref:'x',yref:'paper',x0:o.split_date,x1:o.split_date,y0:0,y1:1,
      line:{color:'rgba(255,194,75,.55)',width:1,dash:'dot'}}],
    annotations:[{xref:'x',yref:'paper',x:o.split_date,y:1,xanchor:'left',yanchor:'bottom',
      text:' out-of-sample →',showarrow:false,font:{size:10,color:GOLD,family:MONO}}]};
}

/* ---------- chart lifecycle ------------------------------------------------ */
let LWC=null, iNav=null;
function resetChart(){
  const c=document.getElementById('chart');
  if(LWC){LWC.remove();LWC=null;}
  iNav=null;
  c.querySelectorAll('.js-plotly-plot').forEach(el=>Plotly.purge(el));
  if(c.classList.contains('js-plotly-plot'))Plotly.purge(c);
  c.innerHTML='';c.classList.remove('intra');
}
document.addEventListener('keydown',e=>{
  if(!iNav||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return;
  if(e.key==='ArrowLeft'){e.preventDefault();iNav(-1);}
  else if(e.key==='ArrowRight'){e.preventDefault();iNav(1);}
});

/* ---------- intraday chart (TradingView Lightweight Charts) ---------------- */
// Every bar is embedded, but the chart only draws what is on screen, so scrolling a
// year of 5-minute bars stays smooth. Opens on one session; ◀ ▶ (or the arrow keys)
// step a day, the zoom buttons widen the window, and clicking the equity curve jumps there.
function tsec(iso){return Math.floor(Date.parse(iso.slice(0,19)+'Z')/1000);}
function dayStr(t){return new Date(t*1000).toISOString().slice(0,10);}
function drawIntraday(s,p){
  const c=document.getElementById('chart');c.classList.add('intra');
  c.innerHTML=`<div class="ibar">`+
    `<button class="ib" id="dPrev" title="Previous session (← key)">◀</button>`+
    `<select class="sel" id="dSel" aria-label="Session"></select>`+
    `<button class="ib" id="dNext" title="Next session (→ key)">▶</button><span class="isep"></span>`+
    `<span class="vtog" id="zoomTog">${['1D','1W','1M','All'].map(z=>`<button class="vbtn" data-z="${z}">${z}</button>`).join('')}</span>`+
    `<span class="ileg" id="ileg"></span></div>`+
    `<div id="lwc"></div><div id="daytr"></div><div id="eqplot"></div>`+
    `<div class="attrib">Price chart: <a href="https://www.tradingview.com/" target="_blank" rel="noopener">TradingView Lightweight Charts™</a></div>`;

  // sessions = runs of bars on the same calendar date
  const T=p.t, n=T.length, sStart=[], sEnd=[], sDay=[], first=new Uint8Array(n);
  for(let i=0;i<n;i++){const d=Math.floor(T[i]/86400);
    if(!i||d!==Math.floor(T[i-1]/86400)){if(i)sEnd.push(i-1);sStart.push(i);sDay.push(dayStr(T[i]));first[i]=1;}}
  sEnd.push(n-1);
  const byDay={};(s.trades||[]).forEach(tr=>{const d=tr.entry_date.slice(0,10);(byDay[d]=byDay[d]||[]).push(tr);});
  const split=s.oos&&s.oos.split_date;
  const sel=document.getElementById('dSel');
  sel.innerHTML=sDay.map((d,k)=>{const m=(byDay[d]||[]).length;
    return `<option value="${k}">${d}${m?`  • ${m} trade${m>1?'s':''}`:''}${split&&d>=split?'  · OOS':''}</option>`;}).join('');

  LWC=LightweightCharts.createChart(document.getElementById('lwc'),{autoSize:true,
    layout:{background:{type:'solid',color:'#0c121b'},textColor:TXT,fontFamily:MONO,fontSize:11},
    grid:{vertLines:{color:'#151c27'},horzLines:{color:'#151c27'}},
    rightPriceScale:{borderColor:LINE},crosshair:{mode:0},
    timeScale:{borderColor:LINE,timeVisible:true,secondsVisible:false,rightOffset:3}});
  const cs=LWC.addCandlestickSeries({upColor:G,downColor:R,borderUpColor:G,borderDownColor:R,wickUpColor:G,wickDownColor:R,
    priceLineVisible:false,lastValueVisible:false}); // the dataset's final price is noise when viewing an older day
  const bars=new Array(n);
  for(let i=0;i<n;i++)bars[i]={time:T[i],open:p.open[i],high:p.high[i],low:p.low[i],close:p.close[i]};
  cs.setData(bars);
  let leg='';
  (s.overlays||[]).forEach(o=>{const v=p.ov[o.id];if(!v)return;
    const band=/σ/.test(o.label), dashed=/range/.test(o.label);
    const ls=LWC.addLineSeries({color:o.color,lineWidth:band?1:2,lineStyle:dashed?2:0,
      priceLineVisible:false,lastValueVisible:false,crosshairMarkerVisible:false});
    // A line series joins every point and colors each segment by its starting point, so
    // the last point before a new session (or a gap) is transparent: lines break between days.
    const pts=new Array(n), HIDE='rgba(0,0,0,0)';
    for(let i=0;i<n;i++){
      if(v[i]==null){pts[i]={time:T[i]};continue;}
      const brk=i===n-1||first[i+1]||v[i+1]==null;
      pts[i]={time:T[i],value:v[i],color:brk?HIDE:o.color};}
    ls.setData(pts);
    leg+=`<span><i style="background:${o.color}"></i>${o.label}</span>`;});
  leg+=`<span style="color:#00e676">▲ long</span><span style="color:#ff4d6d">▼ short</span><span>● exit</span>`;
  document.getElementById('ileg').innerHTML=leg;
  const mk=[];
  (s.trades||[]).forEach(tr=>{const L=(tr.side||1)>0;
    mk.push({time:tsec(tr.entry_date),position:L?'belowBar':'aboveBar',color:L?'#00e676':'#ff4d6d',
      shape:L?'arrowUp':'arrowDown',text:(L?'Long ':'Short ')+tr.entry_price});
    mk.push({time:tsec(tr.exit_date),position:L?'aboveBar':'belowBar',color:tr.return_pct>0?'#2fd49d':'#f26d78',
      shape:'circle',text:fmt(tr.return_pct)+'%'+(tr.exit_reason?' '+tr.exit_reason:'')});});
  mk.sort((a,b)=>a.time-b.time);cs.setMarkers(mk);

  // equity curve (one point per session) with the out-of-sample region shaded
  const ex=s.equity.dates, sh=oosShade(s,ex[ex.length-1]);
  const eqLayout=Object.assign(baseLayout(),{margin:{l:58,r:18,t:18,b:26},showlegend:false,hovermode:'x',
    xaxis:Object.assign({},GRIDX),yaxis:pctAxis(Object.assign({title:{text:'Return (%)',font:{size:11,color:DIM}}},GRIDY)),
    shapes:sh.shapes,annotations:sh.annotations});
  const eqTr=returnTraces(ex,s.equity.values,(s.stats||{}).starting_capital,null,'Return');
  eqTr[2].hovertemplate='%{x|%Y-%m-%d}  %{y:+.2f}%<extra>click to view this day</extra>';
  Plotly.newPlot('eqplot',eqTr,eqLayout,{responsive:true,displayModeBar:false});
  const eqEl=document.getElementById('eqplot');
  eqEl.on('plotly_click',ev=>{const d=String(ev.points[0].x).slice(0,10), k=sDay.indexOf(d);if(k>=0){cur=k;show(true);}});

  let cur=sStart.length-1, zoom='1D';
  for(let k=sDay.length-1;k>=0;k--)if(byDay[sDay[k]]){cur=k;break;} // open on the latest trading day with a trade
  const span={'1D':1,'1W':5,'1M':21};
  function dayTrades(){
    const d=sDay[cur], list=byDay[d]||[];
    const head=`<div class="dh">${d}${split&&d>=split?' · out-of-sample':''} — ${list.length} trade${list.length===1?'':'s'}</div>`;
    if(!list.length){document.getElementById('daytr').innerHTML=head;return;}
    document.getElementById('daytr').innerHTML=head+`<table><tr><th>Side</th><th>Entry</th><th>Exit</th><th>Exit reason</th><th>Return</th><th>R</th></tr>`+
      list.map(t=>`<tr><td style="color:${(t.side||1)>0?'#00e676':'#ff4d6d'}">${(t.side||1)>0?'Long':'Short'}</td>`+
        `<td>${t.entry_date.slice(11,16)} @ ${t.entry_price}</td><td>${t.exit_date.slice(11,16)} @ ${t.exit_price}</td>`+
        `<td>${t.exit_reason||''}</td><td class="${t.return_pct>0?'rpos':'rneg'}">${fmt(t.return_pct)}%</td><td>${num(t.r_multiple)}</td></tr>`).join('')+`</table>`;
  }
  function markDay(){
    const d=sDay[cur];
    Plotly.relayout('eqplot',{shapes:sh.shapes.concat([{type:'line',xref:'x',yref:'paper',x0:d,x1:d,y0:0,y1:1,
      line:{color:'rgba(231,237,244,.35)',width:1}}])});
  }
  function show(rezoom){
    cur=Math.max(0,Math.min(sStart.length-1,cur));
    sel.value=String(cur);
    document.querySelectorAll('#zoomTog .vbtn').forEach(b=>b.classList.toggle('on',b.dataset.z===zoom));
    if(rezoom){
      if(zoom==='All')LWC.timeScale().fitContent();
      else{const a=Math.max(0,cur-span[zoom]+1);
        LWC.timeScale().setVisibleLogicalRange({from:sStart[a]-3,to:sEnd[cur]+0.5});}
    }
    dayTrades();markDay();
  }
  // panning by hand: the session at the right edge of the view becomes the current one
  let panTimer=null;
  LWC.timeScale().subscribeVisibleLogicalRangeChange(r=>{
    if(!r)return;clearTimeout(panTimer);
    panTimer=setTimeout(()=>{const i=Math.max(0,Math.min(n-1,Math.floor(r.to)));
      let k=cur;while(k<sStart.length-1&&sStart[k+1]<=i)k++;while(k>0&&sStart[k]>i)k--;
      if(k!==cur){cur=k;show(false);}},120);});
  iNav=step=>{cur+=step;show(true);};
  document.getElementById('dPrev').onclick=()=>iNav(-1);
  document.getElementById('dNext').onclick=()=>iNav(1);
  sel.onchange=()=>{cur=+sel.value;show(true);};
  document.querySelectorAll('#zoomTog .vbtn').forEach(b=>b.onclick=()=>{zoom=b.dataset.z;show(true);});
  show(true);
}

/* ---------- axis builder (variable stacked panels) ------------------------- */
const GRIDY={gridcolor:'#1a2230',zerolinecolor:'#243042',color:DIM,tickfont:{family:MONO,size:10,color:DIM}};
const GRIDX={gridcolor:'#1a2230',zerolinecolor:'#1a2230',color:DIM,tickfont:{family:MONO,size:10,color:DIM}};
function buildAxes(panels){ // panels top->bottom: {key,h,title}
  const gap=0.07,n=panels.length,tot=panels.reduce((a,p)=>a+p.h,0),usable=1-gap*(n-1);
  const layout={},ax={};let top=1;
  panels.forEach((p,i)=>{
    const h=usable*p.h/tot, bot=Math.max(top-h,0);
    const xa=i?'xaxis'+(i+1):'xaxis', ya=i?'yaxis'+(i+1):'yaxis';
    layout[ya]=Object.assign({domain:[bot,top],title:{text:p.title||'',font:{size:11,color:DIM}}},GRIDY);
    layout[xa]=Object.assign({domain:[0,1],showticklabels:i===n-1,rangeslider:{visible:false}},GRIDX);
    if(i){layout[xa].matches='x';layout[xa].anchor=ya;}else{layout[xa].anchor='y';}
    ax[p.key]={x:i?'x'+(i+1):'x',y:i?'y'+(i+1):'y'};
    top=bot-gap;
  });
  return {layout,ax};
}
function baseLayout(){return{paper_bgcolor:PAPER,plot_bgcolor:PLOT,font:{color:TXT,family:MONO,size:11},
  margin:{l:58,r:18,t:30,b:26},showlegend:true,hovermode:'x unified',
  legend:{bgcolor:'rgba(12,18,27,.65)',bordercolor:LINE,borderwidth:1,orientation:'h',y:1.06,x:0,font:{size:11,color:TXT}},
  hoverlabel:{bgcolor:'#10151e',bordercolor:LINE,font:{family:MONO,size:11,color:'#e7edf4'}}};}

/* ---------- equity as % return from the start ------------------------------ */
// Curves are plotted as cumulative % return, so every one starts on the 0% line no
// matter what the starting capital was. Gains fill green above it, losses red below.
function pctReturn(values,base){base=base||values[0]||1;return values.map(v=>+((v/base-1)*100).toFixed(3));}
function returnTraces(x,values,base,A,name){
  const y=pctReturn(values,base);
  const up=y.map(v=>Math.max(v,0)), dn=y.map(v=>Math.min(v,0));
  const ax=A?{xaxis:A.x,yaxis:A.y}:{};
  return [
    Object.assign({type:'scatter',mode:'lines',x,y:up,line:{width:0},fill:'tozeroy',
      fillcolor:'rgba(47,212,157,.13)',hoverinfo:'skip',showlegend:false},ax),
    Object.assign({type:'scatter',mode:'lines',x,y:dn,line:{width:0},fill:'tozeroy',
      fillcolor:'rgba(242,109,120,.15)',hoverinfo:'skip',showlegend:false},ax),
    Object.assign({type:'scatter',mode:'lines',x,y,line:{color:BLUE,width:1.8},name,
      hovertemplate:'%{x|%Y-%m-%d}  %{y:+.2f}%<extra></extra>'},ax)];
}
function pctAxis(yaxis){return Object.assign(yaxis,{ticksuffix:'%',zeroline:true,zerolinecolor:'#56627a',zerolinewidth:1.5});}

/* ---------- single-strategy chart with strategy-specific overlays ---------- */
function drawChart(s){
  const p=PRICES[s.price_key]||PRICES[s.ticker]||{}, hasPrice=p.dates&&p.dates.length;
  const pr=s.params||{}, strat=s.strategy, traces=[];
  // does this strategy want a dedicated oscillator panel?
  let osc=null;
  if(strat==='rsi_reversion')osc='rsi';
  else if(strat.indexOf('vol_')===0||strat.indexOf('vol_target')===0||strat.indexOf('vol_gate')===0)osc='vol';
  const panels=[];
  if(hasPrice){panels.push({key:'price',h:osc?2.4:3,title:'Price ($)'});
    if(osc)panels.push({key:'osc',h:1,title:osc==='rsi'?'RSI':'Realized Vol %'});}
  panels.push({key:'eq',h:hasPrice?1.3:3,title:'Return (%)'});
  const {layout,ax}=buildAxes(panels);
  Object.assign(layout,baseLayout());

  if(hasPrice){
    const A=ax.price, x=p.dates;
    traces.push({type:'candlestick',x,open:p.open,high:p.high,low:p.low,close:p.close,
      increasing:{line:{color:G}},decreasing:{line:{color:R}},name:'Price',xaxis:A.x,yaxis:A.y,showlegend:false});
    // ---- strategy-specific price overlays ----
    if(strat==='sma_crossover'){
      const f=pget(pr,['fast'],20),sl=pget(pr,['slow'],50);
      line(traces,x,sma(p.close,f),GOLD,'SMA '+f,A);line(traces,x,sma(p.close,sl),ORANGE,'SMA '+sl,A);
    }else if(strat==='bollinger_meanrev'){
      const pd=pget(pr,['period','length','window'],20),k=pget(pr,['num_std','std','k'],2);
      const mid=sma(p.close,pd),sd=rstd(p.close,pd);
      const up=mid.map((m,i)=>m==null?null:m+k*sd[i]),lo=mid.map((m,i)=>m==null?null:m-k*sd[i]);
      line(traces,x,up,'rgba(180,140,255,.55)','Upper band',A);
      band(traces,x,lo,'Lower band',A,'rgba(180,140,255,.10)');
      line(traces,x,mid,PURPLE,'Mid (SMA'+pd+')',A,1);
    }else if(strat==='donchian_trend'){
      const eL=pget(pr,['entry_lookback','entry','lookback','n'],55),xL=pget(pr,['exit_lookback','exit','m'],20);
      line(traces,x,priorHigh(p.high,eL),GOLD,'Donchian high '+eL,A,1.3,'hv');
      line(traces,x,priorLow(p.low,xL),'#7fb2ff','Donchian low '+xL,A,1.3,'hv');
    }else if(strat==='breakout'){
      const lb=pget(pr,['lookback','n'],20);
      line(traces,x,priorHigh(p.high,lb),GOLD,'Breakout high '+lb,A,1.3,'hv');
    }else if(osc==='vol'){
      const tp=pget(pr,['trend_period','trend','sma','ema'],100);
      line(traces,x,ema(p.close,tp),ORANGE,'EMA '+tp+' (trend)',A);
    }else if(strat==='dual_momentum'){
      const sp=pget(pr,['sma','trend_period'],200);line(traces,x,sma(p.close,sp),ORANGE,'SMA '+sp,A);
    }else if(strat==='anchored_vwap_trend'){
      const lb=pget(pr,['swing_lookback'],10),ts=pget(pr,['trend_sma'],50);
      line(traces,x,avwapSwing(p.high,p.low,p.close,p.volume,lb),GOLD,'Anchored VWAP (swing '+lb+')',A,1.6);
      if(ts>0)line(traces,x,sma(p.close,ts),ORANGE,'SMA '+ts+' (trend gate)',A,1);
    }
    // entry/exit markers — placed in CLEAR SPACE (buys below the bar's low, sells above the
    // high) in VIVID distinct colors with a dark outline, so they never blend into the candles.
    let _pmin=1e18,_pmax=-1e18;
    for(let i=0;i<p.low.length;i++){if(p.low[i]<_pmin)_pmin=p.low[i];if(p.high[i]>_pmax)_pmax=p.high[i];}
    const moff=(_pmax-_pmin)*0.022||0;
    const loAt={},hiAt={};for(let i=0;i<x.length;i++){loAt[x[i]]=p.low[i];hiAt[x[i]]=p.high[i];}
    const dkey=d=>(d||'').slice(0,10);
    const et=(s.trades||[]).filter(t=>t.entry_date), xt=(s.trades||[]).filter(t=>t.exit_date);
    if(et.length)traces.push({type:'scatter',mode:'markers',name:'▲ Buy',
      x:et.map(t=>t.entry_date),
      y:et.map(t=>{const lo=loAt[dkey(t.entry_date)];return (lo!=null?lo:t.entry_price)-moff;}),
      marker:{symbol:'triangle-up',size:12,color:'#00e676',line:{color:'#06131f',width:1.5}},
      text:et.map(t=>'Buy $'+t.entry_price),hovertemplate:'%{text}<extra></extra>',xaxis:A.x,yaxis:A.y});
    if(xt.length)traces.push({type:'scatter',mode:'markers',name:'▼ Sell',
      x:xt.map(t=>t.exit_date),
      y:xt.map(t=>{const hi=hiAt[dkey(t.exit_date)];return (hi!=null?hi:t.exit_price)+moff;}),
      marker:{symbol:'triangle-down',size:12,color:'#ff4d6d',line:{color:'#06131f',width:1.5}},
      text:xt.map(t=>'Sell $'+t.exit_price),hovertemplate:'%{text}<extra></extra>',xaxis:A.x,yaxis:A.y});
    // ---- oscillator panel ----
    if(osc==='rsi'){
      const O=ax.osc, rp=pget(pr,['rsi_period','period'],14);
      line(traces,x,rsi(p.close,rp),'#c9d1d9','RSI '+rp,O,1.4);
      hline(traces,x,pget(pr,['buy_below','buy'],30),G,'buy',O);
      hline(traces,x,pget(pr,['sell_above','sell'],55),R,'sell',O);
      layout[O.y.replace('y','yaxis')]&&(layout[oscYaxis(O)].range=[0,100]);
    }else if(osc==='vol'){
      const O=ax.osc, vp=pget(pr,['vol_period','vol'],20);
      line(traces,x,realizedVol(p.close,vp),'#ffd27f','Realized vol '+vp,O,1.4);
      let cap=pget(pr,['vol_cap_pct','vol_cap','cap'],null);
      if(cap!=null){if(cap<1)cap=cap*100;else if(cap<5)cap=cap*Math.sqrt(252);hline(traces,x,cap,R,'cap',O);}
    }
  }
  // equity (always)
  const E=ax.eq;
  traces.push(...returnTraces(s.equity.dates,s.equity.values,st0(s),E,'Return'));
  pctAxis(layout[E.y==='y'?'yaxis':'yaxis'+E.y.slice(1)]);
  const sh=oosShade(s,s.equity.dates[s.equity.dates.length-1]);
  layout.shapes=sh.shapes;layout.annotations=sh.annotations;
  Plotly.newPlot('chart',traces,layout,{responsive:true,displayModeBar:false});
}
function st0(s){return (s.stats||{}).starting_capital;}
function oscYaxis(O){return O.y==='y'?'yaxis':'yaxis'+O.y.slice(1);}
function line(tr,x,y,color,name,A,w,shape){tr.push({type:'scatter',mode:'lines',x,y,
  line:{color,width:w||1.2,shape:shape||'linear'},name,xaxis:A.x,yaxis:A.y});}
function band(tr,x,y,name,A,fill){tr.push({type:'scatter',mode:'lines',x,y,line:{color:'rgba(180,140,255,.55)',width:1},
  name,fill:'tonexty',fillcolor:fill,xaxis:A.x,yaxis:A.y});}
function hline(tr,x,val,color,name,A){if(val==null)return;tr.push({type:'scatter',mode:'lines',
  x:[x[0],x[x.length-1]],y:[val,val],line:{color,width:1,dash:'dot'},name,showlegend:false,xaxis:A.x,yaxis:A.y});}

/* ---------- combined-portfolio chart -------------------------------------- */
function legsSummary(view){
  const d=view.details||{};
  const w=d.weights, legs=d.legs||d.constituents||d.members;
  let parts=[];
  if(legs)parts.push((Array.isArray(legs)?legs.length:Object.keys(legs).length)+' legs');
  if(d.scheme)parts.push(d.scheme);
  if(w){const ws=Array.isArray(w)?w:Object.entries(w).map(([k,v])=>shortLabel(k)+' '+(v*100).toFixed(0)+'%');
    parts.push(ws.slice(0,8).join('  '));}
  if(d.combos_tried!=null)parts.push(d.combos_tried+' combos tried');
  return parts.join(' · ');
}
function drawPortfolioView(view){
  const d=view.details||{};
  const corr=d.correlation||d.corr_matrix, labels=d.corr_labels||(corr&&corr.labels);
  const matrix=corr&&(corr.matrix||corr.data||Array.isArray(corr)&&corr);
  const hasCorr=Array.isArray(matrix)&&matrix.length;
  // Equity curve dominates; correlation matrix is a compact panel beneath it.
  const panels=[{key:'eq',h:3,title:'Combined return (%)'}];
  if(hasCorr)panels.push({key:'corr',h:1.35,title:''});
  const {layout,ax}=buildAxes(panels);Object.assign(layout,baseLayout());
  const traces=returnTraces(view.equity.dates,view.equity.values,(view.stats||{}).starting_capital,ax.eq,'Portfolio');
  pctAxis(layout[ax.eq.y==='y'?'yaxis':'yaxis'+ax.eq.y.slice(1)]);
  if(hasCorr){
    const labs=(labels||matrix.map((_,i)=>'#'+(i+1))).map(shortLabel);
    const hm={type:'heatmap',z:matrix,x:labs,y:labs,xaxis:ax.corr.x,yaxis:ax.corr.y,
      zmin:-1,zmax:1,xgap:2,ygap:2,
      colorscale:[[0,'#1f8f6e'],[0.4,'#0e1622'],[0.5,'#0e1622'],[0.6,'#2a1822'],[1,'#e0556a']],
      text:matrix,texttemplate:'%{z:.2f}',textfont:{family:MONO,size:10,color:'#e7edf4'},
      hovertemplate:'%{y}  ↔  %{x}<br>corr %{z:.2f}<extra></extra>',showscale:true};
    traces.push(hm);
    const xk=ax.corr.x==='x'?'xaxis':'xaxis'+ax.corr.x.slice(1);
    const yk=ax.corr.y==='y'?'yaxis':'yaxis'+ax.corr.y.slice(1);
    // Keep the matrix compact (left ~45% width) so it doesn't dwarf the equity curve.
    layout[xk].domain=[0,0.45];
    layout[xk].tickangle=-25;layout[xk].tickfont={family:MONO,size:9,color:DIM};layout[xk].showgrid=false;layout[xk].ticks='';
    layout[yk].autorange='reversed';layout[yk].tickfont={family:MONO,size:9,color:DIM};layout[yk].showgrid=false;layout[yk].ticks='';
    const yd=layout[yk].domain||[0,0.3];
    hm.colorbar={x:0.47,xanchor:'left',y:(yd[0]+yd[1])/2,yanchor:'middle',len:yd[1]-yd[0],
      thickness:7,outlinewidth:0,tickfont:{size:8,color:DIM},tickvals:[-1,0,1]};
    layout.margin={l:104,r:18,t:30,b:64};
  }
  Plotly.newPlot('chart',traces,layout,{responsive:true,displayModeBar:false});
}

/* ---------- controls ------------------------------------------------------- */
function setF(f){filt=f;[['All','all'],['Win','win'],['Lose','lose']].forEach(([id,v])=>
  document.getElementById('f'+id).classList.toggle('on',v===f));render();}
document.getElementById('q').addEventListener('input',e=>{query=e.target.value.trim().toLowerCase();render();});
document.getElementById('sortBy').addEventListener('change',e=>{sortKey=e.target.value;render();});

/* ---------- boot ----------------------------------------------------------- */
(function(){
  const n=DATA.length, strat=DATA.filter(s=>s.kind!=='portfolio'), ports=DATA.filter(s=>s.kind==='portfolio');
  const wins=strat.filter(s=>s.total_return_pct>0).length;
  const best=strat.length?strat.slice().sort((a,b)=>b.sharpe-a.sharpe)[0]:null;
  document.getElementById('summary').innerHTML = n
    ? `<b>${strat.length}</b> strateg${strat.length===1?'y':'ies'}`+
      (ports.length?` · <b>${ports.length}</b> portfolio${ports.length===1?'':'s'}`:'')+
      ` · <span class="rpos">${wins}▲</span>/<span class="rneg">${strat.length-wins}▼</span>`+
      (best?` · best Sharpe <b>${num(best.sharpe)}</b> (${best.ticker} ${best.strategy})`:'')
    : 'No results yet — run a backtest.';
  if(!n){document.getElementById('hd').textContent='No results in ./results yet.';return;}
  render();
  // auto-open + select a sensible default: best non-stale portfolio (by in-sample
  // Sharpe) if any, else the best strategy. The portfolio opens on its IS view.
  const anyLive = ports.filter(p=>!p.cached);
  const pool = anyLive.length?anyLive:ports;
  const firstPort = pool.slice().sort((a,b)=>b.sharpe-a.sharpe)[0];
  const first = firstPort || best;
  if(first){if(first.kind!=='portfolio'){openTk.add(first.ticker);render();}pick(first.id);}
})();
</script></body></html>"""


def _logo_uri() -> str:
    """The Alpha Agents logo as a data URI, so the file needs nothing beside it."""
    import base64
    if not LOGO.exists():
        return ""
    return "data:image/png;base64," + base64.b64encode(LOGO.read_bytes()).decode("ascii")


def build_html(strategies: list[dict], out_path: Path) -> None:
    # Embed each data file's candles ONCE (shared map) — keeps big sweeps small. Keyed by
    # data file, not ticker, so QQQ daily and QQQ 5-minute don't overwrite each other.
    prices: dict[str, dict] = {}
    frames: dict[str, pd.DataFrame] = {}
    for s in strategies:
        tk, key = s.get("ticker"), s.get("price_key")
        if not tk or not key:
            s.pop("_data_file", None)
            continue
        if key not in prices:
            df = _load_prices(s.get("_data_file"), tk)
            if df is not None:
                prices[key] = _price_payload(df)
                frames[key] = df
        price = prices.get(key)
        if price and price.get("intraday"):
            s["overlays"] = []
            for oid, label, color, fn in _intraday_overlays(s["strategy"], s.get("params") or {}):
                if oid not in price["ov"]:
                    try:
                        price["ov"][oid] = _series(fn(frames[key]))
                    except (ValueError, KeyError) as exc:
                        print(f"  note: no {label} overlay for {key} ({exc})")
                        continue
                s["overlays"].append({"id": oid, "label": label, "color": color})
        s.pop("_data_file", None)

    data_json = json.dumps(strategies).replace("</", "<\\/")
    prices_json = json.dumps(prices).replace("</", "<\\/")
    class_json = json.dumps(CLASS_ORDER)
    html = (PAGE
            .replace("__DATA__", data_json)
            .replace("__PRICES__", prices_json)
            .replace("__CLASSORDER__", class_json)
            .replace("__PLOTLYJS__", get_plotlyjs())
            .replace("__LWCJS__", LWC_JS.read_text(encoding="utf-8"))
            .replace("__LOGO__", _logo_uri()))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Aggregate all backtests in ./results into ONE offline dashboard HTML.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--results-dir", default="results",
                        help="Folder of backtest *.json files to aggregate.")
    parser.add_argument("--results", nargs="*",
                        help="Explicit results.json paths (overrides --results-dir).")
    parser.add_argument("--out", default="reports/dashboard.html", help="Output HTML path.")
    args = parser.parse_args(argv)

    strategies = collect_strategies(args)
    n_port = sum(1 for s in strategies if s["kind"] == "portfolio")
    n_strat = len(strategies) - n_port
    if not strategies:
        print(f"No results found in {args.results_dir or args.results}. Run a backtest first.")
    build_html(strategies, Path(args.out))
    print(f"Dashboard saved to: {args.out}  ({n_strat} strategies, {n_port} portfolios)")
    print("Open it by double-clicking — it works fully offline (no internet needed).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
