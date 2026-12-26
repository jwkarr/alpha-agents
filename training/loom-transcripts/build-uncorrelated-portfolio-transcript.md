# Build Uncorrelated Portfolio — Transcript

**Source:** `loom-videos/build-uncorrelated-portfolio.mp4`
**Duration:** 448.9s (7.5 min)
**Language:** en (prob 1.00)

---

[0.6s - 4.6s] We're gonna pick up where we left off and now we're gonna test lots of different ideas

[4.8s - 9.6s] So this is where you can start getting creative. I'm just gonna go ahead and tell it. Hey, let's make 50 different tests

[9.9s - 14.1s] Use different indicators different strategies make them as diverse as possible

[14.6s - 19.0s] Different universes or assets and try to come up with many different uncorrelated ideas

[19.2s - 24.0s] So let's go ahead and do that and see what happens. Okay, now as this is running. I'm just gonna walk through

[24.7s - 27.6s] What this skill is and what's actually happening here. So

[28.4s - 35.6s] Basically, what you have here in the AI trading floor is a series of prompts and a series of scripts

[35.8s - 42.7s] Okay, and this has all been curated over lots and lots of testing to get it to this point first and foremost

[42.7s - 49.0s] We have an orchestrator. All right, so the orchestrators job essentially is to

[49.7s - 51.7s] Put all of the pieces together for us

[52.2s - 57.0s] It manages the team for us. Okay, then we have a data engineer

[57.6s - 65.0s] Data engineers job is to pull data and to make sure it's pulling things properly and setting up the proper

[65.6s - 72.3s] Columns and just organizing all of the information. We have a chart builder agent, which is pretty self-explanatory

[72.3s - 78.1s] But it makes sure the charts come out looking great. We have an auditor agent which makes sure that any test that we run is

[79.6s - 86.6s] Verified and that it's looking for any common mistakes and things like look ahead bias and removing all of those errors

[86.7s - 94.3s] We have an optimizer agent whose job is to make sure any additional scripts that get added are lightning fast and

[94.6s - 100.4s] It's always looking for ways to optimize the performance as far as the actual code itself

[100.4s - 103.4s] Okay, this isn't like performance of the strategies is more foot

[103.4s - 107.7s] So specifically for making sure the code runs quickly so that you can test a lot of ideas quickly

[107.9s - 112.4s] And then we have a strategy analyst the strategy analyst is the one that comes up with ideas

[112.4s - 119.5s] You can give it a set of ideas or you can even what I like to do sometimes is give it a YouTube transcript or something like that

[119.5s - 121.4s] And they can help you come up with ideas

[121.4s - 124.8s] So I'll show you that a little bit and then we have the chart render just this is a another

[125.6s - 131.6s] Documents describing how the chart should be rendered and things like that other things conventions. This is just a scribe

[132.8s - 137.1s] Okay, so the results are in let's see what it said. So first off

[137.9s - 142.0s] It says let's go ahead and try to come up with these uncorrelated strategies

[142.4s - 147.1s] Looks good, and it's gonna do in sample and out of sample splits. All right, so

[147.5s - 150.0s] If you don't know what any of this means by the way, there is

[150.4s - 154.5s] Many sections underneath this module that talks about a lot of the theory

[154.6s - 158.9s] So definitely worth you going through and studying those theory sections

[159.4s - 164.4s] This is more like the practical application, right? Again, I talk about in sample out of sample and things like that

[164.4s - 169.2s] So definitely check that out. Okay, so the first step you can see it's fetching all of the data

[169.2s - 172.3s] So it found the tickers. It got 10 years worth of history and

[173.0s - 179.5s] It's going through and pulling all the data. Okay. All right now. It's just running through and setting up its back tests

[180.8s - 183.7s] Okay, and it came up with 144 ideas and

[185.4s - 187.3s] It's running all the tests

[187.3s - 195.2s] then it's testing to see if they're correlated or not and I'm gonna show you this in a second and we can see the winners here and

[197.0s - 200.4s] Okay, cool. So let me just show you what this looks like

[200.5s - 207.9s] So just refresh this, you know see now we have all of these different tests that ran so we have QQQ

[207.9s - 209.5s] We can see all these tests

[209.5s - 213.3s] Breakout strategies bull under banned strategy mean reversion our cyber version

[214.6s - 219.8s] crossovers you can see on the different asset classes and test at all of these

[221.6s - 224.7s] Gold bonds commodities

[226.3s - 229.9s] Bitcoin etc, so it tested all these and then what it does is

[230.4s - 235.8s] It starts to combine them and tries to find the best combination and again?

[235.8s - 242.8s] It definitely check out the theory on this in the sections below you'll see where we talk about having uncorrelated strategies

[242.8s - 244.5s] And that's really the key to this entire game

[244.5s - 248.7s] So this might not make as much sense until you watch that but you can see here

[248.7s - 252.0s] This is the correlation matrix where what we want to see is a low correlation

[252.5s - 257.3s] So we can see here at 0.02 0.05 0 0.09

[257.7s - 261.6s] These are all very low correlation, so that's really good

[261.6s - 264.9s] That's what we're looking for right and as you can see this equity curve

[265.7s - 270.8s] Looks really solid what I really think is interesting is that it had the discipline and not trade in this section

[271.1s - 275.8s] So it has filters on this. That's probably just trading on certain regimes

[277.0s - 282.4s] Okay, so this is our in sample return and then we have it out of sample return

[282.4s - 286.0s] So this is what we test so and again, this is all explaining the theory

[286.0s - 291.9s] But basically what that means is that we determine the combination that we want in sample and then we test it out of sample

[291.9s - 295.4s] So this is none of this out of sample result wasn't trained

[295.6s - 298.2s] It wasn't used to determine the best configuration

[298.9s - 303.6s] So here we can see the actual out of sample result was quite good as well

[303.6s - 310.2s] So that's a really good sign so we have a sharp ratio of 1.89 in sample and then out of sample 1.72. So that's great

[310.4s - 313.0s] So this is over obviously it started

[313.7s - 315.7s] 2016 so this is a 10-year period and

[316.2s - 321.3s] Yeah, obviously looks pretty good. The most important number here in my opinion is this max drawdown

[321.7s - 326.1s] Okay, this is a pretty low drawdown with respect to the compound in the annual growth rate

[326.2s - 329.7s] Kalmore of 2.38. So let's explain a little bit more about what it did

[329.7s - 332.3s] You can see here the different asset classes that it looked for

[333.5s - 335.5s] Let's see what it's saying here

[335.9s - 342.0s] Okay, so here it's trying to warn us that we shouldn't be we want to make sure that we're not using all trend-following

[342.2s - 348.0s] Right, so it's saying hey, but there are several good results that we got so if we look at

[348.9s - 351.9s] In here and maybe we look at some of the trend-following results

[352.5s - 356.9s] Obviously if we were to trend-follow Bitcoin, you know, it's gonna do really well and

[357.7s - 363.6s] In here there's a lot of trend-following but the point is we want to make sure that we don't just pick all the best

[363.7s - 369.0s] Trend-following ones and say hey, this is gonna be great because those are essentially one bet

[369.7s - 374.3s] They're all correlated. So the main things we're looking for what are the uncorrelated pairs, right?

[374.3s - 378.8s] So that's what it's doing here. It's trying to find the best uncorrelated pairs and

[379.6s - 385.4s] Then it says okay did combining these uncorrelated assets help us and we can see that the biggest drawdown in the

[385.5s - 388.3s] The single biggest drawdown was 52% alone

[388.3s - 391.9s] But when we combine them the drawdown drops all the way down to just 12%

[392.5s - 397.1s] So that makes a huge difference in our equity curve and it keeps the stronger turns

[397.1s - 399.5s] And that's the whole idea of combining uncorrelated stream

[399.5s - 405.6s] So I talk a lot about this in the theory section underneath this and why it's so important to combine different strategies

[406.0s - 409.3s] But what we're looking for is uncorrelated ideas

[409.5s - 413.9s] So that now it gives us the things that we can do next and we want to keep making this more and more robust

[414.0s - 415.6s] But that was the first pass

[415.6s - 421.1s] I hope this is starting to click a little bit for you and you can see how powerful this is you can see that and so that took us

[421.2s - 426.7s] Five minutes and it's got already come up with a strategy that would have taken me in the past months to figure this out

[426.7s - 432.3s] months to run all these different tests and combine all these things now you can do this in minutes you can find a new strategy and

[432.9s - 437.0s] You can really your creativity is the limit here. You can just keep testing different ideas

[437.1s - 441.7s] So let's go ahead on to the next video and we'll talk about how we can take a strategy

[441.9s - 447.3s] Let's say that we learn on YouTube. We're in a course and try to convert it so that our AI trading team can test it


---

## Clean Transcript

We're gonna pick up where we left off and now we're gonna test lots of different ideas So this is where you can start getting creative. I'm just gonna go ahead and tell it. Hey, let's make 50 different tests Use different indicators different strategies make them as diverse as possible Different universes or assets and try to come up with many different uncorrelated ideas So let's go ahead and do that and see what happens. Okay, now as this is running. I'm just gonna walk through What this skill is and what's actually happening here. So Basically, what you have here in the AI trading floor is a series of prompts and a series of scripts Okay, and this has all been curated over lots and lots of testing to get it to this point first and foremost We have an orchestrator. All right, so the orchestrators job essentially is to Put all of the pieces together for us It manages the team for us. Okay, then we have a data engineer Data engineers job is to pull data and to make sure it's pulling things properly and setting up the proper Columns and just organizing all of the information. We have a chart builder agent, which is pretty self-explanatory But it makes sure the charts come out looking great. We have an auditor agent which makes sure that any test that we run is Verified and that it's looking for any common mistakes and things like look ahead bias and removing all of those errors We have an optimizer agent whose job is to make sure any additional scripts that get added are lightning fast and It's always looking for ways to optimize the performance as far as the actual code itself Okay, this isn't like performance of the strategies is more foot So specifically for making sure the code runs quickly so that you can test a lot of ideas quickly And then we have a strategy analyst the strategy analyst is the one that comes up with ideas You can give it a set of ideas or you can even what I like to do sometimes is give it a YouTube transcript or something like that And they can help you come up with ideas So I'll show you that a little bit and then we have the chart render just this is a another Documents describing how the chart should be rendered and things like that other things conventions. This is just a scribe Okay, so the results are in let's see what it said. So first off It says let's go ahead and try to come up with these uncorrelated strategies Looks good, and it's gonna do in sample and out of sample splits. All right, so If you don't know what any of this means by the way, there is Many sections underneath this module that talks about a lot of the theory So definitely worth you going through and studying those theory sections This is more like the practical application, right? Again, I talk about in sample out of sample and things like that So definitely check that out. Okay, so the first step you can see it's fetching all of the data So it found the tickers. It got 10 years worth of history and It's going through and pulling all the data. Okay. All right now. It's just running through and setting up its back tests Okay, and it came up with 144 ideas and It's running all the tests then it's testing to see if they're correlated or not and I'm gonna show you this in a second and we can see the winners here and Okay, cool. So let me just show you what this looks like So just refresh this, you know see now we have all of these different tests that ran so we have QQQ We can see all these tests Breakout strategies bull under banned strategy mean reversion our cyber version crossovers you can see on the different asset classes and test at all of these Gold bonds commodities Bitcoin etc, so it tested all these and then what it does is It starts to combine them and tries to find the best combination and again? It definitely check out the theory on this in the sections below you'll see where we talk about having uncorrelated strategies And that's really the key to this entire game So this might not make as much sense until you watch that but you can see here This is the correlation matrix where what we want to see is a low correlation So we can see here at 0.02 0.05 0 0.09 These are all very low correlation, so that's really good That's what we're looking for right and as you can see this equity curve Looks really solid what I really think is interesting is that it had the discipline and not trade in this section So it has filters on this. That's probably just trading on certain regimes Okay, so this is our in sample return and then we have it out of sample return So this is what we test so and again, this is all explaining the theory But basically what that means is that we determine the combination that we want in sample and then we test it out of sample So this is none of this out of sample result wasn't trained It wasn't used to determine the best configuration So here we can see the actual out of sample result was quite good as well So that's a really good sign so we have a sharp ratio of 1.89 in sample and then out of sample 1.72. So that's great So this is over obviously it started 2016 so this is a 10-year period and Yeah, obviously looks pretty good. The most important number here in my opinion is this max drawdown Okay, this is a pretty low drawdown with respect to the compound in the annual growth rate Kalmore of 2.38. So let's explain a little bit more about what it did You can see here the different asset classes that it looked for Let's see what it's saying here Okay, so here it's trying to warn us that we shouldn't be we want to make sure that we're not using all trend-following Right, so it's saying hey, but there are several good results that we got so if we look at In here and maybe we look at some of the trend-following results Obviously if we were to trend-follow Bitcoin, you know, it's gonna do really well and In here there's a lot of trend-following but the point is we want to make sure that we don't just pick all the best Trend-following ones and say hey, this is gonna be great because those are essentially one bet They're all correlated. So the main things we're looking for what are the uncorrelated pairs, right? So that's what it's doing here. It's trying to find the best uncorrelated pairs and Then it says okay did combining these uncorrelated assets help us and we can see that the biggest drawdown in the The single biggest drawdown was 52% alone But when we combine them the drawdown drops all the way down to just 12% So that makes a huge difference in our equity curve and it keeps the stronger turns And that's the whole idea of combining uncorrelated stream So I talk a lot about this in the theory section underneath this and why it's so important to combine different strategies But what we're looking for is uncorrelated ideas So that now it gives us the things that we can do next and we want to keep making this more and more robust But that was the first pass I hope this is starting to click a little bit for you and you can see how powerful this is you can see that and so that took us Five minutes and it's got already come up with a strategy that would have taken me in the past months to figure this out months to run all these different tests and combine all these things now you can do this in minutes you can find a new strategy and You can really your creativity is the limit here. You can just keep testing different ideas So let's go ahead on to the next video and we'll talk about how we can take a strategy Let's say that we learn on YouTube. We're in a course and try to convert it so that our AI trading team can test it
