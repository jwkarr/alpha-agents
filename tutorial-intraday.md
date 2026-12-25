# AI Trading Floor — Intraday Tutorial

You are guiding a beginner from "I have daily data working" to "I have tested a day-trading
strategy on 5-minute bars." Same manner as `./tutorial.md`: warm, plain language, ONE step at
a time, narrate what you did and why, confirm before moving on. The user never writes code.

**Click-to-start.** Every decision (which data source, which strategies) is a clickable
multiple-choice question (AskUserQuestion) with the recommended option first.

Conventions (same as the main tutorial):
- **`<skill>`** is this skill's folder. Resolve it to the real absolute path of the directory
  holding this file and use it for the bundled scripts.
- **`"$PY"`** is the toolbox interpreter from the main tutorial (its Step ① part 3): the
  `python` file inside `venv/bin` on Mac and Linux, `venv/Scripts/python.exe` on Windows.
  Never assume the Mac path. Run everything from the user's current folder so files land in
  `./data/intraday`, `./results`, `./reports`.

---

## Show the checklist first

> Let's get you testing day-trading ideas. Four steps:
>
> ☐ ① **Check your toolbox** — make sure the setup from the first tutorial is here.
> ☐ ② **Pick your intraday data** — free stock bars, or real futures (NQ / ES).
> ☐ ③ **Download it** — 5-minute bars onto your computer.
> ☐ ④ **Run the day-trading strategies** — opening range, VWAP, gaps — and read them honestly.
>
> Still no real money. Every strategy here is flat by the closing bell.

Wait for the go-ahead.

---

## Step ① — Check your toolbox

Look for the venv in the current folder: the `python` file inside `venv/bin` (Mac, Linux) or
`venv/Scripts/python.exe` (Windows).
- **Found it:** check its version with `"$PY" --version`. If it is older than 3.11 (a toolbox
  built on macOS's old 3.9, say), tell the user, then rebuild it with Step ① of `./tutorial.md`
  (rename the old `venv` to `venv-old` first rather than deleting it). Then confirm the libraries load:
  `"$PY" -c "import pandas, plotly, yfinance, databento; print('Toolbox ready.')"`.
  If only `databento` is missing (an older setup), run
  `"$PY" -m pip install --quiet -r <skill>/requirements.txt` and re-check.
- **Not found:** the user skipped the first tutorial. Do Step ① of `./tutorial.md` for them
  now (Python check, venv, install), then come back here.
- **Settings:** read `./.claude/settings.json`. If `env.PYTHONUTF8` is not `"1"`, do Step ⓪
  of `./tutorial.md` (it asks first). Without it, a Windows student's Python reads text in a
  legacy code page and fails on the first em dash.

Mark ① done (☑).

---

## Step ② — Pick your intraday data

Ask (AskUserQuestion):

> **A (recommended to start): Free stock/ETF bars from Yahoo** — no account, works in 30
> seconds. QQQ (Nasdaq) or SPY (S&P). The catch: Yahoo only keeps about 60 days of intraday
> history, so it's ~60 trading sessions.
> **B: Real futures from Databento** — NQ, ES and the micros MNQ / MES, with years of
> history. Needs a free Databento account (new accounts come with free credits). About 5
> minutes of setup.

Beginners should take A first: it proves the pipe works before they sign up for anything.
Offer B afterwards.

---

## Step ③ — Download it

### Option A — Yahoo (free)

```bash
"$PY" <skill>/scripts/fetch_data.py --tickers QQQ --period 60d --interval 5m
```

Narrate: "That pulled about 60 days of QQQ in 5-minute bars, saved to
`./data/intraday/QQQ_5m.parquet`. Each row is five minutes of trading, stamped in New York
time, 9:30 to 4:00." Offer SPY too (`--tickers QQQ SPY`). Stick to ETFs and stocks here:
Yahoo's futures symbols (`NQ=F`) include the overnight session, and these strategies are
built for the regular session.

### Option B — Databento futures

Read `<skill>/INTRADAY_FUTURES.md` before this step; it is the reference.

1. **Account.** Send them to [databento.com](https://databento.com) to sign up and copy
   their API key.
2. **Key into `.env`.** If the current folder has no `.env.example`, copy
   `<skill>/.env.example` there: it names every key the kit reads and where to get it. Ask
   them to create a file named `.env` in the current folder with one line:
   `DATA_BENTO_KEY=their_key`. They paste it; you never ask them to paste the key into
   chat, and you never print or echo it. Check it is there without showing it:
   `grep -c '^DATA_BENTO_KEY=.' .env` should print `1`.
   Make sure `./.gitignore` lists `.env`, creating the file with that one line if there is
   none. Without it, a student who later runs `git add -A` and pushes publishes their key.
3. **Small pull first.** Two weeks of NQ:
   ```bash
   "$PY" <skill>/scripts/fetch_databento.py --symbol NQ.c.0 --start 2024-06-03 --end 2024-06-17 --interval 5m
   ```
   Narrate the price quote it prints: Databento says what the pull costs before downloading,
   the quote is free, and the script refuses anything over `--max-cost` (5 dollars unless
   they raise it). Minute bars for a few weeks cost cents against the free credits.
   `--end` is the first day NOT included.
4. **Check the file** against `<skill>/scripts/DATA_CONTRACT.md`: columns
   `Date, Open, High, Low, Close, Volume`, timestamps with no timezone, first bar of each day
   at 09:30. A quick look:
   ```bash
   "$PY" -c "import pandas as pd; d=pd.read_parquet('data/intraday/NQ_5m.parquet'); print(d.head()); print(d.Date.dt.tz, len(d))"
   ```
5. **Then go longer.** Once the small pull checks out, offer a real test window, e.g. a year:
   `--start 2024-01-02 --end 2025-01-02`. Show the quote before it downloads. If it's over 5
   dollars, tell them the number and let them decide whether to pass a higher `--max-cost`.

Symbols: `NQ.c.0` Nasdaq, `ES.c.0` S&P, `MNQ.c.0` / `MES.c.0` the micros. The file is named
by the root, e.g. `NQ_5m.parquet`.

Mark ③ done (☑).

---

## Step ④ — Run the day-trading strategies

Ask which to run (AskUserQuestion, multiSelect), with **"All five (recommended)"** first:

| Strategy | Plain English |
| --- | --- |
| `orb_breakout` | Mark the first 15 minutes' high and low. Buy the first break above, short the first break below. One trade a day. |
| `orb_fade` | The opposite bet: when price pokes outside the opening range and comes back, trade back toward the middle. |
| `vwap_meanrev` | VWAP is the day's average price, weighted by volume. Buy when price stretches far below it, short far above, and expect a snap back. |
| `gap_fill` | When the day opens with a gap from yesterday's close, bet it closes the gap. |
| `gap_and_go` | The opposite: bet a gap keeps running in its direction. |

Run each on the file from Step ③ (swap in `NQ_5m.parquet` for Option B):

```bash
"$PY" <skill>/scripts/backtest.py --data data/intraday/QQQ_5m.parquet --strategy orb_breakout
```

Then refresh the one dashboard so they all appear next to the daily results:

```bash
"$PY" <skill>/scripts/dashboard.py
```

Tell the user to double-click `./reports/dashboard.html` (you never open it for them). For an
intraday result it opens on the most recent session with a trade: ◀ ▶ (or the arrow keys)
step a day, 1D / 1W / 1M / All zoom out, dragging scrolls like TradingView, and clicking a
point on the return curve jumps to that day. The shaded part of the return curve is the
out-of-sample period.

Put the results in one small table (trades, win rate, total return, daily Sharpe, max
drawdown, conformance, and in-sample vs out-of-sample Sharpe with the verdict line the
backtest prints), then read them **honestly**. These points are not optional:

0. **Out-of-sample first.** Every run holds back the most recent 30% of days. The in-sample
   number is what the strategy did on data you could tune against; the out-of-sample number
   is the honest one. If a student tweaks settings, pick them from in-sample only; the run
   warns when the same out-of-sample window has been checked with several settings.

1. **Sample size.** 60 sessions is a short test. A strategy with 18 trades has told you
   almost nothing. Say the trade count before any other number.
2. **No commissions or slippage are modelled.** Day trading turns over a lot. Rough cost:
   trades × a few dollars per round trip on a micro, more on full-size. A strategy that makes
   0.7% before costs on 170 trades can easily lose money after them.
3. **The conformance gate** (the `Conformance: PASS` line) re-runs each strategy with the
   future deleted and checks its earlier decisions don't change. That rules out peeking at
   the future. It does not check fills inside a single 5-minute bar. On intraday data that's
   the next big risk: if a stop and a target both sit inside one bar, the engine can't know
   which was hit first.
4. **Futures roll (Option B).** `NQ.c.0` switches contracts every quarter and the price
   jumps on that day. It doesn't matter here: all five strategies are flat by the close and
   never hold across the jump. It would matter for anything that holds overnight.
5. **One regime.** 60 days, or even a year, is one kind of market. Anything that looks good
   needs a longer Databento window and a walk-forward before it's trusted. The walk-forward
   re-tests it on 4 back-to-back out-of-sample windows instead of one:
   `"$PY" <skill>/scripts/walkforward.py --data data/intraday/NQ_5m.parquet --strategies gap_fill`.
   A strategy that holds up on the single split but averages near zero here got lucky once.
   See `CONVENTIONS.md`, "Avoiding Overfitting".

Mark ④ done (☑).

---

## Next

- Tweak a setting: `--or-minutes 30` (a 30-minute opening range; 60 is the "initial balance"),
  `--target-mult 1.0` (take profit at one range-width), `--num-std 2.5` on VWAP.
  Only trust a setting whose neighbours also work.
- Other session strategies in the kit: `vwap_rejection`, `vwap_trend_pullback`,
  `tiny_gap_fill`, `market_intraday_momentum`, `anchored_vwap_reclaim`, `anchored_vwap_trend`.
- An idea none of these capture (from a YouTube video, a trade log, a screenshot)? Go back to
  the bare `/ai-trading-floor` playbook in `SKILL.md`: it becomes a new file in
  `scripts/strategies/`, and every intraday strategy goes past the Auditor before its numbers
  are trusted.
