# Prop Lesson 10 — Transcript

**Source:** `vsl-audio/prop-lesson-10.mp3`
**Duration:** 262.3s
**Language:** en (prob 1.00)

---

[0.0s - 3.0s] Everything in this course runs on your back test.

[3.0s - 8.2s] The size curve, the cost model, the pass rate, the days of target, all of it is computed

[8.2s - 11.2s] from an equity curve that you supplied.

[11.4s - 16.4s] So if that curve is a fantasy, every number downstream is a fantasy computed to two decimal

[16.4s - 19.9s] places, and that's why this is last and not first.

[20.2s - 23.3s] A lesson about overfitting in the abstract is forgettable.

[23.7s - 29.3s] A lesson about why the number you just computed for what funding costs you might be a lie is not lie one.

[29.6s - 33.3s] It was overfit somebody tuned the settings until the back test looked good.

[33.6s - 38.4s] Tune long enough against one stretch of history and you will always find something that looks brilliant.

[38.7s - 39.9s] It didn't learn the market.

[40.1s - 41.9s] It learned that one specific past.

[42.2s - 46.1s] How do you spot it, ask what was tuned and how many combinations were tried?

[46.4s - 50.8s] If the answer is we searched a big parameter space and took the best, then you're

[50.8s - 54.8s] looking at the luckiest configuration, not the most robust one.

[55.2s - 59.8s] And here's the tell performance falls off a cliff when you move one parameter slightly.

[60.0s - 64.8s] A real edge sits in a region that works and overfit one sits on a spike.

[65.1s - 69.8s] Now there's a tension here and I want to name it out loud because a sharp viewer will spot it.

[70.2s - 72.2s] This course also tells you to optimize.

[72.4s - 73.6s] Isn't that the same thing?

[73.9s - 76.4s] No, and the difference is the whole discipline.

[76.9s - 81.4s] Optimization picks the stable region, overfitting picks the single lucky peak.

[81.7s - 85.8s] You find the region by searching and then you prove it on data you held back.

[85.9s - 92.3s] If it only works at one exact setting, it was never a region lie to the costs were fake.

[92.4s - 95.2s] No spread, no slippage, no commission.

[95.6s - 99.4s] This one is quieter than overfitting and it kills more strategies.

[99.5s - 104.8s] It alone destroys most intraday edges because if a strategy makes money at zero

[104.8s - 108.7s] cost and loses at real cost, it was never an edge.

[108.8s - 111.0s] It was a rounding error you were counting as profit.

[111.4s - 116.2s] To spot it, take the average win in ticks and compare it to the round trip cost in ticks.

[116.4s - 120.0s] If the edge is two ticks and the cost is one and a half, there's nothing there.

[120.3s - 123.1s] The tell is a strategy that trades often and wins small.

[123.2s - 128.9s] High frequency plus thin margins is exactly where fake costs hide and exactly where

[128.9s - 135.3s] the damage compounds lie three, one strategy, every market, no filter and nothing beside it.

[135.5s - 137.6s] It was only ever going to work in the market.

[137.6s - 140.9s] It was born in a trend strategy back tested through

[140.9s - 146.0s] a trending decade looks superb until the range shows up, cut the equity curve by

[146.0s - 149.2s] year, by regime, by volatility band.

[149.4s - 152.8s] If all the profit comes from one stretch, you don't have a strategy.

[153.0s - 155.3s] You have a correct call about one period.

[155.7s - 160.4s] The tell is a smooth curve that's really a flat line with one big move in it.

[160.6s - 162.2s] There are more ways to fool yourself.

[162.5s - 167.8s] These three are the ones that show up over and over and each one is checkable in minutes.

[168.0s - 169.4s] Does it survive data?

[169.4s - 170.5s] It is never seen.

[170.7s - 172.4s] Does it survive real costs?

[172.6s - 174.5s] Does it survive a different market?

[174.8s - 175.8s] Three questions.

[175.8s - 179.7s] If a strategy answers all three, the numbers in this course mean something.

[179.9s - 182.1s] If it fails, any one of them, they don't.

[182.4s - 185.0s] And the strongest version of this isn't an argument.

[185.0s - 185.8s] It's an artifact.

[186.1s - 190.4s] Run the strategy through explicit stages and record which ones it passed.

[190.6s - 193.1s] Not a claim that the process was followed.

[193.3s - 197.5s] A record showing that it was that matters because you are going to be tempted.

[197.7s - 202.8s] A strategy that fails out of sample can always be rescued by widening the search a little.

[203.2s - 205.8s] The gates are what stop you doing that quietly.

[206.2s - 207.5s] So what does good look like?

[207.8s - 213.1s] Average R and max drawdown in R and the ratio between them, not win rate.

[213.1s - 215.6s] Tested on data, the tuning never touched.

[215.8s - 221.4s] Real cost applied, enough trades of the grade you actually intend to take and a drawdown

[221.4s - 226.2s] you have looked at in dollars, not just in R because the firm's floor is in dollars,

[226.4s - 228.4s] which connects back to the size curve.

[228.8s - 231.2s] A strategy isn't good or bad in isolation.

[231.5s - 235.8s] It's good or bad against a specific rule book at a specific size.

[236.1s - 239.8s] And you cannot know which until you've run both together.

[240.0s - 241.2s] So where does that leave you?

[241.3s - 245.5s] You can read a rule book, build a size curve, compute what funding costs, pass

[245.5s - 250.8s] fast, survive orbit, scale after the lock, stack for speed, and tell whether the

[250.8s - 252.9s] numbers underneath any of it are real.

[253.3s - 257.5s] That's the whole thing, not a strategy, a way of deciding whether a strategy is

[257.5s - 262.3s] worth putting in front of a prop firm at all and what it will cost you when you do.


---

## Clean Transcript

Everything in this course runs on your back test. The size curve, the cost model, the pass rate, the days of target, all of it is computed from an equity curve that you supplied. So if that curve is a fantasy, every number downstream is a fantasy computed to two decimal places, and that's why this is last and not first. A lesson about overfitting in the abstract is forgettable. A lesson about why the number you just computed for what funding costs you might be a lie is not lie one. It was overfit somebody tuned the settings until the back test looked good. Tune long enough against one stretch of history and you will always find something that looks brilliant. It didn't learn the market. It learned that one specific past. How do you spot it, ask what was tuned and how many combinations were tried? If the answer is we searched a big parameter space and took the best, then you're looking at the luckiest configuration, not the most robust one. And here's the tell performance falls off a cliff when you move one parameter slightly. A real edge sits in a region that works and overfit one sits on a spike. Now there's a tension here and I want to name it out loud because a sharp viewer will spot it. This course also tells you to optimize. Isn't that the same thing? No, and the difference is the whole discipline. Optimization picks the stable region, overfitting picks the single lucky peak. You find the region by searching and then you prove it on data you held back. If it only works at one exact setting, it was never a region lie to the costs were fake. No spread, no slippage, no commission. This one is quieter than overfitting and it kills more strategies. It alone destroys most intraday edges because if a strategy makes money at zero cost and loses at real cost, it was never an edge. It was a rounding error you were counting as profit. To spot it, take the average win in ticks and compare it to the round trip cost in ticks. If the edge is two ticks and the cost is one and a half, there's nothing there. The tell is a strategy that trades often and wins small. High frequency plus thin margins is exactly where fake costs hide and exactly where the damage compounds lie three, one strategy, every market, no filter and nothing beside it. It was only ever going to work in the market. It was born in a trend strategy back tested through a trending decade looks superb until the range shows up, cut the equity curve by year, by regime, by volatility band. If all the profit comes from one stretch, you don't have a strategy. You have a correct call about one period. The tell is a smooth curve that's really a flat line with one big move in it. There are more ways to fool yourself. These three are the ones that show up over and over and each one is checkable in minutes. Does it survive data? It is never seen. Does it survive real costs? Does it survive a different market? Three questions. If a strategy answers all three, the numbers in this course mean something. If it fails, any one of them, they don't. And the strongest version of this isn't an argument. It's an artifact. Run the strategy through explicit stages and record which ones it passed. Not a claim that the process was followed. A record showing that it was that matters because you are going to be tempted. A strategy that fails out of sample can always be rescued by widening the search a little. The gates are what stop you doing that quietly. So what does good look like? Average R and max drawdown in R and the ratio between them, not win rate. Tested on data, the tuning never touched. Real cost applied, enough trades of the grade you actually intend to take and a drawdown you have looked at in dollars, not just in R because the firm's floor is in dollars, which connects back to the size curve. A strategy isn't good or bad in isolation. It's good or bad against a specific rule book at a specific size. And you cannot know which until you've run both together. So where does that leave you? You can read a rule book, build a size curve, compute what funding costs, pass fast, survive orbit, scale after the lock, stack for speed, and tell whether the numbers underneath any of it are real. That's the whole thing, not a strategy, a way of deciding whether a strategy is worth putting in front of a prop firm at all and what it will cost you when you do.
