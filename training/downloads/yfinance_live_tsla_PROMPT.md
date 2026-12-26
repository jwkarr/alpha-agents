Build a paper-trading script and a config that drive it.

## Setup

- Requires Python 3.10+ with `yfinance` installed: `pip install yfinance`.
- All three files below live **in the same directory** — pick whatever directory makes sense for the project (project root, a `scripts/` folder, etc.). The script self-locates its config and state via `Path(__file__).resolve().parent`, so it works no matter where it's dropped.

## Files (all sibling, same directory)

- Script: `yfinance_live_tsla.py`
- Config: `yfinance_live_config.json` (hand-edited by user to switch phases)
- State: `yfinance_live_state.json` (auto-written, single source of truth)

## Shared behavior (all phases)

- Polls `yf.Ticker(<ticker>).history(period="1d", interval="1m", prepost=False)` every `poll_seconds` (default 60). Reads the latest bar's close.
- Reloads the config on every iteration so the user can edit the JSON live without restarting.
- Wraps each poll in `try/except` — transient yfinance errors print and continue, never kill the loop.
- Long-only paper sim. Max one open position. No shorting.
- State file is resume-safe: load on startup, write after every poll.
- Log line every poll: `[HH:MM:SS] TICKER <bar_iso_min>  C=<close>  pos=<flat|long>`. On a buy bar append `  -> BUY @ <price>`. On a sell bar append `  -> SELL @ <price>  pnl=±X.XX%`. `pos=` is captured **before** the trade decision (intentional — the buy bar shows `pos=flat -> BUY`, the next bar shows `pos=long`).

## Config schema

```json
{
  "ticker": "TSLA",
  "poll_seconds": 60,
  "rules": {
    "type": "fetch_only",
    "buy_above": null,
    "sell_target": null,
    "ema_period": 20
  }
}
```

`rules.type` is one of `"fetch_only"`, `"static"`, `"ema"` and selects the phase. Other fields are only read by the rule type that uses them.

### Example configs (one per phase)

**Phase 1 — fetch only:**
```json
{
  "ticker": "TSLA",
  "poll_seconds": 60,
  "rules": { "type": "fetch_only" }
}
```

**Phase 2 — static thresholds, auto-set near current price:**
```json
{
  "ticker": "TSLA",
  "poll_seconds": 60,
  "rules": {
    "type": "static",
    "buy_above": null,
    "sell_target": null
  }
}
```

**Phase 2 — static thresholds, hand-picked:**
```json
{
  "ticker": "TSLA",
  "poll_seconds": 60,
  "rules": {
    "type": "static",
    "buy_above": 376.00,
    "sell_target": 380.00
  }
}
```

**Phase 3 — EMA crossover:**
```json
{
  "ticker": "TSLA",
  "poll_seconds": 60,
  "rules": {
    "type": "ema",
    "ema_period": 20
  }
}
```

## State schema

```json
{
  "ticker": "TSLA",
  "position": "flat",
  "entry_price": null,
  "entry_time": null,
  "last_price": null,
  "last_update": null,
  "rules_snapshot": {},
  "trades": []
}
```

Each closed trade: `{entry_time, entry_price, exit_time, exit_price, pnl_pct}`. `rules_snapshot` holds the auto-resolved thresholds (see Phase 2).

### Example state — fresh / Phase 1 (no trading):
```json
{
  "ticker": "TSLA",
  "position": "flat",
  "entry_price": null,
  "entry_time": null,
  "last_price": 377.31,
  "last_update": "2026-04-30T11:24:00-04:00",
  "rules_snapshot": {},
  "trades": []
}
```

### Example state — Phase 2 mid-trade (long, hasn't hit target yet):
```json
{
  "ticker": "TSLA",
  "position": "long",
  "entry_price": 376.04,
  "entry_time": "2026-04-30T12:21:00-04:00",
  "last_price": 378.95,
  "last_update": "2026-04-30T12:48:00-04:00",
  "rules_snapshot": {
    "type": "static",
    "buy_above": 377.36,
    "sell_target": 377.51
  },
  "trades": []
}
```

### Example state — Phase 2 after one closed winner:
```json
{
  "ticker": "TSLA",
  "position": "flat",
  "entry_price": null,
  "entry_time": null,
  "last_price": 381.42,
  "last_update": "2026-04-30T13:18:00-04:00",
  "rules_snapshot": {
    "type": "static",
    "buy_above": 377.36,
    "sell_target": 377.51
  },
  "trades": [
    {
      "entry_time": "2026-04-30T12:21:00-04:00",
      "entry_price": 376.04,
      "exit_time": "2026-04-30T13:12:00-04:00",
      "exit_price": 380.10,
      "pnl_pct": 1.080
    }
  ]
}
```

## Phase-by-phase rules

### Phase 1 — fetch only (`rules.type = "fetch_only"`)
Just print the latest bar every poll. No trading logic, no position mutations. Goal: verify the data feed works.

### Phase 2 — static thresholds (`rules.type = "static"`)
Take-profit semantics, both crosses going UP:
- If `position == "flat"` and `price > buy_above` → enter long.
- If `position == "long"` and `price > sell_target` → exit (take profit).

**Critical UX detail:** if `buy_above` or `sell_target` is `null` in the config, the script auto-sets them on first run from the current price:
- `buy_above   = round(current_price + 0.05, 2)`
- `sell_target = round(current_price + 0.20, 2)`

Persist the resolved values into `state.rules_snapshot` so they don't change on restart. Print on startup:
```
Auto-set BUY_ABOVE=377.36, SELL_TARGET=377.51 from current price 377.31.
```
That way, normal tick movement during market hours fires `→ BUY` within a minute or two — the whole point of Phase 2 is to feel the agent trigger.

If the values are NOT null in the config, use them as-is (user override).

### Phase 3 — EMA crossover (`rules.type = "ema"`)
Replace the static lines with an EMA on minute closes:
```python
df["Close"].ewm(span=period, adjust=False).mean()
```
Take the last two values (`ema_prev`, `ema_curr`) and the last two closes (`close_prev`, `close_curr`).
- If `position == "flat"` and `close_prev <= ema_prev` and `close_curr > ema_curr` → enter long.
- If `position == "long"` and `close_prev >= ema_prev` and `close_curr < ema_curr` → exit.

Fire at the exact bar of the cross — no buffer, no smoothing. This is for teaching; the cross visualization is the point.

## Example terminal output

### Phase 1 — fetch only
```
$ python yfinance_live_tsla.py
Polling TSLA every 60s. Phase: fetch_only. State -> ./yfinance_live_state.json
[11:24:48] TSLA 2026-04-30T11:24  C=377.31  pos=flat
[11:25:48] TSLA 2026-04-30T11:25  C=377.62  pos=flat
[11:26:48] TSLA 2026-04-30T11:26  C=377.45  pos=flat
```

### Phase 2 — static, auto-set thresholds, BUY fires within 1-2 min
```
$ python yfinance_live_tsla.py
Auto-set BUY_ABOVE=377.36, SELL_TARGET=377.51 from current price 377.31.
Polling TSLA every 60s. Phase: static. State -> ./yfinance_live_state.json
[11:24:48] TSLA 11:24  C=377.31  pos=flat
[11:25:48] TSLA 11:25  C=377.40  pos=flat  → BUY @ 377.40
[11:26:48] TSLA 11:26  C=377.45  pos=long
[11:27:48] TSLA 11:27  C=377.58  pos=long  → SELL @ 377.58  pnl=+0.05%
[11:28:48] TSLA 11:28  C=377.62  pos=flat
```

### Phase 3 — EMA crossover
```
$ python yfinance_live_tsla.py
Polling TSLA every 60s. Phase: ema(20). State -> ./yfinance_live_state.json
[11:24:48] TSLA 11:24  C=377.31  ema=377.45  pos=flat
[11:25:48] TSLA 11:25  C=377.62  ema=377.47  pos=flat  → BUY @ 377.62
[11:26:48] TSLA 11:26  C=377.85  ema=377.51  pos=long
[11:27:48] TSLA 11:27  C=377.45  ema=377.52  pos=long  → SELL @ 377.45  pnl=-0.05%
```
(Phase 3 also prints the `ema=` value so the user can see the cross.)

## Script skeleton (rough shape, not literal)

```python
"""yfinance live paper-trading agent. Three phases via config: fetch_only | static | ema."""
from __future__ import annotations
import json, time
from datetime import datetime
from pathlib import Path
import yfinance as yf

HERE        = Path(__file__).resolve().parent
CONFIG_PATH = HERE / "yfinance_live_config.json"
STATE_PATH  = HERE / "yfinance_live_state.json"


def empty_state(ticker: str) -> dict: ...
def load_state(ticker: str) -> dict: ...
def save_state(state: dict) -> None: ...
def load_config() -> dict: ...

def fetch_df(ticker: str): ...                # returns the 1d/1m DataFrame
def latest_bar(df) -> dict: ...               # {time, open, high, low, close, volume}

def resolve_static_thresholds(state, rules, current_price) -> dict:
    """Auto-fill null buy_above / sell_target from current price on first run.
    Persist into state.rules_snapshot."""

def step_fetch_only(state, df) -> dict: ...
def step_static(state, df, rules) -> dict: ...
def step_ema(state, df, rules) -> dict: ...

def step(state, config) -> dict:
    df = fetch_df(config["ticker"])
    rtype = config["rules"]["type"]
    if rtype == "fetch_only": return step_fetch_only(state, df)
    if rtype == "static":     return step_static(state, df, config["rules"])
    if rtype == "ema":        return step_ema(state, df, config["rules"])
    raise ValueError(f"unknown rules.type: {rtype}")

def main() -> None:
    config = load_config()
    state = load_state(config["ticker"])
    print(f"Polling {config['ticker']} every {config['poll_seconds']}s. "
          f"Phase: {config['rules']['type']}. State -> {STATE_PATH}.")
    while True:
        try:
            config = load_config()                # hot reload
            state = step(state, config)
        except Exception as exc:
            print(f"[{datetime.now():%H:%M:%S}] step error: {exc}")
        time.sleep(config["poll_seconds"])

if __name__ == "__main__":
    main()
```

## After writing

1. Create the config file (sibling of the script) with the Phase 1 contents:
   `{"ticker":"TSLA","poll_seconds":60,"rules":{"type":"fetch_only"}}`
   so the user starts on Phase 1.
2. Run **one iteration** (not the full loop) to confirm:
   - `yf.Ticker("TSLA").history(...)` returns a non-empty DataFrame.
   - The state file is created next to the script with the expected schema.
3. Print a friendly summary of how to switch phases — edit `rules.type` in the config file. Thanks to hot reload, no restart is needed.
4. Don't run the full polling loop. The user does that with `python yfinance_live_tsla.py`.
