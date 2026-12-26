# Audit Mindset — Transcript

**Source:** `vsl-audio/audit-mindset.m4a`
**Duration:** 362.5s
**Language:** en (prob 1.00)

---

[0.0s - 4.0s] Alright, this might be the most important video in the course, and it's the one I most wished

[4.0s - 6.8s] someone had drilled into my head 10 years ago.

[6.8s - 11.0s] Remember the story I told in the first video, the yoyo pattern of finding a strategy, getting

[11.0s - 15.3s] excited, then realizing the code was cheating somewhere and the edge was fake.

[15.3s - 18.5s] That happened to me probably 20 or 30 times over the years.

[18.5s - 22.4s] Every single time I'd build something, I'd see an amazing back test result, I'd start

[22.4s - 26.2s] planning how to deploy it, and then either I'd catch a bug or someone else would point

[26.2s - 28.4s] out a flaw and the whole thing would collapse.

[28.4s - 30.0s] Here's the thing I eventually learned.

[30.0s - 34.2s] If a back test result looks too good to be true, it almost certainly is.

[34.2s - 35.7s] That's the audit mindset.

[35.7s - 42.7s] When you see 40% Kager, 90% win rate, sharp of 3.0, your default reaction should not be

[42.7s - 45.0s] excitement, it should be suspicion.

[45.0s - 48.1s] Your first thought should be, where is this cheating?

[48.1s - 50.2s] What bug is producing these numbers?

[50.2s - 52.4s] Because profitable trading is hard.

[52.4s - 56.0s] If your back test is showing results that are dramatically better than what working professional

[56.0s - 59.7s] traders achieve, you haven't discovered a goldmine, you've got a bug.

[59.7s - 62.9s] Let me walk through the most common bugs so you can spot them.

[62.9s - 64.6s] Number one, look ahead bias.

[64.6s - 69.7s] This is where your code uses information from the future to make decisions in the past.

[69.7s - 74.5s] A classic example, you calculate today's signal using today's closing price, and then you execute

[74.5s - 76.8s] the trade at today's opening price.

[76.8s - 79.8s] In real life, you don't know today's clothes when the market opens.

[79.8s - 83.0s] So the trade you took is based on information you wouldn't have had.

[83.0s - 86.9s] Every back test you run needs to answer the question, would this information have been

[86.9s - 89.7s] available at the moment the trade was executed?

[89.7s - 91.8s] If not, it's look ahead bias.

[91.8s - 93.9s] Number two, same bar fills.

[93.9s - 97.0s] This one killed a whole family of intraday strategies I tested.

[97.0s - 102.2s] Here's the setup, you're using 15 minute bars, your strategy enters at one price, and exits

[102.2s - 104.8s] at another price on the same 15 minute bar.

[104.8s - 110.0s] The back test records both as successful, but in reality you have no idea whether the bar hit

[110.0s - 115.3s] your entry price first or your exit price first, you can't know without tick level data.

[115.3s - 119.3s] The back test is basically assuming you got the best possible fill sequence which you wouldn't

[119.3s - 121.2s] have gotten in live trading.

[121.2s - 125.9s] When I finally audited this properly, strategies that looked like they had a solid edge turned

[125.9s - 130.9s] out to be pure artifacts of the back test engine assuming impossible fill sequences,

[130.9s - 133.8s] the edge wasn't real, the bug was the edge.

[133.8s - 135.0s] Number three, inverted stops.

[135.0s - 138.6s] This is embarrassing, but I've seen it multiple times, including in my own code.

[138.6s - 143.1s] Your stop loss is supposed to be below your entry price for a long position, but because

[143.1s - 147.5s] of a sign error or a misplaced variable, it ends up above your entry.

[147.5s - 151.5s] Every time the stop triggers, it's actually a winner instead of a loser.

[151.5s - 154.8s] Win rate looks amazing, it's completely fake.

[154.8s - 156.6s] Number four, survivorship bias.

[156.6s - 161.6s] You test the stock-baking strategy on the current S&P 500 going back 20 years, but the

[161.6s - 166.1s] current S&P 500 only contains companies that survived through the ones that when bankrupt

[166.1s - 170.4s] are silently missing from your data, your strategy looks amazing because it's literally

[170.4s - 174.7s] impossible for it to have picked a bankrupt stock, those stocks aren't in the data.

[174.7s - 177.4s] Number five, data leakage through pre-processing.

[177.4s - 182.3s] You normalize your features using the mean and standard deviation of the entire data set,

[182.3s - 183.9s] including the test period.

[183.9s - 187.7s] Information about the future has leaked into the normalization, subtle but real.

[187.7s - 189.6s] There are more, but those are the big ones.

[189.6s - 192.4s] Every back test you run, you need to check for all of these.

[192.4s - 197.8s] Now, here's the more nuanced lesson on logical audits, reading code and checking for bugs.

[197.8s - 199.1s] Catch some of these, but not all.

[199.1s - 202.8s] Some bugs are logically consistent, but produce impossible results in real trading.

[202.8s - 206.0s] The same bar fill issue I mentioned is exactly that kind.

[206.0s - 208.1s] The code is perfectly self-consistent.

[208.1s - 210.8s] It's just that what it's simulating is impossible.

[210.8s - 213.0s] For those bugs, you need visual audits.

[213.0s - 216.7s] You pull up a chart of an actual trade, the back test claims you took, and you look at it

[216.7s - 217.7s] with your eyes.

[217.7s - 220.7s] You check, did the bar actually trade at that price?

[220.7s - 223.3s] Does the entry make sense given the bars range?

[223.3s - 226.2s] Does the exit match what the strategy rules would have done live?

[226.2s - 230.3s] In my own experience, multiple rounds of code audits have missed bugs that were immediately

[230.3s - 232.3s] obvious once I looked at a chart.

[232.3s - 234.1s] Don't skip the visual step.

[234.1s - 237.6s] Generate charts of a random sample of trades, and actually look at them.

[237.6s - 239.9s] And here's another thing, audit the audit.

[239.9s - 242.4s] Sometimes the fix for a bug is itself wrong.

[242.4s - 247.3s] I've had cases where an auditor flagged a bug, I fixed it, the numbers got much worse.

[247.3s - 251.3s] I thought, oh well, the strategy was fake, but the fix was over correcting.

[251.3s - 254.5s] The real bug was subtler, and the correction killed a real edge.

[254.5s - 258.2s] The lesson, when you fix something, check that the fix makes sense too.

[258.2s - 260.4s] Don't just trust the corrected numbers.

[260.4s - 263.9s] One more category of bug I want to mention, transaction costs.

[263.9s - 268.4s] Your back test runs without slippage, without commissions, without bid-ask spread.

[268.4s - 272.1s] In live trading, those costs can easily be half a percent per trade.

[272.1s - 277.0s] For a strategy that turns over frequently that adds up fast, a strategy showing 15% annual

[277.0s - 281.5s] return before costs might be 5% after costs, or negative.

[281.5s - 283.5s] Always model costs, even if roughly.

[283.5s - 287.3s] An edge that only exists before transaction costs is not an edge.

[287.3s - 289.7s] One more thing, the hardest part of all this is emotional.

[289.7s - 293.2s] You want the strategy to work, you spent hours, days, weeks on it.

[293.2s - 296.7s] Finding a bug means you wasted that time, and the exciting thing you thought you had

[296.7s - 298.0s] is actually nothing.

[298.0s - 299.1s] It's painful.

[299.1s - 303.7s] Most people, myself included, will unconsciously avoid looking too hard at a strategy that's producing

[303.7s - 307.7s] amazing numbers because they don't want to find the reason it's actually wrong.

[307.7s - 308.9s] You have to fight that.

[308.9s - 311.3s] Be more skeptical of your wins than your losses.

[311.3s - 315.7s] If a strategy is producing a mediocre sharp, it's probably telling you the truth.

[315.7s - 319.8s] If it's producing spectacular numbers, assume it's lying until you've proven otherwise.

[319.8s - 324.4s] The traders who survive long-term are the ones who kill their own ideas the hardest.

[324.4s - 327.5s] Every strategy you trust is one you've tried to break and failed.

[327.5s - 331.4s] Here's the habit I try to build for every new strategy result before I celebrate.

[331.4s - 335.0s] I spend time actively looking for the reason the result might be wrong.

[335.0s - 339.6s] I write down possible bugs, I check them, I look at individual trades, I compare entry

[339.6s - 344.4s] prices to bar ranges, I verify the time zone is right, I make sure the data source is what

[344.4s - 349.7s] I think it is, only after I've failed to find a bug do I start taking the results seriously.

[349.7s - 351.9s] That sounds paranoid, it should.

[351.9s - 355.0s] Trading is one of the few fields where paranoia is a survival trait.

[355.0s - 357.5s] In the next video, the flip side.

[357.5s - 361.1s] Simplicity wins, why the cleanest, simplest version of a strategy usually beats the complex

[361.1s - 362.1s] one.

[362.1s - 362.3s] See you there.


---

## Clean Transcript

Alright, this might be the most important video in the course, and it's the one I most wished someone had drilled into my head 10 years ago. Remember the story I told in the first video, the yoyo pattern of finding a strategy, getting excited, then realizing the code was cheating somewhere and the edge was fake. That happened to me probably 20 or 30 times over the years. Every single time I'd build something, I'd see an amazing back test result, I'd start planning how to deploy it, and then either I'd catch a bug or someone else would point out a flaw and the whole thing would collapse. Here's the thing I eventually learned. If a back test result looks too good to be true, it almost certainly is. That's the audit mindset. When you see 40% Kager, 90% win rate, sharp of 3.0, your default reaction should not be excitement, it should be suspicion. Your first thought should be, where is this cheating? What bug is producing these numbers? Because profitable trading is hard. If your back test is showing results that are dramatically better than what working professional traders achieve, you haven't discovered a goldmine, you've got a bug. Let me walk through the most common bugs so you can spot them. Number one, look ahead bias. This is where your code uses information from the future to make decisions in the past. A classic example, you calculate today's signal using today's closing price, and then you execute the trade at today's opening price. In real life, you don't know today's clothes when the market opens. So the trade you took is based on information you wouldn't have had. Every back test you run needs to answer the question, would this information have been available at the moment the trade was executed? If not, it's look ahead bias. Number two, same bar fills. This one killed a whole family of intraday strategies I tested. Here's the setup, you're using 15 minute bars, your strategy enters at one price, and exits at another price on the same 15 minute bar. The back test records both as successful, but in reality you have no idea whether the bar hit your entry price first or your exit price first, you can't know without tick level data. The back test is basically assuming you got the best possible fill sequence which you wouldn't have gotten in live trading. When I finally audited this properly, strategies that looked like they had a solid edge turned out to be pure artifacts of the back test engine assuming impossible fill sequences, the edge wasn't real, the bug was the edge. Number three, inverted stops. This is embarrassing, but I've seen it multiple times, including in my own code. Your stop loss is supposed to be below your entry price for a long position, but because of a sign error or a misplaced variable, it ends up above your entry. Every time the stop triggers, it's actually a winner instead of a loser. Win rate looks amazing, it's completely fake. Number four, survivorship bias. You test the stock-baking strategy on the current S&P 500 going back 20 years, but the current S&P 500 only contains companies that survived through the ones that when bankrupt are silently missing from your data, your strategy looks amazing because it's literally impossible for it to have picked a bankrupt stock, those stocks aren't in the data. Number five, data leakage through pre-processing. You normalize your features using the mean and standard deviation of the entire data set, including the test period. Information about the future has leaked into the normalization, subtle but real. There are more, but those are the big ones. Every back test you run, you need to check for all of these. Now, here's the more nuanced lesson on logical audits, reading code and checking for bugs. Catch some of these, but not all. Some bugs are logically consistent, but produce impossible results in real trading. The same bar fill issue I mentioned is exactly that kind. The code is perfectly self-consistent. It's just that what it's simulating is impossible. For those bugs, you need visual audits. You pull up a chart of an actual trade, the back test claims you took, and you look at it with your eyes. You check, did the bar actually trade at that price? Does the entry make sense given the bars range? Does the exit match what the strategy rules would have done live? In my own experience, multiple rounds of code audits have missed bugs that were immediately obvious once I looked at a chart. Don't skip the visual step. Generate charts of a random sample of trades, and actually look at them. And here's another thing, audit the audit. Sometimes the fix for a bug is itself wrong. I've had cases where an auditor flagged a bug, I fixed it, the numbers got much worse. I thought, oh well, the strategy was fake, but the fix was over correcting. The real bug was subtler, and the correction killed a real edge. The lesson, when you fix something, check that the fix makes sense too. Don't just trust the corrected numbers. One more category of bug I want to mention, transaction costs. Your back test runs without slippage, without commissions, without bid-ask spread. In live trading, those costs can easily be half a percent per trade. For a strategy that turns over frequently that adds up fast, a strategy showing 15% annual return before costs might be 5% after costs, or negative. Always model costs, even if roughly. An edge that only exists before transaction costs is not an edge. One more thing, the hardest part of all this is emotional. You want the strategy to work, you spent hours, days, weeks on it. Finding a bug means you wasted that time, and the exciting thing you thought you had is actually nothing. It's painful. Most people, myself included, will unconsciously avoid looking too hard at a strategy that's producing amazing numbers because they don't want to find the reason it's actually wrong. You have to fight that. Be more skeptical of your wins than your losses. If a strategy is producing a mediocre sharp, it's probably telling you the truth. If it's producing spectacular numbers, assume it's lying until you've proven otherwise. The traders who survive long-term are the ones who kill their own ideas the hardest. Every strategy you trust is one you've tried to break and failed. Here's the habit I try to build for every new strategy result before I celebrate. I spend time actively looking for the reason the result might be wrong. I write down possible bugs, I check them, I look at individual trades, I compare entry prices to bar ranges, I verify the time zone is right, I make sure the data source is what I think it is, only after I've failed to find a bug do I start taking the results seriously. That sounds paranoid, it should. Trading is one of the few fields where paranoia is a survival trait. In the next video, the flip side. Simplicity wins, why the cleanest, simplest version of a strategy usually beats the complex one. See you there.
