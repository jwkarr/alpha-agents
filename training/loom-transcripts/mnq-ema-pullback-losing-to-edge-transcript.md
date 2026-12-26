# Mnq Ema Pullback Losing To Edge — Transcript

**Source:** `loom-videos/mnq-ema-pullback-losing-to-edge.mp4`
**Duration:** 608.1s (10.1 min)
**Language:** en (prob 1.00)

---

[1.1s - 4.4s] In this video, I'm gonna walk through another strategy here.

[4.4s - 8.0s] This strategy was a crossover strategy.

[8.0s - 11.2s] And you can see that it was a kind of traditional,

[11.2s - 16.1s] just two EMA, we have a nine and a 21 EMA on the MNQ chart.

[16.2s - 19.0s] And here we can see what the strategy is.

[19.0s - 21.2s] I'll just go ahead and play this real quick.

[21.2s - 25.7s] Essentially, we have the crossover and we enter our trade.

[25.7s - 28.0s] We set our target and our stop.

[28.0s - 33.0s] And our total R here came out to negative 106R.

[34.3s - 37.5s] And on average, we were about slightly negative.

[37.5s - 40.8s] So we had to figure out how can we improve this strategy?

[41.9s - 44.9s] So we had the agents take a look at this

[44.9s - 47.9s] and what they found was actually quite interesting.

[47.9s - 51.9s] We ended up with a variation of a two, a EMA strategy.

[51.9s - 56.8s] So we do have a five and a 50 EMA on a three bar, okay?

[56.8s - 58.7s] And I'll just show how this works.

[58.7s - 60.2s] It's quite interesting.

[60.2s - 63.3s] And one of the biggest changes here is the grading system.

[63.3s - 65.0s] So I'll go that, I'll talk about that in a second.

[65.0s - 69.3s] But you can see we have a fast five and a slow 50 EMA.

[69.3s - 72.0s] So when the five is above the 50, that would be a buy.

[72.0s - 76.3s] When it's below the 50, it's a sell or a short.

[76.3s - 79.8s] Okay, this arms the trade at a 945.

[79.8s - 82.4s] We're looking for what's happening here.

[82.4s - 86.1s] Touching is not enough a bar as it close back above it, okay?

[86.1s - 89.2s] And then what we do is we actually have a scoring system.

[89.2s - 91.0s] So we take a lot of these different factors.

[91.0s - 93.6s] We score the gap slope, the trend age,

[93.6s - 95.2s] the room through yesterday's level.

[95.2s - 98.8s] So a lot of different factors that go into scoring the trade.

[98.8s - 101.1s] And then we can get an actual number to say,

[101.1s - 104.6s] is this better than our median score?

[104.6s - 107.2s] And if it is, then we take this trades.

[107.2s - 109.1s] So that is one of the biggest things

[109.1s - 111.3s] that can help these algorithms,

[111.3s - 114.1s] is these agents find how to grade them properly.

[114.1s - 116.9s] All right, so now we go ahead and we enter our trade.

[116.9s - 119.8s] We put our stop at 1.5 ATR.

[121.0s - 124.6s] And then we exit at 3.30.

[124.6s - 126.8s] And we are, and we just exit by the end of the day.

[126.8s - 131.0s] Okay, now you'll see here that we allow up to two trades.

[131.0s - 133.0s] Okay, we get multiple signals per day.

[133.0s - 134.7s] We only take two.

[134.7s - 136.9s] We don't take any other ones.

[136.9s - 139.1s] And that second one also gets scored.

[139.1s - 141.8s] If it's under our median, then we skip it.

[141.8s - 144.8s] Okay, so you can see the score for all the other trades

[144.8s - 145.8s] on this day.

[145.8s - 147.7s] We only take the first two

[147.7s - 151.8s] and they have to be better than the median score.

[151.8s - 155.3s] So quite interesting, but that filtering process

[155.3s - 156.8s] makes a huge difference.

[156.8s - 160.6s] So you can see how we started with an idea as inspiration,

[160.6s - 165.6s] but the agents will go and find potentially a brand new idea

[165.7s - 167.9s] and something that you might have never even thought of.

[167.9s - 169.0s] And that's what's really exciting about this.

[169.0s - 173.4s] So here is the original thesis, the nine and 21 cross.

[173.4s - 177.1s] You can see that over time, it's negative expected value.

[177.1s - 179.2s] And this is on our training set, okay?

[179.2s - 182.5s] So I'll go ahead and explain what training set is real quick.

[182.5s - 184.7s] Okay, so let's say this is our data set.

[184.7s - 189.1s] We physically break the data set into two different files.

[189.1s - 192.2s] Okay, and we take this as our training set.

[192.2s - 193.0s] This is our in sample.

[193.0s - 195.4s] This is where we create the algorithm.

[195.4s - 199.2s] We just have the agents study this data, okay?

[199.2s - 201.6s] They never see any of this data.

[201.6s - 205.2s] Okay, so this is all completely hidden from them.

[205.2s - 209.2s] And then at the very end, we go ahead and we reveal this data

[209.2s - 212.5s] and we see if the algorithm that we got here

[212.5s - 216.6s] will actually work on this data set, okay?

[216.6s - 218.6s] So let's go ahead and do that now.

[218.6s - 220.2s] We can see this is our training set.

[220.2s - 223.1s] So we can normally always get a training set

[223.1s - 226.4s] to look pretty good because that's the data

[226.4s - 227.4s] that we're training it on, right?

[227.4s - 229.6s] So it can find a way to fit that data.

[229.6s - 232.4s] Now the real question is, is it gonna work out of sample?

[233.5s - 235.9s] Okay, so again, this is the original thesis.

[235.9s - 238.0s] Here's what we found in training.

[238.0s - 240.4s] Now what we wanna look at is the out of sample.

[240.4s - 242.3s] Ideally, you only do this once.

[242.3s - 244.7s] Sometimes you might do it twice or three times,

[244.7s - 245.7s] but the more times you do it,

[245.7s - 248.1s] the less confident you can be in your results.

[248.1s - 251.9s] So in this case, we never looked at the out of sample data.

[251.9s - 253.6s] And this is the first time we look at it.

[253.6s - 259.6s] So let's go ahead and reveal the results.

[259.6s - 263.6s] Okay, so this is the out of sample data.

[263.6s - 265.3s] Again, we're applying the algorithm now

[265.3s - 267.1s] onto this set of data.

[267.1s - 268.7s] And let's see what the results are.

[268.7s - 273.3s] You can see here that the average trade is 0.32R,

[273.3s - 275.9s] over 230 trades per year, which is fantastic.

[276.8s - 280.8s] Okay, in our training set, our average R was 0.28

[280.8s - 282.8s] and 240 trades per year.

[282.8s - 286.6s] And now in our out of sample, it's 0.32.

[286.6s - 289.5s] So the score increased out of sample.

[289.5s - 291.5s] That's fantastic.

[291.5s - 294.9s] That means it got even better out of sample.

[294.9s - 295.8s] That's really good.

[295.8s - 297.4s] That means we're not overfitting the data.

[297.4s - 301.8s] Total R, 110, back drawdown, 22.5.

[303.2s - 305.7s] So this is a really great strategy.

[305.7s - 307.9s] Has a little bit bigger of a drawdown than I'd wanna see.

[307.9s - 309.5s] That's the only thing I don't like about it.

[309.5s - 311.1s] But overall, this is solid.

[311.1s - 312.6s] So now let's go ahead and check it out

[312.6s - 315.3s] in the back test lab results here.

[315.3s - 318.4s] We can see again, the full, okay.

[318.4s - 320.9s] You can see in sample out of sample.

[320.9s - 324.2s] All right, now let's go ahead and look at our prop firm.

[324.2s - 326.2s] If you were interested in trading this in a prop form,

[326.2s - 328.5s] the first thing that I always do is turn off the time limit.

[328.5s - 332.6s] I like to use a prop firm that doesn't have any time limits.

[332.6s - 334.0s] I guess we can take a look first.

[334.0s - 336.4s] If you were gonna use a prop firm that has time limits,

[336.4s - 340.7s] you would essentially have to use a high number of contracts

[340.7s - 342.0s] in order to make that work.

[342.0s - 344.1s] So let's go ahead and turn that clock off.

[344.1s - 346.4s] Now we can see with a one contract,

[346.4s - 350.3s] our pass rate is 83% with this strategy,

[350.3s - 354.5s] two contracts, 65%, three contracts, 52%.

[354.5s - 356.7s] But as we increase the contracts size,

[356.7s - 361.7s] we see that the average time to pass also, also goes down.

[361.8s - 365.0s] So I always say it's better to be aggressive phase one,

[365.0s - 366.2s] passing the eval.

[366.2s - 369.1s] So basically if you just purchased two evals

[369.1s - 372.1s] and ran them at three contract sizes,

[372.1s - 374.0s] again, this is just based on historical data,

[374.0s - 375.1s] our back test data,

[375.1s - 377.7s] there's just no promise of anything in the future.

[377.7s - 380.9s] But we could say, okay, the median time to pass

[380.9s - 382.4s] that test would be 28 days.

[383.5s - 385.3s] So again, if we had two of them,

[385.3s - 386.8s] here's an example, we can play it forward,

[386.8s - 389.1s] we can run that, this one would have blew up.

[389.1s - 390.5s] Let's see what happens here,

[390.5s - 392.3s] and this one would have passed, there you go.

[392.3s - 397.3s] And now what we can do is once we get the funded account,

[397.8s - 399.2s] then we can go a little bit slower

[399.2s - 400.6s] and be a little bit more conservative

[400.6s - 404.3s] to make sure we again get past that drawdown level.

[404.3s - 406.4s] Once we lock on a 50K account,

[406.4s - 409.4s] then you start to get a little bit more room,

[409.4s - 412.3s] and then you can go, we call that phase two.

[412.3s - 414.1s] You wanna just, once you get funded,

[414.1s - 415.6s] you wanna get past that lock,

[415.6s - 416.5s] then phase three,

[416.5s - 417.7s] you can be a little bit more aggressive again

[417.7s - 418.8s] and put more size on.

[418.8s - 420.7s] So that's what it looks like.

[420.7s - 423.4s] Here's the simulation of all the different,

[423.4s - 424.6s] if you were to run this many times.

[424.6s - 427.3s] What I'd like to look at is a typical payout as well.

[427.3s - 431.3s] Obviously, this is ranges and it's gonna depend on the size.

[431.3s - 434.1s] So this would be after 120 trades,

[434.1s - 436.7s] the typical profit, again, this is just based on historical data,

[436.7s - 439.2s] there's no promise of the future.

[439.2s - 441.0s] But it gives us an idea, right?

[441.0s - 442.9s] We wanna make an educated decision,

[442.9s - 444.3s] and a decision based on data,

[444.3s - 446.3s] and then we can do that so we can see

[446.3s - 447.9s] the sizing parameters as well.

[447.9s - 452.9s] So this strategy is, I'd call it like a B minus.

[453.5s - 455.5s] I'd like to see this number a little bit higher,

[455.5s - 456.8s] but it's not bad.

[456.8s - 459.7s] I'll show some examples of some better strategies here.

[459.7s - 461.8s] And you can see that as we increase,

[461.8s - 463.2s] let's turn this off, no clock,

[463.2s - 465.1s] as we increase the contract size,

[465.1s - 468.0s] we can see the typical profit get a little bit higher here,

[468.0s - 470.9s] which allows us to get more out of the accounts.

[470.9s - 473.0s] Again, this is on a 50K account.

[473.0s - 476.1s] Again, this is only if you're interested in the prop firm,

[476.1s - 477.3s] just showing this as an example.

[477.3s - 480.8s] Here's one more strategy I'll just quickly show, no clock.

[480.9s - 484.6s] And we can see as we increase the size here,

[484.6s - 486.9s] some of these strategies can do much better

[486.9s - 490.1s] as that typical profit after 120 trades,

[490.1s - 491.9s] again, based on historical data.

[491.9s - 494.9s] And obviously this would be the median run

[494.9s - 496.9s] based on the simulations,

[496.9s - 499.1s] but you can see the swing between the 5th percentile

[499.1s - 501.5s] and 95th percentile.

[501.5s - 503.1s] So it's all a numbers game.

[503.1s - 507.6s] You gotta know the statistical data for every single strategy,

[507.6s - 512.1s] and then that will allow you to basically play the game

[512.1s - 514.9s] in a way that rigs the odds in your favor.

[514.9s - 516.0s] So again, once we get started,

[516.0s - 519.1s] we want to make sure we pass the eval,

[519.1s - 521.4s] but we can be aggressive to pass the eval,

[521.4s - 523.8s] depending on the price of that evaluation,

[523.8s - 525.8s] which you can actually just change the price here,

[525.8s - 527.6s] and that changes some of these numbers.

[527.6s - 529.7s] And then once we pass the eval,

[529.7s - 531.1s] I call that now we're in stage two,

[531.1s - 533.6s] we have a funded account,

[533.6s - 535.6s] but we need to get past the lock.

[535.6s - 537.9s] So then we want to be conservative

[537.9s - 539.3s] to make sure you get past the lock,

[539.3s - 542.9s] and once you're out of what I call pass escape velocity,

[542.9s - 544.1s] so once you get past the lock

[544.1s - 545.3s] and you're a little bit above the lock,

[545.3s - 547.3s] you have a lot more room to be aggressive,

[547.3s - 550.3s] so then you can put size on if that's what you're looking to do.

[550.3s - 552.4s] Again, this is just, it's not financial advice,

[552.4s - 554.5s] it's just speaking to the data,

[554.5s - 557.1s] that's kind of how you play the game in the best way,

[557.1s - 559.9s] and then you can obviously stack on multiple accounts.

[559.9s - 562.1s] So hopefully this was helpful.

[562.1s - 564.9s] If you want to learn how to take any strategy

[564.9s - 566.6s] that originally starts as an idea

[566.6s - 568.2s] that maybe isn't so profitable,

[568.2s - 569.8s] but then turn it into something

[569.8s - 571.6s] that can be quite a good strategy,

[571.6s - 573.0s] quite profitable.

[573.0s - 574.7s] Again, this is based on historical data,

[574.7s - 575.9s] no promises in the future,

[575.9s - 578.6s] but at least you can know statistically

[578.6s - 580.8s] what gives you an edge, what's gonna give you an advantage,

[580.8s - 582.9s] and how to play the game so that the odds

[582.9s - 583.9s] are rigged in your favor.

[583.9s - 585.0s] If you want to learn that, then go ahead

[585.0s - 586.7s] and you can just reply to this email

[586.7s - 588.7s] or whatever you saw this video,

[588.7s - 590.9s] and chat with me, I'll show you how to do this.

[590.9s - 594.3s] You can have agents that go and find edges for you.

[594.3s - 596.2s] So I have a team of agents that will go,

[596.2s - 598.1s] and they'll study any kind of strategy

[598.1s - 599.4s] and find these edges like this.

[599.4s - 600.8s] So again, if you're interested in that,

[600.8s - 602.3s] go ahead and reply to this email

[602.3s - 603.4s] or whatever you got this,

[603.4s - 604.8s] and I'll show you how it works.

[604.8s - 605.7s] Talk to you soon.


---

## Clean Transcript

In this video, I'm gonna walk through another strategy here. This strategy was a crossover strategy. And you can see that it was a kind of traditional, just two EMA, we have a nine and a 21 EMA on the MNQ chart. And here we can see what the strategy is. I'll just go ahead and play this real quick. Essentially, we have the crossover and we enter our trade. We set our target and our stop. And our total R here came out to negative 106R. And on average, we were about slightly negative. So we had to figure out how can we improve this strategy? So we had the agents take a look at this and what they found was actually quite interesting. We ended up with a variation of a two, a EMA strategy. So we do have a five and a 50 EMA on a three bar, okay? And I'll just show how this works. It's quite interesting. And one of the biggest changes here is the grading system. So I'll go that, I'll talk about that in a second. But you can see we have a fast five and a slow 50 EMA. So when the five is above the 50, that would be a buy. When it's below the 50, it's a sell or a short. Okay, this arms the trade at a 945. We're looking for what's happening here. Touching is not enough a bar as it close back above it, okay? And then what we do is we actually have a scoring system. So we take a lot of these different factors. We score the gap slope, the trend age, the room through yesterday's level. So a lot of different factors that go into scoring the trade. And then we can get an actual number to say, is this better than our median score? And if it is, then we take this trades. So that is one of the biggest things that can help these algorithms, is these agents find how to grade them properly. All right, so now we go ahead and we enter our trade. We put our stop at 1.5 ATR. And then we exit at 3.30. And we are, and we just exit by the end of the day. Okay, now you'll see here that we allow up to two trades. Okay, we get multiple signals per day. We only take two. We don't take any other ones. And that second one also gets scored. If it's under our median, then we skip it. Okay, so you can see the score for all the other trades on this day. We only take the first two and they have to be better than the median score. So quite interesting, but that filtering process makes a huge difference. So you can see how we started with an idea as inspiration, but the agents will go and find potentially a brand new idea and something that you might have never even thought of. And that's what's really exciting about this. So here is the original thesis, the nine and 21 cross. You can see that over time, it's negative expected value. And this is on our training set, okay? So I'll go ahead and explain what training set is real quick. Okay, so let's say this is our data set. We physically break the data set into two different files. Okay, and we take this as our training set. This is our in sample. This is where we create the algorithm. We just have the agents study this data, okay? They never see any of this data. Okay, so this is all completely hidden from them. And then at the very end, we go ahead and we reveal this data and we see if the algorithm that we got here will actually work on this data set, okay? So let's go ahead and do that now. We can see this is our training set. So we can normally always get a training set to look pretty good because that's the data that we're training it on, right? So it can find a way to fit that data. Now the real question is, is it gonna work out of sample? Okay, so again, this is the original thesis. Here's what we found in training. Now what we wanna look at is the out of sample. Ideally, you only do this once. Sometimes you might do it twice or three times, but the more times you do it, the less confident you can be in your results. So in this case, we never looked at the out of sample data. And this is the first time we look at it. So let's go ahead and reveal the results. Okay, so this is the out of sample data. Again, we're applying the algorithm now onto this set of data. And let's see what the results are. You can see here that the average trade is 0.32R, over 230 trades per year, which is fantastic. Okay, in our training set, our average R was 0.28 and 240 trades per year. And now in our out of sample, it's 0.32. So the score increased out of sample. That's fantastic. That means it got even better out of sample. That's really good. That means we're not overfitting the data. Total R, 110, back drawdown, 22.5. So this is a really great strategy. Has a little bit bigger of a drawdown than I'd wanna see. That's the only thing I don't like about it. But overall, this is solid. So now let's go ahead and check it out in the back test lab results here. We can see again, the full, okay. You can see in sample out of sample. All right, now let's go ahead and look at our prop firm. If you were interested in trading this in a prop form, the first thing that I always do is turn off the time limit. I like to use a prop firm that doesn't have any time limits. I guess we can take a look first. If you were gonna use a prop firm that has time limits, you would essentially have to use a high number of contracts in order to make that work. So let's go ahead and turn that clock off. Now we can see with a one contract, our pass rate is 83% with this strategy, two contracts, 65%, three contracts, 52%. But as we increase the contracts size, we see that the average time to pass also, also goes down. So I always say it's better to be aggressive phase one, passing the eval. So basically if you just purchased two evals and ran them at three contract sizes, again, this is just based on historical data, our back test data, there's just no promise of anything in the future. But we could say, okay, the median time to pass that test would be 28 days. So again, if we had two of them, here's an example, we can play it forward, we can run that, this one would have blew up. Let's see what happens here, and this one would have passed, there you go. And now what we can do is once we get the funded account, then we can go a little bit slower and be a little bit more conservative to make sure we again get past that drawdown level. Once we lock on a 50K account, then you start to get a little bit more room, and then you can go, we call that phase two. You wanna just, once you get funded, you wanna get past that lock, then phase three, you can be a little bit more aggressive again and put more size on. So that's what it looks like. Here's the simulation of all the different, if you were to run this many times. What I'd like to look at is a typical payout as well. Obviously, this is ranges and it's gonna depend on the size. So this would be after 120 trades, the typical profit, again, this is just based on historical data, there's no promise of the future. But it gives us an idea, right? We wanna make an educated decision, and a decision based on data, and then we can do that so we can see the sizing parameters as well. So this strategy is, I'd call it like a B minus. I'd like to see this number a little bit higher, but it's not bad. I'll show some examples of some better strategies here. And you can see that as we increase, let's turn this off, no clock, as we increase the contract size, we can see the typical profit get a little bit higher here, which allows us to get more out of the accounts. Again, this is on a 50K account. Again, this is only if you're interested in the prop firm, just showing this as an example. Here's one more strategy I'll just quickly show, no clock. And we can see as we increase the size here, some of these strategies can do much better as that typical profit after 120 trades, again, based on historical data. And obviously this would be the median run based on the simulations, but you can see the swing between the 5th percentile and 95th percentile. So it's all a numbers game. You gotta know the statistical data for every single strategy, and then that will allow you to basically play the game in a way that rigs the odds in your favor. So again, once we get started, we want to make sure we pass the eval, but we can be aggressive to pass the eval, depending on the price of that evaluation, which you can actually just change the price here, and that changes some of these numbers. And then once we pass the eval, I call that now we're in stage two, we have a funded account, but we need to get past the lock. So then we want to be conservative to make sure you get past the lock, and once you're out of what I call pass escape velocity, so once you get past the lock and you're a little bit above the lock, you have a lot more room to be aggressive, so then you can put size on if that's what you're looking to do. Again, this is just, it's not financial advice, it's just speaking to the data, that's kind of how you play the game in the best way, and then you can obviously stack on multiple accounts. So hopefully this was helpful. If you want to learn how to take any strategy that originally starts as an idea that maybe isn't so profitable, but then turn it into something that can be quite a good strategy, quite profitable. Again, this is based on historical data, no promises in the future, but at least you can know statistically what gives you an edge, what's gonna give you an advantage, and how to play the game so that the odds are rigged in your favor. If you want to learn that, then go ahead and you can just reply to this email or whatever you saw this video, and chat with me, I'll show you how to do this. You can have agents that go and find edges for you. So I have a team of agents that will go, and they'll study any kind of strategy and find these edges like this. So again, if you're interested in that, go ahead and reply to this email or whatever you got this, and I'll show you how it works. Talk to you soon.
