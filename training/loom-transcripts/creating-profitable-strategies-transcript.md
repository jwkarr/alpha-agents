# Creating Profitable Strategies — Transcript

**Source:** `loom-videos/creating-profitable-strategies.mp4`
**Duration:** 596.5s (9.9 min)
**Language:** en (prob 1.00)

---

[0.8s - 7.9s] Okay, so in this video I'm gonna walk through how to create profitable trading strategies. I'm gonna walk a little bit through how I

[8.7s - 13.4s] Found myself here and everything that I've tested and I'm sure you've tested a lot as well

[13.6s - 18.8s] But over the past 10 years I've been trying to prove that trading strategies actually work

[18.8s - 24.3s] And in fact I spent most my time proving that they don't work because a lot of the things that I've tried

[24.9s - 28.5s] Unfortunately never really panned out. Okay. I did a thesis on

[29.0s - 37.5s] Algorithmic trading about 10 or 12 years ago and I spent the past 10 years coding up different things different types of systems

[37.5s - 42.1s] I've taken a lot of guru courses and tried to convert their strategies

[42.7s - 45.4s] Into trading systems and it never really worked out

[45.4s - 50.2s] So I'm gonna walk through that journey a little bit and show you what I did find that actually did work

[50.2s - 54.1s] Okay, so let's get started and hopefully by the end of this video

[54.1s - 59.4s] You understand really how to create profitable trading strategies and how you can do it and how it's a lot easier

[59.6s - 64.0s] Then you would really think okay, so over the past 10 years like I said I learned from a lot of gurus

[64.0s - 67.1s] I'd watch podcasts books YouTube channels you name it

[67.1s - 72.1s] I would try to code up a solution whether I've done grid bodge momentum systems mean reversions

[72.1s - 76.5s] I've literally spent thousands of hours coding and backtesting and tuning and

[77.4s - 79.9s] Unfortunately after all of that I

[80.3s - 84.4s] Would always prove that just didn't work and I went through this heartbreak it

[84.4s - 90.6s] Or after heartbreak if you will where I would try to trade some creative trading strategy and inevitably

[90.6s - 96.5s] I've always somehow had some kind of look-ahead bias somehow my code was cheating in just one little way

[96.5s - 98.7s] And I thought it was gonna be so profitable

[98.7s - 104.2s] But it turned out that I had that that bias in there and when I removed it of course a strategy didn't work

[104.4s - 109.8s] So I did this yo-yo pattern of trying something and failing and trying and failing and I would go through this cycle

[109.9s - 115.2s] Where I would hope I would build and then I would have this false peak where I said wow this thing is gonna be amazing

[115.2s - 119.8s] This is it I found that one strategy that one thing that's finally gonna be the breakthrough

[120.2s - 127.3s] Just to realize after code audit there was cheating somewhere and I had that crushing defeat and then I would reset

[127.5s - 129.8s] After a couple weeks or months I would try again

[129.8s - 134.3s] And but I never really found anything that worked and that that was kind of my pattern for a very long time

[134.6s - 138.4s] And then eventually I gave up on the process I put algo projects down

[138.4s - 144.5s] I stopped trying to find the next setup and then I started thinking about maybe trading doesn't work

[144.5s - 149.7s] But what about investing does investing really work and then I learned about Ray Dalio, okay?

[149.7s - 154.7s] And Ray Dalio he had he taught me this one idea that kind of changed everything for me

[154.9s - 160.0s] He says that diversification isn't risk management. It's the whole game, okay?

[160.0s - 166.7s] He spent 40 years running Bridgewater and he has this all-weather fun that works in any environment and he was

[167.2s - 174.5s] Pretty much known as one of the best hedge fund managers in the world. So here's his holy grail of investing chart

[174.5s - 180.0s] I'll just quickly go through it basically what it's showing is that on the left side here

[180.0s - 185.1s] This is the standard deviation of the annual portfolio and the more

[185.5s - 190.9s] The higher the standard deviation of that those returns the bumpier the ride is gonna be

[191.0s - 196.6s] So the more pain you're gonna have to endure the more the drawdown is gonna be and what we're looking for is a

[197.0s - 200.8s] Equity curve that has very little drawdown and goes up into the right, right?

[200.8s - 206.6s] That's what we want now if we have just a few assets that are highly correlated

[207.0s - 211.0s] We're gonna have a very bumpy ride. Okay, we're gonna have higher drawdowns

[211.0s - 215.9s] but if we have a large number of assets and really you can see the inflection points around seven and

[216.1s - 218.1s] And

[218.1s - 220.1s] If we have very little correlation

[221.0s - 226.6s] Then our standard deviation in other words how bumpy that ride is gets reduced significantly

[227.2s - 234.7s] So here you can see his chart for return to risk ratios and you can see as we reduce the correlation between the number of assets that we have

[235.3s - 237.3s] We have a much better

[237.3s - 241.2s] Return to risk ratio and the odds of losing money go down significantly

[241.4s - 244.2s] So this was his holy grail thesis for investing

[244.9s - 247.8s] And I thought hey, what if this works for trading too?

[248.3s - 253.2s] Dalio was stacking uncorlian assets, but his logic doesn't care what you stack

[253.8s - 256.8s] It just needs streams of returns that don't move together

[256.8s - 259.4s] So trading strategies are streams of returns, right?

[259.4s - 265.4s] So I started thinking what if we can apply the same system that read Dalio has perfected with investing

[265.4s - 268.8s] But apply it to trading or instead of thinking about different types of assets

[268.8s - 271.0s] We're thinking about different types of trading strategies

[271.5s - 273.6s] And then it really comes down to I realized that

[274.2s - 278.0s] This whole quest I was on to find the perfect trading strategy

[278.1s - 281.4s] That was the wrong way of thinking about it all along. It really doesn't matter

[281.4s - 286.3s] There is no perfect trading strategy, but that doesn't matter. So here's a quick example

[286.6s - 289.6s] Let's say we take a trend following strategy that does around 14

[290.6s - 293.8s] A compound annual growth rate not bad with a max draw on a 28

[295.2s - 299.9s] Not a bad strategy. Okay, but what happens when we take another strategy

[299.9s - 305.8s] Let's say we have a mean reversion that does 11 percent compound annual growth rate and a max draw down 24

[306.4s - 309.6s] Okay, they look the same if you were to look at them separately you'd say man

[309.6s - 311.4s] I definitely found maybe something here

[311.4s - 315.8s] But not really if you compare it to I and hold it could be close and there was really not too much here

[316.1s - 319.2s] But what happens is you can see it with that when this one goes down

[319.9s - 325.3s] This green line which is the mean reversion goes up and you can see how they're opposites

[325.9s - 329.3s] That allows us to get a comp a combined

[330.2s - 332.2s] Portfolio that looks more like this

[332.6s - 337.5s] So now you'll see that our CAGR compound annual growth rate is about the average

[337.9s - 343.9s] But look what happened to the max draw down and that is the key. Okay, the max draw down goes down significantly

[344.3s - 351.0s] So this is the same idea the same principles. How do we stack strategies right that have a positive expected value?

[351.6s - 353.8s] but also

[353.8s - 359.8s] Are not correlated right or even better. They have they help each other when one's doing poorly

[359.8s - 362.5s] The other one's doing well and vice versa, right?

[362.7s - 364.4s] So that is the secret

[364.4s - 369.2s] It's not about finding the perfect strategy in fact most strategies that work are super simple

[369.8s - 374.5s] And this is the big key. This is the big takeaway that I want you to walk away from with from this video is that

[375.3s - 377.4s] In order to create a profitable trading strategy

[377.4s - 381.3s] It's not about having one strategy and it's not about having a complicated or

[381.7s - 383.4s] Difficult to implement some big secret

[383.6s - 390.2s] It's really about just having a few simple strategies that work long-term and combining them in the right way

[390.9s - 394.2s] All right, so now we'll just continue the example is add a third strategy here

[395.2s - 400.7s] And you can see that our max draw down continues to decrease and that's the whole idea. All right, so

[401.4s - 405.0s] This is what I realized was kind of like the big breakthrough, but there was just one big problem still

[405.6s - 410.0s] It took me forever to code up a single strategy by hand

[410.2s - 414.5s] It could take me weeks it could take me months and not to mention the fact that I would oftentimes

[415.0s - 418.8s] Find out that I was cheating some way or another with look-up head bias

[419.8s - 423.3s] And it was just a very frustrating game trying to create those strategies by hand all the time

[423.9s - 428.3s] Okay, that's what I learned about clawed code and AI clawed code

[428.5s - 432.6s] You could also use other AI agents right coding agents basically doesn't matter

[432.6s - 435.9s] Which one but the point is now that we have these AI coding agents

[436.6s - 441.7s] It doesn't take us so long doesn't take us months per strategy anymore. We don't have to hand code then

[441.7s - 447.0s] We don't have to do the research. We don't have to debug them. We don't have to try to validate every single line by ourselves

[447.8s - 451.1s] Now what used to take months we can literally do in minutes

[451.4s - 454.2s] We can create strategies test them in minutes

[454.9s - 459.0s] And we can have the agents be set up in a way where we automatically know

[459.5s - 461.0s] They're going to audit everything

[461.0s - 463.0s] They're going to make sure there's no look-ahead bias

[463.0s - 466.1s] All of those problems are already stripped out from the beginning

[466.5s - 467.4s] So

[467.4s - 470.6s] We can immediately trust our strategies and we can build them in minutes

[470.8s - 474.5s] But now we can do a thousand strategies if we wanted to in a week or even a day

[474.9s - 477.8s] Okay, so we've literally gone for months to minutes

[478.0s - 481.7s] And that's a big breakthrough here because most strategies aren't going to work

[481.9s - 488.6s] But it doesn't matter because we just need to find a few of them that are uncorrelated and that can become our system

[488.7s - 491.7s] Okay, so it's about volume. It's about testing a lot

[492.4s - 494.9s] So how do you actually do it now? There's a couple steps

[495.0s - 496.6s] I'm going to show you we're going to break this down

[496.6s - 499.0s] The first step is we want to find a proven strategy, okay?

[499.0s - 503.1s] So we want to go and we want to look at interviews. We want to look at podcasts

[503.1s - 506.7s] We want to look at courses, whatever it may be get your inspiration

[507.6s - 510.1s] And then we're going to go and we're going to bring it to cloud code

[510.1s - 512.9s] We're going to bring it to our AI agent coding assistant

[513.3s - 516.1s] And we're going to have it break down the system break down that strategy

[516.3s - 518.9s] So we're going to give it the data feeds and anything else that it needs

[519.2s - 523.8s] So that it can start running this code and basically checking if this strategy is going to work

[524.0s - 528.4s] If it has worked backtest it successfully over the past couple years or even the decade

[528.6s - 533.3s] It's going to check we're going to do things like out of sample tests to make sure that it's statistically valid

[533.7s - 536.2s] And then what we're going to do is we're going to check the correlation

[536.6s - 539.2s] Between the strategies right just like we just talked about

[539.4s - 542.2s] We want to make sure these strategies are uncorrelated

[542.3s - 546.4s] And then we stack the uncorrelated ones and that becomes our portfolio

[547.0s - 547.9s] So

[547.9s - 554.2s] I'd like to say that I'm not a trader. I'm a fund manager. I find strategies. I put them together

[554.6s - 556.6s] I create a system

[556.6s - 559.4s] And the portfolio of strategies is my strategy

[559.9s - 561.9s] So diversifying is the holy grail

[561.9s - 565.9s] But only if the game is playable when each strategy takes months to code by hand

[565.9s - 567.8s] You never get to stack enough of them that matters

[567.8s - 571.3s] That's the whole reason this idea stayed theoretical for me for a decade

[571.3s - 573.4s] But now with alpha agents

[573.4s - 577.1s] Which is a platform that we built to be able to allow us to test all these things

[577.5s - 582.6s] And with our AI trading floor, we can now spit them new strategies and hours instead of months

[582.7s - 587.8s] Okay, so that's what I want to dive into that's what we're going to take some time to really teach you how to do this

[588.1s - 590.7s] Of course, we have our platform where you can just do it right now

[591.1s - 593.8s] So i'm going to show you how to do that and i'm excited to dive in more

[594.2s - 596.6s] So jump over to the next video and let's get started


---

## Clean Transcript

Okay, so in this video I'm gonna walk through how to create profitable trading strategies. I'm gonna walk a little bit through how I Found myself here and everything that I've tested and I'm sure you've tested a lot as well But over the past 10 years I've been trying to prove that trading strategies actually work And in fact I spent most my time proving that they don't work because a lot of the things that I've tried Unfortunately never really panned out. Okay. I did a thesis on Algorithmic trading about 10 or 12 years ago and I spent the past 10 years coding up different things different types of systems I've taken a lot of guru courses and tried to convert their strategies Into trading systems and it never really worked out So I'm gonna walk through that journey a little bit and show you what I did find that actually did work Okay, so let's get started and hopefully by the end of this video You understand really how to create profitable trading strategies and how you can do it and how it's a lot easier Then you would really think okay, so over the past 10 years like I said I learned from a lot of gurus I'd watch podcasts books YouTube channels you name it I would try to code up a solution whether I've done grid bodge momentum systems mean reversions I've literally spent thousands of hours coding and backtesting and tuning and Unfortunately after all of that I Would always prove that just didn't work and I went through this heartbreak it Or after heartbreak if you will where I would try to trade some creative trading strategy and inevitably I've always somehow had some kind of look-ahead bias somehow my code was cheating in just one little way And I thought it was gonna be so profitable But it turned out that I had that that bias in there and when I removed it of course a strategy didn't work So I did this yo-yo pattern of trying something and failing and trying and failing and I would go through this cycle Where I would hope I would build and then I would have this false peak where I said wow this thing is gonna be amazing This is it I found that one strategy that one thing that's finally gonna be the breakthrough Just to realize after code audit there was cheating somewhere and I had that crushing defeat and then I would reset After a couple weeks or months I would try again And but I never really found anything that worked and that that was kind of my pattern for a very long time And then eventually I gave up on the process I put algo projects down I stopped trying to find the next setup and then I started thinking about maybe trading doesn't work But what about investing does investing really work and then I learned about Ray Dalio, okay? And Ray Dalio he had he taught me this one idea that kind of changed everything for me He says that diversification isn't risk management. It's the whole game, okay? He spent 40 years running Bridgewater and he has this all-weather fun that works in any environment and he was Pretty much known as one of the best hedge fund managers in the world. So here's his holy grail of investing chart I'll just quickly go through it basically what it's showing is that on the left side here This is the standard deviation of the annual portfolio and the more The higher the standard deviation of that those returns the bumpier the ride is gonna be So the more pain you're gonna have to endure the more the drawdown is gonna be and what we're looking for is a Equity curve that has very little drawdown and goes up into the right, right? That's what we want now if we have just a few assets that are highly correlated We're gonna have a very bumpy ride. Okay, we're gonna have higher drawdowns but if we have a large number of assets and really you can see the inflection points around seven and And If we have very little correlation Then our standard deviation in other words how bumpy that ride is gets reduced significantly So here you can see his chart for return to risk ratios and you can see as we reduce the correlation between the number of assets that we have We have a much better Return to risk ratio and the odds of losing money go down significantly So this was his holy grail thesis for investing And I thought hey, what if this works for trading too? Dalio was stacking uncorlian assets, but his logic doesn't care what you stack It just needs streams of returns that don't move together So trading strategies are streams of returns, right? So I started thinking what if we can apply the same system that read Dalio has perfected with investing But apply it to trading or instead of thinking about different types of assets We're thinking about different types of trading strategies And then it really comes down to I realized that This whole quest I was on to find the perfect trading strategy That was the wrong way of thinking about it all along. It really doesn't matter There is no perfect trading strategy, but that doesn't matter. So here's a quick example Let's say we take a trend following strategy that does around 14 A compound annual growth rate not bad with a max draw on a 28 Not a bad strategy. Okay, but what happens when we take another strategy Let's say we have a mean reversion that does 11 percent compound annual growth rate and a max draw down 24 Okay, they look the same if you were to look at them separately you'd say man I definitely found maybe something here But not really if you compare it to I and hold it could be close and there was really not too much here But what happens is you can see it with that when this one goes down This green line which is the mean reversion goes up and you can see how they're opposites That allows us to get a comp a combined Portfolio that looks more like this So now you'll see that our CAGR compound annual growth rate is about the average But look what happened to the max draw down and that is the key. Okay, the max draw down goes down significantly So this is the same idea the same principles. How do we stack strategies right that have a positive expected value? but also Are not correlated right or even better. They have they help each other when one's doing poorly The other one's doing well and vice versa, right? So that is the secret It's not about finding the perfect strategy in fact most strategies that work are super simple And this is the big key. This is the big takeaway that I want you to walk away from with from this video is that In order to create a profitable trading strategy It's not about having one strategy and it's not about having a complicated or Difficult to implement some big secret It's really about just having a few simple strategies that work long-term and combining them in the right way All right, so now we'll just continue the example is add a third strategy here And you can see that our max draw down continues to decrease and that's the whole idea. All right, so This is what I realized was kind of like the big breakthrough, but there was just one big problem still It took me forever to code up a single strategy by hand It could take me weeks it could take me months and not to mention the fact that I would oftentimes Find out that I was cheating some way or another with look-up head bias And it was just a very frustrating game trying to create those strategies by hand all the time Okay, that's what I learned about clawed code and AI clawed code You could also use other AI agents right coding agents basically doesn't matter Which one but the point is now that we have these AI coding agents It doesn't take us so long doesn't take us months per strategy anymore. We don't have to hand code then We don't have to do the research. We don't have to debug them. We don't have to try to validate every single line by ourselves Now what used to take months we can literally do in minutes We can create strategies test them in minutes And we can have the agents be set up in a way where we automatically know They're going to audit everything They're going to make sure there's no look-ahead bias All of those problems are already stripped out from the beginning So We can immediately trust our strategies and we can build them in minutes But now we can do a thousand strategies if we wanted to in a week or even a day Okay, so we've literally gone for months to minutes And that's a big breakthrough here because most strategies aren't going to work But it doesn't matter because we just need to find a few of them that are uncorrelated and that can become our system Okay, so it's about volume. It's about testing a lot So how do you actually do it now? There's a couple steps I'm going to show you we're going to break this down The first step is we want to find a proven strategy, okay? So we want to go and we want to look at interviews. We want to look at podcasts We want to look at courses, whatever it may be get your inspiration And then we're going to go and we're going to bring it to cloud code We're going to bring it to our AI agent coding assistant And we're going to have it break down the system break down that strategy So we're going to give it the data feeds and anything else that it needs So that it can start running this code and basically checking if this strategy is going to work If it has worked backtest it successfully over the past couple years or even the decade It's going to check we're going to do things like out of sample tests to make sure that it's statistically valid And then what we're going to do is we're going to check the correlation Between the strategies right just like we just talked about We want to make sure these strategies are uncorrelated And then we stack the uncorrelated ones and that becomes our portfolio So I'd like to say that I'm not a trader. I'm a fund manager. I find strategies. I put them together I create a system And the portfolio of strategies is my strategy So diversifying is the holy grail But only if the game is playable when each strategy takes months to code by hand You never get to stack enough of them that matters That's the whole reason this idea stayed theoretical for me for a decade But now with alpha agents Which is a platform that we built to be able to allow us to test all these things And with our AI trading floor, we can now spit them new strategies and hours instead of months Okay, so that's what I want to dive into that's what we're going to take some time to really teach you how to do this Of course, we have our platform where you can just do it right now So i'm going to show you how to do that and i'm excited to dive in more So jump over to the next video and let's get started
