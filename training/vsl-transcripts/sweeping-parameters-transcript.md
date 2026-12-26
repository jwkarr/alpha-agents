# Sweeping Parameters — Transcript

**Source:** `vsl-audio/sweeping-parameters.m4a`
**Duration:** 303.1s
**Language:** en (prob 1.00)

---

[0.0s - 4.4s] Alright, so let's say you've got an idea, you've pulled it from an interview or a book,

[4.4s - 8.1s] you've got the basic mechanics encoded, and now you need to set the knobs.

[8.1s - 13.6s] How oversold does RSI have to be below 10, below 15, below 20?

[13.6s - 16.9s] What moving average do you use 50-day, 100-day, 200-day?

[16.9s - 17.9s] How long do you hold?

[17.9s - 20.1s] Five days, 20 days, 60 days.

[20.1s - 21.3s] These are parameters.

[21.3s - 22.7s] Every strategy has them.

[22.7s - 27.7s] In the process of testing many values to see which ones work best is called parameter sweeping.

[27.7s - 32.5s] The mechanic is simple, you run the back test with RSI below 5, record the result, then with

[32.5s - 37.8s] RSI below 10, record the result, then 15, then 20, all the way up.

[37.8s - 42.0s] You end up with a table that shows you how the strategy performed across every value.

[42.0s - 43.9s] Same thing for any other parameter.

[43.9s - 48.8s] If you're sweeping two parameters at once, say RSI threshold and hold period, you run every

[48.8s - 54.5s] combination, five RSI values, times five hold periods, equals 25 back tests.

[54.5s - 56.1s] That's a parameter grid.

[56.1s - 58.0s] Different engines run all of this automatically.

[58.0s - 62.0s] You just tell the engine, sweep these values in the config, and it does the work.

[62.0s - 67.1s] You get back a table sorted by whatever metric you care about, sharp ratio, k-gore, win rate,

[67.1s - 70.8s] and you can see at a glance which parameter combinations worked.

[70.8s - 74.0s] Now here's the part where almost everyone screws up.

[74.0s - 75.4s] You look at the table.

[75.4s - 80.0s] You find the single best row, the one with the highest sharp or the highest return.

[80.0s - 82.1s] And you say, great, that's my strategy.

[82.1s - 85.1s] You take those exact parameter values and you start trading.

[85.1s - 88.0s] Congratulations, you have just over fit.

[88.0s - 89.0s] Here's the problem.

[89.0s - 93.2s] If you test 500 parameter combinations, one of them is going to look amazing purely by

[93.2s - 94.2s] luck.

[94.2s - 99.4s] The back test might show 40% Kager because the specific values you picked happen to align

[99.4s - 104.0s] with a specific noise in your historical data, changes start date by a month, or rerun on

[104.0s - 106.6s] different tickers, and the result collapses.

[106.6s - 112.0s] The best combination wasn't really best, it was just the luckiest on that specific dataset.

[112.0s - 116.2s] This is called curve fitting, and is probably the single biggest reason retail traders think

[116.2s - 119.8s] they found a gold mine and then lose money in live trading.

[119.8s - 123.7s] So how do you tell the difference between a genuinely good parameter value and one that

[123.7s - 124.8s] just got lucky?

[124.8s - 127.6s] You look at the shape of the parameter surface.

[127.6s - 131.5s] Here's the mental model I use, imagine the parameter sweep as a landscape.

[131.5s - 136.5s] Each parameter combination is a point on a map, and the height of each point is the performance

[136.5s - 137.5s] metric.

[137.5s - 140.1s] You're looking for a broad plateau of good values.

[140.1s - 143.6s] A mountain with a flat top that's high across a wide area.

[143.6s - 147.8s] That means the strategy works across a range of similar parameter values.

[147.8s - 149.0s] It's robust.

[149.0s - 154.1s] What you don't want is a single sharp spike, a pinnacle where exactly one parameter combination

[154.1s - 157.2s] performs brilliantly and everything around it performs poorly.

[157.2s - 160.4s] That's not a real edge, that's a lottery ticket.

[160.4s - 166.1s] If your strategy only works at RSI less than 11.5 but fails at 10 or 13, you haven't found

[166.1s - 167.1s] an edge.

[167.1s - 168.1s] You found noise.

[168.1s - 169.6s] The test is adjacency.

[169.6s - 174.0s] If you pick a parameter value, the neighboring value should give you similar results.

[174.0s - 181.5s] If RSI below 10 gives a sharp of 1.2, and RSI below 15 gives a sharp of 1.1, and RSI

[181.5s - 185.8s] below 20 gives a sharp of 1.0, that's a robust parameter.

[185.8s - 188.1s] It's a gentle slope, not a cliff.

[188.1s - 195.3s] If RSI below 10 gives a sharp of 1.8, and RSI below 8 gives 0.3, and RSI below 12 gives

[195.3s - 197.4s] 0.4, that's a cliff.

[197.4s - 198.6s] Run away.

[198.6s - 201.1s] This leads to a counterintuitive guideline.

[201.1s - 203.4s] Don't pick the best parameter value.

[203.4s - 206.1s] Pick one that's near the middle of a broad plateau.

[206.1s - 210.3s] The slightly worse value that's surrounded by other good values is almost always better

[210.3s - 213.9s] than the single peak because it's much more likely to hold up when you go live.

[213.9s - 216.3s] Now there's another trap, dimensionality.

[216.3s - 220.6s] If you sweep one parameter over 10 values, you have 10 tests.

[220.6s - 226.2s] If you sweep 5 parameters each over 10 values, you have 100,000 combinations.

[226.2s - 229.4s] With that many tests, some of them will look incredible by sheer chance.

[229.4s - 233.0s] The more parameters you optimize, the easier it becomes to overfit.

[233.0s - 236.8s] The discipline here is, sweep as few parameters as possible.

[236.8s - 240.4s] If you don't need to sweep a parameter, leave it at a reasonable default.

[240.4s - 243.6s] Only optimize the values you have specific questions about.

[243.6s - 246.4s] Fewer knobs means less overfitting risk.

[246.4s - 250.7s] Another thing worth knowing, not all parameters are equally important.

[250.7s - 253.2s] Usually one or two parameters do most of the work.

[253.2s - 254.8s] The rest barely matter.

[254.8s - 259.2s] When you sweep, you'll often find that cagger changes by 20 percentage points when you move

[259.2s - 263.2s] your RSI threshold, but barely moves when you change your stop width.

[263.2s - 268.0s] That tells you something, the RSI threshold is the real lever, and the stop width is basically

[268.0s - 270.2s] noise within a reasonable range.

[270.2s - 272.2s] Focus your testing on the levers.

[272.2s - 276.1s] Set the noise parameters to same defaults and leave them alone.

[276.1s - 279.4s] One more thing, parameter sweeping gives you hypotheses.

[279.4s - 281.1s] It doesn't give you answers.

[281.1s - 285.0s] Even if you find a parameter value that sits in the middle of a nice plateau, you still

[285.0s - 287.0s] don't know if the strategy is real.

[287.0s - 289.8s] You know it worked on this specific slice of data.

[289.8s - 290.8s] That's all.

[290.8s - 295.4s] To actually validate that a strategy is real, you need to test it on data it's never seen.

[295.4s - 298.0s] And that's what the next video is about, walk forward testing.

[298.0s - 301.5s] It's the discipline that separates back tests that look good from strategies that actually

[301.5s - 302.5s] make money.

[302.5s - 303.0s] See you there.


---

## Clean Transcript

Alright, so let's say you've got an idea, you've pulled it from an interview or a book, you've got the basic mechanics encoded, and now you need to set the knobs. How oversold does RSI have to be below 10, below 15, below 20? What moving average do you use 50-day, 100-day, 200-day? How long do you hold? Five days, 20 days, 60 days. These are parameters. Every strategy has them. In the process of testing many values to see which ones work best is called parameter sweeping. The mechanic is simple, you run the back test with RSI below 5, record the result, then with RSI below 10, record the result, then 15, then 20, all the way up. You end up with a table that shows you how the strategy performed across every value. Same thing for any other parameter. If you're sweeping two parameters at once, say RSI threshold and hold period, you run every combination, five RSI values, times five hold periods, equals 25 back tests. That's a parameter grid. Different engines run all of this automatically. You just tell the engine, sweep these values in the config, and it does the work. You get back a table sorted by whatever metric you care about, sharp ratio, k-gore, win rate, and you can see at a glance which parameter combinations worked. Now here's the part where almost everyone screws up. You look at the table. You find the single best row, the one with the highest sharp or the highest return. And you say, great, that's my strategy. You take those exact parameter values and you start trading. Congratulations, you have just over fit. Here's the problem. If you test 500 parameter combinations, one of them is going to look amazing purely by luck. The back test might show 40% Kager because the specific values you picked happen to align with a specific noise in your historical data, changes start date by a month, or rerun on different tickers, and the result collapses. The best combination wasn't really best, it was just the luckiest on that specific dataset. This is called curve fitting, and is probably the single biggest reason retail traders think they found a gold mine and then lose money in live trading. So how do you tell the difference between a genuinely good parameter value and one that just got lucky? You look at the shape of the parameter surface. Here's the mental model I use, imagine the parameter sweep as a landscape. Each parameter combination is a point on a map, and the height of each point is the performance metric. You're looking for a broad plateau of good values. A mountain with a flat top that's high across a wide area. That means the strategy works across a range of similar parameter values. It's robust. What you don't want is a single sharp spike, a pinnacle where exactly one parameter combination performs brilliantly and everything around it performs poorly. That's not a real edge, that's a lottery ticket. If your strategy only works at RSI less than 11.5 but fails at 10 or 13, you haven't found an edge. You found noise. The test is adjacency. If you pick a parameter value, the neighboring value should give you similar results. If RSI below 10 gives a sharp of 1.2, and RSI below 15 gives a sharp of 1.1, and RSI below 20 gives a sharp of 1.0, that's a robust parameter. It's a gentle slope, not a cliff. If RSI below 10 gives a sharp of 1.8, and RSI below 8 gives 0.3, and RSI below 12 gives 0.4, that's a cliff. Run away. This leads to a counterintuitive guideline. Don't pick the best parameter value. Pick one that's near the middle of a broad plateau. The slightly worse value that's surrounded by other good values is almost always better than the single peak because it's much more likely to hold up when you go live. Now there's another trap, dimensionality. If you sweep one parameter over 10 values, you have 10 tests. If you sweep 5 parameters each over 10 values, you have 100,000 combinations. With that many tests, some of them will look incredible by sheer chance. The more parameters you optimize, the easier it becomes to overfit. The discipline here is, sweep as few parameters as possible. If you don't need to sweep a parameter, leave it at a reasonable default. Only optimize the values you have specific questions about. Fewer knobs means less overfitting risk. Another thing worth knowing, not all parameters are equally important. Usually one or two parameters do most of the work. The rest barely matter. When you sweep, you'll often find that cagger changes by 20 percentage points when you move your RSI threshold, but barely moves when you change your stop width. That tells you something, the RSI threshold is the real lever, and the stop width is basically noise within a reasonable range. Focus your testing on the levers. Set the noise parameters to same defaults and leave them alone. One more thing, parameter sweeping gives you hypotheses. It doesn't give you answers. Even if you find a parameter value that sits in the middle of a nice plateau, you still don't know if the strategy is real. You know it worked on this specific slice of data. That's all. To actually validate that a strategy is real, you need to test it on data it's never seen. And that's what the next video is about, walk forward testing. It's the discipline that separates back tests that look good from strategies that actually make money. See you there.
