# Prop Lesson 01 — Transcript

**Source:** `vsl-audio/prop-lesson-01.mp3`
**Duration:** 315.5s
**Language:** en (prob 1.00)

---

[0.0s - 3.0s] Most people approach a prop challenge as a trading problem.

[3.0s - 7.4s] It isn't. It's an arithmetic problem with three inputs, and once you can see all three,

[7.4s - 11.8s] you can tell before you pay whether the thing you're about to attempt is even possible.

[11.8s - 16.6s] Here's the whole of it. One, the firm publishes a drawdown limit. That's a fixed number.

[16.6s - 20.2s] You don't get to negotiate it, and it does not care how good your strategy is.

[20.2s - 25.2s] Two, your strategy has a drawdown of its own, measured in R, and it scales with the size you

[25.2s - 29.3s] trade. Two contracts is roughly twice the drawdown of one, three.

[29.3s - 34.4s] So the question is simply this, how small do you have to size for number two to fit inside?

[34.4s - 39.0s] Number one, that's it. That's the entire pre-flight check, and almost nobody runs it.

[39.0s - 44.1s] They pick a size because it feels about right, and then they find out. Before we compute anything,

[44.1s - 48.8s] one thing has to go. Wind rate is the number everybody talks about, and here it tells you almost

[48.8s - 55.0s] nothing. A strategy that wins 70% of the time and gives it all back on the losers will fail

[55.0s - 61.4s] a challenge. A strategy that wins 40% of the time with a tight stop can pass one comfortably.

[61.4s - 67.9s] What matters is two numbers. Your average R portrayed what you make on average per unit of risk,

[67.9s - 73.7s] and your max drawdown in R. The worst peak to trough run the strategy has ever produced.

[73.7s - 79.0s] And then the one that ties them together, total R divided by max drawdown in R.

[79.0s - 83.8s] That ratio is the whole story. It says how much profit the strategy produces per unit of

[83.8s - 89.8s] pain it puts you through. And pain is exactly what a prop firm is measuring you on. A firm does not

[89.8s - 95.0s] care how much you make. It cares how far you fall back from your best day. Now here's something that

[95.0s - 100.8s] surprises people. If you trade equities, you can size precisely. If you want your risk per trade

[100.8s - 106.9s] to be 100 dollars, you can almost always get it to 100 dollars. Buy fewer shares, buy more shares,

[106.9s - 112.2s] tune it exactly. Futures don't work like that. One contract is the smallest unit you have.

[112.2s - 118.5s] So at one contract, you can't adjust anything. Whatever your stop is, that is your R. You have no

[118.5s - 123.8s] resolution. And the counterintuitive consequence is that at one contract, you are not necessarily

[123.8s - 129.6s] safer. You're stuck. Your risk per trade is whatever the strategy stop happens to be that day.

[129.6s - 135.2s] And you cannot smooth it. More capital buys you resolution. On a bigger account, you can size

[135.2s - 140.5s] in a way that keeps your R consistent, which is why the same strategy can look meaningfully different

[140.5s - 147.7s] on a $50,000 account than on a $150,000 one. That's a real trade off with a real cost,

[147.7s - 153.1s] not a reason to always go bigger. Once you have those three numbers, two things fall out that you

[153.1s - 159.7s] could not get any other way. First, your pass rate at each size, not a guess. You run the strategy's

[159.7s - 165.3s] actual equity curve through the firm's actual rules thousands of times, and you count how often

[165.3s - 171.9s] it finishes. And second, this is the one nobody computes what a funded account is going to cost you.

[171.9s - 177.3s] You know the fee per attempt. You know your probability of passing at a given size. Put those

[177.3s - 182.6s] together and you get an expected number of attempts. And from that, an expected total spend to reach

[182.6s - 190.0s] one funded account, the fee divided by your pass rate. If a test costs $50 and you pass a quarter of

[190.1s - 195.8s] the time at your chosen size, then you should expect to spend about $200 to get funded,

[195.8s - 201.2s] not 50. Most people budget for one attempt and they're surprised for attempts later.

[201.2s - 206.2s] The arithmetic was available the whole time. That's a completely different question from

[206.2s - 211.6s] can I pass? It turns the whole thing into a budget, and a budget is something you can actually make a

[211.6s - 217.4s] decision about. Here's the trade off you're actually making. Every contract you add does two

[217.4s - 223.5s] things at once. In opposite directions, it gets you to the target faster, more per trade, fewer

[223.5s - 229.4s] trades needed, and it brings the drawdown limit closer, bigger swings against the fixed floor.

[229.4s - 234.1s] So your pass rate doesn't climb forever, and it doesn't fall forever either. It moves,

[234.1s - 239.0s] and where it peaks depends on your strategy, the firm's rules, and the account size, which is why

[239.0s - 245.0s] there is no universal right answer and why anybody selling you one is guessing. Here's what that

[245.0s - 250.4s] looks like in the simulation on one strategy. At a single contract, it finished about six times

[250.4s - 257.2s] in 10 and took roughly 60 days at two contracts, closer to three and a half in 10. That looks like

[257.2s - 263.6s] smaller is better, but it isn't a rule on a different strategy with a tighter stop. A single contract

[263.6s - 269.3s] finished almost every time and took well over 200 days. Three contracts dropped it to about seven

[269.4s - 276.1s] and 10 and got there in 65. Same tool, opposite conclusions, because the strategies are different.

[276.1s - 282.2s] And to be clear about what that is, you're looking at what a simulation produced on historical data.

[282.2s - 287.4s] Hypothetical performance has inherent limitations, and it is not a recommendation about what to trade.

[287.4s - 292.1s] What you actually put on is your call. The point of the curve isn't to hand you a number.

[292.1s - 297.0s] It's to show you the shape of your own trade off so you can choose where on it you want to sit.

[297.0s - 300.6s] So now you have the three numbers and you can compute a size from them.

[300.6s - 305.6s] But every one of those numbers came from a rule book and the rule book is not the same everywhere.

[305.6s - 311.4s] The next lesson is about the decision you make before any of this, which firm you're doing it at

[311.4s - 322.5s] and why that choice moves your odds more than your strategy does.


---

## Clean Transcript

Most people approach a prop challenge as a trading problem. It isn't. It's an arithmetic problem with three inputs, and once you can see all three, you can tell before you pay whether the thing you're about to attempt is even possible. Here's the whole of it. One, the firm publishes a drawdown limit. That's a fixed number. You don't get to negotiate it, and it does not care how good your strategy is. Two, your strategy has a drawdown of its own, measured in R, and it scales with the size you trade. Two contracts is roughly twice the drawdown of one, three. So the question is simply this, how small do you have to size for number two to fit inside? Number one, that's it. That's the entire pre-flight check, and almost nobody runs it. They pick a size because it feels about right, and then they find out. Before we compute anything, one thing has to go. Wind rate is the number everybody talks about, and here it tells you almost nothing. A strategy that wins 70% of the time and gives it all back on the losers will fail a challenge. A strategy that wins 40% of the time with a tight stop can pass one comfortably. What matters is two numbers. Your average R portrayed what you make on average per unit of risk, and your max drawdown in R. The worst peak to trough run the strategy has ever produced. And then the one that ties them together, total R divided by max drawdown in R. That ratio is the whole story. It says how much profit the strategy produces per unit of pain it puts you through. And pain is exactly what a prop firm is measuring you on. A firm does not care how much you make. It cares how far you fall back from your best day. Now here's something that surprises people. If you trade equities, you can size precisely. If you want your risk per trade to be 100 dollars, you can almost always get it to 100 dollars. Buy fewer shares, buy more shares, tune it exactly. Futures don't work like that. One contract is the smallest unit you have. So at one contract, you can't adjust anything. Whatever your stop is, that is your R. You have no resolution. And the counterintuitive consequence is that at one contract, you are not necessarily safer. You're stuck. Your risk per trade is whatever the strategy stop happens to be that day. And you cannot smooth it. More capital buys you resolution. On a bigger account, you can size in a way that keeps your R consistent, which is why the same strategy can look meaningfully different on a $50,000 account than on a $150,000 one. That's a real trade off with a real cost, not a reason to always go bigger. Once you have those three numbers, two things fall out that you could not get any other way. First, your pass rate at each size, not a guess. You run the strategy's actual equity curve through the firm's actual rules thousands of times, and you count how often it finishes. And second, this is the one nobody computes what a funded account is going to cost you. You know the fee per attempt. You know your probability of passing at a given size. Put those together and you get an expected number of attempts. And from that, an expected total spend to reach one funded account, the fee divided by your pass rate. If a test costs $50 and you pass a quarter of the time at your chosen size, then you should expect to spend about $200 to get funded, not 50. Most people budget for one attempt and they're surprised for attempts later. The arithmetic was available the whole time. That's a completely different question from can I pass? It turns the whole thing into a budget, and a budget is something you can actually make a decision about. Here's the trade off you're actually making. Every contract you add does two things at once. In opposite directions, it gets you to the target faster, more per trade, fewer trades needed, and it brings the drawdown limit closer, bigger swings against the fixed floor. So your pass rate doesn't climb forever, and it doesn't fall forever either. It moves, and where it peaks depends on your strategy, the firm's rules, and the account size, which is why there is no universal right answer and why anybody selling you one is guessing. Here's what that looks like in the simulation on one strategy. At a single contract, it finished about six times in 10 and took roughly 60 days at two contracts, closer to three and a half in 10. That looks like smaller is better, but it isn't a rule on a different strategy with a tighter stop. A single contract finished almost every time and took well over 200 days. Three contracts dropped it to about seven and 10 and got there in 65. Same tool, opposite conclusions, because the strategies are different. And to be clear about what that is, you're looking at what a simulation produced on historical data. Hypothetical performance has inherent limitations, and it is not a recommendation about what to trade. What you actually put on is your call. The point of the curve isn't to hand you a number. It's to show you the shape of your own trade off so you can choose where on it you want to sit. So now you have the three numbers and you can compute a size from them. But every one of those numbers came from a rule book and the rule book is not the same everywhere. The next lesson is about the decision you make before any of this, which firm you're doing it at and why that choice moves your odds more than your strategy does.
