# Same Indicator Brand New Edge — Transcript

**Source:** `loom-videos/same-indicator-brand-new-edge.mp4`
**Duration:** 615.4s (10.3 min)
**Language:** en (prob 1.00)

---

[0.2s - 3.1s] In this video, we're gonna cover an interesting strategy,

[3.1s - 6.0s] a Gaussian trend indicator,

[6.0s - 7.7s] and we're gonna go through, again,

[7.7s - 9.9s] what was the original idea,

[9.9s - 12.5s] and how it changed, how the agents discovered

[12.5s - 14.4s] just a slightly different strategy

[14.4s - 15.9s] that ended up being much more profitable.

[15.9s - 17.7s] So I'll go ahead and go through this.

[17.7s - 21.3s] Now again, it's a Gaussian trend filter.

[21.3s - 23.1s] We look at the 15, the five minute,

[23.1s - 26.9s] and the one minute on the M and Q.

[26.9s - 29.7s] All right, so I'll just show you here

[29.7s - 34.3s] what this looks like.

[34.3s - 37.5s] All right, so here's our smooth filter,

[37.5s - 39.5s] our Gaussian filter,

[39.5s - 42.3s] when all three flip to buy signal,

[42.3s - 44.5s] the 15 to five and the one,

[44.5s - 46.0s] that's when we enter the trade.

[47.4s - 50.4s] And you can see here we've got stopped out,

[50.4s - 54.1s] and then we, again, have all three of them flipping.

[54.1s - 56.0s] Same thing, we would've got stopped out.

[56.0s - 59.3s] So it can get chopped up quite a bit.

[59.4s - 62.3s] So we had the agents go to work

[62.3s - 65.2s] to figure out how to make this profitable,

[65.2s - 67.0s] and we use the same indicator.

[67.0s - 70.6s] We changed some of the smoothing parameters.

[70.6s - 73.9s] We have, again, the three time frames,

[73.9s - 77.0s] but we're looking for some other conditions.

[77.0s - 78.8s] So again, rather than just reading through all of these,

[78.8s - 81.0s] I'll just show it here on the chart.

[81.0s - 85.4s] So again, we have the Gaussian filter at the 15 to five,

[85.4s - 86.7s] and the one minute.

[86.7s - 89.5s] Now, some differences are that we're only looking

[89.5s - 93.8s] for the setup inside of this window from 935 to 11.

[93.8s - 96.8s] And then we look for an extension above our smooth line,

[96.8s - 98.5s] and that's what arms the trade,

[98.5s - 101.5s] but doesn't actually enter the trade, it's just arming it.

[101.5s - 105.7s] Then we check how fast is align climbing.

[105.7s - 110.2s] So we have a, we look at essentially the median

[110.2s - 112.3s] of over the last 60 arm setups,

[112.3s - 117.0s] and we need to be under that line, okay?

[117.0s - 119.3s] So again, what I mean by that is we need to be,

[119.3s - 120.6s] it needs to be less than, okay?

[120.6s - 125.7s] It needs to be not as steep of a curve, okay?

[125.7s - 129.6s] Then what we do is we only enter the trade,

[129.6s - 134.1s] we put a limit order where that the line was.

[134.1s - 136.5s] So here in this case, this is where that smooth line was,

[136.5s - 140.5s] so we extend outwards, and we look for it to touch

[140.5s - 143.4s] basically back in that line, okay?

[143.4s - 146.3s] In this case, when we take that trade, we enter,

[146.3s - 148.8s] we put our stop to ATR below,

[148.8s - 153.1s] and we go for a 5R target, okay?

[153.1s - 155.4s] So that is how that works.

[155.4s - 157.7s] It's obviously a lot more detailed

[157.7s - 160.0s] than the simple version here.

[161.4s - 162.9s] And let's go through some of the results.

[162.9s - 167.3s] So before and after, so we have the,

[167.3s - 169.4s] what the original thesis was,

[169.4s - 171.4s] so you can see 2,500 trades,

[172.3s - 175.5s] and you can see here, basically a break even,

[175.5s - 177.0s] if not very negative result.

[177.0s - 178.6s] And then we have what we found,

[178.6s - 183.6s] this is our main system here, and 568 trades.

[183.8s - 187.3s] So significantly less trades, much better performance overall,

[187.3s - 191.6s] we can actually see the average R, okay?

[191.6s - 195.8s] And the main system was basically just break even,

[195.8s - 199.4s] slightly negative, and then our average R here

[199.4s - 204.4s] and our training set was 0.36 per trade,

[204.6s - 205.8s] which is fantastic.

[205.8s - 210.0s] Total 210 R, max drawdown 18.

[210.0s - 213.2s] So R divided by max drawdown, which is 11, which is great.

[213.2s - 215.8s] Lots of trades, lots of good trades.

[215.8s - 217.6s] So that's what we're looking for.

[217.6s - 219.4s] Okay, so again, this is just a closeup

[219.4s - 221.7s] on the equity curve of the original thesis.

[221.7s - 225.1s] Here's the closeup on the training equity curve.

[225.1s - 231.3s] So now let's go ahead and reveal the out of sample data.

[231.3s - 233.1s] So I'll explain real quick how this works,

[233.1s - 236.5s] how we have a training set and a test set.

[236.5s - 240.4s] So basically what this means is we take our entire data set

[240.4s - 245.4s] and we physically cut it into two different data sets, okay?

[245.4s - 248.4s] So the agent is being trained on all of this data.

[249.6s - 250.9s] It never sees this data.

[250.9s - 253.4s] This is our out of sample, this our test set.

[253.4s - 256.5s] Okay, so what we're about to do is reveal this data

[256.5s - 260.4s] and let the algorithm that we discovered on this data

[260.4s - 262.4s] and see if it works on this data.

[262.4s - 265.6s] If it doesn't, that means that we overfit

[265.6s - 267.6s] and that it's not gonna work in the future.

[267.6s - 269.1s] If the algorithm does work here,

[269.1s - 272.0s] that means that our algorithm generalizes

[272.0s - 274.5s] to a new set of data and that's a very good sign.

[274.5s - 277.0s] That means that this algorithm can in fact have an edge.

[277.0s - 278.0s] So let's go ahead and see what happens.

[278.0s - 280.6s] We're gonna unlock the data and have it calculate

[280.6s - 282.8s] on that out of sample set.

[282.8s - 286.0s] So here we go, we can see already that the average R

[286.0s - 289.2s] on this out of sample set was 0.3.

[289.2s - 292.0s] And we had here that our average R in the in sample

[292.0s - 294.2s] was 0.36 or 0.37.

[294.2s - 296.4s] So pretty close, that is a great sign.

[297.4s - 298.6s] We can see that we have plenty of trades.

[298.6s - 302.1s] Total R74R, so this is good.

[302.1s - 303.8s] So let's take a look at the equity curve here.

[303.8s - 305.5s] Now one thing I noticed right away

[305.5s - 307.5s] is that we do have a little bit of a drawdown here.

[307.5s - 311.7s] So not a big fan, but overall, very profitable.

[311.7s - 315.9s] We have 74R, max drawn as 19.7.

[315.9s - 320.4s] So what I like to do is look at the ratio of our R

[320.4s - 321.8s] divided by our max drawdown.

[321.8s - 325.4s] In this case, our R in the training set,

[325.4s - 328.4s] our ratio was 11, which is fantastic.

[328.4s - 332.9s] But in our holdout, in our test set, our ratio was 3.7.

[332.9s - 337.3s] That means if you take 74 divided by 19, you get 3.7.

[337.3s - 339.6s] And it's not as good obviously

[339.6s - 344.6s] as the original training set, which had 210 divided

[345.2s - 347.4s] by 19 essentially, which is 11.

[347.4s - 349.9s] So this is a much smoother curve in our training set.

[351.6s - 352.4s] And then we have a little bit more

[352.4s - 354.1s] of a bumpy ride in our test set.

[354.1s - 355.4s] But that is expected again,

[355.4s - 360.2s] because this was trained on this data.

[360.2s - 363.4s] And now we're looking at our out of sample data.

[363.4s - 366.3s] So normally out of sample is gonna be a little bit worse.

[366.3s - 369.1s] And that's fine, but the point is, is it profitable?

[369.1s - 373.5s] And in this case, yes, very profitable, very good strategy.

[373.5s - 377.4s] I would say this strategy is maybe like a B plus strategy,

[377.4s - 379.2s] but you know, there are definitely better strategies

[379.2s - 381.1s] to have a smoother curve.

[381.1s - 382.0s] So now let's go ahead

[382.0s - 383.9s] and look at how we would potentially trade this

[383.9s - 386.0s] if we were considering a prop firm.

[386.0s - 387.2s] So here's a full data set.

[387.2s - 388.5s] You can see it looks pretty clean.

[388.5s - 389.7s] This is our in sample.

[389.7s - 391.9s] This is our out of sample, what we just saw.

[391.9s - 394.6s] All right, now I'm gonna go into the prop firm tab

[394.6s - 396.0s] and we'll take a look at this.

[396.0s - 399.0s] So I'm just gonna assume we're using Apex rules,

[399.0s - 402.4s] EOD, trailing stop, and I'm gonna go ahead and put no clock.

[402.4s - 404.6s] Well, actually Apex has a 30-day clock.

[404.6s - 407.0s] So there are other prop firms

[407.0s - 408.9s] that don't have a 30-day clock

[408.9s - 410.5s] that have very similar rules to Apex.

[410.5s - 412.7s] So we're gonna go ahead and turn the clock off.

[414.4s - 416.7s] Now let's go ahead and look at,

[416.7s - 420.2s] if we were to use one contract, what would our pass rate be?

[420.2s - 422.2s] And in this case, pass rate would be 93%.

[422.2s - 424.1s] The only problem is it would take a very long time.

[424.1s - 427.3s] So as we increase the contracts, pass rate goes down,

[427.3s - 430.4s] time to pass goes down as well.

[430.4s - 434.4s] So this is probably around a reasonable timeframe.

[434.4s - 438.0s] 55% pass rate, 30 days to pass, okay?

[438.0s - 439.6s] Not bad.

[439.6s - 444.5s] And here we play it forward, we can see this one blew up.

[444.5s - 446.8s] Pass, pass.

[446.8s - 448.9s] Okay, so basically what this simulation is

[448.9s - 452.5s] is just showing one example out of the 20,000

[452.5s - 454.5s] that it runs in order to get these numbers.

[454.5s - 456.7s] So this is running many, many simulations

[456.7s - 459.5s] in order to determine how this works.

[459.5s - 461.8s] And these are the parameters that were input

[461.8s - 463.6s] from the strategy, okay?

[464.6s - 467.9s] Now we can see how this looks over time

[467.9s - 472.9s] after we pass at what contract size would allow us

[473.1s - 476.7s] to get payouts consistently and at what potential profit,

[476.7s - 479.3s] again, this is all based on historical data.

[479.3s - 481.3s] It's all based on the back-test analysis.

[481.3s - 483.9s] There's no guarantee of future performance,

[483.9s - 485.7s] but this is just for educational purposes

[485.7s - 487.4s] and it's based on the data.

[487.4s - 489.6s] So we can make educated decisions.

[489.6s - 493.2s] So yeah, overall, I'd say not a bad strategy.

[493.2s - 496.3s] I'd like to see the typical profit after 120 trades

[496.3s - 498.1s] a little bit higher that has,

[498.1s - 500.5s] and also a little bit lower of a potential risk

[500.5s - 502.1s] of blowing up that account.

[502.1s - 506.3s] Now, so we can look at some of the other examples

[506.3s - 509.5s] that we've done recently and compare them.

[509.5s - 513.3s] If I were to put on four contracts here, for example,

[513.3s - 514.5s] this one would do worse.

[514.5s - 516.1s] Let's look at another one.

[516.1s - 519.4s] Let's say I put on, go ahead and turn this off.

[519.4s - 521.4s] I'm gonna put on four contracts here

[521.4s - 523.7s] so we can, again, get a comparison across the board.

[523.7s - 526.6s] See, this one has a much higher potential profit.

[526.6s - 529.3s] You can also look at the best and worst case.

[529.3s - 531.9s] This is the fifth percentile 95th.

[531.9s - 534.0s] This is the fifth and 95th percentile.

[534.0s - 535.6s] Potential numbers here,

[535.6s - 537.4s] again, with just some variance thrown in.

[537.4s - 540.3s] So we can see how different strategies

[540.3s - 543.3s] can have obviously much different performance

[543.3s - 547.2s] based on their volatility and based on their potential R.

[547.2s - 548.8s] So I'll just show a couple other strategies

[548.8s - 550.1s] that we have in here.

[550.1s - 552.4s] Let's go ahead and put this on four.

[553.6s - 558.6s] Let's see.

[558.6s - 560.6s] Here's a great strategy.

[560.6s - 563.7s] You can see a much higher typical payout.

[563.7s - 566.7s] This strategy is very consistent.

[566.7s - 570.8s] One of the best that we've found is failed auction strategy.

[570.8s - 573.2s] So hopefully you're getting the point here.

[573.2s - 574.5s] We can have these agents.

[574.5s - 577.3s] They can study the original idea

[577.3s - 580.0s] and then find something that's much more profitable

[580.0s - 581.7s] and then we can go ahead and deploy that.

[581.7s - 584.4s] And we can combine that with many different agents

[584.4s - 586.9s] so that we can have a well-rounded portfolio

[586.9s - 588.4s] of uncorrelated agents.

[588.4s - 590.7s] And that is how you can really grow

[590.7s - 592.6s] your automated trading system using agents.

[592.6s - 594.4s] So if you're interested in learning how to do this,

[594.4s - 596.6s] if you want to learn how to build your own agents

[596.6s - 598.6s] that can go and take an idea that you have

[598.6s - 601.1s] and find a strategy that gives you an edge,

[601.1s - 603.7s] that gives you an advantage based on the data,

[603.7s - 606.3s] based on the historical back test.

[606.3s - 608.6s] And go ahead and either reply to my email

[608.6s - 610.9s] or wherever you got this video,

[610.9s - 612.7s] you can just shoot me message.

[612.7s - 613.5s] I'd love to chat with you

[613.5s - 615.8s] and show you how you can build your own agents to do this.


---

## Clean Transcript

In this video, we're gonna cover an interesting strategy, a Gaussian trend indicator, and we're gonna go through, again, what was the original idea, and how it changed, how the agents discovered just a slightly different strategy that ended up being much more profitable. So I'll go ahead and go through this. Now again, it's a Gaussian trend filter. We look at the 15, the five minute, and the one minute on the M and Q. All right, so I'll just show you here what this looks like. All right, so here's our smooth filter, our Gaussian filter, when all three flip to buy signal, the 15 to five and the one, that's when we enter the trade. And you can see here we've got stopped out, and then we, again, have all three of them flipping. Same thing, we would've got stopped out. So it can get chopped up quite a bit. So we had the agents go to work to figure out how to make this profitable, and we use the same indicator. We changed some of the smoothing parameters. We have, again, the three time frames, but we're looking for some other conditions. So again, rather than just reading through all of these, I'll just show it here on the chart. So again, we have the Gaussian filter at the 15 to five, and the one minute. Now, some differences are that we're only looking for the setup inside of this window from 935 to 11. And then we look for an extension above our smooth line, and that's what arms the trade, but doesn't actually enter the trade, it's just arming it. Then we check how fast is align climbing. So we have a, we look at essentially the median of over the last 60 arm setups, and we need to be under that line, okay? So again, what I mean by that is we need to be, it needs to be less than, okay? It needs to be not as steep of a curve, okay? Then what we do is we only enter the trade, we put a limit order where that the line was. So here in this case, this is where that smooth line was, so we extend outwards, and we look for it to touch basically back in that line, okay? In this case, when we take that trade, we enter, we put our stop to ATR below, and we go for a 5R target, okay? So that is how that works. It's obviously a lot more detailed than the simple version here. And let's go through some of the results. So before and after, so we have the, what the original thesis was, so you can see 2,500 trades, and you can see here, basically a break even, if not very negative result. And then we have what we found, this is our main system here, and 568 trades. So significantly less trades, much better performance overall, we can actually see the average R, okay? And the main system was basically just break even, slightly negative, and then our average R here and our training set was 0.36 per trade, which is fantastic. Total 210 R, max drawdown 18. So R divided by max drawdown, which is 11, which is great. Lots of trades, lots of good trades. So that's what we're looking for. Okay, so again, this is just a closeup on the equity curve of the original thesis. Here's the closeup on the training equity curve. So now let's go ahead and reveal the out of sample data. So I'll explain real quick how this works, how we have a training set and a test set. So basically what this means is we take our entire data set and we physically cut it into two different data sets, okay? So the agent is being trained on all of this data. It never sees this data. This is our out of sample, this our test set. Okay, so what we're about to do is reveal this data and let the algorithm that we discovered on this data and see if it works on this data. If it doesn't, that means that we overfit and that it's not gonna work in the future. If the algorithm does work here, that means that our algorithm generalizes to a new set of data and that's a very good sign. That means that this algorithm can in fact have an edge. So let's go ahead and see what happens. We're gonna unlock the data and have it calculate on that out of sample set. So here we go, we can see already that the average R on this out of sample set was 0.3. And we had here that our average R in the in sample was 0.36 or 0.37. So pretty close, that is a great sign. We can see that we have plenty of trades. Total R74R, so this is good. So let's take a look at the equity curve here. Now one thing I noticed right away is that we do have a little bit of a drawdown here. So not a big fan, but overall, very profitable. We have 74R, max drawn as 19.7. So what I like to do is look at the ratio of our R divided by our max drawdown. In this case, our R in the training set, our ratio was 11, which is fantastic. But in our holdout, in our test set, our ratio was 3.7. That means if you take 74 divided by 19, you get 3.7. And it's not as good obviously as the original training set, which had 210 divided by 19 essentially, which is 11. So this is a much smoother curve in our training set. And then we have a little bit more of a bumpy ride in our test set. But that is expected again, because this was trained on this data. And now we're looking at our out of sample data. So normally out of sample is gonna be a little bit worse. And that's fine, but the point is, is it profitable? And in this case, yes, very profitable, very good strategy. I would say this strategy is maybe like a B plus strategy, but you know, there are definitely better strategies to have a smoother curve. So now let's go ahead and look at how we would potentially trade this if we were considering a prop firm. So here's a full data set. You can see it looks pretty clean. This is our in sample. This is our out of sample, what we just saw. All right, now I'm gonna go into the prop firm tab and we'll take a look at this. So I'm just gonna assume we're using Apex rules, EOD, trailing stop, and I'm gonna go ahead and put no clock. Well, actually Apex has a 30-day clock. So there are other prop firms that don't have a 30-day clock that have very similar rules to Apex. So we're gonna go ahead and turn the clock off. Now let's go ahead and look at, if we were to use one contract, what would our pass rate be? And in this case, pass rate would be 93%. The only problem is it would take a very long time. So as we increase the contracts, pass rate goes down, time to pass goes down as well. So this is probably around a reasonable timeframe. 55% pass rate, 30 days to pass, okay? Not bad. And here we play it forward, we can see this one blew up. Pass, pass. Okay, so basically what this simulation is is just showing one example out of the 20,000 that it runs in order to get these numbers. So this is running many, many simulations in order to determine how this works. And these are the parameters that were input from the strategy, okay? Now we can see how this looks over time after we pass at what contract size would allow us to get payouts consistently and at what potential profit, again, this is all based on historical data. It's all based on the back-test analysis. There's no guarantee of future performance, but this is just for educational purposes and it's based on the data. So we can make educated decisions. So yeah, overall, I'd say not a bad strategy. I'd like to see the typical profit after 120 trades a little bit higher that has, and also a little bit lower of a potential risk of blowing up that account. Now, so we can look at some of the other examples that we've done recently and compare them. If I were to put on four contracts here, for example, this one would do worse. Let's look at another one. Let's say I put on, go ahead and turn this off. I'm gonna put on four contracts here so we can, again, get a comparison across the board. See, this one has a much higher potential profit. You can also look at the best and worst case. This is the fifth percentile 95th. This is the fifth and 95th percentile. Potential numbers here, again, with just some variance thrown in. So we can see how different strategies can have obviously much different performance based on their volatility and based on their potential R. So I'll just show a couple other strategies that we have in here. Let's go ahead and put this on four. Let's see. Here's a great strategy. You can see a much higher typical payout. This strategy is very consistent. One of the best that we've found is failed auction strategy. So hopefully you're getting the point here. We can have these agents. They can study the original idea and then find something that's much more profitable and then we can go ahead and deploy that. And we can combine that with many different agents so that we can have a well-rounded portfolio of uncorrelated agents. And that is how you can really grow your automated trading system using agents. So if you're interested in learning how to do this, if you want to learn how to build your own agents that can go and take an idea that you have and find a strategy that gives you an edge, that gives you an advantage based on the data, based on the historical back test. And go ahead and either reply to my email or wherever you got this video, you can just shoot me message. I'd love to chat with you and show you how you can build your own agents to do this.
