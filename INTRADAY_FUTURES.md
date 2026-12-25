# Intraday futures

The Yahoo downloader is for stocks, and it only keeps about 60 days of intraday
bars. Futures — Nasdaq (NQ), S&P (ES), and the micros MNQ and MES — come from
Databento. A new account at [databento.com](https://databento.com) includes free
credits, which is enough for the minute bars in this guide.

The strategies that want this data are the ones that trade a session and finish
flat: opening-range breakout, opening-range fade, VWAP, gap fill. They read the
same parquet shape as everything else in the kit. The timestamps are Eastern
Time with no timezone attached, and the regular session is 09:30–16:00.

## Get a key

1. Sign up at [databento.com](https://databento.com). The free credits are on the new account.
2. Copy the API key.
3. In the folder where you run the toolkit, create a file named `.env` (it stays off git):

```
DATA_BENTO_KEY=your_key_here
```

## Download

The downloader prices the request first. That quote is free. It will not download
if the price is above `--max-cost` (5 dollars unless you change it).

```bash
python scripts/fetch_databento.py --symbol NQ.c.0 --start 2024-06-03 --end 2024-06-14 --interval 5m
```

That writes `./data/intraday/NQ_5m.parquet`.

| You want | Symbol | What it is |
| --- | --- | --- |
| Nasdaq, full size | `NQ.c.0` | continuous front month |
| Nasdaq, micro | `MNQ.c.0` | same pattern, smaller contract |
| S&P, full size | `ES.c.0` | continuous front month |
| S&P, micro | `MES.c.0` | same pattern, smaller contract |

`--interval` is `1m`, `5m`, or `15m`. `--session rth` (the default) keeps
09:30–16:00 Eastern. `--session all` also keeps the overnight session. The
opening-range and VWAP strategies are built for the regular session, so leave
the default until you mean to study the overnight.

`--end` is the first day you do NOT want. `--start 2024-06-03 --end 2024-06-14`
is June 3 through June 13.

## Run a strategy on it

```bash
python scripts/backtest.py --data data/intraday/NQ_5m.parquet --strategy orb_breakout
```

Other session strategies that read this file: `orb_fade`, `vwap_meanrev`,
`vwap_rejection`, `vwap_trend_pullback`, `gap_fill`, `gap_and_go`. The backtest
runs the conformance gate the same way it does on a stock.

## The roll

`NQ.c.0` is not one contract. Nasdaq futures expire, and the continuous symbol
switches to the next contract. On the day it switches, the price can jump by
the gap between the two contracts. That jump is not a move the market traded.

It does not matter for these strategies. They are flat by the close, so they
never hold a position across the switch. The gap is not one of their trades.

It does matter if a strategy holds overnight or across days. Then the jump shows
up as a profit or a loss that never happened. Do not point a multi-day hold at
this file and read the result as real. Building a series that removes the gap
(shifting older contracts so the prices line up) is a separate step, and this
downloader does not do it.
