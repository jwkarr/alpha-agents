# 4000 Trades To 354 That Matter — Transcript

**Source:** `loom-videos/4000-trades-to-354-that-matter.mp4`
**Duration:** 577.1s (9.6 min)
**Language:** en (prob 1.00)

---

[0.6s - 6.2s] Hey, in this video, I'm going to dive into a strategy that a user submitted and I'm going

[6.2s - 11.8s] to walk through their original thesis, what their original strategy was doing, what happened.

[11.8s - 18.9s] We can see here that the original conditions as we had them gave us a certain result and

[18.9s - 24.4s] then what we found and how we changed those conditions to find ultimately what became a

[24.4s - 25.4s] very profitable strategy.

[25.4s - 27.4s] So I'm going to walk through that real quick.

[27.4s - 32.9s] Before I do that, I just want to explain a little bit about how this works when we're testing

[32.9s - 37.7s] to make sure that we're not cheating as we're finding an edge.

[37.7s - 40.3s] So imagine this is the data set that we have.

[40.3s - 46.1s] And what we do is we physically break this data set into two different samples.

[46.1s - 51.2s] So we have in sample, okay, which is just going to contain this data.

[51.2s - 53.7s] This is a, there's a few years of data.

[53.7s - 57.2s] And then we have out of sample, which is just going to contain this data.

[57.2s - 59.0s] This data is our training set.

[59.0s - 62.0s] So we're going to test our algorithms on this data.

[62.0s - 66.9s] And we're never going to even allow our system to look at this data.

[66.9s - 71.5s] So our tests are completely just running on this set.

[71.5s - 73.8s] We're never touching this data set.

[73.8s - 78.9s] We first try to figure out if there's an edge in our training set.

[78.9s - 83.7s] And then we'll see if it works.

[83.7s - 88.5s] So here are the results, basically how this algorithm worked was there was a specific

[88.5s - 91.7s] bot that has some signals on a five minute chart.

[91.7s - 95.3s] And there was some entry and exit signals.

[95.3s - 99.0s] You essentially would enter until the opposite signal happened or on a three bar

[99.0s - 101.0s] reversible. We've tested that extensively.

[101.0s - 104.8s] And what we found was actually there's a much better way to do it.

[104.8s - 107.5s] Was to actually only take the first signal of that day.

[107.5s - 110.7s] And we had to make sure that there was confluence between the five minute

[110.7s - 112.7s] and the 15 minute signals.

[112.7s - 115.5s] And we had certain execution parameters that made a huge difference.

[115.5s - 117.5s] So let's go ahead and look at the results.

[117.5s - 125.8s] The red line is the original signal that we got from the user who requested this algorithm.

[125.8s - 131.6s] And the green line is what we found based on how our algorithm was finding this,

[131.6s - 132.3s] finding the results.

[132.3s - 137.6s] So you can see the average R for the original signal was basically zero over all

[137.6s - 140.3s] these trades, 4000 trades.

[140.3s - 145.6s] But what we found is if we take only 354 of those trades with this,

[145.6s - 151.4s] with these parameters, our average R was 0.44 R, which is extremely good.

[151.4s - 159.5s] And now again, here's the original thesis equity curve for our training set.

[159.5s - 165.8s] So again, almost zero average R max for all down was around 90 R, negative 90 R.

[165.8s - 168.7s] And here's our training set looks great.

[168.7s - 170.2s] But again, this is the training set, right?

[170.2s - 173.6s] So it's easy to make any training set look good.

[173.6s - 179.1s] Because again, we are, this is the data that we're optimizing our algorithm on.

[179.1s - 182.3s] But now let's go ahead and let's reveal the results.

[182.3s - 183.8s] So this is the sealed data.

[183.8s - 186.9s] This is the data that was untouched, unused.

[186.9s - 192.3s] So we have no idea if it's going to work on if this algorithm is going to continue to work

[192.3s - 194.5s] as if we were using it live forward testing.

[194.5s - 200.4s] So let's go ahead and feel the results.

[200.4s - 203.4s] And the results look great.

[203.4s - 209.6s] OK, so what we can see here is that this is the holdout, AKA the out of sample data.

[209.6s - 211.8s] So let me go ahead and pull that up again.

[211.8s - 213.2s] So this is the out of sample data.

[213.2s - 215.9s] Again, the algorithm never saw any of this.

[215.9s - 221.8s] And we can see that even though it didn't see any of this, with the conditions and the algorithm

[221.8s - 228.3s] that we found to continue to work and it generalized, it was not overfit, it generalized to the test set.

[228.3s - 231.4s] OK, so we can see here 153 trades in our test set.

[231.4s - 238.6s] The average R is 0.477, which is actually better than the training set, which is an amazing sign.

[238.6s - 243.7s] OK, total return, total R73R.

[243.7s - 245.1s] Max drawdown 8.5R.

[245.1s - 247.7s] So this is fantastic.

[247.7s - 253.0s] You want to see your equity curve look great in training, but it really doesn't matter until you see

[253.0s - 256.6s] an out of sample set that looks great.

[256.6s - 261.6s] All right, now let's take this strategy and put it over into our prop firm analysis tool.

[261.6s - 267.5s] And we'll see how fast we could potentially pass a prop from challenge, you know, based on all the numbers

[267.5s - 269.9s] is just through obviously our historical bath test.

[269.9s - 275.6s] There's no guarantees here of future results, but based on our data, we can make some predictions

[275.6s - 278.4s] or at least some probabilities and get some estimates.

[278.4s - 282.6s] So we can look at here with this strategy.

[282.6s - 286.6s] We can see what our average R is the number of trades we get per week and things like that.

[286.8s - 288.7s] And what we're going to do is turn the clock off.

[288.7s - 294.2s] So we're going to assume we're using a prop firm that does not have a 30 day time limit.

[294.2s - 300.4s] We can see here that if we're using one contract, we essentially have a hundred percent pass rate,

[300.4s - 302.2s] but it would just take a very long time.

[302.2s - 305.8s] OK, now let's go ahead and speed this up.

[305.8s - 312.0s] You can see how I add contracts and the pass rate goes down slightly, but also the time the pass goes down.

[312.0s - 314.2s] That's because our size is going to be increasing.

[314.2s - 319.4s] You can see here that one contract is $70 per trade.

[319.4s - 324.5s] And you can see as we put on contracts or as we increase our size, our pass rate goes down slightly

[324.5s - 331.6s] because our variance and the size of each trade goes up, but also our time to pass goes down quite significantly.

[331.6s - 336.6s] So here's just some examples, depending on how many contracts you could put on based on your prop firm.

[336.6s - 341.6s] Let's just say it was five in this case, 42 days, 68 percent pass rate.

[341.6s - 346.7s] And you can see here, if we increase the number of evaluations bought at once,

[346.7s - 350.6s] you can really increase how quickly we can pass that challenge.

[350.6s - 357.4s] OK, so I'm going to go ahead and keep this at one, assuming we're just using one at a time.

[357.4s - 360.9s] And these are the parameters that have set costs per evaluation.

[360.9s - 362.9s] I guess some of them, they're more likely a hundred dollars.

[362.9s - 364.9s] You can change these parameters.

[364.9s - 366.1s] Here's the profit target.

[366.1s - 370.7s] This is just basically a $50,000 like Apex account.

[370.7s - 372.4s] I'm just turning the clock off.

[372.4s - 375.8s] OK, I know that actually Apex has $50 emails as well.

[375.8s - 380.2s] So in with these parameters, again, you can adjust these.

[380.2s - 383.5s] It would be pretty cheap to pass an account.

[383.5s - 386.8s] And if we use more contracts, we might blow up some more accounts.

[386.8s - 394.4s] But on average, it would only cost us at these numbers around $125 to pass an account with an average past time of 42 days.

[394.4s - 396.9s] Plus or minus, so it could be even faster than that.

[396.9s - 400.7s] And that's kind of the cool thing about this tool.

[400.7s - 403.5s] Now, we can even simulate some of these passes.

[403.5s - 412.9s] And basically what's happening here is every time we run this, it's running 20,000 simulations of these parameters.

[412.9s - 416.6s] And it's determining that's how it determines these probabilities.

[416.6s - 418.4s] It's not just like one simulation.

[418.4s - 421.9s] It's almost like a Monte Carlo simulation, if you will.

[421.9s - 427.0s] And these are just one instance of what that looks like at different contract sizes.

[427.0s - 428.3s] So you can see 72% here.

[428.3s - 430.1s] So sometimes it's going to blow up.

[430.1s - 431.0s] Sometimes it will pass.

[431.0s - 432.9s] Majority of times this case will pass.

[432.9s - 440.7s] And as long as you know these numbers, then you can make an educated decision about, well, how many emails should you purchase?

[440.7s - 443.3s] How much size should you put on?

[443.3s - 447.3s] And what risk does that do you incur when you put on that size?

[447.3s - 452.4s] How much longer is it going to take to pass a challenge if you go with less size and things like that?

[452.4s - 460.8s] So you can really adjust according to your risk parameters and do the math essentially to see what would happen under these different scenarios.

[460.8s - 464.1s] So if I put on more size, then I'll blow up more often.

[464.1s - 469.5s] But I'll also pass more emails, which means I can get payouts faster and I can have multiple accounts running.

[469.5s - 476.1s] So then you can do the math and see, well, what would this look like after 120 trades based on historical data?

[476.1s - 479.7s] Obviously, this is not any promise of the future.

[479.7s - 481.6s] This is just based on historical data.

[481.6s - 488.4s] We can see simulations of many of many different accounts where how often they would continue to succeed.

[488.4s - 489.6s] You can see the red lines here.

[489.6s - 493.7s] Some of them failing around 24% of them blow up after the pass.

[493.7s - 496.4s] Many of them go on to make a good profit.

[496.4s - 497.8s] So that's how this works.

[497.8s - 506.1s] And you can see again, as you size, how much time it would take to pass and how much time it would take to get paid out and things like that.

[506.2s - 507.9s] So this is a great strategy.

[507.9s - 515.1s] As you can see, some really great statistics here and definitely something that could be used with a prop firm successfully.

[515.1s - 517.6s] So hopefully you got a lot of this video.

[517.6s - 535.4s] If you want to be able to find strategies like this and have agents that can take something that's an idea that's not profitable to now a statistically proven backtest again with historical data that shows you have a great chance of being profitable.

[535.4s - 542.2s] Again, based on the data, and you can just see how different the results are from this historical backtest.

[542.2s - 551.1s] And when you do it right, you can be more confident because we have an out of sample test set where we can actually see, hey, how would this have worked if I traded this live, right?

[551.1s - 552.7s] So that's how this works.

[552.7s - 559.6s] If you want to learn how to do this, then go ahead and reply to my email where you can not just make one strategy, but as many as you want.

[559.7s - 569.4s] Any ideas that you have, you can take them from an idea, a thesis that maybe isn't profitable to then finding a true edge and then stacking them.

[569.4s - 572.4s] So you have multiple agents working at the same time for you.

[572.4s - 576.3s] Go ahead and reply to my email if that's something you want to do and I'll show you how it works.

[576.3s - 576.8s] Talk to you soon.


---

## Clean Transcript

Hey, in this video, I'm going to dive into a strategy that a user submitted and I'm going to walk through their original thesis, what their original strategy was doing, what happened. We can see here that the original conditions as we had them gave us a certain result and then what we found and how we changed those conditions to find ultimately what became a very profitable strategy. So I'm going to walk through that real quick. Before I do that, I just want to explain a little bit about how this works when we're testing to make sure that we're not cheating as we're finding an edge. So imagine this is the data set that we have. And what we do is we physically break this data set into two different samples. So we have in sample, okay, which is just going to contain this data. This is a, there's a few years of data. And then we have out of sample, which is just going to contain this data. This data is our training set. So we're going to test our algorithms on this data. And we're never going to even allow our system to look at this data. So our tests are completely just running on this set. We're never touching this data set. We first try to figure out if there's an edge in our training set. And then we'll see if it works. So here are the results, basically how this algorithm worked was there was a specific bot that has some signals on a five minute chart. And there was some entry and exit signals. You essentially would enter until the opposite signal happened or on a three bar reversible. We've tested that extensively. And what we found was actually there's a much better way to do it. Was to actually only take the first signal of that day. And we had to make sure that there was confluence between the five minute and the 15 minute signals. And we had certain execution parameters that made a huge difference. So let's go ahead and look at the results. The red line is the original signal that we got from the user who requested this algorithm. And the green line is what we found based on how our algorithm was finding this, finding the results. So you can see the average R for the original signal was basically zero over all these trades, 4000 trades. But what we found is if we take only 354 of those trades with this, with these parameters, our average R was 0.44 R, which is extremely good. And now again, here's the original thesis equity curve for our training set. So again, almost zero average R max for all down was around 90 R, negative 90 R. And here's our training set looks great. But again, this is the training set, right? So it's easy to make any training set look good. Because again, we are, this is the data that we're optimizing our algorithm on. But now let's go ahead and let's reveal the results. So this is the sealed data. This is the data that was untouched, unused. So we have no idea if it's going to work on if this algorithm is going to continue to work as if we were using it live forward testing. So let's go ahead and feel the results. And the results look great. OK, so what we can see here is that this is the holdout, AKA the out of sample data. So let me go ahead and pull that up again. So this is the out of sample data. Again, the algorithm never saw any of this. And we can see that even though it didn't see any of this, with the conditions and the algorithm that we found to continue to work and it generalized, it was not overfit, it generalized to the test set. OK, so we can see here 153 trades in our test set. The average R is 0.477, which is actually better than the training set, which is an amazing sign. OK, total return, total R73R. Max drawdown 8.5R. So this is fantastic. You want to see your equity curve look great in training, but it really doesn't matter until you see an out of sample set that looks great. All right, now let's take this strategy and put it over into our prop firm analysis tool. And we'll see how fast we could potentially pass a prop from challenge, you know, based on all the numbers is just through obviously our historical bath test. There's no guarantees here of future results, but based on our data, we can make some predictions or at least some probabilities and get some estimates. So we can look at here with this strategy. We can see what our average R is the number of trades we get per week and things like that. And what we're going to do is turn the clock off. So we're going to assume we're using a prop firm that does not have a 30 day time limit. We can see here that if we're using one contract, we essentially have a hundred percent pass rate, but it would just take a very long time. OK, now let's go ahead and speed this up. You can see how I add contracts and the pass rate goes down slightly, but also the time the pass goes down. That's because our size is going to be increasing. You can see here that one contract is $70 per trade. And you can see as we put on contracts or as we increase our size, our pass rate goes down slightly because our variance and the size of each trade goes up, but also our time to pass goes down quite significantly. So here's just some examples, depending on how many contracts you could put on based on your prop firm. Let's just say it was five in this case, 42 days, 68 percent pass rate. And you can see here, if we increase the number of evaluations bought at once, you can really increase how quickly we can pass that challenge. OK, so I'm going to go ahead and keep this at one, assuming we're just using one at a time. And these are the parameters that have set costs per evaluation. I guess some of them, they're more likely a hundred dollars. You can change these parameters. Here's the profit target. This is just basically a $50,000 like Apex account. I'm just turning the clock off. OK, I know that actually Apex has $50 emails as well. So in with these parameters, again, you can adjust these. It would be pretty cheap to pass an account. And if we use more contracts, we might blow up some more accounts. But on average, it would only cost us at these numbers around $125 to pass an account with an average past time of 42 days. Plus or minus, so it could be even faster than that. And that's kind of the cool thing about this tool. Now, we can even simulate some of these passes. And basically what's happening here is every time we run this, it's running 20,000 simulations of these parameters. And it's determining that's how it determines these probabilities. It's not just like one simulation. It's almost like a Monte Carlo simulation, if you will. And these are just one instance of what that looks like at different contract sizes. So you can see 72% here. So sometimes it's going to blow up. Sometimes it will pass. Majority of times this case will pass. And as long as you know these numbers, then you can make an educated decision about, well, how many emails should you purchase? How much size should you put on? And what risk does that do you incur when you put on that size? How much longer is it going to take to pass a challenge if you go with less size and things like that? So you can really adjust according to your risk parameters and do the math essentially to see what would happen under these different scenarios. So if I put on more size, then I'll blow up more often. But I'll also pass more emails, which means I can get payouts faster and I can have multiple accounts running. So then you can do the math and see, well, what would this look like after 120 trades based on historical data? Obviously, this is not any promise of the future. This is just based on historical data. We can see simulations of many of many different accounts where how often they would continue to succeed. You can see the red lines here. Some of them failing around 24% of them blow up after the pass. Many of them go on to make a good profit. So that's how this works. And you can see again, as you size, how much time it would take to pass and how much time it would take to get paid out and things like that. So this is a great strategy. As you can see, some really great statistics here and definitely something that could be used with a prop firm successfully. So hopefully you got a lot of this video. If you want to be able to find strategies like this and have agents that can take something that's an idea that's not profitable to now a statistically proven backtest again with historical data that shows you have a great chance of being profitable. Again, based on the data, and you can just see how different the results are from this historical backtest. And when you do it right, you can be more confident because we have an out of sample test set where we can actually see, hey, how would this have worked if I traded this live, right? So that's how this works. If you want to learn how to do this, then go ahead and reply to my email where you can not just make one strategy, but as many as you want. Any ideas that you have, you can take them from an idea, a thesis that maybe isn't profitable to then finding a true edge and then stacking them. So you have multiple agents working at the same time for you. Go ahead and reply to my email if that's something you want to do and I'll show you how it works. Talk to you soon.
