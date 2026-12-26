# Auditing Portfolio — Transcript

**Source:** `vsl-audio/auditing-portfolio.m4a`
**Duration:** 441.9s
**Language:** en (prob 1.00)

---

[0.0s - 4.8s] Alright, this is the last video in the Portfolio Optimization module, and it's the most important

[4.8s - 9.1s] one, same way the audit mindset video was the most important one back in strategy basics.

[9.1s - 13.3s] Because we've now built a beautiful, diversified portfolio, the combined back test is printing

[13.3s - 17.4s] a gorgeous number, and that gorgeous number is exactly when you should get nervous.

[17.4s - 21.0s] Remember the rule from the audit video, if a result looks too good to be true, it almost

[21.0s - 22.1s] certainly is.

[22.1s - 25.7s] That rule doesn't go away when you build a portfolio, it gets stronger.

[25.7s - 29.4s] Because a portfolio gives you a whole new set of ways to fool yourself that a single

[29.4s - 31.5s] strategy audit will never catch.

[31.5s - 35.2s] So let me walk you through the portfolio specific bugs, the same way we walk through look ahead

[35.2s - 37.2s] bias and same bar fills earlier.

[37.2s - 41.4s] The first one, and the biggest, is selection bias stacking up across layers.

[41.4s - 44.6s] Let me explain what I mean, because this is subtle, and it's everywhere.

[44.6s - 48.3s] When you build a portfolio the way we've described, you're not making one choice, you're making

[48.3s - 53.1s] a chain of choices, and each link in the chain is a filter that keeps the winners and drops

[53.1s - 54.1s] the losers.

[54.1s - 58.6s] Think about our own process, we started with maybe 50 strategy ideas and kept the best 30.

[58.6s - 62.7s] We ran those through dozens of parameter experiments and kept the cells that passed.

[62.7s - 65.7s] We tested gate variants on each survivor and kept the best variant.

[65.7s - 69.2s] We walked forward tested and demoted the ones that failed.

[69.2s - 73.6s] And then out of the 10 or so that survived all of that, we handpicked the four that combined

[73.6s - 79.3s] best together, count the layers, idea selection, parameter selection, variant selection, walk

[79.3s - 82.4s] forward selection, and final stacking selection.

[82.4s - 86.5s] That headline portfolio number sits at the very top of a seven layer funnel.

[86.5s - 90.5s] And here's the problem, even if every single layer is individually reasonable, the whole

[90.5s - 95.0s] stack of them compresses out an enormous amount of luck driven noise and presents it back to

[95.0s - 96.4s] you as skill.

[96.4s - 101.0s] You ran thousands of configurations, some of them look spectacular purely by chance, and

[101.0s - 104.5s] those lucky ones are exactly the ones that floated to the top of the funnel, because you

[104.5s - 107.5s] were selecting for it looks spectacular at every layer.

[107.5s - 111.0s] So when you see the final number, you have to mentally discount it hard.

[111.0s - 115.7s] Our honest estimate was that as much as half of the headline could be selection bias.

[115.7s - 120.0s] So if the back test says it earned some huge return, you size your expectations for maybe

[120.0s - 124.6s] half of that, and you treat the lower half as the realistic case, not because the strategy

[124.6s - 129.1s] is fake, but because a seven layer selection process inflates apparent edge, no matter how

[129.1s - 130.3s] careful you are.

[130.3s - 135.2s] The second portfolio bug is what I call single event over claiming, and it's the one that

[135.2s - 137.1s] scares me the most about our own work.

[137.1s - 140.6s] Go back to that beautiful Q1 2025 story from the last video.

[140.6s - 142.1s] The workhorse collapsed.

[142.1s - 144.2s] The defensive leg carried the portfolio.

[144.2s - 146.4s] The worst quarter became the best quarter.

[146.4s - 147.4s] Great story.

[147.4s - 149.0s] Here's the uncomfortable question.

[149.0s - 151.8s] How many times did that actually happen in our data?

[151.8s - 155.8s] Once we had exactly one real bear quarter in our test window.

[155.8s - 161.0s] So every single claim about how our portfolio handles a downturn, the failure diversity,

[161.0s - 165.0s] the rotation into defensives, all of it rests on one event, one.

[165.0s - 171.0s] We do not actually know how this portfolio behaves in a 2008 style year long grind or 2020 style

[171.0s - 176.8s] five week crash or a 2022 style slow bleed, because none of those were in our window.

[176.8s - 180.6s] And it's worse than that, because we picked those defensive legs partly because they did

[180.6s - 182.1s] well in that one quarter.

[182.1s - 186.1s] So we may have fitted our portfolio to the one bear market we could see.

[186.1s - 190.6s] That's the portfolio version of overfitting, except instead of overfitting to noise in the

[190.6s - 193.6s] parameters, you're overfitting to a single tail event.

[193.6s - 196.1s] The lesson there is brutal, but simple.

[196.1s - 201.1s] A diversification story built on one crisis is a hypothesis, not a result.

[201.1s - 205.4s] You don't actually know your portfolio survives bad times until you've watched it survive several

[205.4s - 207.1s] different kinds of bad times.

[207.1s - 210.7s] So the most important pre-deployment test we have isn't tuning anything.

[210.7s - 214.5s] It's just running the whole thing over a much longer window with several different bear markets

[214.5s - 219.4s] in it and seeing if the magic holds until you've done that, hold the story loosely.

[219.4s - 223.0s] The third bug is sneaky and almost everyone misses it.

[223.0s - 227.4s] Low correlation between your strategies does not prove low exposure to the market.

[227.4s - 229.7s] Let me say that again because it sounds contradictory.

[229.7s - 233.4s] You can have a portfolio where every pair of strategies has a nice low correlation with

[233.4s - 237.2s] each other, and yet the whole basket is still secretly just a leveraged bet on the stock

[237.2s - 238.2s] market.

[238.2s - 239.2s] How?

[239.2s - 243.5s] Because correlation between your legs and correlation to the market are two different measurements.

[243.5s - 247.6s] Imagine four strategies that each have a slight long tilt to the market.

[247.6s - 251.0s] Individually paired against each other, they can look beautifully uncorrelated because their

[251.0s - 252.8s] day-to-day wiggles are different.

[252.8s - 257.2s] But all four of those small long tilts add up, and when the market really drops, all four

[257.2s - 260.9s] lean the same way at once, and the whole portfolio drops with it.

[260.9s - 265.6s] Your diversified portfolio turns out to have a high beta to the market, meaning it moves

[265.6s - 268.7s] a lot when the market moves, and you never notice because you only ever looked at the

[268.7s - 273.0s] correlations between the legs, not the correlation of the whole thing to the market itself.

[273.0s - 276.8s] The fix is a 30-minute check and you should never skip it.

[276.8s - 280.9s] Take the daily return of your entire combined portfolio and measure it against the daily return

[280.9s - 281.9s] of the market.

[281.9s - 283.3s] That's a portfolio's beta.

[283.3s - 286.2s] If it's low, say under 0.3, great.

[286.2s - 288.8s] You genuinely built something market-neutral-ish.

[288.8s - 293.7s] If it's high, say above 0.6, then I'm sorry, but you didn't build a diversified portfolio.

[293.7s - 297.4s] You built a complicated way to be along the market, and it's going to hurt exactly as much

[297.4s - 299.5s] as the market does in the next crash.

[299.5s - 303.7s] Measure the beta, don't assume it, and then there are the costs, which stack up worse in

[303.7s - 306.3s] a portfolio than in a single strategy.

[306.3s - 308.5s] Every leg pays slippage and spread on every trade.

[308.5s - 312.6s] When you've got 5 strategies all turning over, those frictions add up across all of

[312.6s - 313.6s] the portfolio.

[313.6s - 316.3s] And there's a portfolio-specific version, too.

[316.3s - 320.0s] Sometimes several of your legs want to trade at the exact same moment in a panic when spreads

[320.0s - 321.9s] are widest and fills are worst.

[321.9s - 326.3s] The back test assumes you've got all those fills cleanly and simultaneously.

[326.3s - 328.1s] Real life does not cooperate.

[328.1s - 331.8s] So when you add it all up, selection bias, the single bear quarter problem, hidden market

[331.8s - 336.0s] beta, and stacked up costs, you land on the most honest number in this whole course.

[336.0s - 341.0s] Our best in sample combined portfolio showed a sharp ratio above 2, our realistic expectation

[341.0s - 344.8s] after discounting for all of this, with something more like 1.3 to 1.7.

[344.8s - 348.2s] That's still a very good portfolio, but it's not the headline.

[348.2s - 351.4s] The gap between the two point something back test and the one point something reality is

[351.4s - 353.3s] precisely the stuff in this video.

[353.3s - 354.3s] The headline is real.

[354.3s - 357.8s] It's a real measurement of what happened on one specific slice of history.

[357.8s - 359.8s] It's just not a promise about the future.

[359.8s - 364.2s] So here's the discipline, and it's the same paranoia from the single strategy audit just

[364.2s - 366.0s] aimed at the whole portfolio.

[366.0s - 370.1s] Before you trust the combined back test, you stress test it under higher costs and see how

[370.1s - 371.3s] much survives.

[371.3s - 373.0s] You measure its beta to the market.

[373.0s - 376.1s] You run it across as many different bad markets as you can find.

[376.1s - 380.3s] And before you ever size it up with real money, you paper trade it, then you run a small live

[380.3s - 382.6s] pilot, and only then do you scale.

[382.6s - 386.5s] You're trying to find every reason the portfolio might be lying before the market finds them for

[386.5s - 387.6s] you.

[387.6s - 389.8s] And that brings the whole course full circle.

[389.8s - 393.8s] The mindset that ties it all together is the one from the very first video.

[393.8s - 396.7s] You're not a trader hunting for the one perfect strategy.

[396.7s - 398.0s] You're a fun manager.

[398.0s - 400.0s] Your job isn't to fall in love with a back test.

[400.0s - 405.3s] Your job is to know exactly how it could be wrong, to assemble a handful of honest, uncorrelated,

[405.3s - 409.8s] simple strategies to combine them so they fail in different weather, and then to be ruthlessly

[409.8s - 412.8s] skeptical of the beautiful number that comes out the other end.

[412.8s - 414.3s] There is no perfect strategy.

[414.3s - 415.6s] There never was.

[415.6s - 421.5s] The portfolio is a strategy and building it well, honestly, skeptically, with real diversification

[421.5s - 425.0s] and a clear-eyed view of how it could fail, that's the whole game.

[425.0s - 429.2s] That wraps the portfolio optimization module and really the core of everything I wish someone

[429.2s - 431.0s] had taught me 10 years ago.

[431.0s - 434.5s] From here, it's about putting it into practice, building these strategies, measuring their

[434.5s - 439.1s] correlations, stacking the ones that fit, and doing it fast enough that the numbers game

[439.1s - 440.8s] actually works in your favor.

[440.8s - 441.8s] See you in the next module.


---

## Clean Transcript

Alright, this is the last video in the Portfolio Optimization module, and it's the most important one, same way the audit mindset video was the most important one back in strategy basics. Because we've now built a beautiful, diversified portfolio, the combined back test is printing a gorgeous number, and that gorgeous number is exactly when you should get nervous. Remember the rule from the audit video, if a result looks too good to be true, it almost certainly is. That rule doesn't go away when you build a portfolio, it gets stronger. Because a portfolio gives you a whole new set of ways to fool yourself that a single strategy audit will never catch. So let me walk you through the portfolio specific bugs, the same way we walk through look ahead bias and same bar fills earlier. The first one, and the biggest, is selection bias stacking up across layers. Let me explain what I mean, because this is subtle, and it's everywhere. When you build a portfolio the way we've described, you're not making one choice, you're making a chain of choices, and each link in the chain is a filter that keeps the winners and drops the losers. Think about our own process, we started with maybe 50 strategy ideas and kept the best 30. We ran those through dozens of parameter experiments and kept the cells that passed. We tested gate variants on each survivor and kept the best variant. We walked forward tested and demoted the ones that failed. And then out of the 10 or so that survived all of that, we handpicked the four that combined best together, count the layers, idea selection, parameter selection, variant selection, walk forward selection, and final stacking selection. That headline portfolio number sits at the very top of a seven layer funnel. And here's the problem, even if every single layer is individually reasonable, the whole stack of them compresses out an enormous amount of luck driven noise and presents it back to you as skill. You ran thousands of configurations, some of them look spectacular purely by chance, and those lucky ones are exactly the ones that floated to the top of the funnel, because you were selecting for it looks spectacular at every layer. So when you see the final number, you have to mentally discount it hard. Our honest estimate was that as much as half of the headline could be selection bias. So if the back test says it earned some huge return, you size your expectations for maybe half of that, and you treat the lower half as the realistic case, not because the strategy is fake, but because a seven layer selection process inflates apparent edge, no matter how careful you are. The second portfolio bug is what I call single event over claiming, and it's the one that scares me the most about our own work. Go back to that beautiful Q1 2025 story from the last video. The workhorse collapsed. The defensive leg carried the portfolio. The worst quarter became the best quarter. Great story. Here's the uncomfortable question. How many times did that actually happen in our data? Once we had exactly one real bear quarter in our test window. So every single claim about how our portfolio handles a downturn, the failure diversity, the rotation into defensives, all of it rests on one event, one. We do not actually know how this portfolio behaves in a 2008 style year long grind or 2020 style five week crash or a 2022 style slow bleed, because none of those were in our window. And it's worse than that, because we picked those defensive legs partly because they did well in that one quarter. So we may have fitted our portfolio to the one bear market we could see. That's the portfolio version of overfitting, except instead of overfitting to noise in the parameters, you're overfitting to a single tail event. The lesson there is brutal, but simple. A diversification story built on one crisis is a hypothesis, not a result. You don't actually know your portfolio survives bad times until you've watched it survive several different kinds of bad times. So the most important pre-deployment test we have isn't tuning anything. It's just running the whole thing over a much longer window with several different bear markets in it and seeing if the magic holds until you've done that, hold the story loosely. The third bug is sneaky and almost everyone misses it. Low correlation between your strategies does not prove low exposure to the market. Let me say that again because it sounds contradictory. You can have a portfolio where every pair of strategies has a nice low correlation with each other, and yet the whole basket is still secretly just a leveraged bet on the stock market. How? Because correlation between your legs and correlation to the market are two different measurements. Imagine four strategies that each have a slight long tilt to the market. Individually paired against each other, they can look beautifully uncorrelated because their day-to-day wiggles are different. But all four of those small long tilts add up, and when the market really drops, all four lean the same way at once, and the whole portfolio drops with it. Your diversified portfolio turns out to have a high beta to the market, meaning it moves a lot when the market moves, and you never notice because you only ever looked at the correlations between the legs, not the correlation of the whole thing to the market itself. The fix is a 30-minute check and you should never skip it. Take the daily return of your entire combined portfolio and measure it against the daily return of the market. That's a portfolio's beta. If it's low, say under 0.3, great. You genuinely built something market-neutral-ish. If it's high, say above 0.6, then I'm sorry, but you didn't build a diversified portfolio. You built a complicated way to be along the market, and it's going to hurt exactly as much as the market does in the next crash. Measure the beta, don't assume it, and then there are the costs, which stack up worse in a portfolio than in a single strategy. Every leg pays slippage and spread on every trade. When you've got 5 strategies all turning over, those frictions add up across all of the portfolio. And there's a portfolio-specific version, too. Sometimes several of your legs want to trade at the exact same moment in a panic when spreads are widest and fills are worst. The back test assumes you've got all those fills cleanly and simultaneously. Real life does not cooperate. So when you add it all up, selection bias, the single bear quarter problem, hidden market beta, and stacked up costs, you land on the most honest number in this whole course. Our best in sample combined portfolio showed a sharp ratio above 2, our realistic expectation after discounting for all of this, with something more like 1.3 to 1.7. That's still a very good portfolio, but it's not the headline. The gap between the two point something back test and the one point something reality is precisely the stuff in this video. The headline is real. It's a real measurement of what happened on one specific slice of history. It's just not a promise about the future. So here's the discipline, and it's the same paranoia from the single strategy audit just aimed at the whole portfolio. Before you trust the combined back test, you stress test it under higher costs and see how much survives. You measure its beta to the market. You run it across as many different bad markets as you can find. And before you ever size it up with real money, you paper trade it, then you run a small live pilot, and only then do you scale. You're trying to find every reason the portfolio might be lying before the market finds them for you. And that brings the whole course full circle. The mindset that ties it all together is the one from the very first video. You're not a trader hunting for the one perfect strategy. You're a fun manager. Your job isn't to fall in love with a back test. Your job is to know exactly how it could be wrong, to assemble a handful of honest, uncorrelated, simple strategies to combine them so they fail in different weather, and then to be ruthlessly skeptical of the beautiful number that comes out the other end. There is no perfect strategy. There never was. The portfolio is a strategy and building it well, honestly, skeptically, with real diversification and a clear-eyed view of how it could fail, that's the whole game. That wraps the portfolio optimization module and really the core of everything I wish someone had taught me 10 years ago. From here, it's about putting it into practice, building these strategies, measuring their correlations, stacking the ones that fit, and doing it fast enough that the numbers game actually works in your favor. See you in the next module.
