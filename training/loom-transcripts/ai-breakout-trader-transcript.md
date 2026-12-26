# Ai Breakout Trader — Transcript

**Source:** `loom-videos/ai-breakout-trader.mp4`
**Duration:** 1283.1s (21.4 min)
**Language:** en (prob 1.00)

---

[0.0s - 4.6s] Here we can see, we entered here, exited here, 3.56R, great.

[5.6s - 9.4s] Here's a great trade, entered here, exited here, 1.82.

[10.6s - 11.6s] Great trade here, entered here.

[11.6s - 14.3s] You can see how close it got to getting stopped.

[14.3s - 18.2s] Rode all the way, 5.6R, another great trade here, 4R.

[18.2s - 22.3s] The total R was 25.28 at a 60% win rate.

[22.3s - 25.6s] The average R per trade was 0.53.

[25.6s - 28.4s] And this is one of the most impressive parts about all this.

[28.4s - 29.7s] In this video, I'm gonna be showing

[29.7s - 32.0s] how to build a co-pilot agent.

[32.0s - 34.7s] And we're also gonna be doing back testing

[34.7s - 36.8s] on this idea of sector rotation.

[36.8s - 39.3s] So I had a thesis and it was,

[39.3s - 42.9s] can we use sector rotation to determine

[42.9s - 44.9s] where we should be investing capital,

[44.9s - 46.8s] where we should be looking for good trades?

[46.8s - 49.8s] So I started off by loading up an agent

[49.8s - 52.6s] to help me visualize sector rotation.

[52.6s - 54.2s] So we have these different sectors

[54.2s - 56.9s] and now we can play the year forward.

[56.9s - 59.4s] We can start to see some patterns here.

[59.4s - 62.4s] Or at least we can see what may be some patterns.

[62.4s - 64.9s] I also have each sector here separately.

[65.9s - 67.4s] And if you just pause on a certain day,

[67.4s - 69.6s] you can say, okay, obviously,

[69.6s - 73.2s] semis is getting a lot of interest here.

[73.2s - 74.2s] We can see it here as well.

[74.2s - 75.3s] And then we can have the breakdown

[75.3s - 77.5s] of the particular stocks that are doing well.

[77.5s - 79.0s] I was thinking, how can we take advantage

[79.0s - 79.8s] of this information?

[79.8s - 81.7s] So the first thing I asked it was,

[81.7s - 85.6s] hey, let's go ahead and do a study on this.

[85.6s - 89.6s] I asked it to run some studies using machine learning

[89.6s - 91.3s] to come up with different ideas

[91.3s - 93.3s] on if we can identify any patterns.

[93.3s - 96.2s] And I said use half the year for the training set

[96.2s - 98.8s] and then the other half for our out of sample set.

[98.8s - 101.7s] And yeah, this is what we got back from it.

[101.7s - 104.3s] It's saying there's a clear pattern

[104.3s - 107.9s] where the real edges, multi weeks of regime analysis,

[107.9s - 110.4s] as well as specifically the seesaw pattern

[110.4s - 114.2s] between the risk appetite, defensive versus speculative growth.

[114.2s - 115.4s] Okay, so that's interesting.

[115.4s - 117.7s] So before we move forward, I do want to fix some things.

[117.7s - 118.8s] I want this section.

[118.8s - 121.6s] So I'm just going to take a screenshot of it and say,

[121.6s - 122.9s] we'll put this side section

[124.2s - 128.1s] and actually do just talk to cloud, basically.

[128.1s - 129.7s] I like to use the chat GPT app.

[129.7s - 133.0s] Then I just talk, okay, can you put this side section

[133.0s - 134.5s] actually underneath the graph?

[134.5s - 136.3s] So it's a little bit more organized.

[136.3s - 142.9s] Let's do that first.

[142.9s - 143.7s] Great.

[143.7s - 146.0s] Now I like the way that this looks a little bit better.

[146.0s - 148.6s] I'm still not super satisfied with some of this,

[148.6s - 150.3s] but it's fine for now.

[150.3s - 153.4s] We can get the point across and we can move forward.

[153.4s - 154.2s] Okay.

[155.6s - 157.4s] So now let's do this.

[158.9s - 160.6s] All right, so the next step for me right now

[160.6s - 162.7s] is I want to do this multi week analysis

[162.7s - 165.2s] because it was saying multi this weekly horizon.

[165.2s - 166.3s] There might be something there,

[166.3s - 168.1s] but I realized another thing.

[168.1s - 170.1s] This is an absolute measure, right?

[170.1s - 172.0s] So we can see what's moving,

[172.0s - 174.2s] but I really want to see this with respect

[174.2s - 175.8s] to the relative strength.

[175.8s - 179.7s] So I want to see this minus what the SPY is doing,

[179.7s - 180.7s] what would the actual markets doing?

[180.7s - 182.2s] I think we might be able to see more.

[182.2s - 184.2s] My thesis is always,

[184.2s - 186.4s] how can we see what's unseen, right?

[186.4s - 189.1s] So I want to measure them with respect to ATR.

[189.1s - 190.0s] Okay.

[190.0s - 193.6s] So I asked it again about measuring this in ATR.

[193.6s - 198.0s] So it says yes, normalized by volatility.

[198.0s - 198.8s] And it's pretty cool.

[198.8s - 201.0s] It actually sees the actual chart.

[201.0s - 202.9s] So it's actually able to look at this

[202.9s - 205.9s] and recognize what the patterns are.

[207.0s - 208.6s] And again, that's just another benefit

[208.6s - 210.3s] like when we're using these tools

[210.3s - 213.9s] to always have them actually look visually at charts

[213.9s - 215.7s] and inspect the numbers.

[215.7s - 217.0s] Okay, that's a benefit of our agent.

[217.0s - 218.1s] They can visualize things.

[218.1s - 219.2s] They can see them, right?

[219.2s - 222.8s] So let's use that capability.

[222.8s - 223.7s] Okay.

[223.7s - 226.8s] So we're going to go ahead and build this out.

[226.8s - 228.9s] So I want to actually put the most risky at the top

[228.9s - 230.0s] all the way down to the least risky.

[230.0s - 232.4s] So we might see a clear pattern if we do that.

[232.4s - 233.2s] So I'm going to go ahead.

[233.2s - 234.8s] I told it to do that as well.

[234.8s - 237.0s] And we'll wait till we get that back.

[237.0s - 237.9s] Okay.

[237.9s - 239.4s] So we got a couple of things going on here.

[239.4s - 240.7s] Let me break this down.

[240.7s - 243.4s] First off, we have the ability now

[243.4s - 245.4s] to adjust by percent return.

[245.4s - 248.3s] So this is the absolute percent return.

[248.3s - 251.6s] So you can see and we're ranking it by highest risk

[251.6s - 253.1s] to lowest risk.

[253.1s - 254.2s] Now what's really interesting though,

[254.2s - 257.8s] is if we order this or if we standardize by ATR,

[258.8s - 261.2s] okay, so if we standardize by ATR,

[261.2s - 263.0s] it looks very different, right?

[263.0s - 267.6s] We're essentially removing volatility as a differentiator.

[267.6s - 270.4s] So now we can actually see this is showing us

[270.4s - 274.4s] more accurately where anomalous moves are happening.

[274.4s - 278.7s] So it's all standardized with respect to its own ATR, right?

[278.7s - 280.5s] I think we can see the most here.

[280.5s - 283.5s] Now we did do a back test and you can see this blue line

[283.5s - 287.2s] is where the training data was.

[287.2s - 289.3s] So this is actually post training data.

[289.3s - 291.7s] So this is out of sample, which is really interesting.

[291.7s - 293.0s] And it's just taking, it's going along

[293.0s - 296.8s] on the top three sectors for that week.

[297.8s - 300.4s] So yeah, I want to dig a little bit deeper.

[300.4s - 301.5s] This is pretty cool.

[301.5s - 302.3s] I'd like to where this is going.

[302.3s - 306.6s] So let's see how we're looking at the results here

[306.6s - 307.8s] with a little bit more data.

[309.2s - 313.0s] And yeah, so it does seem like there's an edge,

[313.0s - 317.1s] although it's true, we should be skeptical

[317.1s - 320.3s] because the reason this edge likely exists

[320.3s - 324.2s] is because we cut the future baked into this test.

[324.2s - 328.1s] The winners from the past five, 10 years,

[328.3s - 330.4s] are essentially already pre-chosen, right?

[330.4s - 333.4s] So all these stocks we already know they did well.

[333.4s - 336.7s] So running them in the back on a back test

[336.7s - 337.6s] doesn't really tell us much.

[337.6s - 340.1s] It's essentially survivorship bias.

[340.1s - 343.6s] So yeah, unfortunately that's not too helpful.

[343.6s - 346.0s] Okay, so edge does not survive.

[346.0s - 347.8s] Here we can see the sharp ratio

[347.8s - 349.7s] with the top three for the ETF.

[349.7s - 350.6s] Okay, unfortunate.

[350.6s - 354.2s] So let's see, is it how else can I use this data though?

[354.2s - 356.4s] I still feel like there's something here.

[356.5s - 359.0s] I wonder if there's a way to remove

[359.0s - 360.9s] survivorship bias from this.

[362.1s - 365.3s] Let me think about that.

[365.3s - 367.3s] All right, so here's what we decided.

[367.3s - 369.5s] Sector rotation is going to be a tool

[369.5s - 370.6s] that we're gonna give our agents.

[370.6s - 374.4s] All right, situational awareness from the sectors

[374.4s - 376.1s] is not alpha, but that's fine.

[376.1s - 378.6s] It's gonna be used as a context layer,

[378.6s - 380.3s] not a signal generator.

[380.3s - 382.6s] So our agents are gonna be able to use this to determine

[382.6s - 385.2s] is a tape risk off, is defensive leaning,

[385.2s - 387.5s] are defensive leading, for example,

[387.5s - 389.9s] and are there any regime changes detected, et cetera.

[389.9s - 394.3s] So we're going to build this now as our macro weather tool

[394.3s - 397.2s] and then we're gonna give it to our agents to use

[397.2s - 399.3s] rather than trying to rely on it solely

[399.3s - 403.6s] from a algorithmic perspective.

[403.6s - 407.1s] Great, so we're adding this tool to our toolkits.

[407.1s - 409.5s] Let's see, this is pretty cool.

[409.5s - 415.6s] We can see at any point in time what the regime is

[415.6s - 418.3s] and now we can ping this at any moment

[418.3s - 423.3s] and yeah, get our kind of situational awareness overview.

[423.7s - 425.0s] And yeah, now this is gonna be interesting.

[425.0s - 427.3s] We can give this to our agents

[427.3s - 429.5s] and see how they can use this tool.

[430.7s - 433.4s] Okay, so now that we're set up,

[433.4s - 435.5s] we have our sector rotation skill.

[435.5s - 437.2s] Let's try to put it to work now

[437.2s - 442.2s] and have a co-pilot agent leverage this skill.

[442.3s - 444.7s] So I said, hey, should we use a breakout agent for this?

[444.7s - 449.5s] And it says that I would maybe be a perfect match for this.

[449.5s - 457.1s] So let's go ahead and give this a shot.

[457.1s - 461.0s] Our hard work here might actually be paying off.

[461.0s - 464.6s] So here is what the last experiment yielded.

[464.6s - 469.2s] We were now trying to come up with a strategy

[469.2s - 471.1s] that we can leverage this sector rotation, right?

[471.1s - 474.5s] We saw that sector rotation by itself wasn't that helpful.

[474.5s - 476.0s] But if we use it as context

[476.0s - 478.9s] in conjunction with another strategy, that might work.

[478.9s - 480.1s] So what I asked it was, hey,

[480.1s - 483.9s] can we use a breakout strategy with our sector rotation tool

[483.9s - 484.9s] that we now have?

[484.9s - 486.4s] So that's what we did.

[486.4s - 489.1s] We took the top three sectors

[489.1s - 491.4s] and then we looked for breakouts in those sectors.

[491.4s - 493.0s] And we actually got a signal

[493.0s - 495.7s] that is one of the best signals that you can find.

[495.7s - 497.4s] When you see that something is monotonic,

[497.4s - 500.4s] meaning what we did is we took the top three,

[500.4s - 503.4s] we took the middle and we took the bottom three.

[503.4s - 508.1s] And we saw a significant improvement

[508.1s - 512.0s] over the benchmark from taking the top three

[512.0s - 514.2s] and then versus the bottom three.

[514.2s - 515.2s] That's a very good sign.

[515.2s - 517.2s] That means there's actually signal here

[517.2s - 518.9s] that we might not actually be fooling ourselves

[518.9s - 522.8s] that there's potentially some something to leverage from this.

[522.8s - 525.2s] So we're gonna do more research here

[525.2s - 527.5s] and see if we can verify this.

[527.5s - 529.6s] And then we're gonna build out an agent

[529.6s - 531.7s] to trade these breakouts.

[531.7s - 534.6s] So let's see what happens.

[534.6s - 538.3s] We've looked at the breakouts now bisector

[538.3s - 539.5s] and we were looking at the equity curve

[539.5s - 541.3s] if we were to take those top three.

[541.3s - 545.3s] Unfortunately, it's not as good as I originally thought it would be,

[545.3s - 547.8s] but what this shows us is that there's potential,

[547.8s - 550.3s] but we need to be selecting the proper breakouts,

[550.3s - 552.0s] which kind of makes sense.

[552.0s - 555.0s] That's technically always true, but we know where to look.

[555.0s - 556.3s] Okay, so we're gonna be looking in the top three

[556.3s - 558.9s] and then now we're gonna be looking for those breakouts

[558.9s - 561.0s] in that specific sector.

[561.0s - 563.5s] So what we're gonna do now is this is a step

[563.5s - 566.6s] where we're gonna start incorporating our AI trading agent.

[566.6s - 568.8s] Okay, now what we need to do here

[568.8s - 573.0s] is we're going to build what we call a sandbox

[573.9s - 577.6s] and the breakout sandbox is gonna contain a ticker

[577.6s - 579.2s] that the agent is gonna scan.

[579.2s - 581.4s] Here's a good example that's gonna get the weekly, right?

[581.4s - 583.7s] It's gonna get daily with 80 bars.

[583.7s - 585.2s] I'm probably gonna change this to an hourly

[585.2s - 587.6s] and I'll get all these dialed in.

[587.6s - 589.4s] But that's what I'm just doing now.

[589.4s - 591.0s] And then it's so it's gonna have three different timeframes

[591.0s - 592.7s] and then it's also gonna have this harness.

[592.7s - 595.1s] So it's gonna have the context.

[595.1s - 597.9s] It will have some of the indicators.

[598.9s - 600.6s] It will have the swing high and lows

[600.6s - 602.7s] and it's gonna have the actual chart data as well.

[602.7s - 604.6s] So that's the plan.

[604.6s - 607.8s] We're gonna give it the harness and the actual images

[607.8s - 610.3s] and we'll have the agent go through and rank these.

[610.3s - 612.3s] Okay, if we can get the ranking working,

[612.3s - 614.4s] that's gonna be a really good sign.

[614.4s - 616.7s] So we'll see how it turns out.

[616.7s - 619.2s] We don't have the answer key,

[619.2s - 622.1s] which is like how these trades actually turned out.

[622.1s - 623.7s] We don't have that on disk.

[623.7s - 626.5s] So the agent isn't gonna know the answer to these.

[626.5s - 628.1s] We don't actually don't even know the answer to these.

[628.1s - 629.1s] Once we get the grading back,

[629.1s - 630.1s] then we're gonna get the answer.

[630.1s - 631.0s] All right.

[631.0s - 633.9s] So yeah, let's go ahead and finish this up

[633.9s - 635.7s] while the agents start ranking them.

[635.7s - 637.8s] And we'll see how it performs.

[637.8s - 639.9s] All right, so I'm just organizing the data a little bit.

[639.9s - 642.3s] One thing that I wanted to change was that

[642.3s - 645.9s] it had all the candle data here in a JSON, just a heads up.

[645.9s - 648.3s] It's always better to put the candle data in a CSV file

[648.3s - 652.0s] because then you get a much cleaner document.

[652.0s - 653.2s] If it puts it all in a JSON,

[653.2s - 655.5s] then it's gonna say, it's not very token efficient.

[655.5s - 656.8s] You can just say it like that.

[656.9s - 659.8s] CSV files are technically more token efficient for candles.

[659.8s - 661.9s] So just a heads up on that, it's good best practice.

[661.9s - 663.9s] All right, so these charts are looking better.

[663.9s - 668.9s] It's using our chart rendering tool for this.

[668.9s - 672.0s] Our chart running tool has a wall clock associated

[672.0s - 674.2s] so that it doesn't automatically look into the future.

[674.2s - 675.9s] What we do is we give it a certain date

[675.9s - 678.6s] and then it's only able to pull that data up to that date.

[678.6s - 680.9s] So all that's built in like the safety

[680.9s - 683.1s] for look ahead bias and things like that.

[683.1s - 684.5s] So this is looking pretty good.

[684.5s - 685.5s] I'm happy with this.

[685.5s - 689.9s] The only thing I don't like is that these candidates

[689.9s - 692.3s] are like already breaking out.

[692.3s - 694.5s] This one's pretty good, I like this,

[694.5s - 698.5s] but yeah, I'm not a huge fan of some of these other ones,

[698.5s - 701.7s] but we'll see how the agent grades them anyways.

[701.7s - 703.7s] Some of these already look like they're in the middle

[703.7s - 705.9s] for breakout, this one is interesting.

[705.9s - 710.8s] Okay, in any case, let's go ahead and see what the agent does.

[710.8s - 712.0s] We're just finalizing some of the setup

[712.0s - 713.4s] and I'm turning this into a skill as well

[713.4s - 715.0s] so that creating these sandboxes

[715.0s - 716.4s] becomes easier and easier over time.

[716.4s - 718.2s] Okay, I actually changed my mind.

[718.2s - 721.5s] I asked it to give me more fresh breakouts

[721.5s - 724.2s] and these look a little bit better.

[724.2s - 726.3s] So we'll see how this does.

[728.1s - 729.6s] Yeah, I like these better.

[729.6s - 733.1s] We have the agent decided it on the sandbox.

[733.1s - 736.4s] We gave it 10 different sandboxes.

[736.4s - 738.5s] So I'll just pull this up quick.

[738.5s - 741.1s] We now have them nice and clean.

[741.1s - 742.3s] Here's what it's seeing.

[743.5s - 747.7s] Has the breakout line here and this is all,

[747.7s - 749.4s] again, as of a certain date,

[749.4s - 751.3s] it's not seeing anything in the future

[751.3s - 754.0s] and all these are the same structure.

[754.0s - 755.4s] Okay, and we have the harness setup.

[755.4s - 757.7s] Now we had the agent review these.

[757.7s - 760.0s] He got a prompt, an agent prompt like this

[760.0s - 762.9s] and it is deciding on what it should take.

[762.9s - 765.9s] It decided on these three that it would take.

[765.9s - 768.3s] Here's the conviction and this is a stop

[768.3s - 770.9s] and entry placement and it took this one as well.

[770.9s - 774.2s] And now we're gonna go ahead and render the actual results

[774.2s - 776.3s] and see how it did.

[776.3s - 780.5s] All right, so here is the first sandbox results.

[780.5s - 783.5s] We have all the data and we can go ahead and reveal

[783.5s - 785.8s] the outcome and we can see what happened.

[785.8s - 788.1s] It entered here, exit here, the negative one.

[788.1s - 789.1s] We should actually just look at the ones

[789.1s - 791.5s] that actually were taken.

[792.6s - 797.6s] So the ones that were taken were, yeah, this one was taken.

[797.9s - 800.4s] You can see it entered here and broke out a little bit

[800.4s - 801.9s] but then it got stopped.

[801.9s - 806.9s] This one was also taken, entered, got stopped out.

[806.9s - 808.1s] This one was taken.

[808.1s - 811.3s] This one is the best so far, entered right here.

[811.3s - 814.8s] And then we exited here at a three ATR trailing stop

[814.8s - 817.8s] but as you can see, it still rallied up a little bit more.

[817.8s - 820.5s] And then we also took this one, entered here

[821.5s - 825.1s] and then we exited at the three ATR trailing stop here.

[825.1s - 828.1s] But if we held it, it also would have done pretty well.

[828.1s - 830.1s] So cool, these look good.

[830.1s - 832.7s] Now, this is our first sandbox.

[832.7s - 836.4s] I am going to, I'm gonna let this run for a little while.

[836.4s - 839.8s] So I'm gonna do forward slash remote control.

[839.8s - 841.9s] Now I can use this on my phone.

[841.9s - 844.2s] So now I can do this remotely, I can manage this.

[844.2s - 846.3s] But what I'm gonna do now is do forward slash goal

[846.3s - 851.3s] and I'm gonna say complete nine more sandbox rounds

[853.6s - 860.3s] and names in each, sure we follow.

[860.3s - 861.8s] So yeah, I'm just gonna go ahead and let this go.

[861.8s - 865.8s] I'm just reminding it to use the sector rotation process.

[865.8s - 867.5s] And then it's gonna run these.

[867.5s - 870.0s] It's gonna probably take 30 minutes or so

[870.0s - 872.5s] and we'll come back in a bit and see the final result.

[872.5s - 876.0s] And when this is done, we would have 100 tests

[876.0s - 877.4s] that would have completed.

[877.4s - 880.5s] So getting a little bit closer to knowing

[880.5s - 882.3s] if this actually works, obviously we want a bigger sample.

[882.3s - 884.3s] So yeah, let's see how that goes.

[884.3s - 887.6s] The results are in and before I dive into them,

[887.6s - 890.1s] just a reminder that every round that we did

[890.1s - 891.9s] followed this process,

[891.9s - 894.6s] where we take the top three rotation breakouts,

[894.6s - 897.5s] we remove the ticker name and the dates.

[897.5s - 901.4s] Okay, so the LLM or the agent doesn't know the actual ticker

[901.4s - 903.6s] or the date, it just sees the price.

[903.6s - 906.0s] Then we truncated at the decision bar

[906.0s - 908.2s] and the agent was using the same prompt every time

[908.2s - 909.6s] with no look ahead.

[909.6s - 913.1s] The answer key was generated only after the scoring as well.

[913.1s - 918.1s] And then we had a three ATR chandelier trailing stop.

[918.2s - 920.4s] So our process is designed well to make sure

[920.4s - 922.9s] that we don't have any look ahead bias.

[922.9s - 925.2s] So we'll dive into each round in a second here,

[925.2s - 926.7s] according to this, and again,

[926.7s - 928.5s] we're gonna look at each trade in a second.

[928.5s - 932.6s] The total R was 25.28 at a 60% win rate.

[932.6s - 935.0s] The average R per trade was 0.53.

[935.9s - 938.7s] And this is one of the most impressive parts about all this

[938.7s - 942.3s] is that out of 50 trades that it did not take,

[942.3s - 945.1s] 41 of those were losers.

[945.1s - 950.1s] So 82% on properly avoiding bad trades.

[950.5s - 952.7s] That's actually maybe the most important thing

[952.7s - 956.5s] that this discretionary agent does really well.

[956.5s - 961.5s] So yeah, at first glance, I'm pretty happy with these results.

[961.7s - 963.2s] Let's go ahead and take a look at every single trade

[963.2s - 964.7s] and just verify it visually.

[966.1s - 970.9s] Okay, so let's take a look at this curve.

[970.9s - 975.5s] Now, the max drawdown was negative 3.85 R

[975.5s - 977.7s] and the total return was great.

[977.7s - 981.1s] You can see the equity curve looks pretty good.

[981.1s - 982.2s] Pretty happy with this.

[983.1s - 985.2s] Okay, now let's look at the trades.

[986.3s - 988.4s] Now just kinda go through some of these.

[988.4s - 991.3s] What I'm looking for is things like this, okay?

[991.3s - 993.5s] You can see that this was a gap down

[993.5s - 995.7s] and we did in fact have a negative 1.4 R.

[995.7s - 996.5s] So that's good.

[996.5s - 998.0s] I always visually inspect the trades

[998.0s - 1000.3s] because we can see, okay, negative one R looks good.

[1000.3s - 1001.3s] That's right.

[1001.3s - 1004.2s] Here we can see that we entered here, exited here,

[1004.2s - 1006.0s] 3.56 R, great.

[1007.1s - 1008.6s] Looks right too.

[1008.6s - 1012.2s] So I'll just check each one, I'll go through it.

[1012.2s - 1015.7s] Here another one, again, looks good.

[1015.7s - 1024.0s] Here's a great trade, entered here, exited here, 1.82.

[1024.0s - 1026.1s] So just giving through some of these,

[1026.1s - 1027.2s] another great trade here.

[1027.2s - 1031.4s] You can see this one got wrecked, 1.79 R on that gap down.

[1031.4s - 1032.4s] Great trade here, entered here.

[1032.4s - 1035.1s] You can see how close it got the getting stopped.

[1035.1s - 1039.3s] I wrote all the way 5.6 R, another great trade here for R.

[1039.3s - 1042.1s] You can see that these could be managed better as well.

[1042.1s - 1045.6s] We're using a very simple trailing stop.

[1045.6s - 1048.3s] There's probably a much better way to do this.

[1048.3s - 1049.7s] I think another experiment I'd like to run

[1049.7s - 1051.9s] is having the agent actually manage the trade.

[1051.9s - 1053.0s] That's a little bit more complicated,

[1053.0s - 1054.4s] but this is fine for now.

[1054.4s - 1056.6s] So yeah, I'm overall happy with the results.

[1056.6s - 1059.4s] We can see, I'm just like validating

[1059.4s - 1063.7s] that these are in fact good trades.

[1063.7s - 1066.1s] Great, and that's pretty much it for this.

[1066.1s - 1069.3s] I think that this is ready to be deployed, honestly,

[1069.3s - 1071.9s] at least in a forward test.

[1071.9s - 1073.4s] We can keep doing back testing,

[1073.4s - 1074.5s] but at the end of the day,

[1074.5s - 1077.6s] the only way to really know if it works is to forward test it.

[1077.6s - 1080.0s] So next up is, let me turn this into a skill,

[1080.0s - 1081.7s] and then we'll get it started to run.

[1081.7s - 1083.4s] We'll have it start running live.

[1083.4s - 1084.3s] Okay, now we're gonna test this.

[1084.3s - 1089.3s] We have our skill, our co-pilot, sector, rotation breakouts,

[1089.7s - 1092.7s] and now all I have to do to get this agent to run

[1092.8s - 1095.8s] is click enter.

[1095.8s - 1098.7s] It's gonna ask me if I wanna do back test or real time,

[1098.7s - 1101.7s] and now we're ready to run this agent in real time.

[1101.7s - 1103.1s] So I'm just gonna click real time.

[1103.1s - 1103.9s] There we have it.

[1103.9s - 1107.1s] It's gonna go and find us some trades,

[1107.1s - 1107.9s] potentially for today.

[1107.9s - 1109.5s] So it's gonna first do its scan.

[1109.5s - 1112.0s] Then it's gonna build the hardness, exactly what we just did.

[1112.0s - 1114.0s] It's gonna create the sandbox,

[1114.0s - 1116.2s] and then we're gonna get our potential trades.

[1116.2s - 1119.6s] So let's see how it plays out.

[1119.6s - 1121.6s] All right, so we can see here,

[1121.6s - 1125.5s] we have our hardness, exactly how it was built,

[1125.5s - 1128.7s] the previous times we have our charts.

[1128.7s - 1131.0s] And what's cool is it isn't telling us,

[1131.0s - 1134.4s] the ticker is being hidden the same way it was

[1134.4s - 1136.2s] on all the other trades.

[1136.2s - 1139.1s] So there's no kind of bias that the agent is seeing.

[1139.1s - 1140.7s] It doesn't know what ticker this is.

[1140.7s - 1143.6s] So I think that's an interesting caveat.

[1143.6s - 1145.0s] So let's see what it says.

[1145.0s - 1150.0s] It says here, entry on a VGO,

[1150.8s - 1153.7s] take conviction four, and then for Microsoft,

[1153.7s - 1155.1s] it says take conviction three.

[1155.1s - 1156.2s] All right, let's go ahead.

[1156.2s - 1158.3s] And now all I have to do is take these trades.

[1158.3s - 1161.7s] I'm gonna go ahead and say place orders,

[1161.7s - 1164.0s] and I'm just gonna say place the order.

[1164.0s - 1166.3s] Good till cancel, and I'll say max.

[1166.3s - 1167.9s] And I'll just define my max risk

[1167.9s - 1173.0s] and my max position size.

[1173.0s - 1174.2s] Okay, and there you have it.

[1174.2s - 1178.0s] The orders have been placed, trades are taken.

[1178.0s - 1178.8s] Yeah, they're limited orders.

[1178.8s - 1180.8s] So when the market opens, we'll see if we get filled.

[1180.8s - 1183.3s] And to have this essentially run every morning.

[1183.3s - 1185.6s] If I wanna run it locally, I can do that also.

[1185.6s - 1186.5s] I can set it up remotely,

[1186.5s - 1188.5s] but for now I'll just do this loop.

[1188.5s - 1193.0s] And I'll just say every, let's do every day.

[1193.0s - 1194.2s] I'll just say 24 hours.

[1194.2s - 1197.0s] Now every 24 hours, it's gonna run this skill.

[1197.0s - 1198.6s] It's gonna look for new setups,

[1198.6s - 1201.0s] and then it's gonna place those trades.

[1201.0s - 1203.8s] Now, obviously, you might wanna be,

[1203.8s - 1205.1s] you might wanna remove the ability

[1205.1s - 1206.1s] for it to actually place trades,

[1206.1s - 1208.0s] but it can maybe just give you the recommendation.

[1208.0s - 1209.4s] Then you can review it.

[1209.4s - 1211.0s] I'm just showing you here one quick way

[1211.0s - 1213.7s] of how you can do a local loop,

[1213.8s - 1216.9s] but there's other ways to automate these agents.

[1216.9s - 1218.8s] And again, I recommend that you set them up

[1218.8s - 1222.8s] in a way where they simply give you the recommendation,

[1222.8s - 1225.0s] and then you have to prove them, right?

[1225.0s - 1226.9s] So, but this is just a quick example.

[1226.9s - 1229.4s] So, but hopefully you guys got a lot out of this.

[1229.4s - 1232.2s] We walked through the whole entire research process,

[1232.2s - 1234.8s] the thesis of just having an idea

[1234.8s - 1237.3s] how we saw that back test data come in,

[1237.3s - 1239.3s] and that back test data gave us information

[1239.3s - 1241.9s] about where the actual edge was, right?

[1241.9s - 1243.2s] So then we kept moving through.

[1243.2s - 1246.9s] We saw that there was a signal here,

[1246.9s - 1248.1s] and then we leveraged that signal,

[1248.1s - 1250.3s] and we turned it into a sandbox

[1250.3s - 1253.1s] where we can have an agent start discretionary trading

[1253.1s - 1254.4s] based on that signal.

[1254.4s - 1256.6s] So, it was like a filtering mechanism on top of it.

[1256.6s - 1260.7s] Then we did our test, more of a higher sample test.

[1260.7s - 1262.9s] We got a positive result,

[1262.9s - 1264.8s] then we verified the trades,

[1264.8s - 1267.6s] and now we're setting up the actual automated processor run.

[1267.6s - 1268.9s] And this doesn't have to be automated, by the way.

[1268.9s - 1271.8s] You could just do this every morning as a co-pilot agent,

[1271.8s - 1273.3s] and then you can review the process.

[1273.3s - 1274.3s] You can see what it's saying,

[1274.3s - 1276.4s] and you can decide how you wanna trade from there.

[1276.4s - 1278.8s] So, yeah, hopefully you got a lot of this video.

[1278.8s - 1280.5s] I'm gonna keep making more agents like this,

[1280.5s - 1282.8s] so stay tuned, and I'll see you in the next one.


---

## Clean Transcript

Here we can see, we entered here, exited here, 3.56R, great. Here's a great trade, entered here, exited here, 1.82. Great trade here, entered here. You can see how close it got to getting stopped. Rode all the way, 5.6R, another great trade here, 4R. The total R was 25.28 at a 60% win rate. The average R per trade was 0.53. And this is one of the most impressive parts about all this. In this video, I'm gonna be showing how to build a co-pilot agent. And we're also gonna be doing back testing on this idea of sector rotation. So I had a thesis and it was, can we use sector rotation to determine where we should be investing capital, where we should be looking for good trades? So I started off by loading up an agent to help me visualize sector rotation. So we have these different sectors and now we can play the year forward. We can start to see some patterns here. Or at least we can see what may be some patterns. I also have each sector here separately. And if you just pause on a certain day, you can say, okay, obviously, semis is getting a lot of interest here. We can see it here as well. And then we can have the breakdown of the particular stocks that are doing well. I was thinking, how can we take advantage of this information? So the first thing I asked it was, hey, let's go ahead and do a study on this. I asked it to run some studies using machine learning to come up with different ideas on if we can identify any patterns. And I said use half the year for the training set and then the other half for our out of sample set. And yeah, this is what we got back from it. It's saying there's a clear pattern where the real edges, multi weeks of regime analysis, as well as specifically the seesaw pattern between the risk appetite, defensive versus speculative growth. Okay, so that's interesting. So before we move forward, I do want to fix some things. I want this section. So I'm just going to take a screenshot of it and say, we'll put this side section and actually do just talk to cloud, basically. I like to use the chat GPT app. Then I just talk, okay, can you put this side section actually underneath the graph? So it's a little bit more organized. Let's do that first. Great. Now I like the way that this looks a little bit better. I'm still not super satisfied with some of this, but it's fine for now. We can get the point across and we can move forward. Okay. So now let's do this. All right, so the next step for me right now is I want to do this multi week analysis because it was saying multi this weekly horizon. There might be something there, but I realized another thing. This is an absolute measure, right? So we can see what's moving, but I really want to see this with respect to the relative strength. So I want to see this minus what the SPY is doing, what would the actual markets doing? I think we might be able to see more. My thesis is always, how can we see what's unseen, right? So I want to measure them with respect to ATR. Okay. So I asked it again about measuring this in ATR. So it says yes, normalized by volatility. And it's pretty cool. It actually sees the actual chart. So it's actually able to look at this and recognize what the patterns are. And again, that's just another benefit like when we're using these tools to always have them actually look visually at charts and inspect the numbers. Okay, that's a benefit of our agent. They can visualize things. They can see them, right? So let's use that capability. Okay. So we're going to go ahead and build this out. So I want to actually put the most risky at the top all the way down to the least risky. So we might see a clear pattern if we do that. So I'm going to go ahead. I told it to do that as well. And we'll wait till we get that back. Okay. So we got a couple of things going on here. Let me break this down. First off, we have the ability now to adjust by percent return. So this is the absolute percent return. So you can see and we're ranking it by highest risk to lowest risk. Now what's really interesting though, is if we order this or if we standardize by ATR, okay, so if we standardize by ATR, it looks very different, right? We're essentially removing volatility as a differentiator. So now we can actually see this is showing us more accurately where anomalous moves are happening. So it's all standardized with respect to its own ATR, right? I think we can see the most here. Now we did do a back test and you can see this blue line is where the training data was. So this is actually post training data. So this is out of sample, which is really interesting. And it's just taking, it's going along on the top three sectors for that week. So yeah, I want to dig a little bit deeper. This is pretty cool. I'd like to where this is going. So let's see how we're looking at the results here with a little bit more data. And yeah, so it does seem like there's an edge, although it's true, we should be skeptical because the reason this edge likely exists is because we cut the future baked into this test. The winners from the past five, 10 years, are essentially already pre-chosen, right? So all these stocks we already know they did well. So running them in the back on a back test doesn't really tell us much. It's essentially survivorship bias. So yeah, unfortunately that's not too helpful. Okay, so edge does not survive. Here we can see the sharp ratio with the top three for the ETF. Okay, unfortunate. So let's see, is it how else can I use this data though? I still feel like there's something here. I wonder if there's a way to remove survivorship bias from this. Let me think about that. All right, so here's what we decided. Sector rotation is going to be a tool that we're gonna give our agents. All right, situational awareness from the sectors is not alpha, but that's fine. It's gonna be used as a context layer, not a signal generator. So our agents are gonna be able to use this to determine is a tape risk off, is defensive leaning, are defensive leading, for example, and are there any regime changes detected, et cetera. So we're going to build this now as our macro weather tool and then we're gonna give it to our agents to use rather than trying to rely on it solely from a algorithmic perspective. Great, so we're adding this tool to our toolkits. Let's see, this is pretty cool. We can see at any point in time what the regime is and now we can ping this at any moment and yeah, get our kind of situational awareness overview. And yeah, now this is gonna be interesting. We can give this to our agents and see how they can use this tool. Okay, so now that we're set up, we have our sector rotation skill. Let's try to put it to work now and have a co-pilot agent leverage this skill. So I said, hey, should we use a breakout agent for this? And it says that I would maybe be a perfect match for this. So let's go ahead and give this a shot. Our hard work here might actually be paying off. So here is what the last experiment yielded. We were now trying to come up with a strategy that we can leverage this sector rotation, right? We saw that sector rotation by itself wasn't that helpful. But if we use it as context in conjunction with another strategy, that might work. So what I asked it was, hey, can we use a breakout strategy with our sector rotation tool that we now have? So that's what we did. We took the top three sectors and then we looked for breakouts in those sectors. And we actually got a signal that is one of the best signals that you can find. When you see that something is monotonic, meaning what we did is we took the top three, we took the middle and we took the bottom three. And we saw a significant improvement over the benchmark from taking the top three and then versus the bottom three. That's a very good sign. That means there's actually signal here that we might not actually be fooling ourselves that there's potentially some something to leverage from this. So we're gonna do more research here and see if we can verify this. And then we're gonna build out an agent to trade these breakouts. So let's see what happens. We've looked at the breakouts now bisector and we were looking at the equity curve if we were to take those top three. Unfortunately, it's not as good as I originally thought it would be, but what this shows us is that there's potential, but we need to be selecting the proper breakouts, which kind of makes sense. That's technically always true, but we know where to look. Okay, so we're gonna be looking in the top three and then now we're gonna be looking for those breakouts in that specific sector. So what we're gonna do now is this is a step where we're gonna start incorporating our AI trading agent. Okay, now what we need to do here is we're going to build what we call a sandbox and the breakout sandbox is gonna contain a ticker that the agent is gonna scan. Here's a good example that's gonna get the weekly, right? It's gonna get daily with 80 bars. I'm probably gonna change this to an hourly and I'll get all these dialed in. But that's what I'm just doing now. And then it's so it's gonna have three different timeframes and then it's also gonna have this harness. So it's gonna have the context. It will have some of the indicators. It will have the swing high and lows and it's gonna have the actual chart data as well. So that's the plan. We're gonna give it the harness and the actual images and we'll have the agent go through and rank these. Okay, if we can get the ranking working, that's gonna be a really good sign. So we'll see how it turns out. We don't have the answer key, which is like how these trades actually turned out. We don't have that on disk. So the agent isn't gonna know the answer to these. We don't actually don't even know the answer to these. Once we get the grading back, then we're gonna get the answer. All right. So yeah, let's go ahead and finish this up while the agents start ranking them. And we'll see how it performs. All right, so I'm just organizing the data a little bit. One thing that I wanted to change was that it had all the candle data here in a JSON, just a heads up. It's always better to put the candle data in a CSV file because then you get a much cleaner document. If it puts it all in a JSON, then it's gonna say, it's not very token efficient. You can just say it like that. CSV files are technically more token efficient for candles. So just a heads up on that, it's good best practice. All right, so these charts are looking better. It's using our chart rendering tool for this. Our chart running tool has a wall clock associated so that it doesn't automatically look into the future. What we do is we give it a certain date and then it's only able to pull that data up to that date. So all that's built in like the safety for look ahead bias and things like that. So this is looking pretty good. I'm happy with this. The only thing I don't like is that these candidates are like already breaking out. This one's pretty good, I like this, but yeah, I'm not a huge fan of some of these other ones, but we'll see how the agent grades them anyways. Some of these already look like they're in the middle for breakout, this one is interesting. Okay, in any case, let's go ahead and see what the agent does. We're just finalizing some of the setup and I'm turning this into a skill as well so that creating these sandboxes becomes easier and easier over time. Okay, I actually changed my mind. I asked it to give me more fresh breakouts and these look a little bit better. So we'll see how this does. Yeah, I like these better. We have the agent decided it on the sandbox. We gave it 10 different sandboxes. So I'll just pull this up quick. We now have them nice and clean. Here's what it's seeing. Has the breakout line here and this is all, again, as of a certain date, it's not seeing anything in the future and all these are the same structure. Okay, and we have the harness setup. Now we had the agent review these. He got a prompt, an agent prompt like this and it is deciding on what it should take. It decided on these three that it would take. Here's the conviction and this is a stop and entry placement and it took this one as well. And now we're gonna go ahead and render the actual results and see how it did. All right, so here is the first sandbox results. We have all the data and we can go ahead and reveal the outcome and we can see what happened. It entered here, exit here, the negative one. We should actually just look at the ones that actually were taken. So the ones that were taken were, yeah, this one was taken. You can see it entered here and broke out a little bit but then it got stopped. This one was also taken, entered, got stopped out. This one was taken. This one is the best so far, entered right here. And then we exited here at a three ATR trailing stop but as you can see, it still rallied up a little bit more. And then we also took this one, entered here and then we exited at the three ATR trailing stop here. But if we held it, it also would have done pretty well. So cool, these look good. Now, this is our first sandbox. I am going to, I'm gonna let this run for a little while. So I'm gonna do forward slash remote control. Now I can use this on my phone. So now I can do this remotely, I can manage this. But what I'm gonna do now is do forward slash goal and I'm gonna say complete nine more sandbox rounds and names in each, sure we follow. So yeah, I'm just gonna go ahead and let this go. I'm just reminding it to use the sector rotation process. And then it's gonna run these. It's gonna probably take 30 minutes or so and we'll come back in a bit and see the final result. And when this is done, we would have 100 tests that would have completed. So getting a little bit closer to knowing if this actually works, obviously we want a bigger sample. So yeah, let's see how that goes. The results are in and before I dive into them, just a reminder that every round that we did followed this process, where we take the top three rotation breakouts, we remove the ticker name and the dates. Okay, so the LLM or the agent doesn't know the actual ticker or the date, it just sees the price. Then we truncated at the decision bar and the agent was using the same prompt every time with no look ahead. The answer key was generated only after the scoring as well. And then we had a three ATR chandelier trailing stop. So our process is designed well to make sure that we don't have any look ahead bias. So we'll dive into each round in a second here, according to this, and again, we're gonna look at each trade in a second. The total R was 25.28 at a 60% win rate. The average R per trade was 0.53. And this is one of the most impressive parts about all this is that out of 50 trades that it did not take, 41 of those were losers. So 82% on properly avoiding bad trades. That's actually maybe the most important thing that this discretionary agent does really well. So yeah, at first glance, I'm pretty happy with these results. Let's go ahead and take a look at every single trade and just verify it visually. Okay, so let's take a look at this curve. Now, the max drawdown was negative 3.85 R and the total return was great. You can see the equity curve looks pretty good. Pretty happy with this. Okay, now let's look at the trades. Now just kinda go through some of these. What I'm looking for is things like this, okay? You can see that this was a gap down and we did in fact have a negative 1.4 R. So that's good. I always visually inspect the trades because we can see, okay, negative one R looks good. That's right. Here we can see that we entered here, exited here, 3.56 R, great. Looks right too. So I'll just check each one, I'll go through it. Here another one, again, looks good. Here's a great trade, entered here, exited here, 1.82. So just giving through some of these, another great trade here. You can see this one got wrecked, 1.79 R on that gap down. Great trade here, entered here. You can see how close it got the getting stopped. I wrote all the way 5.6 R, another great trade here for R. You can see that these could be managed better as well. We're using a very simple trailing stop. There's probably a much better way to do this. I think another experiment I'd like to run is having the agent actually manage the trade. That's a little bit more complicated, but this is fine for now. So yeah, I'm overall happy with the results. We can see, I'm just like validating that these are in fact good trades. Great, and that's pretty much it for this. I think that this is ready to be deployed, honestly, at least in a forward test. We can keep doing back testing, but at the end of the day, the only way to really know if it works is to forward test it. So next up is, let me turn this into a skill, and then we'll get it started to run. We'll have it start running live. Okay, now we're gonna test this. We have our skill, our co-pilot, sector, rotation breakouts, and now all I have to do to get this agent to run is click enter. It's gonna ask me if I wanna do back test or real time, and now we're ready to run this agent in real time. So I'm just gonna click real time. There we have it. It's gonna go and find us some trades, potentially for today. So it's gonna first do its scan. Then it's gonna build the hardness, exactly what we just did. It's gonna create the sandbox, and then we're gonna get our potential trades. So let's see how it plays out. All right, so we can see here, we have our hardness, exactly how it was built, the previous times we have our charts. And what's cool is it isn't telling us, the ticker is being hidden the same way it was on all the other trades. So there's no kind of bias that the agent is seeing. It doesn't know what ticker this is. So I think that's an interesting caveat. So let's see what it says. It says here, entry on a VGO, take conviction four, and then for Microsoft, it says take conviction three. All right, let's go ahead. And now all I have to do is take these trades. I'm gonna go ahead and say place orders, and I'm just gonna say place the order. Good till cancel, and I'll say max. And I'll just define my max risk and my max position size. Okay, and there you have it. The orders have been placed, trades are taken. Yeah, they're limited orders. So when the market opens, we'll see if we get filled. And to have this essentially run every morning. If I wanna run it locally, I can do that also. I can set it up remotely, but for now I'll just do this loop. And I'll just say every, let's do every day. I'll just say 24 hours. Now every 24 hours, it's gonna run this skill. It's gonna look for new setups, and then it's gonna place those trades. Now, obviously, you might wanna be, you might wanna remove the ability for it to actually place trades, but it can maybe just give you the recommendation. Then you can review it. I'm just showing you here one quick way of how you can do a local loop, but there's other ways to automate these agents. And again, I recommend that you set them up in a way where they simply give you the recommendation, and then you have to prove them, right? So, but this is just a quick example. So, but hopefully you guys got a lot out of this. We walked through the whole entire research process, the thesis of just having an idea how we saw that back test data come in, and that back test data gave us information about where the actual edge was, right? So then we kept moving through. We saw that there was a signal here, and then we leveraged that signal, and we turned it into a sandbox where we can have an agent start discretionary trading based on that signal. So, it was like a filtering mechanism on top of it. Then we did our test, more of a higher sample test. We got a positive result, then we verified the trades, and now we're setting up the actual automated processor run. And this doesn't have to be automated, by the way. You could just do this every morning as a co-pilot agent, and then you can review the process. You can see what it's saying, and you can decide how you wanna trade from there. So, yeah, hopefully you got a lot of this video. I'm gonna keep making more agents like this, so stay tuned, and I'll see you in the next one.
