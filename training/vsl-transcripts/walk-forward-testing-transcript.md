# Walk Forward Testing — Transcript

**Source:** `vsl-audio/walk-forward-testing.m4a`
**Duration:** 330.4s
**Language:** en (prob 1.00)

---

[0.0s - 3.9s] Alright, so in the last video we talked about parameter sweeping, trying lots of values,

[3.9s - 8.1s] and looking at which ones perform well, we talked about the overfitting trap,

[8.1s - 12.9s] and how picking the single best combination is usually a lottery ticket, not a strategy.

[12.9s - 17.4s] This video is about the solution, or at least the closest thing to a solution we have.

[17.4s - 22.3s] It's called Walk Forward Testing, and it's the discipline that separates a back test that just

[22.3s - 27.0s] looks good from a strategy that actually has a chance of making money in real trading.

[27.0s - 31.2s] Let's start with the core problem. When you sweep parameters and pick the best values,

[31.2s - 36.0s] you fit those values to your historical data. If you then report the back test result using those

[36.0s - 40.9s] same parameters on the same data, the result is meaningless. You've asked, how would this strategy

[40.9s - 45.7s] have done in the past, and answered with the best possible version of the strategy in the past?

[45.7s - 50.1s] Of course, it looks amazing. You selected it to look amazing. The honest question is different.

[50.1s - 54.5s] It's, how would this strategy perform on data? It's never seen. That's the only question that

[54.6s - 60.3s] matters, because when you actually trade live, every day is new data the strategy has never seen.

[60.3s - 65.8s] The basic idea of Walk Forward Testing is to simulate that. You split your historical data into two pieces.

[65.8s - 70.6s] The first piece is called In-Sample. You use that for everything. Developing the strategy,

[70.6s - 76.0s] sweeping parameters, picking the best values, go nuts, overfit if you want. It doesn't matter.

[76.0s - 80.8s] Then the second piece, the out-of-sample. You set aside and don't look at. Once you've

[80.8s - 85.9s] locked in your strategy and your parameters on the in-sample data, you run the strategy on the

[85.9s - 91.9s] out-of-sample data exactly once. Whatever result you get, that's the real answer. If the strategy

[91.9s - 99.2s] made 25% on the in-sample data and made 0% on the out-of-sample, you overfit. The strategy is noise.

[99.2s - 106.6s] Throw it out. If the strategy made 25% on in-sample and 18% on out-of-sample, you've got a real edge.

[106.6s - 110.6s] There's always going to be some decay. Out-of-sample is always worse than in-sample,

[110.6s - 116.0s] because in-sample is optimized and out-of-sample isn't. But if the out-of-sample result is positive

[116.0s - 121.6s] and in the same ballpark, you've got something real. How much decay is normal? A rough rule of thumb.

[121.6s - 128.4s] Expect out-of-sample performance to be about 60 to 80% of in-sample. So if in-sample sharp is 1.5,

[128.4s - 137.4s] an OOS sharp of 1.0 to 1.2 is healthy. Below 0.5 is concerning. Below 0 means your strategy is fake.

[138.3s - 144.2s] Now walk forward takes us one step further. Instead of just one split, you do it repeatedly rolling

[144.2s - 150.2s] through the data. You optimize on years 1 through 3, test on year 4, then you optimize on years 2 through

[150.2s - 155.8s] 4, test on year 5, then years 3 through 5, test year 6, and so on. You end up with a bunch of

[155.8s - 160.3s] out-of-sample windows stitched together, and you can see how the strategy performed across

[160.3s - 165.8s] different market regimes. This gives you a much more honest picture. Maybe the strategy does great

[165.8s - 172.3s] in bull markets and terrible in bear markets. Maybe it works from 2010 to 2019 but dies after 2020.

[172.3s - 177.0s] Maybe it's consistent across every window. You only find out by running multiple walks.

[177.0s - 181.8s] The test I look for, I want the strategy to be positive and at least 4 out of 5 out of sample

[181.8s - 188.2s] windows. 5 out of 5 is rare and very strong. 3 out of 5 is marginal. 2 out of 5 is a fail.

[188.2s - 193.3s] Now a few practical notes. One, it's tempting to peek at the out-of-sample data. Don't. Every time

[193.3s - 197.8s] you look at it, you contaminate it. Once you've seen out-of-sample performance, anything you change

[197.8s - 202.5s] based on what you saw is effectively in-sample optimization. That's called information leakage,

[202.5s - 207.3s] and it's how people fool themselves into believing walk forward testing validated their strategy

[207.3s - 212.8s] when really they just iterated on the whole data set. 2 walk forward testing is not a one-time thing.

[212.8s - 218.3s] You do it at the end before trading, but you should also plan to redo it every year or so on live data.

[218.3s - 224.2s] A strategy that passed walk forward in 2020 might have stopped working in 2023. Markets change.

[224.2s - 229.0s] Stay paranoid. 3 don't over interpret a single walk forward result. If you tested one strategy

[229.0s - 234.5s] and it passed great. If you tested 50 strategies and one of them passed, that one is probably just lucky.

[234.6s - 239.4s] The more things you test, the more you need to adjust for the fact that some will pass by chance.

[239.4s - 244.6s] This is sometimes called multiple comparison bias. The fix is to be extra suspicious when you've

[244.6s - 249.8s] been testing a lot and to set a higher bar before you trust any single result. 4 this applies at

[249.8s - 254.8s] the portfolio level 2. If you're combining strategies, test the combination out-of-sample,

[254.8s - 259.0s] not just the individual strategies. Sometimes strategies that each work individually

[259.0s - 263.2s] combine into a portfolio that doesn't, usually because they're more correlated than they looked.

[263.2s - 268.6s] 5 the length of your out-of-sample matters. Two months of OOS data is basically useless.

[268.6s - 273.6s] You want years, ideally covering at least one bull market and one significant correction.

[273.6s - 277.0s] If your out-of-sample period is too short to include a variety of conditions,

[277.0s - 282.3s] you haven't really tested much. The honest truth, walk forward testing is not a guarantee.

[282.3s - 287.0s] A strategy can pass every walk forward test you give it and still fail in live trading.

[287.0s - 291.0s] Markets evolve, things that worked, stop working. There's no magic bullet,

[291.0s - 295.6s] but walk forward is the best filter we have. It catches the obvious overfits.

[295.6s - 301.0s] It catches the one-raging strategies. It catches the accidentally brilliant parameter combinations.

[301.0s - 305.0s] It's the minimum bar strategy needs to clear before you put real money on it.

[305.0s - 309.2s] One way to think about it, if a strategy fails walk forward, it's almost certainly fake.

[309.2s - 313.5s] If it passes, it might be real. That's asymmetric, but it's still useful.

[313.5s - 317.7s] You're trying to avoid deploying fake strategies. Walk forward doesn't prove something works.

[317.7s - 319.9s] It just flags the things that definitely don't.

[319.9s - 323.3s] In the next video, we're going to go even deeper on trust and verification,

[323.3s - 328.0s] the audit mindset, because even a strategy that passes walk forward might be cheating

[328.0s - 335.8s] in ways you haven't noticed. See you there.


---

## Clean Transcript

Alright, so in the last video we talked about parameter sweeping, trying lots of values, and looking at which ones perform well, we talked about the overfitting trap, and how picking the single best combination is usually a lottery ticket, not a strategy. This video is about the solution, or at least the closest thing to a solution we have. It's called Walk Forward Testing, and it's the discipline that separates a back test that just looks good from a strategy that actually has a chance of making money in real trading. Let's start with the core problem. When you sweep parameters and pick the best values, you fit those values to your historical data. If you then report the back test result using those same parameters on the same data, the result is meaningless. You've asked, how would this strategy have done in the past, and answered with the best possible version of the strategy in the past? Of course, it looks amazing. You selected it to look amazing. The honest question is different. It's, how would this strategy perform on data? It's never seen. That's the only question that matters, because when you actually trade live, every day is new data the strategy has never seen. The basic idea of Walk Forward Testing is to simulate that. You split your historical data into two pieces. The first piece is called In-Sample. You use that for everything. Developing the strategy, sweeping parameters, picking the best values, go nuts, overfit if you want. It doesn't matter. Then the second piece, the out-of-sample. You set aside and don't look at. Once you've locked in your strategy and your parameters on the in-sample data, you run the strategy on the out-of-sample data exactly once. Whatever result you get, that's the real answer. If the strategy made 25% on the in-sample data and made 0% on the out-of-sample, you overfit. The strategy is noise. Throw it out. If the strategy made 25% on in-sample and 18% on out-of-sample, you've got a real edge. There's always going to be some decay. Out-of-sample is always worse than in-sample, because in-sample is optimized and out-of-sample isn't. But if the out-of-sample result is positive and in the same ballpark, you've got something real. How much decay is normal? A rough rule of thumb. Expect out-of-sample performance to be about 60 to 80% of in-sample. So if in-sample sharp is 1.5, an OOS sharp of 1.0 to 1.2 is healthy. Below 0.5 is concerning. Below 0 means your strategy is fake. Now walk forward takes us one step further. Instead of just one split, you do it repeatedly rolling through the data. You optimize on years 1 through 3, test on year 4, then you optimize on years 2 through 4, test on year 5, then years 3 through 5, test year 6, and so on. You end up with a bunch of out-of-sample windows stitched together, and you can see how the strategy performed across different market regimes. This gives you a much more honest picture. Maybe the strategy does great in bull markets and terrible in bear markets. Maybe it works from 2010 to 2019 but dies after 2020. Maybe it's consistent across every window. You only find out by running multiple walks. The test I look for, I want the strategy to be positive and at least 4 out of 5 out of sample windows. 5 out of 5 is rare and very strong. 3 out of 5 is marginal. 2 out of 5 is a fail. Now a few practical notes. One, it's tempting to peek at the out-of-sample data. Don't. Every time you look at it, you contaminate it. Once you've seen out-of-sample performance, anything you change based on what you saw is effectively in-sample optimization. That's called information leakage, and it's how people fool themselves into believing walk forward testing validated their strategy when really they just iterated on the whole data set. 2 walk forward testing is not a one-time thing. You do it at the end before trading, but you should also plan to redo it every year or so on live data. A strategy that passed walk forward in 2020 might have stopped working in 2023. Markets change. Stay paranoid. 3 don't over interpret a single walk forward result. If you tested one strategy and it passed great. If you tested 50 strategies and one of them passed, that one is probably just lucky. The more things you test, the more you need to adjust for the fact that some will pass by chance. This is sometimes called multiple comparison bias. The fix is to be extra suspicious when you've been testing a lot and to set a higher bar before you trust any single result. 4 this applies at the portfolio level 2. If you're combining strategies, test the combination out-of-sample, not just the individual strategies. Sometimes strategies that each work individually combine into a portfolio that doesn't, usually because they're more correlated than they looked. 5 the length of your out-of-sample matters. Two months of OOS data is basically useless. You want years, ideally covering at least one bull market and one significant correction. If your out-of-sample period is too short to include a variety of conditions, you haven't really tested much. The honest truth, walk forward testing is not a guarantee. A strategy can pass every walk forward test you give it and still fail in live trading. Markets evolve, things that worked, stop working. There's no magic bullet, but walk forward is the best filter we have. It catches the obvious overfits. It catches the one-raging strategies. It catches the accidentally brilliant parameter combinations. It's the minimum bar strategy needs to clear before you put real money on it. One way to think about it, if a strategy fails walk forward, it's almost certainly fake. If it passes, it might be real. That's asymmetric, but it's still useful. You're trying to avoid deploying fake strategies. Walk forward doesn't prove something works. It just flags the things that definitely don't. In the next video, we're going to go even deeper on trust and verification, the audit mindset, because even a strategy that passes walk forward might be cheating in ways you haven't noticed. See you there.
