# Beat The Rulebook Prop Firms — Transcript

**Source:** `loom-videos/beat-the-rulebook-prop-firms.mp4`
**Duration:** 590.5s (9.8 min)
**Language:** en (prob 1.00)

---

[0.0s - 3.1s] It's 9.29 in the morning in New York.

[3.1s - 5.8s] A young trader sits at five screens.

[5.8s - 10.5s] In 60 seconds the market opens and he'll place close to 30 trades.

[10.5s - 16.4s] By his own account, each one has only a tiny edge, but over the last 18 months,

[16.4s - 20.6s] he says those trades paid him $1.5 million.

[20.6s - 22.6s] He doesn't predict the market.

[22.6s - 26.8s] He has no inside information and he doesn't run a hedge fund.

[26.9s - 30.2s] He found a different kind of edge in the game the prop firms built.

[31.0s - 32.4s] He outsmarted the rules.

[33.3s - 38.4s] The rules were so beatable that one of the biggest firms had to ban an entire market

[38.4s - 40.8s] because traders found it too easy to exploit.

[41.7s - 47.3s] So, by the end of this video, we'll build an AI agent that trades a strategy inspired by his.

[48.0s - 50.2s] And then we're going to show you exactly how it works.

[52.5s - 54.4s] Before he traded, he played poker.

[54.9s - 57.8s] And poker teaches you one thing above everything else.

[57.8s - 60.2s] You don't win by being right on every hand.

[60.2s - 62.6s] You win by knowing the odds better than the table

[62.6s - 65.2s] and then playing enough hands for the odds to show up.

[65.2s - 67.3s] He studied quantitative finance.

[67.3s - 70.1s] He saved about $20,000 from poker.

[70.1s - 73.9s] And then he found a table where the house had written down every one of its rules.

[74.7s - 76.9s] That table is called a prop firm.

[76.9s - 78.0s] And here's how it works.

[78.7s - 81.5s] You pay a firm about $100 for a test.

[81.5s - 84.2s] They give you a practice account worth $50,000.

[84.7s - 88.9s] If you make $3,000 before you lose $2,000, you pass.

[88.9s - 90.7s] And if you pass, they fund you.

[90.7s - 93.4s] And they pay you a share of everything you make after that.

[93.4s - 94.7s] Most people fail.

[94.7s - 96.2s] The firms know that.

[96.2s - 97.5s] In fact, that's the business.

[98.1s - 101.7s] The fees from everyone who fails pay for the few who get through.

[101.7s - 104.5s] So, here's the question this whole video is about.

[105.1s - 107.5s] If every trade has only a tiny edge,

[107.5s - 110.5s] how do you beat a game that was built for you to lose?

[110.5s - 111.9s] Start with the worst day.

[111.9s - 115.3s] Say you trade $50,000 of your own money and it goes wrong.

[116.0s - 118.7s] You can lose $2,000 and it's gone.

[118.7s - 122.2s] Now take the exact same trades and do them inside a test.

[122.2s - 125.3s] The worst that can happen is you lose the $100 fee.

[125.3s - 125.9s] That's it.

[126.5s - 128.9s] And the best that can happen isn't a good day.

[128.9s - 132.0s] It's a funded account that pays you again and again.

[132.0s - 134.1s] Draw that out and you get a shape.

[134.1s - 135.9s] The loss is flat and small.

[135.9s - 137.5s] The upside keeps going.

[137.5s - 139.7s] On Wall Street, that shape has a name.

[139.7s - 141.3s] It's called an option.

[141.3s - 143.2s] And options have a strange property.

[143.2s - 146.3s] They can be worth money even when you have no edge at all.

[146.3s - 147.3s] So we tested it.

[147.3s - 149.5s] We took the rules of a big test account.

[149.5s - 153.2s] $150,000 with a $9,000 target.

[153.2s - 156.4s] And we ran 20,000 simulated traders through it.

[156.4s - 158.4s] We gave them no skill at all.

[158.4s - 160.7s] Every trade was a pure coin flip.

[160.7s - 163.1s] About one in five still passed.

[163.1s - 165.5s] And if the tests cost $100 each,

[165.5s - 167.6s] then for every dollar they spent on fees,

[167.6s - 170.0s] the payouts came back at about $4.

[170.0s - 173.9s] At $300 a test, it's closer to one and a half.

[173.9s - 177.6s] So the price of the test matters and so does every rule.

[177.6s - 181.0s] Now, that's before the fine print and the fine print matters.

[181.0s - 183.0s] But it's the whole idea in one picture.

[183.0s - 185.7s] It was playing a game where the house had got the odds wrong.

[185.7s - 188.5s] But the firms aren't stupid and they have rules.

[188.5s - 190.1s] The first rule is the floor.

[190.1s - 192.9s] Your $2,000 cushion doesn't stay where it started.

[192.9s - 195.7s] At the end of every day, it follows your best balance up.

[196.5s - 198.1s] And it never comes back down.

[198.1s - 200.1s] So every time you bank a little profit,

[200.1s - 201.9s] the floor moves up behind you.

[201.9s - 205.0s] Most traders take partial profits and let the rest run.

[205.0s - 206.1s] He does the opposite.

[206.1s - 208.9s] In his words, leaving runners and partials

[208.9s - 211.7s] is probably one of the worst things you can do on a prop firm.

[211.7s - 214.0s] He sets a target and he holds to it.

[214.0s - 216.4s] The second rule stops the home run.

[216.4s - 219.6s] Your best day can only be about half of your total profit.

[220.1s - 222.5s] So you can't pass with one lucky trade.

[222.5s - 224.5s] You have to string several wins together

[224.5s - 226.1s] before the floor catches you.

[226.1s - 227.7s] So we ran that too.

[227.7s - 230.4s] A trader going for $10 back on every dollar

[230.4s - 232.9s] risk passed less than 7% of the time.

[232.9s - 234.8s] A trader aiming for one and a half

[234.8s - 236.9s] passed almost 30% of the time

[236.9s - 238.6s] and usually in about two days.

[238.6s - 240.5s] And that's exactly his rule.

[240.5s - 243.1s] Take the target, divide it by the max loss.

[243.1s - 244.8s] And that's the trade you take.

[244.8s - 246.9s] 3,000 to over 2,000.

[246.9s - 248.4s] One to one and a half.

[248.4s - 251.0s] Same dollars at risk on every single trade.

[251.0s - 253.0s] The third gate is the payout desk.

[253.5s - 256.2s] Because passing the test doesn't mean you get paid.

[256.2s - 260.5s] He says the firms have denied him around $300,000 in payouts

[260.5s - 262.1s] with no real way to argue.

[262.1s - 265.3s] So he treats them like a poker player treats a new table.

[265.3s - 268.0s] When a new firm shows up, he buys one account.

[268.0s - 270.3s] If they pay him, he invests more.

[270.3s - 272.3s] If they don't, he walks away.

[272.3s - 275.0s] And the fourth gate is the one nobody controls.

[275.0s - 276.2s] The rules change.

[276.2s - 278.7s] One of the biggest firms had to ban trading silver

[278.7s - 280.5s] altogether and raise its prices.

[280.6s - 283.4s] Because traders had found it too easy to exploit.

[283.4s - 286.4s] There's no way to know which rule changes next.

[286.4s - 288.5s] So far, all of this is about the rules.

[288.5s - 290.8s] But he still has to take trades.

[290.8s - 293.4s] Around 30 of them every single day.

[293.4s - 295.5s] So what is he actually doing on the chart?

[295.5s - 297.2s] It starts with a clock.

[297.2s - 299.1s] Five times a day, something happens

[299.1s - 301.3s] that floods the market with orders.

[301.3s - 304.5s] Half past eight when the economic news comes out.

[304.5s - 307.7s] Half past nine when the stock market opens.

[307.7s - 310.4s] Then two in the afternoon, six at night.

[310.4s - 313.4s] And eight at night when Asia wakes up.

[313.4s - 315.2s] For him, time is the trigger.

[315.2s - 320.0s] Then he draws one line at 929, one minute before the open.

[320.0s - 323.2s] He takes the price and calls it fair price.

[323.2s - 325.0s] Everything that happens after the bell,

[325.0s - 327.0s] he measures against that one number.

[327.0s - 330.7s] The bell rings and one huge candle takes off.

[330.7s - 332.4s] He trades with it once.

[332.4s - 335.8s] His reasoning is that news gets priced in fairly on average.

[335.8s - 338.5s] So the first move usually points the right way.

[338.5s - 340.1s] But then it overshoots.

[340.1s - 343.3s] Volume floods in and price gets pushed much further

[343.3s - 345.0s] than the news deserves.

[345.0s - 347.3s] He calls that an unfair move.

[347.3s - 349.1s] And then the volume dies.

[349.1s - 353.2s] Price stops and goes sideways and it builds a little box.

[353.2s - 356.8s] The moment a one minute candle closes through that box.

[356.8s - 358.5s] Back toward fair price.

[358.5s - 362.0s] He takes the trade and then he does it again and again.

[362.6s - 366.5s] Three or four times every time the market builds a new box.

[366.5s - 368.7s] But he is the part almost nobody does.

[369.3s - 372.3s] Every one of those trades goes on a different account.

[372.3s - 375.0s] He never copies a trade across his accounts.

[375.0s - 377.2s] One signal, one account.

[377.2s - 381.3s] Because copying one trade onto 10 accounts is still one coin flip.

[381.3s - 384.8s] 10 different trades on 10 accounts is 10 coin flips.

[384.8s - 387.7s] If one test in 10 passes and you buy 50 of them,

[387.7s - 390.8s] the chance that every one of them fails is about half of 1%.

[391.8s - 394.6s] And the stop and the target aren't set by the chart.

[394.6s - 397.9s] There are fixed number of dollars picked to fit that accounts rules.

[397.9s - 400.5s] If he sees a one to one and a half in the market,

[400.5s - 402.7s] he knows which account is going to take it.

[402.7s - 404.9s] So how big is the edge on the chart?

[404.9s - 406.5s] He'll tell you himself.

[406.5s - 410.7s] On a normal account he calls it a very small positive expected value.

[410.7s - 412.3s] And remember the simulation.

[412.3s - 413.8s] It doesn't need to be big.

[413.8s - 414.9s] Here's how it started.

[415.5s - 418.2s] He took $5,000 of his poker money

[418.2s - 421.7s] and bought 50 of the smallest tests at about $100 each.

[422.4s - 425.8s] And in about a month he says he turned it into $17,000.

[425.8s - 428.0s] And then he didn't make his trades bigger.

[428.0s - 429.6s] He added more firms.

[429.6s - 433.6s] He got stuck at $75,000 a month on seven firms.

[433.6s - 434.9s] Now he's on 10.

[434.9s - 437.8s] And he says he's making around $100,000 a month.

[437.8s - 439.7s] And there's no home run in there.

[439.7s - 442.7s] His biggest payout was $45,000.

[442.7s - 446.3s] Almost every other one has been $5,000 or less.

[446.3s - 450.1s] So how do you win a game when every trade has only a tiny edge?

[450.1s - 453.3s] You stop trying to win the trades and you win the rules.

[453.3s - 456.1s] You make sure your losses are small and capped.

[456.1s - 459.4s] You make lots of small bets that don't depend on each other.

[459.4s - 462.1s] And you only play where the payout is bigger than the fee,

[462.7s - 464.0s] which leaves one decision.

[464.9s - 467.8s] Put everything back into the game or take it off the table.

[468.6s - 470.4s] He takes it off the table.

[470.4s - 473.6s] Most of his payouts go into long-term investments

[473.6s - 478.2s] because in his words he doesn't know how long prop firm trading is going to be a thing.

[478.9s - 479.9s] Don't beat the market.

[480.9s - 482.5s] Beat the rule book.

[482.5s - 486.0s] So we tried to turn his strategy into an AI trading agent.

[487.0s - 488.8s] The agent has six parts.

[488.8s - 491.3s] The clock only lets it trade in his windows.

[491.3s - 496.2s] The news at 8.30, the open at 9.30, two o'clock, six and eight.

[496.2s - 499.8s] Fair price is the body of the candle right before the bell.

[499.8s - 505.0s] The structure is the one trigger, a one-minute candle that closes past the last swing.

[505.0s - 506.4s] A wick doesn't count.

[506.4s - 508.9s] The news reads the number against the forecast.

[508.9s - 511.7s] And the bracket is always the same shape.

[511.7s - 514.1s] Risk one to make one and a half.

[514.1s - 516.1s] Most of that is just rules.

[516.1s - 516.6s] Code.

[516.6s - 517.9s] It can't bend them.

[517.9s - 519.9s] But three questions aren't math.

[519.9s - 522.1s] Was the opening candle clean?

[522.1s - 524.3s] Where is fair price right now?

[524.3s - 526.6s] And was the news really a surprise?

[526.6s - 530.1s] That's where the AI makes the call and writes down why.

[530.1s - 533.3s] And the first thing it taught us was about news days.

[533.3s - 535.6s] We replayed a CPI morning.

[535.6s - 538.2s] The headline came in right on forecast.

[538.2s - 540.8s] One line missed by a tenth of a percent.

[541.4s - 544.6s] Our first version called that a surprise and chased it.

[544.6s - 546.6s] It was stopped out in the first minute.

[546.6s - 549.7s] Eight minutes later, price was back at fair price.

[549.7s - 551.9s] The market had called it expected.

[551.9s - 557.3s] So now that one question decides the whole news trade, was it actually a surprise?

[557.3s - 558.1s] That's what we built.

[558.9s - 564.9s] Every window, it reads the clock, finds fair price, waits for the close, and it decides.

[564.9s - 566.5s] Here's what most traders miss.

[566.5s - 569.4s] An algorithm on its own just follows rules.

[569.5s - 571.4s] The edge is the judgment on top.

[571.4s - 574.4s] The calls a trader like him makes without thinking.

[574.4s - 576.0s] That's what the AI adds.

[576.0s - 580.9s] So if you have a strategy, one you already trade, or one you found in a YouTube video,

[580.9s - 584.3s] a course, a research paper, click the button below.

[584.3s - 588.6s] And we'll show you how to build your own AI agent for your trading strategy.


---

## Clean Transcript

It's 9.29 in the morning in New York. A young trader sits at five screens. In 60 seconds the market opens and he'll place close to 30 trades. By his own account, each one has only a tiny edge, but over the last 18 months, he says those trades paid him $1.5 million. He doesn't predict the market. He has no inside information and he doesn't run a hedge fund. He found a different kind of edge in the game the prop firms built. He outsmarted the rules. The rules were so beatable that one of the biggest firms had to ban an entire market because traders found it too easy to exploit. So, by the end of this video, we'll build an AI agent that trades a strategy inspired by his. And then we're going to show you exactly how it works. Before he traded, he played poker. And poker teaches you one thing above everything else. You don't win by being right on every hand. You win by knowing the odds better than the table and then playing enough hands for the odds to show up. He studied quantitative finance. He saved about $20,000 from poker. And then he found a table where the house had written down every one of its rules. That table is called a prop firm. And here's how it works. You pay a firm about $100 for a test. They give you a practice account worth $50,000. If you make $3,000 before you lose $2,000, you pass. And if you pass, they fund you. And they pay you a share of everything you make after that. Most people fail. The firms know that. In fact, that's the business. The fees from everyone who fails pay for the few who get through. So, here's the question this whole video is about. If every trade has only a tiny edge, how do you beat a game that was built for you to lose? Start with the worst day. Say you trade $50,000 of your own money and it goes wrong. You can lose $2,000 and it's gone. Now take the exact same trades and do them inside a test. The worst that can happen is you lose the $100 fee. That's it. And the best that can happen isn't a good day. It's a funded account that pays you again and again. Draw that out and you get a shape. The loss is flat and small. The upside keeps going. On Wall Street, that shape has a name. It's called an option. And options have a strange property. They can be worth money even when you have no edge at all. So we tested it. We took the rules of a big test account. $150,000 with a $9,000 target. And we ran 20,000 simulated traders through it. We gave them no skill at all. Every trade was a pure coin flip. About one in five still passed. And if the tests cost $100 each, then for every dollar they spent on fees, the payouts came back at about $4. At $300 a test, it's closer to one and a half. So the price of the test matters and so does every rule. Now, that's before the fine print and the fine print matters. But it's the whole idea in one picture. It was playing a game where the house had got the odds wrong. But the firms aren't stupid and they have rules. The first rule is the floor. Your $2,000 cushion doesn't stay where it started. At the end of every day, it follows your best balance up. And it never comes back down. So every time you bank a little profit, the floor moves up behind you. Most traders take partial profits and let the rest run. He does the opposite. In his words, leaving runners and partials is probably one of the worst things you can do on a prop firm. He sets a target and he holds to it. The second rule stops the home run. Your best day can only be about half of your total profit. So you can't pass with one lucky trade. You have to string several wins together before the floor catches you. So we ran that too. A trader going for $10 back on every dollar risk passed less than 7% of the time. A trader aiming for one and a half passed almost 30% of the time and usually in about two days. And that's exactly his rule. Take the target, divide it by the max loss. And that's the trade you take. 3,000 to over 2,000. One to one and a half. Same dollars at risk on every single trade. The third gate is the payout desk. Because passing the test doesn't mean you get paid. He says the firms have denied him around $300,000 in payouts with no real way to argue. So he treats them like a poker player treats a new table. When a new firm shows up, he buys one account. If they pay him, he invests more. If they don't, he walks away. And the fourth gate is the one nobody controls. The rules change. One of the biggest firms had to ban trading silver altogether and raise its prices. Because traders had found it too easy to exploit. There's no way to know which rule changes next. So far, all of this is about the rules. But he still has to take trades. Around 30 of them every single day. So what is he actually doing on the chart? It starts with a clock. Five times a day, something happens that floods the market with orders. Half past eight when the economic news comes out. Half past nine when the stock market opens. Then two in the afternoon, six at night. And eight at night when Asia wakes up. For him, time is the trigger. Then he draws one line at 929, one minute before the open. He takes the price and calls it fair price. Everything that happens after the bell, he measures against that one number. The bell rings and one huge candle takes off. He trades with it once. His reasoning is that news gets priced in fairly on average. So the first move usually points the right way. But then it overshoots. Volume floods in and price gets pushed much further than the news deserves. He calls that an unfair move. And then the volume dies. Price stops and goes sideways and it builds a little box. The moment a one minute candle closes through that box. Back toward fair price. He takes the trade and then he does it again and again. Three or four times every time the market builds a new box. But he is the part almost nobody does. Every one of those trades goes on a different account. He never copies a trade across his accounts. One signal, one account. Because copying one trade onto 10 accounts is still one coin flip. 10 different trades on 10 accounts is 10 coin flips. If one test in 10 passes and you buy 50 of them, the chance that every one of them fails is about half of 1%. And the stop and the target aren't set by the chart. There are fixed number of dollars picked to fit that accounts rules. If he sees a one to one and a half in the market, he knows which account is going to take it. So how big is the edge on the chart? He'll tell you himself. On a normal account he calls it a very small positive expected value. And remember the simulation. It doesn't need to be big. Here's how it started. He took $5,000 of his poker money and bought 50 of the smallest tests at about $100 each. And in about a month he says he turned it into $17,000. And then he didn't make his trades bigger. He added more firms. He got stuck at $75,000 a month on seven firms. Now he's on 10. And he says he's making around $100,000 a month. And there's no home run in there. His biggest payout was $45,000. Almost every other one has been $5,000 or less. So how do you win a game when every trade has only a tiny edge? You stop trying to win the trades and you win the rules. You make sure your losses are small and capped. You make lots of small bets that don't depend on each other. And you only play where the payout is bigger than the fee, which leaves one decision. Put everything back into the game or take it off the table. He takes it off the table. Most of his payouts go into long-term investments because in his words he doesn't know how long prop firm trading is going to be a thing. Don't beat the market. Beat the rule book. So we tried to turn his strategy into an AI trading agent. The agent has six parts. The clock only lets it trade in his windows. The news at 8.30, the open at 9.30, two o'clock, six and eight. Fair price is the body of the candle right before the bell. The structure is the one trigger, a one-minute candle that closes past the last swing. A wick doesn't count. The news reads the number against the forecast. And the bracket is always the same shape. Risk one to make one and a half. Most of that is just rules. Code. It can't bend them. But three questions aren't math. Was the opening candle clean? Where is fair price right now? And was the news really a surprise? That's where the AI makes the call and writes down why. And the first thing it taught us was about news days. We replayed a CPI morning. The headline came in right on forecast. One line missed by a tenth of a percent. Our first version called that a surprise and chased it. It was stopped out in the first minute. Eight minutes later, price was back at fair price. The market had called it expected. So now that one question decides the whole news trade, was it actually a surprise? That's what we built. Every window, it reads the clock, finds fair price, waits for the close, and it decides. Here's what most traders miss. An algorithm on its own just follows rules. The edge is the judgment on top. The calls a trader like him makes without thinking. That's what the AI adds. So if you have a strategy, one you already trade, or one you found in a YouTube video, a course, a research paper, click the button below. And we'll show you how to build your own AI agent for your trading strategy.
