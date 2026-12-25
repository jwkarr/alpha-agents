#!/usr/bin/env python3
"""Self-contained mini backtest engine for the AI Trading Floor toolkit.

Reads ONE parquet of daily bars (kit schema: Date, Open, High, Low, Close, Volume),
runs a long-only strategy chosen via --strategy, and writes a results.json containing
the trade list, the per-bar equity curve, and summary stats. No repository imports;
the only local dependency is the sibling ``indicators.py`` for indicator math.

NO LOOK-AHEAD: every strategy turns prices into a per-bar POSITION Series — +1 (long),
-1 (short), or 0 (flat) — and the engine shifts it by one bar (``position.shift(1)``)
before trading. A position decided at the close of bar i is acted on at the OPEN of bar
i+1 — you can never trade on information you couldn't have had yet. Long vs short is
decided ENTIRELY by the strategy's own conditions; there is no engine/CLI direction
switch. (A plain boolean Series still works: it's the long-only case, True -> +1.)

Stats use the real conventions:
  * Sharpe is computed on DAILY-AGGREGATED returns of the equity curve (not per-trade),
    then annualized by sqrt(252). Per-trade Sharpe is inflated by ~sqrt(trades/day) and
    is the wrong number; this engine does it right.
  * "R" per trade = trade return / the strategy's risk-per-trade. For these long-only
    templates risk is approximated as the entry-to-stop distance where a stop exists,
    otherwise as the realized loss unit; see ``_compute_trade`` for the exact rule.

Built-in strategies (all long-only, all shift(1)):
  * sma_crossover     — long while fast SMA > slow SMA.            (--fast --slow)
  * rsi_reversion     — buy when RSI dips below --buy-below,
                        sell when RSI rises above --sell-above.    (--rsi-period --buy-below --sell-above)
  * breakout          — long while close > prior --lookback-bar high (excl. current bar). (--lookback)
  * bollinger_meanrev — buy dip < lower band inside an uptrend (Close>SMA200, RSI<35);
                        exit at mid band or 15-bar time stop; entry_low-0.5*ATR stop.
  * donchian_trend    — Turtle System 2: enter > prior 55-bar high, exit < prior 20-bar
                        low, 2*ATR initial stop.                  (--entry-window --exit-window --atr-mult)
  * vol_gate_trend    — vol-target ENTRY-GATE approx (unsized v1): EMA50>EMA200 & Close>EMA50
                        & ann.vol<0.20; 3*ATR stop.              (--ema-fast --ema-slow --vol-cap)
  * dual_momentum     — per-ticker 12-1 momentum sanity baseline (the real rotation leg is
                        the cross-sectional run_rotation.py).    (--mom-lookback --mom-skip)
  * anchored_vwap_trend — long while Close > VWAP anchored to the most recent confirmed
                        swing-pivot low (re-anchors on each new low; optional SMA trend
                        gate).                                   (--swing-lookback --trend-sma)

Strategies may return a bare boolean Series OR a (long_signal, stop_price_series) tuple;
the engine shifts BOTH by one bar (no look-ahead) and runs an intrabar stop if present.

Usage:
    python backtest.py --data data/AAPL.parquet --strategy sma_crossover --fast 20 --slow 50
    python backtest.py --data data/AAPL.parquet --strategy rsi_reversion --buy-below 30 --sell-above 55
    python backtest.py --data data/AAPL.parquet --strategy breakout --lookback 20 --out results/AAPL_breakout.json

------------------------------------------------------------------------------------
HOW TO ADD YOUR OWN STRATEGY (the extensible pattern)
------------------------------------------------------------------------------------
A strategy is ONE function that takes the price DataFrame + its params and returns a
per-bar POSITION Series aligned to df.index: +1 where its conditions say go LONG, -1
where they say go SHORT, 0 to stay flat. The side is decided ENTIRELY by the conditions
— there is NO engine/CLI direction switch and NO separate "short" version of a strategy.
(Returning a plain boolean Series still works: it's the long-only case, True -> +1.) Do
NOT shift it yourself — the engine shifts once, centrally, so no strategy can leak future
data.

1. Long-only is just a boolean (every classic template does this):

       def my_long(df: pd.DataFrame, threshold: float = 1.0) -> pd.Series:
           ema_fast = ind.ema(df["Close"], 10)
           ema_slow = ind.ema(df["Close"], 30)
           return (ema_fast > ema_slow * (1 + threshold / 100))   # bool -> long/flat

2. Long AND short from the same conditions — emit +1 / -1 / 0:

       def my_long_short(df: pd.DataFrame) -> pd.Series:
           fast, slow = ind.sma(df["Close"], 20), ind.sma(df["Close"], 50)
           pos = np.zeros(len(df), dtype=int)
           pos[(fast > slow).to_numpy()] = 1     # long while in an uptrend
           pos[(fast < slow).to_numpy()] = -1    # short while in a downtrend
           return pd.Series(pos, index=df.index)

3. Save it as its OWN file ``scripts/strategies/<name>.py`` with the function PLUS a
   ``SPEC`` (its defaults + CLI flags). It auto-registers as strategy ``<name>`` — NO edit
   to this engine, NO central list to touch:

       # scripts/strategies/my_long_short.py
       import numpy as np, pandas as pd
       import indicators as ind
       from ._spec import Param, StrategySpec

       def my_long_short(df, fast=20, slow=50):
           f, s = ind.sma(df["Close"], int(fast)), ind.sma(df["Close"], int(slow))
           pos = np.zeros(len(df), dtype=int)
           pos[(f > s).to_numpy()] = 1     # long in an uptrend
           pos[(f < s).to_numpy()] = -1    # short in a downtrend
           return pd.Series(pos, index=df.index)

       SPEC = StrategySpec(my_long_short, {"fast": 20, "slow": 50}, params=[
           Param("--fast", "fast", int, "my_long_short: fast SMA"),
           Param("--slow", "slow", int, "my_long_short: slow SMA"),
       ])

That's it — ``backtest.py --strategy my_long_short`` (and run_pipeline / run_universe / the
dashboard) all pick it up automatically. The engine executes whatever position the conditions
emit (next-open fills, long OR short mark-to-market, side-aware stops). Full guide +
the "from a video/article/screenshot" workflow: scripts/strategies/README.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import numpy as np
import pandas as pd

# Import the sibling indicators module whether run as a script or imported.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import indicators as ind  # noqa: E402

SCHEMA_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]
TRADING_DAYS = 252

# Strategy templates live one-per-file in ``strategies/`` and auto-register — see
# strategies/__init__.py. STRATEGIES maps name -> StrategySpec; ALL_PARAMS is the set of
# CLI flags they expose. Add a strategy by dropping a <name>.py in that folder (no edit here).
from strategies import ALL_PARAMS, STRATEGIES, Param, SignalFn, StrategySpec  # noqa: E402,F401


def split_signal_stop(
    fn_output: (
        pd.Series
        | tuple[pd.Series, pd.Series | None]
        | tuple[pd.Series, pd.Series | None, pd.Series | None]
    ),
) -> tuple[pd.Series, pd.Series | None, pd.Series | None]:
    """Normalize a strategy's return into (long_signal, stop_or_None, target_or_None).

    A strategy may return any of:
      * a bare boolean/position Series                         -> no stop, no target
      * a ``(signal, stop)`` tuple                             -> stop, no target
      * a ``(signal, stop, target)`` tuple                     -> stop AND target
    This lets stop-only strategies (Bollinger, Donchian), signal-only built-ins, and the
    intraday target strategies (ORB, gap) coexist through one code path. ``stop`` and/or
    ``target`` may individually be ``None`` inside a tuple (e.g. a target with no stop).
    """
    if isinstance(fn_output, tuple):
        if len(fn_output) == 3:
            signal, stop, target = fn_output
            return signal, stop, target
        signal, stop = fn_output
        return signal, stop, None
    return fn_output, None, None


# ---------------------------------------------------------------------------
# The engine: turn a POSITION Series (+1 long / -1 short / 0 flat) into trades,
# equity, and stats. A boolean Series is accepted as the long-only case (True -> +1).
# ---------------------------------------------------------------------------


def simulate(
    df: pd.DataFrame,
    position: pd.Series,
    capital: float,
    stop: pd.Series | None = None,
    target: pd.Series | None = None,
) -> dict:
    """Run an all-in simulation with next-bar-open execution from a POSITION series.

    ``position`` is the strategy's per-bar intent and is the ONLY thing that decides
    the side: ``+1`` = long, ``-1`` = short, ``0`` = flat. A boolean Series is accepted
    as the long-only case (True -> +1, False -> 0), so every classic long template keeps
    working unchanged. Direction is never chosen by the engine or the CLI — a strategy's
    own conditions emit the sign (``if long-conditions: +1; elif short-conditions: -1;
    else 0``).

    NO LOOK-AHEAD: the series is shifted one bar here (the single, central guard) — the
    value at bar i means "hold this position during bar i+1", filled at bar i+1's OPEN.
    When the target side changes the engine exits at the next open and, if the new side
    is nonzero, opens it the SAME bar (a +1 -> -1 flip closes the long and opens the
    short at one open).

    Mark-to-market: a long marks at ``shares*price``; a short at
    ``entry_equity + shares*(entry_px - price)`` (it gains as price falls).

    INTRABAR STOP (optional): ``stop`` is a per-bar Series of stop-PRICE levels
    (NaN = none), read ``shift(1)`` like the position; the level captured on the entry
    bar is held FIXED. A LONG stop sits BELOW entry and fires when ``Low <= stop`` (fill
    ``min(stop, Open)``); a SHORT stop sits ABOVE entry and fires when ``High >= stop``
    (fill ``max(stop, Open)``) — a gap-through never fills better than the level. A stop
    on the wrong side of entry is skipped (``inverted_stop_skips``), never a fake win. If
    a stop and a side change want the same bar, the stop (worse) wins, counted in
    ``ambiguous_stop_bars``. With ``stop=None`` and a boolean signal this is byte-identical
    to the original long-only engine.

    INTRABAR TARGET (optional): ``target`` is a per-bar Series of target-PRICE levels
    (NaN = none), read ``shift(1)`` exactly like ``stop``; the level captured on the entry
    bar is held FIXED. A LONG target sits ABOVE entry and fires when ``High >= target``
    (fill ``max(target, Open)`` — a gap-up fills at the better open, never worse than the
    level); a SHORT target sits BELOW entry and fires when ``Low <= target`` (fill
    ``min(target, Open)``). A target on the WRONG side of entry is skipped
    (``inverted_target_skips``), never a fake win. When the SAME bar hits both the stop and
    the target the STOP (worse) is taken and counted in ``ambiguous_stop_target_bars``
    (CONVENTIONS §6); a target that coincides with a side change wins (it's the realized
    exit, ``exit_reason="target"``). With ``target=None`` this path is inert and the engine
    is byte-identical to before.
    """
    # Signed target position, shifted one bar. Booleans collapse to the long-only case
    # (True -> +1, False -> 0); any nonzero magnitude is normalized to all-in (sign).
    shifted = pd.to_numeric(position.shift(1), errors="coerce").fillna(0.0).to_numpy()
    target_pos = np.sign(shifted).astype(int)
    if stop is not None:
        stop_arr = stop.shift(1).to_numpy(dtype=float)  # stop level governing each bar
    else:
        stop_arr = np.full(len(df), np.nan)
    if target is not None:
        target_arr = target.shift(1).to_numpy(dtype=float)  # target level governing each bar
    else:
        target_arr = np.full(len(df), np.nan)
    open_px = df["Open"].to_numpy(dtype=float)
    high_px = df["High"].to_numpy(dtype=float)
    low_px = df["Low"].to_numpy(dtype=float)
    close_px = df["Close"].to_numpy(dtype=float)
    dates = pd.to_datetime(df["Date"])

    equity = float(capital)
    shares = 0.0
    side = 0                       # current side: +1 long, -1 short, 0 flat
    entry_i = 0
    entry_px = 0.0
    entry_equity = float(capital)  # equity at entry (baseline for short mark-to-market)
    stop_at_entry = np.nan         # fixed initial stop level for the live trade
    target_at_entry = np.nan       # fixed profit-target level for the live trade

    trades: list[dict] = []
    equity_curve: list[dict] = []
    ambiguous_stop_bars = 0
    inverted_stop_skips = 0
    ambiguous_stop_target_bars = 0
    inverted_target_skips = 0

    for i in range(len(df)):
        # --- Exit path first: a stop, a target, or a change in the target side closes ---
        if side != 0:
            want_side_change = target_pos[i] != side
            if np.isnan(stop_at_entry):
                stop_hit = False
            elif side > 0:
                stop_hit = low_px[i] <= stop_at_entry    # long stop is BELOW entry
            else:
                stop_hit = high_px[i] >= stop_at_entry   # short stop is ABOVE entry

            if np.isnan(target_at_entry):
                target_hit = False
            elif side > 0:
                target_hit = high_px[i] >= target_at_entry   # long target is ABOVE entry
            else:
                target_hit = low_px[i] <= target_at_entry    # short target is BELOW entry

            if stop_hit and want_side_change:
                ambiguous_stop_bars += 1  # stop + side change want this bar -> WORSE (stop)
            if stop_hit and target_hit:
                ambiguous_stop_target_bars += 1  # both targets want this bar -> WORSE (stop)

            if stop_hit:
                # Stop wins over a same-bar target (worse outcome) and over a side change.
                # Gap-through fills at the open, never better than the stop level.
                exit_px = min(stop_at_entry, open_px[i]) if side > 0 else max(stop_at_entry, open_px[i])
                equity = shares * exit_px if side > 0 else entry_equity + shares * (entry_px - exit_px)
                trades.append(_compute_trade(
                    df, dates, entry_i, i, entry_px, exit_px, side,
                    stop_at_entry=stop_at_entry, exit_reason="stop"))
                side, shares, stop_at_entry, target_at_entry = 0, 0.0, np.nan, np.nan
            elif target_hit:
                # Target is the realized exit (wins over a same-bar side change). A gap
                # through the level fills at the better open, never worse than the level.
                exit_px = max(target_at_entry, open_px[i]) if side > 0 else min(target_at_entry, open_px[i])
                equity = shares * exit_px if side > 0 else entry_equity + shares * (entry_px - exit_px)
                trades.append(_compute_trade(
                    df, dates, entry_i, i, entry_px, exit_px, side,
                    stop_at_entry=stop_at_entry, exit_reason="target"))
                side, shares, stop_at_entry, target_at_entry = 0, 0.0, np.nan, np.nan
            elif want_side_change:
                exit_px = open_px[i]
                equity = shares * exit_px if side > 0 else entry_equity + shares * (entry_px - exit_px)
                trades.append(_compute_trade(
                    df, dates, entry_i, i, entry_px, exit_px, side,
                    stop_at_entry=stop_at_entry, exit_reason="signal"))
                side, shares, stop_at_entry, target_at_entry = 0, 0.0, np.nan, np.nan

        # --- Entry path: open the target side at this bar's open if flat and target != 0 ---
        if side == 0 and target_pos[i] != 0:
            new_side = int(target_pos[i])
            entry_px = open_px[i]
            candidate_stop = stop_arr[i]
            if not np.isnan(candidate_stop):
                wrong_side = candidate_stop >= entry_px if new_side > 0 else candidate_stop <= entry_px
                if wrong_side:
                    # Stop on the wrong side of entry: skip it, don't fake a win.
                    candidate_stop = np.nan
                    inverted_stop_skips += 1
            stop_at_entry = candidate_stop
            candidate_target = target_arr[i]
            if not np.isnan(candidate_target):
                # A long target must sit ABOVE entry, a short target BELOW. A target on the
                # wrong side would fire instantly for a fake win -> skip it (mirror the stop).
                wrong_side_t = candidate_target <= entry_px if new_side > 0 else candidate_target >= entry_px
                if wrong_side_t:
                    candidate_target = np.nan
                    inverted_target_skips += 1
            target_at_entry = candidate_target
            shares = equity / entry_px if entry_px > 0 else 0.0
            entry_equity = equity
            side, entry_i = new_side, i

        # Mark-to-market the equity at this bar's close.
        if side == 0:
            bar_equity = equity
        elif side > 0:
            bar_equity = shares * close_px[i]
        else:
            bar_equity = entry_equity + shares * (entry_px - close_px[i])
        equity_curve.append(
            {"date": dates.iloc[i].isoformat(), "equity": round(float(bar_equity), 4)}
        )

    # Close any open position at the final bar's close.
    if side != 0:
        i = len(df) - 1
        exit_px = close_px[i]
        equity = shares * exit_px if side > 0 else entry_equity + shares * (entry_px - exit_px)
        trades.append(_compute_trade(
            df, dates, entry_i, i, entry_px, exit_px, side,
            stop_at_entry=stop_at_entry, exit_reason="eod"))
        equity_curve[-1]["equity"] = round(float(equity), 4)

    return {
        "trades": trades,
        "equity_curve": equity_curve,
        "final_equity": float(equity),
        "ambiguous_stop_bars": ambiguous_stop_bars,
        "inverted_stop_skips": inverted_stop_skips,
        "ambiguous_stop_target_bars": ambiguous_stop_target_bars,
        "inverted_target_skips": inverted_target_skips,
    }


def _compute_trade(
    df: pd.DataFrame,
    dates: pd.Series,
    entry_i: int,
    exit_i: int,
    entry_px: float,
    exit_px: float,
    side: int = 1,
    stop_at_entry: float = float("nan"),
    exit_reason: str = "signal",
) -> dict:
    """Build one trade record including an R-multiple and the exit reason.

    ``side`` is +1 for a long trade or -1 for a short. PnL per share is ``exit - entry``
    for a long and ``entry - exit`` for a short. When the trade had a REAL initial stop
    (``stop_at_entry`` finite), risk = the entry-to-stop distance on the correct side
    (asserted ``stop < entry`` for longs, ``stop > entry`` for shorts). Without a stop we
    fall back to the entry-bar's True-Range as a stop-free proxy for "one unit of adverse
    move" (the original template behavior).

    ``exit_reason`` is one of: "stop" (intrabar stop fired), "signal" (the target side
    changed, next-open exit), or "eod" (open position closed at the final bar). Recording
    it makes the inverted-stop tell visible: a high win-rate dominated by "stop" exits is
    the CONVENTIONS §4 red flag.
    """
    is_short = side < 0
    pnl_per_share = (entry_px - exit_px) if is_short else (exit_px - entry_px)
    if not np.isnan(stop_at_entry):
        if is_short:
            assert stop_at_entry > entry_px, (
                f"inverted short stop: stop {stop_at_entry} <= entry {entry_px}")
            risk = stop_at_entry - entry_px
        else:
            assert stop_at_entry < entry_px, (
                f"inverted long stop: stop {stop_at_entry} >= entry {entry_px}")
            risk = entry_px - stop_at_entry
    else:
        high = float(df["High"].iloc[entry_i])
        low = float(df["Low"].iloc[entry_i])
        prev_close = float(df["Close"].iloc[entry_i - 1]) if entry_i > 0 else low
        true_range = max(high - low, abs(high - prev_close), abs(low - prev_close))
        risk = true_range if true_range > 0 else max(entry_px * 0.01, 1e-9)
    return {
        "entry_index": int(entry_i),
        "exit_index": int(exit_i),
        "entry_date": dates.iloc[entry_i].isoformat(),
        "exit_date": dates.iloc[exit_i].isoformat(),
        "entry_price": round(entry_px, 4),
        "exit_price": round(exit_px, 4),
        "stop_at_entry": round(float(stop_at_entry), 4) if not np.isnan(stop_at_entry) else None,
        "side": -1 if is_short else 1,
        "exit_reason": exit_reason,
        "bars_held": int(exit_i - entry_i),
        "return_pct": round(
            ((entry_px - exit_px) / entry_px if is_short else (exit_px / entry_px - 1.0)) * 100.0, 4
        ) if entry_px else 0.0,
        "r_multiple": round(pnl_per_share / risk, 4),
    }


def _annualized_sharpe(daily_ret: pd.Series) -> float:
    """Annualized Sharpe from a daily-return series (mean/std * sqrt(252)).

    Returns 0.0 when there are too few points or zero variance — the single, shared
    definition used by the headline Sharpe AND the per-year slices so they're consistent.
    """
    if len(daily_ret) > 1 and daily_ret.std(ddof=1) > 0:
        return float(daily_ret.mean() / daily_ret.std(ddof=1) * np.sqrt(TRADING_DAYS))
    return 0.0


def compute_stats(result: dict, capital: float) -> dict:
    """Compute summary stats. Sharpe uses DAILY-aggregated equity returns."""
    trades = result["trades"]
    curve = pd.DataFrame(result["equity_curve"])
    curve["date"] = pd.to_datetime(curve["date"])

    num_trades = len(trades)
    rets = np.array([t["return_pct"] / 100.0 for t in trades], dtype=float)
    wins = int((rets > 0).sum()) if num_trades else 0
    win_rate = (wins / num_trades * 100.0) if num_trades else 0.0

    final_equity = result["final_equity"]
    total_return = (final_equity / capital - 1.0) * 100.0

    # CAGR over the actual calendar span of the equity curve.
    span_days = max((curve["date"].iloc[-1] - curve["date"].iloc[0]).days, 1)
    years = span_days / 365.25
    cagr = ((final_equity / capital) ** (1.0 / years) - 1.0) * 100.0 if years > 0 else 0.0

    # DAILY-aggregated Sharpe: aggregate equity to one value per calendar day, take the
    # day-over-day percent change, annualize. This is the correct convention.
    daily_equity = curve.set_index("date")["equity"].resample("1D").last().dropna()
    daily_ret = daily_equity.pct_change().dropna()
    sharpe = _annualized_sharpe(daily_ret)

    # Per-YEAR Sharpe (subperiod stability): annualized Sharpe of each calendar year's
    # daily returns. Years with < 60 trading days (e.g. a partial first/last year) are
    # still reported but should be read as low-confidence. This is the same daily-return
    # convention as the headline Sharpe, just sliced by calendar year.
    sharpe_by_year: dict[str, float] = {}
    for year, grp in daily_ret.groupby(daily_ret.index.year):
        sharpe_by_year[str(int(year))] = round(_annualized_sharpe(grp), 3)

    # Max drawdown from the equity curve peak.
    eq = curve["equity"].to_numpy(dtype=float)
    running_max = np.maximum.accumulate(eq)
    drawdowns = (eq - running_max) / running_max
    max_dd = float(drawdowns.min() * 100.0) if len(drawdowns) else 0.0

    avg_r = float(np.mean([t["r_multiple"] for t in trades])) if num_trades else 0.0

    # Exit-reason breakdown (visible inverted-stop tell: high WR + mostly stop exits).
    stop_exits = sum(1 for t in trades if t.get("exit_reason") == "stop")
    signal_exits = sum(1 for t in trades if t.get("exit_reason") == "signal")
    ambiguous = int(result.get("ambiguous_stop_bars", 0))
    ambiguous_pct = (ambiguous / num_trades * 100.0) if num_trades else 0.0
    target_exits = sum(1 for t in trades if t.get("exit_reason") == "target")
    ambiguous_st = int(result.get("ambiguous_stop_target_bars", 0))
    ambiguous_st_pct = (ambiguous_st / num_trades * 100.0) if num_trades else 0.0

    return {
        "num_trades": num_trades,
        "win_rate_pct": round(win_rate, 2),
        "total_return_pct": round(total_return, 2),
        "cagr_pct": round(cagr, 2),
        "sharpe_daily": round(sharpe, 3),
        "sharpe_by_year": sharpe_by_year,
        "max_drawdown_pct": round(max_dd, 2),
        "avg_r_multiple": round(avg_r, 3),
        "final_equity": round(final_equity, 2),
        "starting_capital": round(capital, 2),
        "stop_exits": stop_exits,
        "signal_exits": signal_exits,
        "target_exits": target_exits,
        "ambiguous_stop_bars": ambiguous,
        "ambiguous_stop_pct": round(ambiguous_pct, 2),
        "inverted_stop_skips": int(result.get("inverted_stop_skips", 0)),
        "ambiguous_stop_target_bars": ambiguous_st,
        "ambiguous_stop_target_pct": round(ambiguous_st_pct, 2),
        "inverted_target_skips": int(result.get("inverted_target_skips", 0)),
    }


# ---------------------------------------------------------------------------
# Automatic in-sample / out-of-sample split.
#
# Every run holds back the LAST part of the data (default 30%) as out-of-sample. The
# strategy runs ONCE over the full history (the central shift(1) means no bar sees the
# future), then the equity curve and trades are sliced by date into the two windows —
# the same no-leak slicing walkforward.py uses. The split only means something if you
# choose settings by the in-sample numbers; every look at OOS with new settings is
# counted in results/.oos_ledger.json and reported, because each look spends it.
# ---------------------------------------------------------------------------

OOS_LEDGER = Path("results") / ".oos_ledger.json"
MIN_OOS_TRADES = 30  # below this the OOS numbers are too noisy to judge


def oos_split_date(df: pd.DataFrame, oos_frac: float, oos_start: str | None = None) -> pd.Timestamp | None:
    """First session date of the out-of-sample window (None = no split).

    The split falls on a day boundary so an intraday session is never cut in half.
    """
    days = pd.to_datetime(df["Date"]).dt.normalize().drop_duplicates().reset_index(drop=True)
    if oos_start:
        start = pd.Timestamp(oos_start)
        return start if days.iloc[0] < start <= days.iloc[-1] else None
    if not 0 < oos_frac < 1 or len(days) < 10:
        return None
    return days.iloc[int(len(days) * (1 - oos_frac))]


def _window_stats(result: dict, capital: float, start: pd.Timestamp | None,
                  end: pd.Timestamp | None) -> dict:
    """compute_stats on the [start, end) slice of one full run, rebased to ``capital``."""
    curve = result["equity_curve"]
    dates = pd.to_datetime([pt["date"] for pt in curve])
    keep = np.ones(len(curve), dtype=bool)
    if start is not None:
        keep &= dates >= start
    if end is not None:
        keep &= dates < end
    idx = np.flatnonzero(keep)
    if len(idx) < 2:
        return {}
    # Baseline = equity at the close just before the window opens (or capital at the start).
    base = curve[idx[0] - 1]["equity"] if idx[0] > 0 else capital
    scale = capital / base if base else 1.0
    sub_curve = [{"date": curve[i]["date"], "equity": curve[i]["equity"] * scale} for i in idx]
    if idx[0] > 0:
        # Keep the baseline close as the first point so the window's first day counts.
        sub_curve.insert(0, {"date": curve[idx[0] - 1]["date"], "equity": float(capital)})
    lo, hi = curve[idx[0]]["date"], curve[idx[-1]]["date"]
    sub_trades = [t for t in result["trades"] if lo <= t["entry_date"] <= hi]
    stats = compute_stats({
        "trades": sub_trades,
        "equity_curve": sub_curve,
        "final_equity": sub_curve[-1]["equity"],
    }, capital)
    stats["date_range"] = [lo, hi]
    stats.pop("sharpe_by_year", None)
    return stats


def oos_verdict(is_stats: dict, oos_stats: dict) -> str:
    """One plain-English line on whether the in-sample result held out-of-sample."""
    n = oos_stats.get("num_trades", 0)
    is_sh, oos_sh = is_stats.get("sharpe_daily", 0.0), oos_stats.get("sharpe_daily", 0.0)
    if n < MIN_OOS_TRADES:
        return f"Too few out-of-sample trades ({n}) to judge; treat both numbers as noise."
    if is_sh <= 0:
        return "No in-sample edge to confirm (in-sample Sharpe is not positive)."
    if oos_sh <= 0:
        return "Did not hold: the edge disappeared out-of-sample."
    eff = oos_sh / is_sh
    if eff > 1.5:
        return (f"Out-of-sample beat in-sample by a lot ({eff:.1f}x). That is usually a "
                "friendlier market, not proof of an edge.")
    if eff >= 0.5:
        return f"Held up: out-of-sample kept {eff:.0%} of the in-sample Sharpe."
    return f"Weakened: out-of-sample kept only {eff:.0%} of the in-sample Sharpe."


def split_report(result: dict, capital: float, split: pd.Timestamp | None) -> dict | None:
    """The in-sample / out-of-sample block written into every results.json."""
    if split is None:
        return None
    is_stats = _window_stats(result, capital, None, split)
    oos_stats = _window_stats(result, capital, split, None)
    if not is_stats or not oos_stats:
        return None
    is_sh = is_stats["sharpe_daily"]
    return {
        "split_date": split.date().isoformat(),
        "in_sample": is_stats,
        "out_of_sample": oos_stats,
        "efficiency": round(oos_stats["sharpe_daily"] / is_sh, 3) if is_sh > 0 else None,
        "verdict": oos_verdict(is_stats, oos_stats),
    }


def record_oos_look(key: str, params: dict) -> int:
    """Log this parameter set against its OOS window; return how many distinct sets looked."""
    try:
        ledger = json.loads(OOS_LEDGER.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        ledger = {}
    looks = ledger.setdefault(key, [])
    sig = json.dumps(params, sort_keys=True)
    if sig not in looks:
        looks.append(sig)
    try:
        OOS_LEDGER.parent.mkdir(parents=True, exist_ok=True)
        OOS_LEDGER.write_text(json.dumps(ledger, indent=1), encoding="utf-8")
    except OSError:
        pass
    return len(looks)


def is_intraday_strategy(spec: StrategySpec) -> bool:
    """A day-trading strategy: its module ends each session with indicators.flatten_eod,
    which every intraday strategy must (CONVENTIONS.md section 7)."""
    import inspect
    try:
        return "flatten_eod(" in inspect.getsource(sys.modules[spec.fn.__module__])
    except (OSError, TypeError, KeyError):
        return False


def overnight_holds(df: pd.DataFrame, trades: list[dict]) -> int | None:
    """On intraday data, how many trades were held from one session into the next.

    None on daily data. Intraday strategies go flat before the scheduled close, so a
    nonzero count means an unscheduled early close or a strategy without flatten_eod.
    """
    days = pd.to_datetime(df["Date"]).dt.date
    if days.value_counts().median() <= 1:
        return None
    return sum(1 for t in trades if t["entry_date"][:10] != t["exit_date"][:10])


# ---------------------------------------------------------------------------
# CLI.
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run a built-in long-only strategy on one parquet of daily bars.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--data", required=True, help="Path to a <TICKER>.parquet file.")
    parser.add_argument(
        "--strategy", default="sma_crossover", choices=sorted(STRATEGIES),
        help="Which built-in strategy to run.",
    )
    parser.add_argument("--capital", type=float, default=10000.0, help="Starting capital.")
    parser.add_argument("--out", help="Output results.json path (default: ./results/<ticker>_<strategy>.json).")
    parser.add_argument("--oos-frac", type=float, default=0.3,
                        help="Hold back this fraction of the data (the most recent days) as "
                             "out-of-sample. 0 turns the split off.")
    parser.add_argument("--oos-start", help="Start the out-of-sample window on this date "
                                            "(YYYY-MM-DD) instead of using --oos-frac.")
    # Strategy params: one CLI flag per param, generated from each strategy module in
    # scripts/strategies/ (deduped across strategies that legitimately share a flag — e.g.
    # --lookback for breakout + short_breakdown, --atr-mult for donchian + vol_gate). Add a
    # strategy file and its flags appear here automatically; nothing to edit in this parser.
    for p in ALL_PARAMS:
        parser.add_argument(p.flag, dest=p.dest, type=p.type, default=None, help=p.help)
    return parser


def resolve_params(spec: StrategySpec, args: argparse.Namespace) -> dict:
    """Overlay any CLI-provided params on top of the strategy's defaults."""
    params = dict(spec.defaults)
    for key in params:
        val = getattr(args, key, None)
        if val is not None:
            params[key] = val
    return params


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    data_path = Path(args.data)
    if not data_path.exists():
        sys.exit(f"ERROR: data file not found: {data_path}")

    df = pd.read_parquet(data_path)
    if list(df.columns) != SCHEMA_COLUMNS:
        sys.exit(f"ERROR: {data_path} columns {list(df.columns)} != schema {SCHEMA_COLUMNS}")
    if len(df) < 30:
        sys.exit(f"ERROR: only {len(df)} rows — need at least 30 to backtest.")

    spec = STRATEGIES[args.strategy]
    if is_intraday_strategy(spec) and pd.to_datetime(df["Date"]).dt.date.value_counts().median() <= 1:
        sys.exit(f"ERROR: {args.strategy} is a day-trading strategy (it goes flat every close) and "
                 f"{data_path} holds daily bars. Point it at an intraday file, e.g. "
                 f"data/intraday/<TICKER>_5m.parquet.")
    params = resolve_params(spec, args)
    long_signal, stop, target = split_signal_stop(spec.fn(df, **params))

    result = simulate(df, long_signal, args.capital, stop=stop, target=target)
    stats = compute_stats(result, args.capital)
    held = overnight_holds(df, result["trades"])
    if held is not None:
        stats["overnight_holds"] = held
    split = split_report(result, args.capital,
                         oos_split_date(df, args.oos_frac, args.oos_start))

    import fetch_data
    ticker = fetch_data.ticker_from_path(data_path)
    # Intraday files are named <TICKER>_<bar>.parquet (QQQ_5m); keep the bar in the result
    # name so QQQ 5-minute and QQQ daily runs of one strategy don't overwrite each other.
    bar = data_path.stem[len(ticker) + 1:] or "1d"
    out_path = (
        Path(args.out)
        if args.out
        else Path("results") / f"{data_path.stem}_{args.strategy}.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)

    import conformance
    gate = conformance.strategy_gate(spec.fn, df, params)
    looks = (record_oos_look(f"{data_path}|{args.strategy}|{split['split_date']}", params)
             if split else 0)
    if split:
        split["settings_tried"] = looks
    payload = {
        "ticker": ticker,
        "bar": bar,
        "strategy": args.strategy,
        "params": params,
        "data_file": data_path.as_posix(),
        "bars": len(df),
        "date_range": [df["Date"].min().isoformat(), df["Date"].max().isoformat()],
        "stats": stats,
        "oos": split,
        "conformance": {
            "ok": gate["ok"],
            "n_cutoffs": gate["n_cutoffs"],
            "n_mismatch": gate["n_mismatch"],
            "mismatches": gate["mismatches"],
            "summary": gate["summary"],
        },
        "trades": result["trades"],
        "equity_curve": result["equity_curve"],
    }
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print(f"\n=== {ticker} — {args.strategy} {params} ===")
    print(f"Bars              : {len(df)}  ({df['Date'].min().date()} -> {df['Date'].max().date()})")
    print(f"Trades            : {stats['num_trades']}")
    print(f"Win rate          : {stats['win_rate_pct']:.1f}%")
    print(f"Total return      : {stats['total_return_pct']:+.2f}%")
    print(f"CAGR              : {stats['cagr_pct']:+.2f}%")
    print(f"Sharpe (daily)    : {stats['sharpe_daily']:.2f}")
    print(f"Max drawdown      : {stats['max_drawdown_pct']:.2f}%")
    print(f"Avg R / trade     : {stats['avg_r_multiple']:+.2f}")
    print(f"Final equity      : ${stats['final_equity']:,.2f}  (from ${stats['starting_capital']:,.2f})")
    if stop is not None:
        print(f"Exits stop/signal : {stats['stop_exits']} / {stats['signal_exits']}  "
              f"(ambiguous bars {stats['ambiguous_stop_bars']} = {stats['ambiguous_stop_pct']:.1f}%, "
              f"inverted-stop skips {stats['inverted_stop_skips']})")
    if held:
        print(f"Overnight holds   : {held} trade(s) crossed a session boundary. An intraday "
              f"result should have 0; check for an unscheduled early close.")
    if split:
        i_s, o_s = split["in_sample"], split["out_of_sample"]
        print(f"\n--- In-sample vs out-of-sample (split {split['split_date']}) ---")
        print(f"                     {'in-sample':>12} {'out-of-sample':>14}")
        print(f"Trades            : {i_s['num_trades']:>12} {o_s['num_trades']:>14}")
        print(f"Total return      : {i_s['total_return_pct']:>+11.2f}% {o_s['total_return_pct']:>+13.2f}%")
        print(f"Sharpe (daily)    : {i_s['sharpe_daily']:>12.2f} {o_s['sharpe_daily']:>14.2f}")
        print(f"Max drawdown      : {i_s['max_drawdown_pct']:>11.2f}% {o_s['max_drawdown_pct']:>13.2f}%")
        print(f"Verdict           : {split['verdict']}")
        if looks > 1:
            print(f"OOS looks         : {looks} different settings have now been checked against "
                  f"this out-of-sample window. Each look makes it less unseen; choose settings "
                  f"from the in-sample column only.")
        print()
    print(f"Conformance       : {gate['summary']}")
    print(f"\nResults written to: {out_path}\n")
    return 0 if gate["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
