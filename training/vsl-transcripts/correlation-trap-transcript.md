# Correlation Trap — Transcript

**Source:** `vsl-audio/correlation-trap.m4a`
**Duration:** 352.0s
**Language:** en (prob 1.00)

---

[0.0s - 4.8s] Alright in the last video I said the magic is in correlation collect strategies that don't move

[4.8s - 10.3s] together and the portfolio gets smoother. Simple idea. This video is about the way that simple idea

[10.3s - 15.4s] quietly blows up in your face because it happened to me and it's the single most common mistake I see.

[15.4s - 19.9s] Here's the trap. You go and build a handful of strategies that feel completely different,

[19.9s - 24.4s] different names, different indicators, different entry rules. You're convinced you've got real

[24.4s - 29.6s] variety. Then you actually measure the correlation matrix and they're nearly all the same trade.

[29.6s - 33.7s] Your diversified portfolio is one that wearing a bunch of different outfits.

[33.7s - 37.8s] Let me tell you exactly how this bit us because the numbers are almost funny.

[37.8s - 43.0s] At one point we had a solid trend following portfolio built around equities and we wanted

[43.0s - 48.7s] to diversify it. The textbook answer is add mean reversion. Trend following and mean reversion

[48.7s - 54.0s] are supposed to be natural opposites. Trend following rides extremes mean reversion fades them.

[54.0s - 58.0s] They're supposed to profit in different market conditions. So we built nine different mean

[58.0s - 63.0s] reversion strategies to add to the mix. Nine different oversold thresholds, different exits,

[63.0s - 68.2s] different stocks. Then we measured the correlation of each one against our existing trend following

[68.2s - 74.8s] portfolio and every single one of the nine came back positively correlated not near zero positive

[74.8s - 81.7s] somewhere between about 0.18 and 0.62. We had set out to add the natural diversifier to our portfolio

[81.7s - 86.5s] and instead we'd added nine more versions of the bet we already had. So we sat down and asked

[86.6s - 91.9s] the obvious question. How is that even possible mean reversion and trend following are supposed

[91.9s - 97.3s] to be opposites. Why did our mean reversion stay glued to our trend following? And the answer once

[97.3s - 103.0s] we found it was humbling. It was a single rule that every one of those nine strategies had in common.

[103.0s - 107.9s] The 200 day moving average filter let me explain what that filter does because it's a perfectly

[107.9s - 112.3s] sensible rule that quietly destroyed exactly what we were trying to build. Remember from the mean

[112.3s - 117.3s] reversion video buying dips in a downtrend is catching a falling knife. So the standard smart

[117.3s - 122.2s] responsible thing to do is add a trend filter only by the dip if the market is above its 200 day

[122.2s - 127.2s] moving average. In other words, only buy dips when the broader market is in an uptrend. That rule

[127.2s - 131.7s] cuts your drawdowns roughly in half. It's good risk management. We were right to want it. But

[131.7s - 136.5s] look at what it actually does to your exposure. It means your mean reversion strategy is only ever

[136.5s - 141.5s] long stocks when stocks are in an uptrend and it sits in cash when stocks are in a downtrend.

[141.6s - 146.2s] Now go look at our trend following strategy. What does it do? It's long stocks when stocks

[146.2s - 150.5s] are in an uptrend and it's in cash when stocks are in a downtrend. They're the same exposure.

[150.5s - 154.8s] One of them buys dips and the other rides break out. Sure, the entry signal is different,

[154.8s - 159.1s] but underneath both of them are just different ways of being long equities during uptrends

[159.1s - 163.5s] and hiding in cash during downtrends. When the market falls apart, they both go to cash

[163.5s - 167.4s] at the same time. When the market rips, they're both long at the same time. Of course they're

[167.4s - 172.2s] correlated. We built them to be. And here's the part that really stung. The filter we added

[172.2s - 177.0s] to be safe, the responsible drawdown cutting trend filter is the exact thing that destroyed

[177.0s - 181.4s] the diversification we were chasing. The safety net and the diversification were working against

[181.4s - 185.8s] each other and we didn't see it because each piece looked correct on its own. So this is the

[185.8s - 191.3s] deep lesson and I want you to really internalize it because it reframes the entire portfolio game.

[191.3s - 196.5s] True diversification comes from changing the return source, not from changing the entry signal. Say

[196.5s - 201.7s] that one more way, two strategies that are both long, the same asset class in the same direction,

[201.7s - 206.7s] gated to the same market condition, cannot be uncorrelated. It doesn't matter that one uses RSI

[206.7s - 211.1s] and one uses a breakout and one uses a moving average crossover. Those are just three different

[211.1s - 215.3s] doorways into the same room. There are three ways of being long equities in an uptrend.

[215.3s - 220.5s] The indicator is cosmetic. The exposure is what determines correlation. This is why a strategy's

[220.5s - 226.0s] name lies to you. Mean reversion sounds like the opposite of trend following, but along only

[226.1s - 232.1s] uptrend filtered mean reversion strategy on tech stocks and along only trend strategy on tech stocks

[232.1s - 237.0s] are economic siblings, whatever you call them. The label tells you the mechanic, it does not tell

[237.0s - 242.8s] you the exposure and correlation only cares about the exposure. So here's the test I run now and it

[242.8s - 248.4s] would have saved me all nine of those wasted strategies before I even back test a candidate diversifier.

[248.4s - 255.0s] I ask one question, what is this strategy actually exposed to and when, not what's the entry signal,

[255.0s - 260.8s] what's the underlying bet? Is it long or short? What asset class under what market condition is

[260.8s - 265.8s] it allowed to have a position? If the honest answer to those questions matches a strategy I already own,

[265.8s - 270.2s] it's going to be correlated and I don't need to run the back test to know the portfolio won't improve.

[270.2s - 274.9s] I can see the trap before I fall in it and when I'm not sure when a strategy is complicated enough

[274.9s - 280.3s] that I can't eyeball its exposure, I don't guess. I just compute the correlation directly against

[280.3s - 284.6s] everything already in the portfolio and I look hardest at the crisis periods like we covered

[284.6s - 289.1s] last time. The matrix doesn't care about my story for why a strategy should be different.

[289.1s - 294.7s] It shows me what's actually true. One more thing, because there's a tempting wrong fix here, when we

[294.7s - 300.0s] figured out the filter was the problem, the obvious reaction was, okay, just remove the 200-day filter,

[300.0s - 304.6s] then the mean reversion will buy dips in all markets, including downtrends and it'll day

[304.6s - 309.4s] correlate and that's technically true. It does day correlate, but now you're back to catching

[309.4s - 313.6s] falling knives in bear markets, which is exactly the risk the filter was protecting you from.

[313.6s - 318.2s] So you can't just rip the safety net out and call it diversification. You've traded one problem

[318.2s - 323.0s] for a worse one. The real answer isn't to break your good strategy. It's to go find a genuinely

[323.0s - 327.2s] different return source and that's the whole next video, because once you understand that

[327.2s - 331.8s] diversification means changing the source of returns, the obvious question is, okay, what actually

[331.8s - 336.9s] does that? What are the return sources that genuinely don't move with a long equity portfolio?

[336.9s - 341.4s] That's where the real diversifiers live, different asset classes, different time slices of the day,

[341.4s - 346.7s] the short side, and genuinely different mechanisms. We found a few that work beautifully and at least

[346.7s - 350.2s] one that was the single biggest breakthrough of the whole project. Let's go find what actually

[350.2s - 357.4s] diversifies. See you in the next one.


---

## Clean Transcript

Alright in the last video I said the magic is in correlation collect strategies that don't move together and the portfolio gets smoother. Simple idea. This video is about the way that simple idea quietly blows up in your face because it happened to me and it's the single most common mistake I see. Here's the trap. You go and build a handful of strategies that feel completely different, different names, different indicators, different entry rules. You're convinced you've got real variety. Then you actually measure the correlation matrix and they're nearly all the same trade. Your diversified portfolio is one that wearing a bunch of different outfits. Let me tell you exactly how this bit us because the numbers are almost funny. At one point we had a solid trend following portfolio built around equities and we wanted to diversify it. The textbook answer is add mean reversion. Trend following and mean reversion are supposed to be natural opposites. Trend following rides extremes mean reversion fades them. They're supposed to profit in different market conditions. So we built nine different mean reversion strategies to add to the mix. Nine different oversold thresholds, different exits, different stocks. Then we measured the correlation of each one against our existing trend following portfolio and every single one of the nine came back positively correlated not near zero positive somewhere between about 0.18 and 0.62. We had set out to add the natural diversifier to our portfolio and instead we'd added nine more versions of the bet we already had. So we sat down and asked the obvious question. How is that even possible mean reversion and trend following are supposed to be opposites. Why did our mean reversion stay glued to our trend following? And the answer once we found it was humbling. It was a single rule that every one of those nine strategies had in common. The 200 day moving average filter let me explain what that filter does because it's a perfectly sensible rule that quietly destroyed exactly what we were trying to build. Remember from the mean reversion video buying dips in a downtrend is catching a falling knife. So the standard smart responsible thing to do is add a trend filter only by the dip if the market is above its 200 day moving average. In other words, only buy dips when the broader market is in an uptrend. That rule cuts your drawdowns roughly in half. It's good risk management. We were right to want it. But look at what it actually does to your exposure. It means your mean reversion strategy is only ever long stocks when stocks are in an uptrend and it sits in cash when stocks are in a downtrend. Now go look at our trend following strategy. What does it do? It's long stocks when stocks are in an uptrend and it's in cash when stocks are in a downtrend. They're the same exposure. One of them buys dips and the other rides break out. Sure, the entry signal is different, but underneath both of them are just different ways of being long equities during uptrends and hiding in cash during downtrends. When the market falls apart, they both go to cash at the same time. When the market rips, they're both long at the same time. Of course they're correlated. We built them to be. And here's the part that really stung. The filter we added to be safe, the responsible drawdown cutting trend filter is the exact thing that destroyed the diversification we were chasing. The safety net and the diversification were working against each other and we didn't see it because each piece looked correct on its own. So this is the deep lesson and I want you to really internalize it because it reframes the entire portfolio game. True diversification comes from changing the return source, not from changing the entry signal. Say that one more way, two strategies that are both long, the same asset class in the same direction, gated to the same market condition, cannot be uncorrelated. It doesn't matter that one uses RSI and one uses a breakout and one uses a moving average crossover. Those are just three different doorways into the same room. There are three ways of being long equities in an uptrend. The indicator is cosmetic. The exposure is what determines correlation. This is why a strategy's name lies to you. Mean reversion sounds like the opposite of trend following, but along only uptrend filtered mean reversion strategy on tech stocks and along only trend strategy on tech stocks are economic siblings, whatever you call them. The label tells you the mechanic, it does not tell you the exposure and correlation only cares about the exposure. So here's the test I run now and it would have saved me all nine of those wasted strategies before I even back test a candidate diversifier. I ask one question, what is this strategy actually exposed to and when, not what's the entry signal, what's the underlying bet? Is it long or short? What asset class under what market condition is it allowed to have a position? If the honest answer to those questions matches a strategy I already own, it's going to be correlated and I don't need to run the back test to know the portfolio won't improve. I can see the trap before I fall in it and when I'm not sure when a strategy is complicated enough that I can't eyeball its exposure, I don't guess. I just compute the correlation directly against everything already in the portfolio and I look hardest at the crisis periods like we covered last time. The matrix doesn't care about my story for why a strategy should be different. It shows me what's actually true. One more thing, because there's a tempting wrong fix here, when we figured out the filter was the problem, the obvious reaction was, okay, just remove the 200-day filter, then the mean reversion will buy dips in all markets, including downtrends and it'll day correlate and that's technically true. It does day correlate, but now you're back to catching falling knives in bear markets, which is exactly the risk the filter was protecting you from. So you can't just rip the safety net out and call it diversification. You've traded one problem for a worse one. The real answer isn't to break your good strategy. It's to go find a genuinely different return source and that's the whole next video, because once you understand that diversification means changing the source of returns, the obvious question is, okay, what actually does that? What are the return sources that genuinely don't move with a long equity portfolio? That's where the real diversifiers live, different asset classes, different time slices of the day, the short side, and genuinely different mechanisms. We found a few that work beautifully and at least one that was the single biggest breakthrough of the whole project. Let's go find what actually diversifies. See you in the next one.
