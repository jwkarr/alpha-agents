# Alpha Agents — AI Trading Floor Brain

> **This is the master knowledge file for the Alpha Agents AI Trading Floor.**
> Any AI agent working in this repo reads this first. It contains everything needed to
> understand, operate, and extend the system without forgetting context between sessions.

---

## What This Is

A **local, historical backtesting sandbox** — a bundled Python toolkit plus an optional team
of AI quant agents that fetch data, backtest, audit, and chart trading-strategy ideas.
No live trading, no real money, no broker orders. All outputs are local files.

**Two modes:**
1. **Bundled Toolkit (primary):** Self-contained Python scripts that fetch market data, run
   backtests, and build interactive reports. Fast answers to "test idea X on ticker Y."
2. **Agent Floor (advanced):** A team of 5 specialized AI agents for deeper, multi-step
   research when ideas outgrow the built-in strategies.

---

## Architecture Overview

```
alpha-agents/
├── CLAUDE.md                    ← YOU ARE HERE (the brain)
├── SKILL.md                     ← Skill entry point & argument routing
├── CONVENTIONS.md               ← Backtest honesty rules (THE LAW)
├── CHART_RENDERER.md            ← Visual chart standard
├── INTRADAY_FUTURES.md          ← Databento futures data guide
├── tutorial.md                  ← First-time setup walkthrough
├── tutorial-intraday.md         ← Day-trading tutorial
├── .env.example                 ← API key template (Databento)
├── requirements.txt             ← pandas, numpy, matplotlib, plotly, yfinance, databento
├── templates/CLAUDE.md          ← Project guide template for user workspaces
│
├── agent-orchestrator-analyst.md  ← Team lead playbook (NOT a spawnable agent)
├── agent-data-engineer.md         ← The "doer" — codes & runs strategies
├── agent-strategy-analyst.md      ← Designs specs from ideas (no code)
├── agent-auditor.md               ← Adversarial quality gate
├── agent-chart-builder.md         ← Visualization specialist
├── agent-optimizer.md             ← Speed optimization (preserving correctness)
│
└── scripts/
    ├── README.md                ← Indicators contract & how to add your own
    ├── DATA_CONTRACT.md         ← Non-negotiable data schema
    ├── fetch_data.py            ← Yahoo Finance daily/intraday → ./data/*.parquet
    ├── fetch_databento.py       ← Databento futures (NQ/ES) → ./data/intraday/*.parquet
    ├── indicators.py            ← All indicator math (SMA, EMA, RSI, ATR, MACD, Bollinger,
    │                               VWAP, prior-period highs/lows, swing pivots, ADX, etc.)
    ├── backtest.py              ← THE ENGINE — simulate(), conformance gate, stats
    ├── conformance.py           ← Standalone truncation gate (no-look-ahead proof)
    ├── run_pipeline.py          ← One-command: fetch → backtest → dashboard refresh
    ├── run_universe.py          ← Batch: universe × strategies → IS + OOS + param grid
    ├── run_rotation.py          ← Cross-sectional monthly momentum rotation
    ├── portfolio.py             ← Combine N strategies → correlation + blend + deflated Sharpe
    ├── portfolio_walkforward.py ← Portfolio-level walk-forward validation
    ├── walkforward.py           ← Anchored multi-window OOS → per-window Sharpe + efficiency
    ├── robustness.py            ← Parameter-plateau scoring (robust vs overfit)
    ├── strategy_correlation.py  ← Cross-strategy correlation analysis
    ├── dashboard.py             ← THE HEADLINE OUTPUT — one HTML file for everything
    ├── render_chart.py          ← Dark-theme candlestick PNG
    ├── report.py                ← Interactive offline Plotly HTML per strategy
    ├── run_indicators_demo.py   ← Indicator demonstration
    │
    ├── strategies/              ← ONE FILE PER STRATEGY (auto-registered)
    │   ├── __init__.py          ← Auto-discovery loader (don't edit)
    │   ├── _spec.py             ← StrategySpec + Param contract (don't edit)
    │   │
    │   │── DAILY STRATEGIES:
    │   ├── sma_crossover.py     ← Trend: buy fast SMA > slow SMA
    │   ├── rsi_reversion.py     ← Mean-reversion: buy low RSI, sell high RSI
    │   ├── breakout.py          ← Momentum: buy new N-day highs
    │   ├── short_breakdown.py   ← Short-side: short new N-day lows
    │   ├── short_trend.py       ← Short when fast SMA < slow SMA
    │   ├── bollinger_meanrev.py ← Bollinger band mean-reversion
    │   ├── donchian_trend.py    ← Donchian channel trend-following
    │   ├── dual_momentum.py     ← Absolute + relative momentum
    │   ├── vol_gate_trend.py    ← Trend with volatility gate filter
    │   ├── ibs_reversion.py     ← Internal bar strength reversion
    │   ├── turn_of_month.py     ← Calendar-based turn-of-month effect
    │   │
    │   │── INTRADAY STRATEGIES (flat by close):
    │   ├── orb_breakout.py      ← Opening range breakout
    │   ├── orb_fade.py          ← Opening range fade (reversal)
    │   ├── vwap_meanrev.py      ← VWAP mean-reversion
    │   ├── vwap_rejection.py    ← VWAP rejection trades
    │   ├── vwap_trend_pullback.py ← VWAP trend pullback
    │   ├── gap_fill.py          ← Gap fill (bet gap closes)
    │   ├── gap_and_go.py        ← Gap continuation (bet gap runs)
    │   ├── tiny_gap_fill.py     ← Small gap fill variant
    │   ├── market_intraday_momentum.py ← Intraday momentum
    │   ├── anchored_vwap_reclaim.py    ← Anchored VWAP reclaim
    │   └── anchored_vwap_trend.py      ← Anchored VWAP trend
    │
    ├── tests/                   ← Automated test suite
    │   ├── conftest.py
    │   ├── test_conformance.py
    │   ├── test_fade_and_gap.py
    │   ├── test_fetch_databento.py
    │   ├── test_orb_breakout.py
    │   ├── test_phase0_indicators.py
    │   └── test_phase0_target.py
    │
    ├── vendor/                  ← Vendored libraries
    │   ├── lightweight-charts.standalone.production.js
    │   └── LICENSE-lightweight-charts
    │
    └── assets/
        └── alpha-agents-logo.png
```

---

## Data Contract (Non-Negotiable Schema)

Every price file MUST have exactly these columns in this order:

| Column | dtype | Notes |
|--------|-------|-------|
| `Date` | `datetime64[ms]` | Timezone-naive. Daily = date at 00:00. Intraday = bar open in **Eastern Time** |
| `Open` | `float64` | |
| `High` | `float64` | |
| `Low` | `float64` | |
| `Close` | `float64` | |
| `Volume` | `float64` | Yes, float — cast it |

**Structural rules:**
- Index is a plain `RangeIndex` (0, 1, 2, …) — `Date` is a COLUMN, not the index
- No `Adj Close`, no `Dividends`, no extra columns

**File locations (CWD-relative):**
- Daily: `./data/<TICKER>.parquet`
- Intraday: `./data/intraday/<TICKER>_<interval>.parquet`

**Timezone rule (most common porting bug):**
Intraday timestamps are **naive Eastern Time** (9:30–16:00 ET). If your provider returns UTC,
convert to `America/New_York` then strip tz. Never leave `+00:00` on the data.

---

## The Backtest Engine (`scripts/backtest.py`)

### How It Works
- `simulate()` executes a **signed position** — `+1` long, `-1` short, `0` flat
- The strategy emits raw position; the engine applies `shift(1)` centrally (no look-ahead)
- Fills at **next bar's open** for retroactively discovered signals
- Optional ATR `stop` Series (side-aware: long stop below entry, short stop above)
- **No native position sizing** — always all-in on current equity
- **No cross-sectional ranking** — use `run_rotation.py` for that
- Every run includes automatic IS/OOS split (last 30% held back)
- Conformance gate runs on every backtest (truncation test)

### Built-in Strategies (auto-registered from `scripts/strategies/`)
Just use `--strategy <filename_without_py>`:

**Daily:** `sma_crossover`, `rsi_reversion`, `breakout`, `short_breakdown`, `short_trend`,
`bollinger_meanrev`, `donchian_trend`, `dual_momentum`, `vol_gate_trend`, `ibs_reversion`,
`turn_of_month`

**Intraday:** `orb_breakout`, `orb_fade`, `vwap_meanrev`, `vwap_rejection`,
`vwap_trend_pullback`, `gap_fill`, `gap_and_go`, `tiny_gap_fill`,
`market_intraday_momentum`, `anchored_vwap_reclaim`, `anchored_vwap_trend`

### Quick Start
```bash
# Defaults: AAPL, 20/50 SMA crossover, ~3 years
python scripts/run_pipeline.py

# Custom
python scripts/run_pipeline.py --ticker MSFT --strategy sma_crossover --fast 10 --slow 30
python scripts/run_pipeline.py --ticker AAPL --strategy rsi_reversion --buy-below 25 --sell-above 60
python scripts/run_pipeline.py --ticker NVDA --strategy breakout --lookback 20

# Intraday
python scripts/backtest.py --data data/intraday/QQQ_5m.parquet --strategy orb_breakout
```

### Adding a New Strategy
1. Create `scripts/strategies/<name>.py`
2. Write a function returning `+1/-1/0` position Series
3. Export a `SPEC` with `StrategySpec` and `Param` definitions
4. It auto-registers — no other files need editing
5. Backtest it, then walk-forward/OOS anything you'll trust

---

## Conventions — The Rules That Keep Results Honest

These are **THE LAW** — every agent, every strategy, every backtest must follow them.

### No Look-Ahead (Rule 1)
- Signal at bar `i` uses only data through `i-1`
- Engine shifts centrally; strategies return raw, unshifted position
- Conformance gate proves it: reruns with future deleted, decisions must match
- Use `prior_period_high/low` for breakout levels (they exclude current bar)

### Realistic Fills (Rule 2)
- Retroactive signals → fill at **next bar's open**
- Pre-computed levels (prior-day high) → may fill same-bar
- Breakouts: `entry = max(signal_price, bar Open)` — never fill below open

### Daily-Aggregated Sharpe (Rule 3)
- Computed on daily returns × `sqrt(252)` — NEVER per-trade
- Per-trade Sharpe inflated by `~sqrt(trades/day)`

### Stops on Losing Side (Rule 4)
- `assert stop < entry` for longs, `stop > entry` for shorts
- Inverted stop = every stop-out is a fake win → fictional 95% WR

### Same-Bar Realism (Rule 5)
- If >20% of wins are same-bar entry+exit → result is UNRELIABLE
- The intraday killer — silently destroys mean-reversion backtests

### Intraday Time Rules (Rule 7)
- Timestamps are naive **Eastern Time** (9:30–16:00)
- End day by schedule (`flatten_eod`), never by where data ends
- Use `bars_to_close()` for "N bars before close" — never `shift(-1)` or `.transform("last")`

### Avoiding Overfitting (Rule 8)
- **High Sharpe + few trades = noise** — require ≥30 trades, report CI
- **Max IS Sharpe = max overfit** — select by ROBUSTNESS, not best IS metric
- **One OOS window = one regime** — use walk-forward (multiple windows), want efficiency ~0.6
- **Parameter plateau > spike** — neighbors must also work
- **Deflate for search** — deflated Sharpe accounts for N combos tried
- **Survivorship** — Yahoo = survivors only; caveat any cross-sectional claim

### Self-Audit Checklist
- [ ] Signals shifted by 1 bar?
- [ ] Conformance gate green?
- [ ] Retroactive entries filled at next-bar open?
- [ ] Sharpe on daily returns?
- [ ] Stops on correct side?
- [ ] Intraday: same-bar wins < 20%?
- [ ] Intraday: ET timestamps, flatten_eod, overnight_holds == 0?
- [ ] OOS read before IS?
- [ ] Rerunnable .py exists?
- [ ] ≥30 trades + CI reported?
- [ ] Selected by robustness + walk-forward confirms?
- [ ] Deflated Sharpe if from a search?

---

## The Agent Floor (Advanced Mode)

For ideas the built-ins can't express. Requires `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS="1"`.

### The 5 Agents

| Agent | Role | Key Rule |
|-------|------|----------|
| **Data Engineer** | Codes strategies, runs backtests. The "doer." | Uses bundled scripts only. Never builds new engine. |
| **Strategy Analyst** | Designs specs from ideas. Never writes code. | Every rule traces to source. Bounds conclusions. |
| **Auditor** | Adversarial quality gate. Finds flaws. | Verifies claims (D1-D5). Runs full bug checklist. |
| **Chart Builder** | Renders honest charts. | 2000px cap. No future leakage. Dark theme. |
| **Optimizer** | Makes slow code fast. Same results. | Results IDENTICAL before/after. Diff them. |

### The Orchestrator Is NOT an Agent
The **team lead IS the orchestrator** — it combines audited strategies into portfolios using
`portfolio.py` / `walkforward.py` / `robustness.py` directly. Never spawn a separate orchestrator.

### Coordination Rules (Learned the Hard Way)
1. **Disk beats inbox** — SendMessage can silently drop. Write deliverables to files + message the path.
2. **Audit gate before combining** — Data Engineer results NOT trusted until Auditor PASSes.
3. **Files churn during reruns** — Re-run combiner on current files before quoting numbers.
4. **Verify spec on disk before batching** — prototype-vs-spec drift wasted whole batches.

### Portfolio Building (Orchestrator Playbook)
- **1-Day Lag Rule:** Weights on day T use data through T-1 only. `shift(1)` every allocation.
- Combine: `portfolio_ret(T) = Σ weight_i(T) * ret_i(T)`
- Compare combo vs best single strategy on risk-adjusted terms
- Select by robustness, not max IS Sharpe
- Use `portfolio.py` → greedy low-corr subset + deflated Sharpe + IS/OOS
- Walk-forward with `walkforward.py` → want efficiency ~0.6, positive most windows

---

## Data Sources

### Yahoo Finance (Free, Default)
```bash
python scripts/fetch_data.py --tickers AAPL --period 3y
python scripts/fetch_data.py --tickers QQQ --period 60d --interval 5m  # intraday
```
- No API key needed
- Daily: years of history
- Intraday: ~60 days only
- Survivors only (no delisted tickers)

### Databento (Futures — NQ, ES, Micros)
```bash
python scripts/fetch_databento.py --symbol NQ.c.0 --start 2024-06-03 --end 2024-06-14 --interval 5m
```
- Requires API key in `.env` → `DATA_BENTO_KEY=...`
- Quotes cost before downloading; `--max-cost 5` default
- Symbols: `NQ.c.0` (Nasdaq), `ES.c.0` (S&P), `MNQ.c.0`/`MES.c.0` (micros)
- `--session rth` (default) = 09:30–16:00 ET; `--session all` = overnight too
- Roll: continuous front-month switches quarterly; fine for flat-by-close strategies

---

## Toolkit Quick Reference

| Script | Purpose |
|--------|---------|
| `run_pipeline.py` | **One command:** fetch → backtest → dashboard refresh |
| `backtest.py` | Run any strategy → `./results/<ticker>_<strategy>.json` |
| `dashboard.py` | **The headline output:** aggregates ALL results into one HTML |
| `run_universe.py` | Batch: universe × strategies → IS + OOS + param grid |
| `run_rotation.py` | Cross-sectional momentum rotation (separate runner) |
| `portfolio.py` | Combine N strategies → correlation + blend + deflated Sharpe |
| `portfolio_walkforward.py` | Portfolio-level walk-forward validation |
| `walkforward.py` | Anchored multi-window OOS per strategy |
| `robustness.py` | Parameter-plateau scoring |
| `strategy_correlation.py` | Cross-strategy correlation analysis |
| `fetch_data.py` | Yahoo Finance downloader |
| `fetch_databento.py` | Databento futures downloader |
| `indicators.py` | All indicator math (SMA, EMA, RSI, ATR, MACD, BB, VWAP, etc.) |
| `render_chart.py` | Dark-theme candlestick PNG |
| `report.py` | Interactive offline Plotly HTML per strategy |
| `conformance.py` | Standalone truncation gate |
| `prop_firms.py` | **Prop firm evaluation simulator** — test strategies against real firm rules |

---

## Where Things Live (All CWD-Relative)

| Path | Contents |
|------|----------|
| `./data/<TICKER>.parquet` | Daily price data |
| `./data/intraday/<TICKER>_<interval>.parquet` | Intraday price data |
| `./results/<ticker>_<strategy>.json` | Backtest results (daily) |
| `./results/<ticker>_<bar>_<strategy>.json` | Backtest results (intraday) |
| `./results/oos/` | Out-of-sample results from run_universe |
| `./results/grid/` | Parameter sweep results |
| `./results/portfolio_*.json` | Combined portfolio results |
| `./results/.oos_ledger.json` | OOS re-check tracking |
| `./results/.portfolio_cache/` | Portfolio cache for dashboard |
| `./reports/dashboard.html` | **THE one file to open** — everything in one place |
| `./reports/` | Charts and individual reports |

---

## Chart Standard

- Two stacked panels: price candles + volume, sharing x-axis
- Dark theme: `#1a1a2e` figure, `#16213e` plot, `#26a69a` green, `#ef5350` red
- Real OHLC candles (Rectangle + wick), not line charts
- **Hard rule: every PNG under 2000px on BOTH axes** — `figsize=(12,7)`, `dpi=150`
- De-collided right-edge price labels with leader lines
- Timestamps rotated 45° on x-axis
- **No future leakage:** slice to cutoff before plotting decision moments
- Inspect with Read tool — NEVER run `open`/`xdg-open`/`start`

---

## Setup Checklist (For New Users)

1. **Python 3.11+** required
2. Create venv: `python -m venv venv`
3. Install deps: `pip install -r requirements.txt`
4. (Optional) Copy `.env.example` → `.env` and add Databento key
5. Fetch data: `python scripts/fetch_data.py --tickers AAPL --period 3y`
6. Run first test: `python scripts/run_pipeline.py --ticker AAPL --strategy sma_crossover`
7. Open `./reports/dashboard.html` in browser

---

## Source

This system is based on the **Alpha Agents AI Trading Floor** platform
([alphaagents.ai](https://alphaagents.ai)). The training material covers setting up
the full AI-powered trading intelligence system with specialized quant agents.

---

## Prop Firm Evaluation Simulator (`scripts/prop_firms.py`)

Test backtested strategies against real prop firm evaluation rules. See `PROP_FIRMS.md` for
the full rules reference.

### Quick Start
```bash
# List all firms and account sizes:
python scripts/prop_firms.py --list

# Test one strategy against one firm:
python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm bulenox --size 50000

# Test against ALL algo-friendly firms at $50K:
python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm all --size 50000

# Full scan (every firm x every account size):
python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --scan

# Verbose (day-by-day log):
python scripts/prop_firms.py --results results/NQ_5m_orb_breakout.json --firm bulenox --size 50000 -v
```

### Algo-Friendly Firms (7 supported)
| Firm | Slug | Payout | Sizes |
|------|------|--------|-------|
| Bulenox | `bulenox` | 100% first $10K, 90/10 | $10K-$250K |
| FundedNext | `fundednext` | 95/5 | $25K-$200K |
| MyFundedFutures | `mffu` | 90/10 | $25K-$150K |
| Tradeify | `tradeify` | 90/10 | $25K-$150K |
| FTMO Futures | `ftmo` | 90/10 | $50K-$150K (Growth + Pro) |
| Topstep | `topstep` | 90/10 | $50K-$150K |
| TradeDay | `tradeday` | 80/50 or 90/10 | $10K-$150K |

### What It Simulates
- **EOD trailing drawdown** (floor moves up at session close)
- **Intraday trailing drawdown** (floor moves up on every new peak)
- **Daily loss limits** (Tradeify Growth)
- **Consistency rules** (hard: Bulenox/Topstep/TradeDay; soft: FundedNext)
- **Profit target tracking** with day-by-day progress
- **Rescaling** (backtest results auto-scale to any account size)

---

## Principles (Never Forget)

1. **Honesty over aesthetics** — lead with OOS, never present IS as "the result"
2. **No live trading** — historical simulation only, no money at risk
3. **Conformance gate on everything** — if deleting the future changes a past decision, stop
4. **Robustness over Sharpe** — the best IS number is reliably the worst OOS
5. **Bound every conclusion** — one ticker / one window = narrow finding, not universal law
6. **The user opens the dashboard** — never launch GUI apps yourself
7. **Disk beats inbox** — write deliverables to files, not just chat
8. **Audit before trusting** — no result is real until the Auditor passes it
