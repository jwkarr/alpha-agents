# Prop Lesson 03 — Transcript

**Source:** `vsl-audio/prop-lesson-03.mp3`
**Duration:** 230.5s
**Language:** en (prob 1.00)

---

[0.0s - 1.5s] How many contracts should you trade?

[1.5s - 3.4s] Almost everyone answers at the same way.

[3.4s - 5.2s] They pick a number that feels about right,

[5.2s - 6.9s] they trade it, and they find out.

[6.9s - 10.0s] It's the largest single input into whether you pass.

[10.0s - 11.6s] And it's chosen by Vibe.

[11.6s - 12.9s] There is an actual answer.

[12.9s - 14.8s] It's different for every strategy,

[14.8s - 17.5s] and it's computable before you risk anything.

[17.5s - 19.0s] Let's kill the first instinct.

[19.0s - 20.3s] Smaller size is safer,

[20.3s - 22.6s] so one contract must be the safe choice.

[22.6s - 25.1s] Under a deadline, that is exactly backwards.

[25.1s - 27.5s] At one contract, you may simply be unable to reach

[27.5s - 29.3s] the target in the time you're given.

[29.3s - 30.5s] You won't blow up.

[30.5s - 31.8s] You'll run out of clock.

[31.8s - 33.5s] The failure mode isn't a blown account.

[33.5s - 34.7s] It's an expired one.

[34.7s - 37.1s] And it costs you the same fee from the lab.

[37.1s - 39.4s] On a real strategy under a 30 day limit,

[39.4s - 42.6s] a single contract passed about 2% of the time.

[42.6s - 44.2s] Not because it was losing,

[44.2s - 46.0s] because it could not get there fast enough.

[46.0s - 49.4s] Now the other instinct, if small is slow, go big.

[49.4s - 52.0s] Every contract you add does two things at once.

[52.0s - 53.2s] In opposite directions,

[53.2s - 55.9s] it gets you to the target sooner, more per trade,

[55.9s - 58.8s] fewer trades needed, and it brings the floor closer.

[58.8s - 61.6s] Bigger swings against a fixed drawdown limit,

[61.6s - 63.2s] push far enough, and the blow ups

[63.2s - 66.0s] cost you more attempts than the speed ever wins you.

[66.0s - 67.9s] So the pass rate doesn't climb forever,

[67.9s - 69.4s] and it doesn't fall forever.

[69.4s - 72.4s] It moves, and where it peaks depends on your strategy,

[72.4s - 74.4s] the firm's rules, and the account size,

[74.4s - 76.9s] which is exactly why nobody can hand you a number.

[76.9s - 78.4s] Here's the part that makes the point.

[78.4s - 81.0s] Same tool, same firm, opposite conclusions.

[81.0s - 83.1s] The first strategy has a wider stop,

[83.1s - 84.8s] and it's running under a deadline.

[84.8s - 87.6s] At one contract, it finished about six times in 10,

[87.7s - 89.2s] and took roughly two months.

[89.2s - 91.5s] At two contracts, it dropped to around three and a half

[91.5s - 93.9s] and 10, smaller was better here.

[93.9s - 96.2s] The second strategy has a much tighter stop

[96.2s - 97.6s] and no deadline at all.

[97.6s - 100.2s] At one contract, it finished almost every time,

[100.2s - 101.8s] and it took nearly eight months.

[101.8s - 104.5s] At three contracts, it gave up close to 30 points

[104.5s - 107.4s] of pass rate and saved about five and a half months.

[107.4s - 108.8s] Neither of those is a rule.

[108.8s - 111.4s] They're two different strategies producing two different curves.

[111.4s - 113.6s] If you took the first table as advice

[113.6s - 115.3s] and applied it to the second strategy,

[115.3s - 117.2s] you'd be wrong by a wide margin.

[117.2s - 119.1s] So the lesson isn't a number.

[119.1s - 120.6s] The lesson is that you have a curve

[120.6s - 122.2s] and you have never looked at it.

[122.2s - 124.7s] There's one more thing particular to futures

[124.7s - 126.6s] and it surprises equity traders.

[126.6s - 129.0s] If you trade equities, you can size precisely.

[129.0s - 132.0s] If you want your risk per trade to be $100,

[132.0s - 134.4s] you can almost always get it to $100.

[134.4s - 135.9s] Futures don't work like that.

[135.9s - 138.7s] One contract is the smallest unit you have.

[138.7s - 141.4s] At one contract, you cannot adjust anything.

[141.4s - 144.4s] Whatever your stop is, that is your R.

[144.4s - 146.5s] You have no resolution.

[146.5s - 149.0s] So one contract isn't the safe setting.

[149.0s - 150.6s] It's the stuck setting.

[150.6s - 153.8s] Your risk per trade becomes whatever the strategy stop

[153.8s - 157.0s] happens to be that day and you cannot smooth it.

[157.0s - 159.4s] More capital buys resolution.

[159.4s - 161.8s] On a larger account, you can size in a way

[161.8s - 164.2s] that keeps your R consistent,

[164.2s - 166.8s] which is why the same strategy behaves differently

[166.8s - 169.2s] on a smaller account than a bigger one.

[169.2s - 171.4s] That's a real trade off with a real cost.

[171.4s - 173.8s] Not an argument to always go bigger.

[173.8s - 175.6s] So how do you build your own curve?

[175.6s - 177.8s] You need three things, and after lesson one,

[177.8s - 180.0s] you already have all of them.

[180.0s - 182.0s] Your strategy's equity curve.

[182.0s - 184.2s] From a back test with real cost in it,

[184.2s - 186.5s] your firm's published rules that target

[186.5s - 188.8s] the trailing drawdown, the deadline,

[188.8s - 190.8s] and a simulator that runs those two

[190.8s - 193.2s] against each other thousands of times.

[193.2s - 195.7s] Then you read off for every contract size,

[195.7s - 198.9s] how often it passed, and how long it took when it did.

[198.9s - 201.0s] And to be clear about what that is,

[201.0s - 203.4s] you're looking at what a simulation produced

[203.4s - 204.9s] on historical data.

[204.9s - 207.9s] Hypothetical performance has inherent limitations,

[207.9s - 211.6s] and it is not a recommendation about what to trade.

[211.6s - 213.2s] You'll see the whole curve,

[213.2s - 216.0s] including where the pass rate came out highest.

[216.0s - 218.6s] What you actually put on is your decision.

[218.6s - 221.5s] So you can build the curve and you can read it.

[221.5s - 223.4s] Next, we turn it into money.

[223.4s - 225.3s] What a funded account is going to cost you

[225.3s - 227.9s] before you get one, which is the number

[227.9s - 230.6s] that changes how you approach the whole thing.


---

## Clean Transcript

How many contracts should you trade? Almost everyone answers at the same way. They pick a number that feels about right, they trade it, and they find out. It's the largest single input into whether you pass. And it's chosen by Vibe. There is an actual answer. It's different for every strategy, and it's computable before you risk anything. Let's kill the first instinct. Smaller size is safer, so one contract must be the safe choice. Under a deadline, that is exactly backwards. At one contract, you may simply be unable to reach the target in the time you're given. You won't blow up. You'll run out of clock. The failure mode isn't a blown account. It's an expired one. And it costs you the same fee from the lab. On a real strategy under a 30 day limit, a single contract passed about 2% of the time. Not because it was losing, because it could not get there fast enough. Now the other instinct, if small is slow, go big. Every contract you add does two things at once. In opposite directions, it gets you to the target sooner, more per trade, fewer trades needed, and it brings the floor closer. Bigger swings against a fixed drawdown limit, push far enough, and the blow ups cost you more attempts than the speed ever wins you. So the pass rate doesn't climb forever, and it doesn't fall forever. It moves, and where it peaks depends on your strategy, the firm's rules, and the account size, which is exactly why nobody can hand you a number. Here's the part that makes the point. Same tool, same firm, opposite conclusions. The first strategy has a wider stop, and it's running under a deadline. At one contract, it finished about six times in 10, and took roughly two months. At two contracts, it dropped to around three and a half and 10, smaller was better here. The second strategy has a much tighter stop and no deadline at all. At one contract, it finished almost every time, and it took nearly eight months. At three contracts, it gave up close to 30 points of pass rate and saved about five and a half months. Neither of those is a rule. They're two different strategies producing two different curves. If you took the first table as advice and applied it to the second strategy, you'd be wrong by a wide margin. So the lesson isn't a number. The lesson is that you have a curve and you have never looked at it. There's one more thing particular to futures and it surprises equity traders. If you trade equities, you can size precisely. If you want your risk per trade to be $100, you can almost always get it to $100. Futures don't work like that. One contract is the smallest unit you have. At one contract, you cannot adjust anything. Whatever your stop is, that is your R. You have no resolution. So one contract isn't the safe setting. It's the stuck setting. Your risk per trade becomes whatever the strategy stop happens to be that day and you cannot smooth it. More capital buys resolution. On a larger account, you can size in a way that keeps your R consistent, which is why the same strategy behaves differently on a smaller account than a bigger one. That's a real trade off with a real cost. Not an argument to always go bigger. So how do you build your own curve? You need three things, and after lesson one, you already have all of them. Your strategy's equity curve. From a back test with real cost in it, your firm's published rules that target the trailing drawdown, the deadline, and a simulator that runs those two against each other thousands of times. Then you read off for every contract size, how often it passed, and how long it took when it did. And to be clear about what that is, you're looking at what a simulation produced on historical data. Hypothetical performance has inherent limitations, and it is not a recommendation about what to trade. You'll see the whole curve, including where the pass rate came out highest. What you actually put on is your decision. So you can build the curve and you can read it. Next, we turn it into money. What a funded account is going to cost you before you get one, which is the number that changes how you approach the whole thing.
