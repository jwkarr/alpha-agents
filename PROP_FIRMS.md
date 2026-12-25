# Prop Firm Rules — Algo-Friendly Futures Firms (December 2026)

> Reference for building evaluation constraints into the backtesting engine.
> Only firms that **explicitly allow algorithmic/automated trading** are included.

---

## Quick Comparison

| Rank | Firm | Algo? | Split | Consistency (Eval) | Consistency (Funded) | Overnight? | News? | $50K Fee |
|------|------|-------|-------|-------------------|---------------------|------------|-------|----------|
| 1 | **Bulenox** | Yes, fully | 100% first $10K, then 90/10 | 40% | 40% | No | Yes | $175 one-time |
| 2 | **FundedNext** | Yes, fully + VPS | 95/5 | 40% (soft) | None | No | TBD | $260 one-time |
| 3 | **MFFU** | Yes | 90/10 | 50% | None | Allowed (some plans) | Banned (funded) | ~$200 one-time |
| 4 | **Tradeify** | Yes (self-built) | 90/10 | None (Growth) | None (Growth) | No | Yes | $145 one-time |
| 5 | **FTMO** | Yes | 90/10 | 50%/40% | None | No | Yes | $139/mo |
| 6 | **Topstep** | Eval only | 90/10 | 55% | 55% | No | Limited | $99/mo |
| 7 | **TradeDay** | Self-built only | 80/50 or 90/10 | 30% | None (Quick Pay) | No | Yes | $124 one-time |

---

## Detailed Rules Per Firm

### 1. Bulenox (Most Algo-Friendly)
- **Website:** bulenox.com
- **Algo policy:** Fully allowed — bots, algorithms, trade copiers all permitted
- **Platforms:** NinjaTrader 8, Sierra Chart, Quantower, MultiCharts, MotiveWave, ATAS, Bookmap (Rithmic-based)
- **Instruments:** CME futures + micros (ES, NQ, YM, RTY, GC, CL, etc.)

| Account | Profit Target | Max Drawdown | Max Contracts | Fee (one-time) |
|---------|--------------|-------------|---------------|----------------|
| $25K | $1,500 | $1,500 | 3 mini | $125 |
| $50K | $3,000 | $2,500 | 7 mini | $175 |
| $100K | $5,500 | $3,000 | 12 mini | ~$300 |
| $150K | $9,000 | $4,500 | 15 mini | ~$535 |

- **Drawdown type:** Two options — (A) Real-time trailing, no daily limit; (B) EOD trailing + daily limit
- **Consistency:** 40% (eval and funded)
- **Payout:** 100% on first $10,000, then 90/10. Min $1,000/request. 10 trading days per cycle.
- **Restrictions:** Flat by 3:59 PM CT. No overnight/weekend. News trading fully allowed.

### 2. FundedNext Futures (Best Payout Split)
- **Website:** fundednext.com
- **Algo policy:** Fully allowed — EAs, bots, VPS all permitted
- **Platforms:** Tradovate, NinjaTrader, TradingView

| Account | Profit Target | Max Drawdown (EOD Trailing) | Max Contracts | Fee (one-time) |
|---------|--------------|---------------------------|---------------|----------------|
| $25K | $1,500 | $1,500 | ~3 mini | ~$160 |
| $50K | $2,500 | $2,000 | ~5 mini | $260 |
| $100K | $5,000 | $3,000 | ~10 mini | ~$400 |
| $150K | $8,000 | $4,000 | ~15 mini | ~$550 |

- **Consistency:** 40% in eval (soft — breaching raises target, doesn't fail). None once funded.
- **Payout:** 95/5 split (best in industry)
- **Restrictions:** Flat by 3:10 PM CT. No overnight/weekend.

### 3. MyFundedFutures (MFFU)
- **Website:** myfundedfutures.com
- **Algo policy:** Allowed (reversed ban July 2025). Your own strategy only. No HFT.
- **Platforms:** NinjaTrader 8, TradingView, Tradovate, Quantower (Rithmic)

| Account | Profit Target | Max Drawdown (Intraday Trailing) | Max Contracts | Fee (one-time) |
|---------|--------------|-------------------------------|---------------|----------------|
| $50K | $3,000 | $2,000 | 5 mini | ~$200 |
| $100K | $6,000 | $3,500 | 10 mini | ~$300 |
| $150K | $9,000 | $5,000 | 15 mini | ~$450 |

- **Consistency:** 50% in eval (Rapid plan). None once funded.
- **Payout:** 90/10 split. Daily payouts. $500 minimum.
- **Restrictions:** News trading BANNED on funded accounts (Tier 1, ±2 min). Overnight allowed on some plans.

### 4. Tradeify
- **Website:** tradeify.co
- **Algo policy:** Allowed if self-built + exclusive to Tradeify. May require video proof.
- **Platforms:** Tradovate or Rithmic connection (NinjaTrader, TradingView, Quantower, Sierra Chart)

| Account | Profit Target | Max Drawdown (EOD Trailing) | Daily Loss | Max Contracts | Fee (one-time) |
|---------|--------------|---------------------------|-----------|---------------|----------------|
| $25K | $1,500 | $1,000 | $625 | 1 mini | $99 |
| $50K | $3,000 | $2,000 | $1,250 | 4 mini | $145 |
| $100K | $6,000 | $3,500 | $2,500 | 10 mini | $255 |
| $150K | $9,000 | $5,000 | $3,750 | 15 mini | $369 |

- **Consistency:** None on Growth plan. 40% on Select eval, none once funded.
- **Min days:** 1 (Growth), 3 (Select)
- **Payout:** 90/10 split. Daily payouts.
- **Restrictions:** Flat by 4:45 PM ET. 200 trades/day limit. News fully allowed.

### 5. FTMO Futures (Scales to $2M)
- **Website:** ftmo.com
- **Algo policy:** Allowed — EAs, bots, automated strategies. Max 2,000 server requests/day.
- **Platforms:** MT4, MT5, cTrader, TradingView

| Account | Profit Target | Max Drawdown (EOD) | Contracts (Eval) | Contracts (Funded) | Monthly Fee |
|---------|--------------|-------------------|-----------------|-------------------|------------|
| $50K Growth | $3,000 | $2,000 | 5 mini | 2 mini | $119/mo |
| $50K Pro | $3,000 | $3,000 | 5 mini | 2 mini | $139/mo |
| $100K Growth | $6,000 | $3,000 | 10 mini | 4 mini | $179/mo |
| $150K Growth | $9,000 | $4,500 | 15 mini | 6 mini | $229/mo |

- **Consistency:** 50% Pro / 40% Growth in eval. None once funded.
- **Scaling:** 10% growth over 4 months + 2 payouts = double contracts, up to $2M.
- **Payout:** 90/10 split. 14-day cycles.
- **Restrictions:** Flat by 4:10 PM ET. News fully allowed.

### 6. Topstep
- **Website:** topstep.com
- **Algo policy:** Allowed in eval/Express Funded ONLY. Banned on Live Funded. VPS banned.
- **Platforms:** TopstepX (proprietary). Legacy: Tradovate/NinjaTrader/Rithmic.

| Account | Profit Target | Max Drawdown (EOD Trailing) | Max Contracts | Monthly Fee |
|---------|--------------|---------------------------|---------------|-------------|
| $50K | $3,000 | $2,000 | 5 mini | $49/mo |
| $100K | $6,000 | $3,000 | 10 mini | $99/mo |
| $150K | $9,000 | $4,500 | 15 mini | $199/mo |

- **Consistency:** 55% (eval AND funded)
- **Activation fee:** $149 one-time (Standard path)
- **Payout:** 90/10. First $10K at 100%.
- **Restrictions:** Flat by 3:10 PM CT. Limited position size near Tier 1 news.

### 7. TradeDay
- **Website:** tradeday.com
- **Algo policy:** Self-built only. No purchased/third-party bots. 200 trades/day limit.
- **Platforms:** NinjaTrader, Tradovate, TradingView, Quantower (CQG/Rithmic)

| Account | Profit Target | Max Drawdown | Consistency (Eval) | Fee (one-time) |
|---------|--------------|-------------|-------------------|----------------|
| $50K | $3,000 | $2,000 | 30% | $124 |
| $100K | $6,000 | $3,000 | 30% | $248 |
| $150K | $9,000 | $4,500 | 30% | $398 |

- **Consistency:** 30% in eval (Quick Pay), none once funded. 45% in eval AND funded (Fast Pass).
- **Payout:** Quick Pay: 80% above $4K, 50% below. Fast Pass: 90/10.
- **Restrictions:** Flat before close. 200 trades/day.

---

## BANNED FIRMS (Do Not Attempt With Algos)

| Firm | Policy |
|------|--------|
| **Apex Trader Funding** | All automation banned |
| **Take Profit Trader** | All bots/algos banned |
| **Elite Trader Funding** | Banned unless written authorization |
| **Earn2Trade** | Bots not allowed |

---

## Critical Constraints for Backtesting

These are the parameters the backtesting engine must model to simulate prop firm evaluations:

### 1. EOD Trailing Drawdown
Most firms use this. The drawdown floor moves up based on **end-of-day** balance (not intraday peaks).
```
trailing_floor = max(trailing_floor, eod_balance - max_drawdown)
if current_balance <= trailing_floor: FAIL
```

### 2. Consistency Rule
Best single day's P&L cannot exceed X% of total accumulated profit.
```
if max_day_pnl > consistency_pct * total_pnl: FAIL (or TARGET_RAISED at FundedNext)
```
Common values: 30% (TradeDay), 40% (Bulenox, FundedNext, Tradeify Select), 50% (MFFU), 55% (Topstep)

### 3. Flat-by-Close
Every position must be closed before the session cutoff:
- 3:10 PM CT (Topstep, FundedNext)
- 3:59 PM CT (Bulenox)
- 4:10 PM ET (FTMO)
- 4:45 PM ET (Tradeify)

### 4. Contract Limits
Hard caps per account size. Typical $50K: 4-7 minis / 40-70 micros.

### 5. Daily Loss Limit
Some firms have a separate intraday drawdown (Tradeify Growth: 50% of max drawdown).

### 6. News Blackout Windows
- MFFU: ±2 minutes around Tier 1 events (funded accounts)
- Topstep: Position size limited ±10 minutes around Tier 1
- Most others: No restriction

### 7. Minimum Trading Days
- Tradeify Growth: 1 day
- Tradeify Select: 3 days
- Bulenox funded payouts: 10 days per cycle
- FTMO: ~4+ days implied by consistency

---

## Recommended Strategy: Multi-Firm Approach

1. **Start with Bulenox $50K** — cheapest, most algo-friendly, no restrictions
2. **Add FundedNext $50K** — best payout (95/5), soft consistency
3. **Scale with FTMO** — once profitable, the $2M scaling plan is unmatched
4. **Use MFFU for overnight strategies** — only major firm allowing holds

All four allow the same NQ/ES/MNQ/MES instruments the toolkit already supports.
