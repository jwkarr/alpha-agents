# Accelerator Ai Hedge Fund — Transcript

**Source:** `webinars/accelerator-ai-hedge-fund.mp4`
**Duration:** 3066.8s (51.1 min)
**Language:** en (prob 1.00)

---

[0.0s - 1.8s] I guess we'll go ahead and get started now.

[1.8s - 3.3s] I appreciate you guys jumping on again.

[3.3s - 4.2s] If you guys have any questions,

[4.2s - 7.2s] just go ahead and just drop it in the chat.

[7.2s - 9.0s] So yeah, we'll dive into it.

[9.0s - 11.4s] So today what we're going to be talking about is how to build

[11.4s - 15.7s] a team of AI trading agents in Cloud Code.

[15.7s - 17.8s] Let me just turn my camera off so you guys can focus.

[22.3s - 26.1s] Without knowing how to code, and we're going to watch

[26.1s - 29.9s] some live agents actually find trades for tomorrow,

[29.9s - 33.0s] for example, and I'll show you how to build your own.

[35.1s - 39.3s] All right, so the main idea here is that there's really a brand

[39.3s - 41.5s] new way to trade.

[41.5s - 44.7s] Okay, so there are two main methods.

[44.7s - 46.2s] One is algorithmic, right?

[46.2s - 48.2s] And then where there's discretionary.

[48.2s - 52.9s] But now there's this new category, which is agentic.

[52.9s - 55.0s] So we'll get into what that means in a second.

[55.0s - 56.8s] But here's my promise to you,

[56.8s - 59.6s] you can build a team of AI trading agents in Cloud Code

[59.6s - 61.1s] that trade for you without knowing,

[61.1s - 62.6s] without needing to know how to code.

[62.6s - 64.0s] You just need the right frameworks.

[64.0s - 66.9s] You need the right patterns and the right skills.

[66.9s - 69.5s] And the skills are literally a Cloud Code skill.

[69.5s - 70.8s] If you're not sure what that means,

[70.8s - 72.2s] I'll explain that in a second.

[72.2s - 74.6s] But once you have those things, it becomes easy, okay?

[74.6s - 75.7s] It's going to look intimidating.

[75.7s - 78.3s] I know Cloud Code can be intimidating.

[78.3s - 80.4s] But as soon as you start using it,

[80.4s - 83.1s] and you realize it's really not that hard, okay?

[83.1s - 86.7s] So what this is like, I'm going to show you,

[86.7s - 89.8s] this is like having a team of professional traders,

[89.8s - 92.0s] like elite traders working for you 24-7,

[92.0s - 93.5s] they never get emotional.

[93.5s - 95.2s] And they're always watching the data

[95.2s - 96.5s] and you don't have to pay them.

[96.5s - 97.5s] You don't have to manage them.

[97.5s - 98.7s] You don't have to do the work.

[98.7s - 101.0s] And you can clone as many as you want, okay?

[101.0s - 103.8s] For example, you can take a proven trader strategy

[104.8s - 107.0s] and turn that into an agent.

[107.0s - 109.3s] One I really liked building recently was Martin Luke.

[109.3s - 112.7s] So Martin Luke, he's a 2025 US investing champion

[112.7s - 115.5s] with a 969% return last year.

[115.5s - 118.8s] And he is very generous with his strategy.

[118.8s - 121.8s] He did like a four-hour trade line interview

[121.8s - 123.2s] where he explains exactly

[123.3s - 124.1s] how he does what he does.

[124.1s - 125.7s] And there's a lot of source material

[125.7s - 126.9s] where you can go and pull that.

[126.9s - 129.7s] So then we can have agents that go and learn that strategy,

[129.7s - 132.7s] back test that strategy, and then we forward test it, right?

[132.7s - 135.5s] So we can do this with any type of trading strategy,

[135.5s - 137.4s] with any timeframe, with any asset.

[137.4s - 140.5s] If a human can do it, then an agent can do it.

[140.5s - 143.2s] So that's the really exciting thing about this.

[143.2s - 145.8s] So before, as I mentioned,

[145.8s - 149.3s] there was really just algorithms.

[149.3s - 151.5s] The old way was just number crunching.

[152.4s - 156.2s] And now we have LLMs, right?

[156.2s - 157.8s] We have intelligence.

[157.8s - 161.1s] And now an agent can read the chart, it can read the news,

[161.1s - 164.0s] and it can use discretion, it can use judgment.

[164.0s - 167.4s] So what made algorithms difficult to work?

[167.4s - 169.5s] They do work, and I'll explain that again in a second,

[169.5s - 172.3s] but there wasn't much judgment, right?

[172.3s - 175.3s] It's like you have a set of if-then conditions.

[175.3s - 177.8s] And they can't, or they have a hard time

[177.8s - 180.1s] weighing different dynamic factors.

[180.1s - 182.8s] But what makes a good discretionary trader

[182.8s - 184.5s] is that they can look at different variables

[184.5s - 186.7s] that are not all just numbers, right?

[186.7s - 188.0s] They might be looking at the news,

[188.0s - 189.6s] or the macroeconomic climate,

[189.6s - 191.8s] and then they're also looking at the technicals,

[191.8s - 193.8s] and they can kind of pattern match

[193.8s - 196.5s] to these different scenarios and weigh things differently.

[196.5s - 198.7s] And that's now what agents can do,

[198.7s - 200.1s] and they're only getting smarter.

[200.1s - 204.1s] Like a year ago, they weren't really as good at trading,

[204.1s - 205.1s] but they're just getting better.

[205.1s - 208.4s] And in the past six months, they crossed this threshold,

[208.4s - 212.1s] where now they're like getting exceptionally good at this,

[212.1s - 213.4s] and they're only gonna get better and better.

[213.4s - 216.1s] So this is a skill you have to learn.

[216.1s - 218.4s] And the best part is again, we can see what they're thinking.

[218.4s - 222.4s] This isn't a black box, we can actually see their reasoning.

[222.4s - 224.5s] So if you guys don't know who I am, my name is Mike Andia.

[224.5s - 228.1s] I was a robotics engineer, he used to work for Boeing.

[228.1s - 230.4s] I did a thesis on modeling financial markets

[230.4s - 232.0s] using mass spring systems.

[232.0s - 234.8s] So I've been obsessed with this type of stuff

[234.8s - 236.0s] for a long time.

[236.0s - 240.3s] I've tried building every type of bot you could think of,

[240.3s - 241.9s] even before there was AI and stuff.

[241.9s - 245.3s] So I would buy hand, try to build crypto gridbots and stuff.

[245.3s - 249.4s] And I actually scraped like 100 million transactions

[249.4s - 251.3s] on the crypto market one time,

[251.3s - 253.3s] and it took a long time as a long project.

[253.3s - 255.2s] But I was trying to find the best crypto trader.

[255.2s - 257.2s] So I was scraping all of that data.

[257.2s - 258.9s] So I've done everything you should really think of

[258.9s - 260.5s] as far as algorithms have gone.

[260.5s - 262.4s] But I was always kind of disillusioned

[262.4s - 265.1s] because I can never felt like I never could crack the code.

[265.1s - 267.0s] I kept trying, like for years,

[267.0s - 268.6s] when I think back to like some of the vacations

[268.6s - 270.8s] that I've been on, I always have a time where I'm,

[270.8s - 273.5s] there's me in the corner on my computer coding,

[273.5s - 275.3s] even though I'm supposed to be having fun on vacation,

[275.3s - 277.8s] I'm always trying to figure this out.

[277.8s - 280.7s] Algorithmic trading is really like a game for hedge funds.

[280.7s - 283.2s] It does work, and you can get it to work,

[283.2s - 285.0s] but it's more of a game of patience.

[285.0s - 287.1s] And you got to have your algorithms, you got to let them run,

[287.1s - 288.6s] they're going to have drawdowns that is what it is,

[288.6s - 290.9s] and you can try to stack the under corelet strategies.

[290.9s - 292.9s] And that's how algorithmic trading works, right?

[292.9s - 295.4s] But then LLMs arrived, right?

[295.4s - 298.1s] This was like three or four years ago,

[298.1s - 300.8s] chat GPD comes out at first, it was just text,

[300.8s - 302.9s] but eventually there was images that you could input.

[302.9s - 303.9s] Maybe you guys have tried this,

[303.9s - 305.7s] where you go into chat GPT or Claude,

[305.7s - 308.1s] and you take a screenshot of your chart,

[308.1s - 310.7s] and you're like, is this a good trade or not?

[310.7s - 312.1s] That's how it all started.

[312.1s - 314.3s] And I was doing this several years ago,

[314.3s - 317.0s] trying to see where's the edge with this thing?

[317.0s - 318.3s] And I would try everything,

[318.3s - 320.4s] and eventually I learned how to use the API,

[320.4s - 324.1s] and I was pulling data from YouTube transcripts,

[324.1s - 326.3s] like Stan Weinstein, I would get his method,

[326.3s - 328.5s] and I would put it in as a system prompt,

[328.5s - 331.6s] and then I would load in a bunch of images,

[331.6s - 336.0s] and I would try to see, can it categorize traits properly?

[336.0s - 337.3s] Is there any edge here?

[337.3s - 338.9s] But at that time, it was really expensive.

[338.9s - 343.9s] I would spend like $25 just to test 100 or so different images.

[344.0s - 345.9s] So if I wanted to test thousands,

[345.9s - 347.9s] it was just not really viable

[347.9s - 350.4s] to really find a strategy that was gonna work.

[351.8s - 354.3s] So fast forward a little bit,

[354.3s - 356.1s] and after doing this for long enough,

[356.1s - 357.8s] testing different things, I realized something.

[357.8s - 359.0s] This is my first breakthrough,

[359.0s - 360.5s] and this is what's called a supervisor.

[360.5s - 362.1s] So this is where you guys should,

[362.1s - 364.9s] I'll try to start dropping in vocabulary to understand.

[364.9s - 366.6s] So a supervisor agent,

[366.6s - 368.1s] and this is where I started, again,

[368.1s - 372.2s] I found the first hints at where the real edge is with this,

[372.2s - 374.3s] is when you take an algorithm,

[374.3s - 376.3s] and you combine it with an LLM.

[376.3s - 379.4s] So for example, let's say you have an algorithm

[379.4s - 381.5s] that finds breakouts.

[381.5s - 384.1s] So you have a if then statement,

[384.1s - 385.8s] you have some kind of code

[385.8s - 388.4s] that's looking for a specific set of conditions,

[388.4s - 390.4s] and says, okay, this is a potential breakout.

[390.4s - 392.9s] Now a regular algorithm would just take all those traits,

[392.9s - 396.5s] but then you layer in a supervisor on top of it.

[396.5s - 398.1s] This is where you have an LLM,

[398.1s - 402.2s] look at that setup, and essentially grade that setup,

[402.2s - 403.8s] using discretion, so using things

[403.8s - 405.9s] that just the number crunching can't see.

[405.9s - 408.6s] So we'll give it images of the charts on multiple timeframes.

[408.6s - 410.9s] We'll give it, let's say, fundamental data.

[410.9s - 414.1s] We'll give it whatever, any kind of data you wanna give it,

[414.1s - 416.1s] you could give it GAM exposure,

[416.1s - 418.2s] you could give it the macroeconomic data,

[418.2s - 421.1s] you could give it other charts or other asset classes

[421.1s - 422.8s] that maybe would give it hints on

[422.8s - 424.1s] if this was a good trade or not.

[424.1s - 427.2s] I'll talk about the sector rotation in a second.

[427.2s - 429.4s] But the point is we take an algorithm

[429.4s - 431.3s] and we layer it with an LLM, okay,

[431.3s - 433.0s] and that's where I really start to see

[433.0s - 435.3s] some edge with this process.

[435.3s - 440.1s] But the second breakthrough came when cloud code came out.

[440.1s - 443.8s] Because now I wasn't just taking a simple LLM process

[443.8s - 445.2s] which is a large language model

[445.2s - 447.1s] with just one snapshot.

[447.1s - 450.6s] I was able to have essentially multiple snapshots

[450.6s - 453.8s] where now you have an agent is looking at things

[453.8s - 456.2s] like it has tools, so it's looking at different charts.

[456.2s - 458.3s] It's pulling and doing its own research.

[458.3s - 459.8s] Then it's making its own decisions

[459.8s - 461.1s] about what tools it wants to use.

[461.1s - 462.7s] So does it wanna go read the news now?

[462.7s - 464.6s] Does it wanna pull economic data?

[464.6s - 467.0s] And it's deciding, okay, it wants to look at the chart.

[467.0s - 469.1s] Again, maybe it wants to look at a different timeframe.

[469.1s - 471.0s] Maybe it wants to look at different indicators.

[471.0s - 473.4s] So it's making its own decisions.

[473.4s - 475.0s] So that's the difference between, let's say,

[475.0s - 478.2s] an automated process and an agent process

[478.2s - 480.6s] is where the agent actually makes its own decisions.

[480.6s - 482.5s] And then yes, it could even place the orders for you.

[482.5s - 484.6s] So this was the next level.

[484.6s - 488.2s] And then the most recent phase is where

[488.2s - 489.4s] we actually put all that together

[489.4s - 492.9s] where the agent manages the whole process for us.

[492.9s - 495.6s] So it's not just point in time decision-making,

[495.6s - 500.3s] but then it's looping so that on whatever interval

[500.3s - 502.6s] we want it to be looking at the chart,

[502.6s - 505.2s] it's or it sets its own alerts as well.

[505.2s - 506.9s] Then it will actually manage the trade.

[506.9s - 507.9s] It will trail at stop.

[507.9s - 509.5s] It will decide, hey, now is a good time to get out

[509.5s - 512.0s] or no, let's actually let this trade play out

[512.0s - 513.9s] and it can help us manage the trade.

[513.9s - 516.2s] So those are like all the levels here.

[516.2s - 518.4s] We have the just starting with an algorithm.

[518.4s - 520.8s] Then we have supervisors, then we have agents

[520.9s - 523.7s] and then we have a fully managed trade.

[523.7s - 527.2s] So in the beginning, this looks complicated.

[527.2s - 528.9s] If you're just getting started with Cloud Code,

[528.9s - 531.3s] it's gonna look like a lot of Lego pieces

[531.3s - 532.3s] all over the floor.

[533.2s - 536.3s] But once we put it together

[536.3s - 538.2s] into one beautiful piece of architecture,

[538.2s - 539.5s] I'm gonna show you what that is,

[539.5s - 541.5s] then you'll see that this is actually something

[541.5s - 543.3s] that makes sense, okay?

[543.3s - 546.2s] It's not that complicated and it's very simple.

[546.2s - 548.9s] And the whole objective here of just like

[548.9s - 550.5s] when you have all these Lego pieces

[550.5s - 552.9s] and you wanna get to this end state

[552.9s - 554.9s] where you have this satisfaction of,

[554.9s - 556.1s] yes, I built the thing,

[556.1s - 558.3s] that's what it feels like when you build an agent,

[558.3s - 559.4s] a trading agent.

[559.4s - 562.9s] We get it to consolidate into one command.

[562.9s - 565.1s] And I'll show you examples of what this looks like,

[565.1s - 567.2s] but this is the goal and this is the most satisfying part.

[567.2s - 568.5s] When you do all the back testing

[568.5s - 570.2s] and you have all the pieces in place

[570.2s - 571.9s] and you have all the scripts and the Python scripts

[571.9s - 574.8s] and the skills documented

[574.8s - 578.7s] and you get it all consolidated into one single line.

[578.7s - 581.5s] And once you have that, all you do

[581.5s - 583.3s] and whatever interval that's every morning you come

[583.3s - 585.8s] into your office and you just run this single command

[585.8s - 587.6s] for whatever agent you wanna run.

[587.6s - 592.1s] And that's where everything gets really fun, actually.

[592.1s - 593.2s] And this is where I am now.

[593.2s - 596.3s] I have a bunch of agents that are all packaged up

[596.3s - 598.2s] like this, that have been tested

[598.2s - 600.8s] and that I'm forward testing and using live.

[600.8s - 602.0s] And this is for the first time

[602.0s - 604.3s] that I'm consistently profitable

[604.3s - 607.6s] and I have near zero time trading now.

[607.6s - 610.5s] I spend all my time enjoying building these things

[610.5s - 612.4s] and I have fun doing the research

[612.4s - 614.7s] and finding out new agents to make,

[614.7s - 617.5s] but I don't have to spend any time trading anymore.

[617.5s - 621.4s] So we can really just build these once and use them forever.

[621.4s - 623.9s] So I wanna show you some examples where actually again,

[623.9s - 625.0s] I'm gonna do it live in a second

[625.0s - 627.1s] to show you them actually running.

[627.1s - 630.4s] But here's a quick example of one that I recently built.

[630.4s - 632.9s] This should be in your course portal, by the way.

[632.9s - 634.2s] Everybody should have access to this

[634.2s - 636.8s] where they can see the sector rotation breakout build.

[636.8s - 639.4s] You can see my entire process where I,

[639.4s - 642.0s] I didn't even really know how it was gonna end.

[642.0s - 645.4s] I documented the whole experience of finding the edge

[645.4s - 647.9s] first with an algorithm, then we turn it agentic.

[647.9s - 649.3s] So that would make more sense when you watch the video.

[649.3s - 652.4s] But essentially what this one does is it first,

[652.4s - 654.4s] it ranks the sectors.

[654.4s - 657.6s] So it ranks the 11 market sectors by money flow

[657.6s - 659.2s] at that point in time.

[659.2s - 662.4s] And then it has a blind trader agent.

[662.4s - 665.4s] It reads the charts, we anomalize the charts.

[665.4s - 666.6s] I'll explain what that means later.

[666.6s - 668.5s] Basically we remove any kind of hints

[668.5s - 671.2s] so that the agent doesn't know what ticker it is.

[671.2s - 673.0s] And then we allow the ticker, sorry,

[673.0s - 674.9s] we allow the agent to make decision

[674.9s - 676.8s] about the conviction on that trade.

[676.8s - 678.9s] And it's doing this over 90 different stocks.

[678.9s - 681.5s] It's scanning, looking for fresh breakouts.

[681.5s - 683.7s] And then it determines the entry point,

[683.7s - 688.0s] the buy point, or rather the target and the stop loss.

[688.0s - 689.4s] Okay, so this is a sector rotation.

[689.4s - 690.5s] I'm gonna do this live in a second

[690.5s - 692.4s] so I can actually see how this works.

[692.4s - 695.3s] This is another agent that I built a little while ago.

[695.3s - 696.6s] This is one of my favorites.

[696.6s - 700.2s] It combines value investing with technical analysis.

[700.2s - 704.0s] And that's where I found these agents have so much edge

[704.0s - 705.9s] because they're really good at understanding

[705.9s - 707.4s] like first principles thinking.

[707.4s - 710.3s] But then when you combine that with technical analysis,

[710.3s - 713.8s] that's right now that's one of my best performing strategies

[713.8s - 717.0s] is really leveraging the intelligence of these things.

[717.0s - 721.2s] This is Manish Pabrai and he is one of the,

[721.2s - 722.7s] I guess you could say an expert investor.

[722.7s - 723.5s] Let's call him that.

[723.5s - 725.9s] He's with friends with Warren Buffett and things like that.

[725.9s - 727.9s] And what I did is I took his process.

[727.9s - 730.6s] I took his transcript from one of his videos

[730.6s - 732.9s] and I thought, hey, can we turn this into a process

[732.9s - 734.1s] that an agent can use?

[734.1s - 737.9s] So what it does is it scans the latest 13F filings

[737.9s - 742.0s] for a value, basically it's looking for top value stocks.

[743.0s - 746.4s] And it's looking for things like low PE, low BE, high,

[746.4s - 748.9s] free cash flow, things like that.

[748.9s - 751.2s] And then it's looking at multiple timeframes.

[751.2s - 753.6s] It actually takes images of the charts.

[753.6s - 754.8s] It scans them.

[754.8s - 758.9s] It runs a two by four test of basically it has five signals

[758.9s - 760.2s] that it's looking for.

[760.2s - 763.3s] And then it outputs this thesis for you

[763.3s - 764.4s] that a 10 year old could read.

[764.4s - 766.7s] That's what I love about this is it makes it so simple

[766.7s - 768.6s] to understand if this is a good investment.

[768.6s - 770.4s] But then it also looks at charts, like I said,

[770.4s - 772.7s] and it tries to find if this is a good entry point as well.

[772.7s - 776.0s] So it's combining technicals with fundamentals.

[776.0s - 777.5s] And then there's, and again, I'm gonna show you

[777.5s - 778.8s] these live in a second.

[778.8s - 780.5s] This one, the third, this is the last one,

[780.5s - 782.5s] is the insider scout.

[782.5s - 784.7s] What this one does is, I don't know if you guys

[784.7s - 787.1s] are aware of Open Insider, but it's a website

[787.1s - 790.6s] that has the SEC form for insider trading.

[790.6s - 794.6s] And you can basically see when executives are placing,

[794.6s - 797.0s] are buying their own stock or selling their own stock.

[797.0s - 799.6s] Okay, now it does take some discretion to know,

[799.6s - 801.2s] okay, who's the person buying the stock?

[801.2s - 803.5s] Is this somebody who, this is a meaningful purchase

[803.5s - 804.3s] or not?

[804.3s - 805.3s] And that's where the agents excel.

[805.3s - 807.6s] And then they take that, they combine that

[807.6s - 809.1s] with technical analysis.

[809.1s - 810.6s] They do research on the people buying,

[810.6s - 812.3s] they do research on the companies.

[812.3s - 814.1s] And then we have, we're looking for a catalyst

[814.1s - 815.5s] plus the technicals.

[815.5s - 817.2s] So that's the insider scout.

[817.2s - 819.7s] So these are just examples of different agents

[819.7s - 823.3s] that you can build, but ideally you see that this is a process

[823.3s - 826.9s] that combines not just number crunching, right?

[826.9s - 829.2s] We have number crunching in there, right?

[829.2s - 830.9s] We have a scanner that's built in,

[830.9s - 832.5s] we have technicals that are built in,

[832.5s - 836.6s] but there's also that fundamental aspect of it as well.

[836.6s - 842.2s] So let me go ahead and show you some examples of this now.

[842.2s - 843.9s] So I'll go ahead and basically,

[843.9s - 848.9s] I'm gonna go forward slash sector rotation breakouts.

[850.0s - 852.1s] And we'll see that this is gonna start running

[852.1s - 852.9s] the entire process.

[852.9s - 854.9s] Now I don't have to do any coding here.

[854.9s - 857.9s] I don't have to know how this thing works.

[857.9s - 861.4s] I'm gonna go ahead and do real time in order to run this.

[861.4s - 862.2s] Now in order to build this,

[862.2s - 866.9s] obviously it takes some technical understanding,

[866.9s - 868.6s] but that's what I'm gonna show you how to do.

[868.6s - 871.1s] I'm gonna give you the skill sets to be able to do this

[871.1s - 872.0s] and it's not that complicated

[872.0s - 874.5s] in what you have the frameworks.

[874.5s - 875.6s] So it's running right now,

[875.6s - 878.3s] it's gonna start pulling the scans.

[878.3s - 879.2s] And then once it gets to scans,

[879.2s - 881.4s] it will actually make, so here's the scan outputs

[881.4s - 882.2s] that we're getting,

[882.2s - 884.4s] then it's gonna actually take images of the charts

[884.4s - 885.9s] and it's gonna do the analysis.

[885.9s - 890.5s] Okay, here's another one I'm gonna run in parallel,

[890.5s - 891.4s] value investor,

[892.7s - 897.5s] and then I'll also run the insider scout.

[897.5s - 898.7s] Okay.

[898.7s - 900.0s] So these are gonna run,

[900.0s - 902.5s] I have a demo because this takes a few minutes

[902.5s - 903.6s] and you can see we can pick,

[903.6s - 905.2s] do we wanna look for positional trades,

[905.2s - 906.2s] one of the first swing trades?

[906.2s - 907.9s] So these are all things that you can program in.

[907.9s - 910.1s] You can have a literally set of questions

[910.1s - 912.9s] that you wanted to ask you as a user every time.

[912.9s - 914.7s] And then it's as simple as that,

[914.7s - 916.3s] there's you can program in the questions,

[916.3s - 917.1s] you answer the questions,

[917.1s - 919.8s] and then it goes and it does its thing, right?

[919.8s - 923.2s] So here we're looking for the insider trading.

[923.2s - 925.6s] What I also found is that when you combine agents,

[925.6s - 928.5s] if I combine the insider scout and the VIC,

[928.5s - 929.7s] they get even better.

[929.7s - 932.7s] So you can also figure out which ones combine well,

[932.7s - 933.9s] and we'll talk about that later.

[933.9s - 934.7s] So this is running,

[934.7s - 936.7s] I'm gonna show you a quick demo

[936.7s - 939.9s] of what it looks like when you have this tied

[939.9s - 942.6s] to an actual user interface.

[943.7s - 945.1s] And that's part of the process is,

[945.1s - 946.7s] we always wanna tie our agents

[946.7s - 949.3s] to something that we can visually see, right?

[950.9s - 953.9s] Okay, so this is the agent scanning right now.

[953.9s - 956.0s] And now we're actually gonna be able to see visually

[956.0s - 958.9s] what it's finding and what it's actually,

[958.9s - 960.7s] why it's making those decisions, right?

[960.7s - 961.7s] And we have all these different agents

[961.7s - 963.2s] with the sector rotation running,

[964.2s - 967.1s] value-messer, these are running,

[967.1s - 969.6s] and we'll let them, and then here's this insider scout.

[969.6s - 972.5s] So you see this one found five trades, this one found three.

[972.5s - 975.0s] So we can look into it and we can,

[975.0s - 976.7s] again, we wanna be able to read

[976.7s - 978.7s] why is it making that decision?

[978.7s - 979.8s] This isn't just a black box,

[979.8s - 982.4s] we wanna be actually understand the decision that it's making.

[982.4s - 984.3s] We can then visually see the chart

[984.3s - 987.0s] and visually see like why it marked the chart the way it did,

[987.0s - 987.9s] right?

[987.9s - 988.7s] And here are a bunch of different breakouts

[988.7s - 990.0s] that happened recently.

[990.0s - 992.2s] This one you can see actually did it really well.

[992.2s - 994.5s] See, had a great breakout here.

[994.5s - 997.2s] So that's one example here is the value-messer.

[998.3s - 1000.7s] Again, the main idea is where we can read in,

[1000.7s - 1004.5s] why is this a great investment or why is this a great trade, right?

[1004.5s - 1006.5s] So each one will give you a thesis,

[1006.5s - 1009.1s] it will give you its own way of marking up the chart.

[1009.1s - 1011.6s] Whatever that agent specializes in,

[1011.6s - 1013.7s] you can have it show those particular indicators.

[1013.9s - 1016.3s] You can have the chart show you whatever you want it to show you.

[1016.3s - 1018.8s] This is just an example of these agents, right?

[1018.8s - 1022.1s] But the point is you can make this as customized as you want,

[1022.1s - 1024.3s] you can have it highlight and explain

[1024.3s - 1026.7s] whatever you wanna see the here, right?

[1027.7s - 1031.2s] So then we can look at the insiders as well.

[1031.2s - 1035.7s] Okay, so these are running out.

[1035.7s - 1039.0s] Now let's look at the, see if we've got an actual response here.

[1039.0s - 1041.0s] So here's the sector, sector rotation breakout.

[1041.0s - 1043.1s] So these are the trades that is saying

[1043.1s - 1045.3s] are great for tomorrow.

[1045.3s - 1049.3s] See if the value-investor is coming up with anything now.

[1050.5s - 1052.2s] And I'll explain this later,

[1052.2s - 1056.1s] but you can also attach this to your broker, right?

[1056.1s - 1058.6s] Now that's like you gotta do that safely

[1058.6s - 1060.2s] and there's a safe way to do it obviously,

[1060.2s - 1063.8s] but I'm gonna do forward slash place orders.

[1063.8s - 1068.6s] And I'm gonna say let's take the two trades

[1068.6s - 1073.6s] and I'll say max risk, let's just say $100, okay.

[1074.6s - 1077.3s] So now it's gonna instantly place these orders

[1077.3s - 1079.9s] on my account with a stop loss and all that.

[1079.9s - 1081.0s] And obviously you can program,

[1081.0s - 1083.7s] this is just another, again, forward slash command

[1083.7s - 1087.1s] that we can program into however we want it to work.

[1087.1s - 1089.8s] We can, whatever type of orders you want to be placed,

[1089.8s - 1092.4s] however you want it, you can also give it additional parameters

[1092.4s - 1094.4s] or again, that's fully customizable.

[1094.4s - 1096.8s] But the point is you consolidate everything

[1096.8s - 1099.1s] into these little commands like this

[1099.1s - 1100.7s] and you can see how easy this becomes, right?

[1100.7s - 1102.2s] I can run any agent I want

[1102.2s - 1105.7s] in just one little phrase and I can go ahead

[1105.7s - 1107.5s] and set these trades up.

[1107.5s - 1110.3s] And they just end up asking me simple questions like this

[1110.3s - 1111.2s] and it's that simple.

[1111.2s - 1114.3s] You can also do this from your phone, remote control

[1114.3s - 1116.8s] and you can run these agents from your phone as well.

[1116.8s - 1119.2s] And then just not to get too complicated too fast,

[1119.2s - 1120.5s] but you can also loop these agents.

[1120.5s - 1124.5s] So I can say loop every one hour.

[1124.5s - 1126.7s] And now these agents are gonna run every hour,

[1126.7s - 1128.2s] you can run them every five minutes.

[1128.2s - 1130.9s] So you can kind of see how these can become,

[1130.9s - 1133.0s] once you get this process consolidated,

[1133.0s - 1135.2s] it can start being automated as well.

[1135.2s - 1137.3s] And these, you don't have to have them placing trades.

[1137.3s - 1139.1s] I'm doing that here, just an example.

[1139.1s - 1143.2s] You see the orders placed, but you could just have this set up

[1143.2s - 1144.4s] as an alert.

[1144.4s - 1146.8s] So the agent's job will be, hey,

[1146.8s - 1149.3s] send me a message on WhatsApp or message in Slack

[1149.3s - 1152.2s] or Discord, wherever you want that message to go.

[1152.2s - 1155.5s] So the agent can be studying the chart every minute

[1155.5s - 1157.6s] if you want, watching it all the time.

[1157.6s - 1160.4s] And as soon as that agent sees a potential opportunity,

[1160.4s - 1161.8s] you get that message on your phone

[1161.8s - 1164.8s] and the agent explains exactly why it sees that opportunity

[1164.8s - 1166.7s] in the way that you like to see the trade setup,

[1166.7s - 1169.9s] it grades it for you, and that's the whole process.

[1169.9s - 1172.2s] So you can see there's levels here of automation.

[1172.2s - 1173.5s] It doesn't have to be,

[1173.5s - 1175.3s] I'm gonna get into that in a second.

[1175.3s - 1177.9s] This doesn't have to be something that is completely automated.

[1177.9s - 1181.2s] You can be in as much control as you want, okay?

[1181.2s - 1183.2s] So that's what I call co-pilot agent,

[1183.2s - 1186.8s] where it does the majority of the heavy lifting, right?

[1186.8s - 1190.8s] So it's not necessarily, like you just saw,

[1190.8s - 1192.4s] it could place a trade if you want,

[1192.4s - 1194.2s] but it could just filter things down,

[1194.2s - 1196.8s] like you saw as well, it filtered it down

[1196.8s - 1199.1s] to just a handful of trades, right?

[1199.1s - 1201.3s] So rather than me having a look through 100 charts,

[1201.3s - 1203.1s] now I'm just looking at three charts

[1203.1s - 1204.9s] and I can read why these are good opportunities

[1204.9s - 1207.1s] and I can go and spend five minutes

[1207.1s - 1209.4s] looking at the things that actually matter,

[1209.4s - 1211.2s] rather than my entire day,

[1211.2s - 1212.8s] looking at a bunch of charts that weren't great

[1212.8s - 1214.0s] to begin with, right?

[1214.0s - 1216.0s] So that's what this is all about.

[1216.0s - 1220.3s] It's really consolidating this into a simple process

[1220.3s - 1222.5s] and managing your attention, right?

[1222.5s - 1223.5s] And this is again, just showing,

[1223.5s - 1225.3s] you could also do forward slash manage trade,

[1225.3s - 1227.0s] where it will look at all your positions

[1227.0s - 1229.3s] and it will go and deploy each agent

[1229.3s - 1232.1s] and manage them on whatever time interval that you want.

[1233.1s - 1234.9s] So again, it protects your attention.

[1234.9s - 1237.3s] Your most valuable asset becomes your attention, right?

[1237.3s - 1241.0s] Because now you no longer have to be doing so many things.

[1241.0s - 1243.0s] The agents are gonna do the work for you,

[1243.0s - 1244.4s] give you the best opportunities

[1244.4s - 1247.1s] and then you can just spend the least amount of time

[1247.1s - 1249.5s] on the most important opportunities

[1249.5s - 1250.7s] and find those best setups.

[1250.7s - 1252.8s] So it's like a curation and filtration process,

[1252.8s - 1255.0s] specifically built for your trading style.

[1255.0s - 1257.1s] And again, if you don't have a trading style,

[1257.1s - 1259.0s] you can go and find those expert traders,

[1259.0s - 1260.7s] like I showed you earlier.

[1260.7s - 1261.5s] You can find people,

[1261.5s - 1263.2s] you can find strategies that already work

[1263.2s - 1264.5s] and turn them into agents.

[1265.8s - 1267.3s] Okay, so now you might be thinking,

[1267.3s - 1269.0s] how do you know an agent works?

[1269.0s - 1271.5s] We're gonna back test our agents.

[1271.5s - 1274.6s] So this is something that I'm gonna teach you guys.

[1274.6s - 1278.3s] And the way that we back test is with a,

[1278.3s - 1280.6s] what I call a sandbox.

[1280.6s - 1285.2s] So back testing an algorithm is pretty easy.

[1285.2s - 1287.8s] It's just an if then statements run it on some back tests.

[1287.8s - 1291.2s] Back testing an agent is a bit more complicated,

[1291.2s - 1294.4s] but I've packaged it and again into a simple command.

[1294.4s - 1297.5s] And what we do is we essentially build

[1297.5s - 1299.0s] what's called a data harness.

[1299.0s - 1301.4s] So we take the data, we put it in a sandbox

[1301.4s - 1303.3s] and we allow that agent to only look at the data

[1303.3s - 1305.3s] in the sandbox and then make its decisions

[1305.3s - 1306.2s] and work through that.

[1306.2s - 1307.6s] So there's ways to do that

[1307.6s - 1310.5s] where we can actually back test our agents.

[1310.5s - 1313.2s] And then what we can do is we'll forward test the agent, right?

[1313.2s - 1316.3s] So then we validate, hey, this idea has legs.

[1316.3s - 1317.9s] Now let's forward test it

[1317.9s - 1320.5s] and just basically have the agent paper trade.

[1320.5s - 1321.3s] And once we see that,

[1321.3s - 1322.7s] then we can start adding size to our

[1322.7s - 1324.9s] and actually trading with the agent.

[1324.9s - 1326.7s] Okay, so do you need to be technical?

[1327.7s - 1329.0s] No, as long as you can do this,

[1329.0s - 1331.2s] you can use agents, right?

[1331.2s - 1333.0s] I'm gonna show you, I'm gonna build,

[1333.0s - 1334.8s] I've already built the infrastructure, right?

[1334.8s - 1337.3s] So I'm gonna give you the skills

[1337.3s - 1339.5s] that literally they're called skills, their files,

[1339.5s - 1341.8s] what you just saw that forward slash commands.

[1341.8s - 1343.6s] These are called cloud code skills

[1343.6s - 1346.2s] and they're packaged up so that it's gonna,

[1346.2s - 1348.0s] does the heavy lifting for you?

[1348.0s - 1352.8s] So you don't have to know how to do all these pieces.

[1352.8s - 1354.8s] And again, as you just saw,

[1354.8s - 1356.5s] we do run a forward slash command

[1356.5s - 1358.0s] and we can get tomorrow set up.

[1358.0s - 1360.0s] And that was just on the daily timeframe.

[1360.0s - 1362.3s] You can do this on hourly timeframe,

[1362.3s - 1364.0s] five minute time, whatever timeframe you want to do it on,

[1364.0s - 1365.8s] you can run that command as much as you want.

[1365.8s - 1369.0s] The only constraint to that is how much tokens

[1369.0s - 1371.7s] is being used by your agent.

[1371.7s - 1374.1s] And you can just get a max account for cloud.

[1374.1s - 1376.6s] I use a max account and I have more than enough tokens.

[1377.7s - 1378.8s] So will this work for me?

[1378.8s - 1380.5s] Some people use prop firms

[1380.5s - 1382.3s] or different brokers, things like that.

[1382.3s - 1384.8s] At the end of the day, this is simply a tool, right?

[1384.8s - 1389.2s] So you don't have to connect this to your,

[1389.2s - 1391.6s] this doesn't have to be automated trading, right?

[1391.6s - 1394.3s] It's just gonna be filtering trades for you.

[1394.3s - 1396.4s] You'll get the trade and you can manually place your order.

[1396.4s - 1399.0s] So no matter what account you're using,

[1399.0s - 1400.5s] no matter what broker you're using,

[1400.5s - 1403.3s] no matter what prop firm you're using, you can do this.

[1403.3s - 1405.4s] Now, some of you might be,

[1405.4s - 1407.4s] hey, I actually want to be automated.

[1407.4s - 1409.0s] Then obviously you're gonna need prop

[1409.0s - 1410.8s] from the allows for automation

[1410.8s - 1413.1s] or you're gonna need a broker that has an API

[1413.1s - 1413.9s] that you can access.

[1413.9s - 1415.4s] So there's some different levels of automation here,

[1415.4s - 1417.1s] but at the end of the day,

[1417.1s - 1419.0s] anybody can use this on any account

[1419.0s - 1421.0s] because you can think of it's like a tool, right?

[1421.0s - 1423.5s] That doesn't have to plug directly into your broker or anything.

[1424.9s - 1427.0s] Okay, so I just explained that.

[1427.0s - 1428.9s] So the moment, again, the idea here is the moment

[1428.9s - 1430.2s] you find a setup, it will alert you

[1430.2s - 1432.4s] and then you can go and place your trades.

[1432.4s - 1435.0s] And you get an alert like this wherever you'd want to get it.

[1435.0s - 1437.4s] Here's a potential trade, it would show you the reasoning,

[1437.4s - 1440.0s] you can click on it and you can understand like how it works, right?

[1440.0s - 1442.1s] So whether that's WhatsApp or I could show you

[1442.1s - 1446.8s] how to connect it to wherever you wanna get an alert.

[1446.8s - 1448.9s] Okay, so what about funded accounts?

[1448.9s - 1450.3s] Can it pass a challenge?

[1450.3s - 1452.3s] And here's one of the things that's really interesting

[1452.3s - 1457.3s] is you can build an agent that fully understands your proffirms.

[1458.0s - 1460.2s] So again, this is for people who use funded accounts

[1460.2s - 1463.3s] that fully understands the rules for your proffirm, right?

[1463.3s - 1466.6s] So there's very specific rules.

[1466.6s - 1468.0s] You can't have a certain amount of drawdown,

[1468.0s - 1469.9s] you can't have a certain amount of losses each day

[1469.9s - 1473.2s] and your wins even have to be within a certain,

[1473.2s - 1476.0s] what they're looking for is very reliable trading, right?

[1476.0s - 1478.4s] So you can build your agent and back test it

[1478.4s - 1481.3s] to make sure it would pass the challenge

[1481.3s - 1484.3s] and to make sure that it would actually get paid out, right?

[1484.3s - 1489.3s] So the agent will study the criteria for whatever firm you're using

[1490.3s - 1491.6s] and then it will learn that.

[1491.6s - 1494.8s] And then as it's back to, as we're back testing it,

[1494.8s - 1498.2s] it will run its results across the criteria

[1498.2s - 1500.9s] and it will understand what actually success is

[1500.9s - 1504.2s] and it will train it to learn how to trade the right way

[1504.2s - 1507.0s] for that particular, for that particular proffirm, right?

[1507.0s - 1509.5s] So that's, you can build, the point is you can do this

[1509.5s - 1511.4s] for proffirm as you can do this for any kind of trading.

[1511.4s - 1513.7s] If a human can do it, an agent can do it.

[1513.7s - 1515.0s] And yeah, we're gonna do a whole series

[1515.0s - 1517.7s] specifically on proffirms and funded accounts

[1517.7s - 1518.6s] and things like that.

[1518.6s - 1520.7s] It's something I'm really interested in diving deep

[1520.7s - 1523.2s] into like specifically future stage trading.

[1523.2s - 1525.9s] And yeah, I think that there's a lot of exciting agents

[1525.9s - 1529.1s] that we can build there.

[1529.1s - 1533.0s] Okay, so we talked about building some different agents,

[1533.0s - 1537.0s] but the main idea here is that we don't want to just have

[1537.0s - 1540.0s] one agent that's the start, it's not the goal.

[1540.1s - 1543.6s] Once you trust one agent, we want to build the next one, right?

[1543.6s - 1546.6s] And by the way, guys, I see some people in the chat.

[1546.6s - 1548.6s] I'll ask you a question, I'll answer this in a second.

[1548.6s - 1551.4s] But what we want to do here is we want to build

[1551.4s - 1554.5s] multiple agents that are uncorrelated.

[1554.5s - 1556.6s] I don't know if you guys know who Ray Dalio is,

[1556.6s - 1560.0s] but he was, I think he was like the founder or CEO

[1560.0s - 1562.4s] of Bridgewater, which was one of the most successful hedge funds.

[1562.4s - 1565.7s] And he says the Holy Grail of investing is

[1565.7s - 1568.0s] uncorrelated diversification, right?

[1568.0s - 1570.4s] So it's not about having a lot of agents,

[1570.4s - 1573.8s] it's about having the right number of agents

[1573.8s - 1575.5s] that are uncorrelated.

[1576.5s - 1577.9s] So that's the whole game here.

[1577.9s - 1580.3s] And once we're able to start getting,

[1580.3s - 1583.0s] we can back test our agents, then we can forward test them.

[1583.0s - 1585.2s] We can actually get their results.

[1585.2s - 1588.5s] We can compare their equity curves and their strategies

[1588.5s - 1590.1s] and make sure they're uncorrelated.

[1590.1s - 1592.6s] There's no point having agents that are correlated.

[1592.6s - 1595.2s] They're, when they lose, they all lose together.

[1595.2s - 1597.5s] That's not great, we're gonna not have a great,

[1597.5s - 1600.1s] that's gonna, the whole point, what we're trying to do

[1600.1s - 1603.4s] is minimize our drawdown and maximize our returns, right?

[1603.4s - 1606.8s] And we can do that by having uncorrelated strategies.

[1606.8s - 1610.0s] And this is especially effective for prop firms

[1610.0s - 1612.8s] and things like that, because what they essentially want

[1612.8s - 1617.7s] to see is a very small drawdown, and this is how you do it.

[1617.7s - 1619.9s] So we're gonna spend time specifically

[1619.9s - 1624.4s] on developing agents that are uncorrelated.

[1624.4s - 1625.9s] And again, this is just an example.

[1625.9s - 1628.4s] Here are several different equity curves, right?

[1628.4s - 1631.7s] You can see a lot of variance, and they can all have

[1631.7s - 1635.5s] a positive edge, ideally each strategy has a positive edge,

[1635.5s - 1636.6s] but they have a lot of variance,

[1636.6s - 1638.2s] some of them have drawdowns where the other ones,

[1638.2s - 1640.0s] don't have drawdowns, that's what you want.

[1640.0s - 1642.6s] One is doing well while the other one's not doing so well.

[1642.6s - 1647.6s] And then the combined uncorrelated composite, I should say,

[1649.8s - 1652.4s] of your portfolio looks much smoother

[1653.9s - 1655.3s] when you combine uncorrelated strategies.

[1655.3s - 1657.5s] So that's the whole idea.

[1657.5s - 1660.5s] Cool, so hopefully, I know there's a lot.

[1660.5s - 1663.0s] I'm gonna get into the questions here in a second.

[1663.0s - 1665.1s] All right, so I'm really excited to dive in

[1665.1s - 1667.8s] and show you something that I've been building.

[1667.8s - 1670.9s] And I essentially took everything and broke this down

[1670.9s - 1673.5s] into a very simple process that you can do.

[1673.5s - 1677.3s] And you can build your first agent with me live, okay?

[1677.3s - 1680.2s] So if that's cool, I'll go ahead and share it now.

[1680.2s - 1683.2s] Now, it's called the Trading Agent Accelerator,

[1683.2s - 1684.5s] and it's where you'll be able to build

[1684.5s - 1686.6s] your first trading agent.

[1686.6s - 1688.2s] And here's exactly what we're gonna do

[1688.2s - 1690.0s] as we build it together.

[1690.0s - 1692.1s] There's a four-step process.

[1692.1s - 1693.7s] You can do it even in 30 days

[1693.7s - 1696.6s] if you go through all the material quick enough.

[1696.6s - 1697.7s] And here's exactly what we're doing.

[1697.7s - 1700.9s] So step number one is we set up and find an edge.

[1700.9s - 1703.3s] Okay, this is where we use what we call the backtest lab

[1703.3s - 1705.7s] where you're gonna get fluent in clogged code,

[1705.7s - 1707.1s] and then you're gonna pick a strategy

[1707.1s - 1708.5s] and you're gonna backtest it.

[1708.5s - 1710.9s] Using our algorithms and our processes,

[1710.9s - 1713.3s] you'll be able to find an edge very quickly,

[1713.3s - 1714.5s] and then you'll take that edge

[1714.5s - 1715.9s] and we'll bring it into our next step,

[1715.9s - 1718.5s] which is we're gonna build a proven agent.

[1718.5s - 1721.7s] So it's gonna turn your winning strategy, your algorithm,

[1721.7s - 1723.0s] into an agent.

[1723.0s - 1724.7s] So it's gonna enhance the algorithm.

[1724.7s - 1725.9s] It's gonna make it much smarter.

[1725.9s - 1727.9s] So we're gonna add judgment and discretion

[1727.9s - 1729.2s] on top of the algorithm,

[1729.2s - 1730.2s] and you're gonna get that as well.

[1730.2s - 1731.7s] It's called the Supervisor Lab.

[1731.7s - 1734.2s] Then we're gonna start testing it, moving forward.

[1734.2s - 1735.0s] We're gonna have every single day,

[1735.0s - 1737.0s] we're gonna have your agent running live.

[1737.0s - 1740.1s] We're just gonna be paper trading in the beginning, okay?

[1740.1s - 1741.5s] And this is where we're gonna be using

[1741.5s - 1743.3s] our automated trading platform.

[1743.3s - 1744.3s] So you can just go ahead.

[1744.3s - 1745.1s] You're gonna have the software

[1745.1s - 1747.8s] plug in your agents and start testing them right away.

[1747.8s - 1750.1s] Then the four step is gonna automate everything,

[1750.1s - 1753.7s] and we're gonna start stacking on more agents, okay?

[1753.7s - 1755.2s] And you can also just set it up

[1755.2s - 1756.6s] so you get alerts onto your phone.

[1756.6s - 1758.7s] So it doesn't have to be connected

[1758.7s - 1760.5s] to your broker or anything like that.

[1760.5s - 1762.1s] As I mentioned, first step,

[1762.1s - 1764.0s] we're gonna set up and find an edge.

[1764.0s - 1766.1s] And again, this is where you're just gonna get very fluid

[1766.1s - 1766.9s] in Cloud Code.

[1766.9s - 1768.4s] So I'm gonna break everything down for you.

[1768.4s - 1769.8s] If you're not familiar with Cloud Code,

[1769.8s - 1771.0s] it's gonna be very simple.

[1771.0s - 1774.1s] I've taken people who have no idea how to use Cloud Code.

[1774.6s - 1776.9s] And within one hour, get really comfortable.

[1776.9s - 1777.7s] So we're gonna go through that.

[1777.7s - 1778.8s] We're gonna pick your strategy

[1778.8s - 1780.3s] and we're gonna back test it.

[1780.3s - 1781.7s] So you'll have plenty of strategies.

[1781.7s - 1784.1s] You can even find a strategy from a YouTube video

[1784.1s - 1785.5s] or anything like that,

[1785.5s - 1788.5s] and you can start testing them, okay?

[1788.5s - 1789.9s] Next step, again, as I mentioned,

[1789.9s - 1792.1s] we're gonna build the proven agent around this.

[1792.1s - 1794.5s] As we take your strategy and we turn it into an agent,

[1794.5s - 1797.4s] we sanitize the data, we package it into a skill,

[1797.4s - 1799.4s] and all of that is gonna be done for you.

[1799.4s - 1802.8s] We have a simple process called our supervisor lab,

[1802.8s - 1805.1s] where it's gonna set up a supervisor agent for you.

[1805.1s - 1808.0s] You just gotta follow the simple steps, okay?

[1808.0s - 1809.5s] Then we're gonna forward test it,

[1809.5s - 1812.5s] and again, you're gonna get our automated trading platform.

[1812.5s - 1814.1s] So you're gonna have software to help you do this.

[1814.1s - 1816.5s] You're gonna import your back test

[1816.5s - 1818.4s] and your agents right in there.

[1818.4s - 1820.2s] So you'll be ready to go.

[1820.2s - 1821.5s] We have everything made for you.

[1821.5s - 1825.5s] You can jump in and start forward testing your agents.

[1825.5s - 1826.9s] Then we're gonna automate everything.

[1826.9s - 1829.5s] So it just runs, even if you're not at your computer,

[1829.5s - 1832.5s] it's running all the time, and then you can set it up.

[1832.5s - 1834.3s] So it sends you an alert,

[1834.3s - 1836.5s] and then you can decide what you wanna do with that trade,

[1836.5s - 1838.7s] or you can, if you'd like to connect it to your broker,

[1838.7s - 1840.1s] of course, we'd start with just paper trading,

[1840.1s - 1842.0s] things like that, so you can actually have it

[1842.0s - 1844.2s] happening through an API, okay?

[1844.2s - 1846.5s] So that's the trading agent accelerator.

[1846.5s - 1850.1s] It's a step-by-step guide to help you build your first agent.

[1850.1s - 1852.3s] You're gonna go from zero to your first agent

[1852.3s - 1854.2s] in as little as 30 days, okay?

[1854.2s - 1856.5s] You'll have access to that program for three months,

[1856.5s - 1857.7s] so you'll have access to me.

[1857.7s - 1859.3s] We're gonna be building it together.

[1859.3s - 1862.1s] And as you learn, you'll be able to stack on new agents

[1862.1s - 1863.3s] and build different types of things.

[1863.3s - 1865.5s] So that's the whole point of the program,

[1865.5s - 1867.3s] but we're gonna go through all those steps together.

[1867.3s - 1869.8s] Again, as I mentioned, we're gonna be including

[1869.8s - 1872.5s] these additional pieces of software, essentially,

[1872.5s - 1873.5s] and skills that you're gonna be getting.

[1873.5s - 1874.9s] So you're gonna get the back-to-slab.

[1874.9s - 1876.1s] It's not just the training.

[1876.1s - 1877.6s] You're also getting these things that are gonna be really

[1877.6s - 1879.7s] helpful and do the process with you.

[1879.7s - 1881.5s] So you'll be able to make sure you get that first strategy

[1881.5s - 1882.3s] back-aset.

[1882.3s - 1883.5s] There won't be any look-ahead bias.

[1883.5s - 1885.3s] We have all of our software that makes sure

[1885.3s - 1887.5s] there's no problems in your code,

[1887.5s - 1890.4s] and that you are in fact finding a viable strategy

[1890.4s - 1892.2s] as you can do that very quickly.

[1892.2s - 1893.7s] The next step is the agent lab,

[1893.7s - 1897.3s] where we build your supervisor agent,

[1897.3s - 1900.3s] that agent is gonna be where we take a proven algorithm,

[1900.3s - 1903.0s] and we put an agent on top of it to supervise

[1903.0s - 1905.9s] and improve the efficiency of that algorithm.

[1905.9s - 1908.0s] So that is included, as I mentioned,

[1908.0s - 1910.1s] and then you're also getting the automated training platform,

[1910.1s - 1911.7s] the software that runs the agents,

[1911.7s - 1914.0s] where you can build everything and slot them right in

[1914.0s - 1916.2s] so that you can just get connected right away

[1916.2s - 1918.3s] and hit deploy and your agents will be live.

[1918.3s - 1920.2s] Now, as I mentioned, it'll be building this live with me.

[1920.2s - 1921.3s] So I'm gonna have live calls.

[1921.3s - 1923.8s] I even have office hours where you can talk to me one-on-one,

[1923.8s - 1925.1s] where we can look at your agents,

[1925.1s - 1927.5s] whatever help you need and also be doing lessons,

[1927.5s - 1929.9s] so you can constantly improve the quality of your agents.

[1929.9s - 1932.5s] And again, you're gonna be doing that with me live, okay?

[1932.5s - 1935.3s] Now, next we wanted to include lots of bonuses

[1935.3s - 1937.3s] so that you can get started even faster.

[1937.3s - 1938.9s] So if you enroll in the next few days,

[1938.9s - 1940.3s] you'll have access to these bonuses.

[1940.3s - 1942.7s] Now, I do wanna mention that these bonuses do expire.

[1942.7s - 1944.2s] So everything else I just mentioned,

[1944.2s - 1945.6s] that's part of the core program,

[1945.6s - 1948.3s] but these actually do expire the next couple of days.

[1948.3s - 1950.1s] So here's what you're gonna get on top of everything.

[1950.1s - 1952.3s] I just said, you're gonna get prop firm agents.

[1952.3s - 1954.5s] So prop firm agents are designed specifically

[1954.5s - 1956.7s] for people who are trading funded accounts

[1956.7s - 1960.4s] and they are agents that understand the rules of prop firms,

[1960.4s - 1961.7s] they understand the drawdown rules

[1961.7s - 1964.2s] and they understand how to pass prop firm challenges

[1964.2s - 1967.1s] and how to get funded and how to get payouts

[1967.1s - 1968.0s] on a consistent basis.

[1968.0s - 1970.4s] So they're designed for that process

[1970.4s - 1972.5s] and will also show you if you're interested

[1972.5s - 1974.3s] in how to sync up their trades

[1974.3s - 1975.8s] so that you can have one agent

[1975.8s - 1978.3s] that's actually trading on multiple funded accounts.

[1978.3s - 1980.5s] So if you're familiar with a trade sinker

[1980.5s - 1982.6s] or these different copy trader platforms,

[1982.6s - 1983.9s] we'll show you how to connect those as well

[1983.9s - 1986.3s] so you can have an agent that's actually connected

[1986.3s - 1987.9s] to multiple prop firm accounts

[1987.9s - 1990.5s] so you can maximize your performance like that.

[1990.5s - 1992.8s] So again, you're going to be getting the prop from agents

[1992.8s - 1994.5s] as a bonus when you join.

[1994.5s - 1996.2s] You're also gonna be a champion agents,

[1996.2s - 1997.3s] we're champion agents.

[1997.3s - 2000.0s] This is where we show you how to take any professional trader

[2000.0s - 2001.5s] with a verified track record

[2001.5s - 2003.3s] and we're gonna show you how to clone their strategy

[2003.3s - 2005.7s] into an agent so that you can learn

[2005.7s - 2007.7s] how to build up a roster of the best traders

[2007.7s - 2011.1s] in the world each one as an agent working for you 24-7.

[2011.1s - 2013.3s] So you can go ahead, here's just a quick example

[2013.3s - 2016.8s] and find great traders that have proven strategies,

[2016.8s - 2020.9s] turn them into agents and then have those agents running for you.

[2020.9s - 2022.9s] Okay, so that is champion agents.

[2022.9s - 2025.1s] You're also gonna be getting liquidity agents.

[2025.1s - 2028.3s] So these are agents that specialize in liquidity

[2028.3s - 2029.4s] and order book data.

[2029.4s - 2031.2s] They can read where real size is sitting

[2031.2s - 2033.0s] and how price actually gets pushed.

[2033.0s - 2035.0s] So this is really built for futures

[2035.0s - 2036.3s] if that's what you're interested in.

[2036.3s - 2037.8s] So you'll get an order book heat map

[2037.8s - 2040.3s] and these agents specialize in liquidity

[2040.3s - 2041.7s] and order book data.

[2041.7s - 2043.9s] You're also gonna be getting options agents.

[2043.9s - 2045.3s] So if you're interested in options trading,

[2045.3s - 2047.8s] this would be for you and these agents specialize

[2047.8s - 2049.6s] in pulling that type of data, running back to us

[2049.6s - 2053.1s] on that type of data and building supervisors

[2053.1s - 2055.3s] and agent processes around options.

[2055.3s - 2057.6s] We're also gonna be adding equities agents.

[2057.6s - 2059.3s] So if you're a stock trader, if you're interested

[2059.3s - 2061.7s] in even positional trading or value investing,

[2061.7s - 2065.0s] these agents are some of my favorite agents

[2065.0s - 2067.2s] because there are just so many opportunities

[2067.2s - 2070.5s] with equities, especially compounding the ability

[2070.5s - 2073.7s] of agents to deeply research each of these stocks,

[2073.7s - 2076.3s] to deeply find asymmetries and narratives

[2076.3s - 2077.8s] and the first principles analysis

[2077.8s - 2080.0s] and then layer in technical analysis and all of that.

[2080.0s - 2084.0s] So definitely recommend you checking out the equity agents.

[2084.0s - 2085.9s] This is one of my favorite types of trading with agents

[2085.9s - 2087.5s] because there's so much ability for the agents

[2087.5s - 2089.9s] to capitalize on what they're best at with equity.

[2089.9s - 2091.9s] So definitely take a look at that.

[2091.9s - 2094.9s] And then you're also gonna be getting the AI hedge fund.

[2094.9s - 2097.2s] So the AI hedge fund is where we take the process

[2097.2s - 2098.2s] that you're learning here,

[2098.2s - 2100.2s] where you learn how to build your first agent

[2100.2s - 2103.3s] and then we start stacking them with uncorrelated agents.

[2103.3s - 2104.9s] As we talked about, the main idea here

[2104.9s - 2107.4s] is what we wanna have agents that are uncorrelated.

[2107.4s - 2111.5s] That's how you reduce your drawdown while maintaining your return.

[2111.5s - 2114.3s] So the whole idea here is we wanna see you

[2114.3s - 2117.2s] start adding uncorrelated agents to your roster,

[2117.2s - 2119.5s] whether you wanna have 10 or 20 or even more agents

[2119.5s - 2122.0s] in different assets, all working at the same time.

[2122.0s - 2123.8s] Now you'll be able to do that with the AI hedge fund.

[2123.8s - 2126.5s] So that's a separate more advanced training.

[2126.5s - 2129.0s] This is where you learn how to start stacking in agents.

[2129.0s - 2130.5s] This is really where you start thinking more

[2130.5s - 2134.7s] like a portfolio manager of your own personal AI hedge fund.

[2134.7s - 2136.6s] Okay, so as we already talked about this,

[2136.6s - 2138.3s] every edge stacks into one.

[2138.3s - 2140.6s] So we wanna find multiple strategies

[2140.6s - 2142.4s] that have a positive expectancy.

[2142.4s - 2144.9s] And again, what we look for is to smooth out that curve

[2144.9s - 2148.0s] as we start stacking these strategies together.

[2148.0s - 2149.3s] All right, so here's everything you're gonna get,

[2149.3s - 2150.9s] the trading agent accelerator,

[2150.9s - 2153.5s] you're getting the backtest lab, the agent lab,

[2153.5s - 2156.0s] the automated trading platform, your building lab with me,

[2156.0s - 2157.1s] you're also getting all these bonuses,

[2157.1s - 2160.1s] the prop from agents, champion agents, liquidity agents,

[2160.1s - 2163.7s] option agents, equities agents, and the AI hedge fund.

[2163.7s - 2165.8s] Okay, so you're getting 12 month access

[2165.8s - 2168.7s] to the trading agent accelerator and the AI hedge fund.

[2168.7s - 2170.9s] This is where you're gonna learn how to build your first agent

[2170.9s - 2173.7s] and then a whole hedge fund of uncorrelated agents.

[2173.7s - 2175.9s] Okay, now it's 12 months access, as I said,

[2175.9s - 2179.4s] for $13,500, you can break that into three payments

[2179.4s - 2182.8s] of 4,500 each, such as 4,500 per month

[2182.8s - 2185.0s] for three payments, or if you pay in full,

[2185.0s - 2188.6s] you can save $3,500 and the price is just 10,000.

[2188.6s - 2191.3s] Okay, you also get a special bonus for paying in full

[2191.3s - 2194.4s] where we're gonna help you build personally your first agent.

[2194.4s - 2197.5s] So it's done for you that first agent we build for you

[2197.5s - 2199.0s] if you pay in full.

[2199.0s - 2201.8s] All right, the other option is just three month access

[2201.8s - 2203.6s] to the agent accelerator.

[2203.6s - 2204.7s] This is just the accelerator

[2204.7s - 2206.9s] where we help you build your first agent end to end.

[2206.9s - 2209.4s] It's again, three month access, it's $6,000,

[2209.4s - 2212.2s] three payments of $2,000 per month.

[2212.2s - 2214.8s] And if you pay in full, you can save $1,000.

[2214.8s - 2216.5s] So it's just $5,000 for that.

[2216.5s - 2218.6s] So your two options are three month access

[2218.6s - 2220.9s] to the trading agent accelerator.

[2220.9s - 2223.7s] You get all the bonuses, paying in full as 5,000,

[2223.7s - 2226.3s] or it's just three payments of 2,000 per month.

[2226.3s - 2229.0s] Or if you want the best value, you can do 12 month access

[2229.0s - 2232.2s] where you get the accelerator plus the AI hedge fund

[2232.2s - 2235.8s] where you learn how to build and stack a full roster of agents.

[2235.8s - 2238.6s] And if you pay in full, you also get the done for you agent

[2238.6s - 2241.9s] where we build your first agent for you right away.

[2241.9s - 2246.5s] And that's $10,000, or you can do three payments of 4,500 per month.

[2246.5s - 2248.8s] So if you're on this page, you've likely already applied.

[2248.8s - 2251.5s] Now, we will be reviewing your application.

[2251.5s - 2254.7s] If you are approved, then we will go ahead and reach out to you

[2254.7s - 2256.1s] and let you know that you've been approved,

[2256.1s - 2258.0s] and you'll get a private link to enroll.

[2258.0s - 2259.8s] So you can't actually purchase yet.

[2259.8s - 2261.0s] We got to review your application

[2261.0s - 2262.6s] and then you'll be able to go ahead

[2262.6s - 2263.8s] and get that private link.

[2264.7s - 2266.5s] I'm gonna go ahead and answer a couple of questions

[2266.5s - 2268.2s] and we'll dive into that now.

[2268.2s - 2270.7s] So real quick, let me just go through

[2270.7s - 2272.9s] some of the questions that you might have.

[2272.9s - 2274.7s] Do I need to know how to code?

[2274.7s - 2279.2s] No, you need cloud code and willingness to follow the process,

[2279.2s - 2282.6s] but I'm gonna give you, I'm gonna do the heavy lifting for you.

[2282.6s - 2284.0s] I'm gonna make it simple

[2284.0s - 2286.2s] and I'm gonna be there to guide you through it.

[2286.2s - 2287.9s] So I've taken a lot of people who are like,

[2287.9s - 2289.1s] I don't understand cloud code at all

[2289.1s - 2290.3s] and I've showed them how to use it.

[2290.3s - 2291.9s] And after one or two trainings, they're like,

[2291.9s - 2294.1s] wow, this thing is actually pretty easy.

[2294.1s - 2295.9s] And now they use it for their entire life.

[2295.9s - 2298.7s] So one other thing you're gonna get out of this

[2298.7s - 2300.5s] is you're gonna become a cloud code expert

[2300.5s - 2302.5s] and you'll be able to automate not just your trading,

[2302.5s - 2303.9s] but anything you wanna do in your life,

[2303.9s - 2306.3s] basically, you'll have this superpower.

[2306.3s - 2308.1s] Okay, what if your prop from doesn't allow automation?

[2308.1s - 2310.4s] Like I talked about already, you'll get the alerts, right?

[2310.4s - 2313.7s] So that's just a tool and then you can place it, trade yourself.

[2313.7s - 2314.9s] How do I know the agents will actually work?

[2314.9s - 2317.2s] Like we talked about, first we're gonna build on algorithm,

[2317.2s - 2319.5s] the backtest them, then we're gonna do it on real data

[2319.5s - 2320.5s] and we're gonna forward test them.

[2320.5s - 2322.1s] And you're gonna use it as a co-pilot.

[2322.1s - 2324.3s] So you can start small, risking just a small amount

[2324.3s - 2325.4s] and then see it work over time.

[2325.4s - 2327.6s] You're gonna have your dashboard that shows you the agent,

[2327.6s - 2329.0s] the agent performance over time.

[2329.0s - 2330.3s] So you'll be able to see all that.

[2330.3s - 2332.5s] Okay, so that's pretty much it, guys.

[2332.5s - 2335.4s] Stop staring at charts, build a team that trades for you.

[2335.4s - 2337.9s] It's 30 days where you can build your first trading agent.

[2337.9s - 2339.0s] And then once you learn how to do that,

[2339.0s - 2340.6s] you'll be able to build as many as you want.

[2340.6s - 2341.7s] So that's it.

[2341.7s - 2343.5s] And then we stack the next one and the next one.

[2343.5s - 2345.1s] And yeah, you can think of yourself now

[2345.1s - 2346.6s] as a fund manager, right?

[2346.6s - 2349.1s] You no longer have to sit there trading.

[2349.1s - 2352.4s] Now you're picking what agents you want on your team, right?

[2352.4s - 2353.9s] You're picking, these are the agents I want.

[2353.9s - 2354.8s] These are the best traders.

[2354.8s - 2355.7s] Let me get them on my team.

[2355.7s - 2357.2s] They're gonna trade for me and I'm the fund manager.

[2357.2s - 2360.3s] I'm like the coach, I determine who's on the field plane.

[2360.3s - 2362.5s] All right, all right, I'm gonna jump into some questions.

[2362.5s - 2364.1s] Just put them in the chat now.

[2364.1s - 2364.9s] Appreciate you guys.

[2364.9s - 2367.1s] If there's anything that you want me to show,

[2367.1s - 2368.1s] I could jump back into Cloud Code

[2368.1s - 2371.1s] if you guys have specific questions about that.

[2371.1s - 2373.4s] But yeah, I'll dive into just what's on the screen now.

[2373.4s - 2374.4s] Let's see.

[2374.4s - 2377.0s] Okay, what are your hardware suggestions?

[2377.0s - 2379.7s] Honestly, you don't need like super computer

[2379.7s - 2381.1s] or anything like that.

[2381.1s - 2381.9s] It doesn't really matter

[2381.9s - 2384.3s] because the hardest part of this

[2384.3s - 2387.1s] is gonna be running through Cloud Code,

[2387.1s - 2391.1s] which is an API call to Enthropic, right?

[2391.1s - 2394.6s] So they do all like, they do the hard part.

[2394.6s - 2395.7s] Then we just get there.

[2395.7s - 2396.9s] They're just sending us the data back.

[2396.9s - 2398.6s] So you can think of it.

[2398.6s - 2400.9s] Yeah, you can do this on any computer really.

[2400.9s - 2404.4s] There will be some algorithmic pieces to this.

[2404.4s - 2406.0s] But honestly, it's gonna be really lightweight.

[2406.0s - 2408.7s] It shouldn't be a problem for pretty much any computer.

[2408.7s - 2410.7s] Yes, we'll get a recording for this.

[2410.7s - 2412.8s] Can you please show one example for platform rules

[2412.8s - 2414.3s] using this agent like if it's,

[2414.3s - 2416.4s] yeah, we're gonna dive into that as I mentioned.

[2416.4s - 2417.5s] That's gonna be like a,

[2417.5s - 2419.3s] we're gonna do a whole deep dive

[2419.3s - 2421.4s] into pro firm agents and all that.

[2421.4s - 2424.3s] I wanna take my time and really go into that.

[2424.3s - 2426.2s] So yeah, that will all be in there.

[2426.2s - 2429.4s] Okay, if we have a strategy which is well optimized,

[2429.4s - 2431.1s] but there's more potential,

[2431.1s - 2433.6s] would anywhere in the process,

[2434.9s - 2437.3s] settings be, oh, further optimized, yeah.

[2437.3s - 2439.1s] So yeah, how do we know, okay,

[2439.1s - 2440.7s] basically how do we optimize the strategy?

[2440.7s - 2441.5s] Yeah, absolutely.

[2441.5s - 2443.0s] So in the AI trading floor,

[2443.0s - 2445.7s] which is the program you guys all have access to,

[2445.7s - 2448.1s] that's where you build out a team

[2448.1s - 2449.9s] that can do algorithmic testing.

[2449.9s - 2450.8s] So that's the first step.

[2450.8s - 2455.4s] We're gonna do a, what's called a parameter sweep

[2455.4s - 2458.1s] on any strategy that you have.

[2458.1s - 2459.3s] So we'll be able to optimize it.

[2459.3s - 2462.0s] Now, the key thing though, about optimization

[2462.0s - 2464.9s] is that you don't want to,

[2464.9s - 2467.1s] let me turn my camera back on,

[2467.1s - 2469.2s] you don't wanna overfit, right?

[2469.2s - 2471.8s] So when you're optimizing a strategy,

[2471.8s - 2472.9s] it's kind of counterintuitive.

[2472.9s - 2474.4s] And I put this in the course that you guys have.

[2474.4s - 2475.9s] You can see it in there,

[2475.9s - 2479.0s] you can see inside of the strategy basics and stuff,

[2479.0s - 2481.3s] it goes through all this about how overfitting works,

[2481.3s - 2485.9s] but you wanna make sure that you don't just optimize

[2485.9s - 2488.1s] every little parameter so that it works just

[2488.1s - 2490.4s] in your back testing, but then it fails miserably

[2490.4s - 2491.4s] moving forward, right?

[2491.4s - 2493.8s] You want a strategy that is very robust.

[2493.8s - 2497.6s] That means that when you're optimizing it in backtest,

[2497.6s - 2501.9s] you can, what we call perturb the variables.

[2501.9s - 2504.8s] So you can move the variables a little bit

[2504.8s - 2506.5s] and you still get a good result.

[2506.5s - 2508.7s] So you don't want your strategy to only work

[2508.7s - 2510.4s] if it's perfectly fine-tuned, right?

[2510.4s - 2512.9s] We wanna find something that works

[2512.9s - 2515.9s] in a broad range of parameters.

[2515.9s - 2518.4s] So that's what we're gonna do when we're optimizing a strategy.

[2518.4s - 2520.2s] We're actually looking for something

[2520.2s - 2523.3s] that has a large range of variables

[2523.3s - 2525.1s] that still work in the backtest.

[2525.1s - 2527.8s] So this is another thing, like when we're building agents,

[2527.8s - 2531.6s] we're not gonna, we can overfit the prompt

[2531.6s - 2532.5s] as well.

[2532.5s - 2534.7s] And the same way we can overfit a algorithm,

[2534.7s - 2535.7s] we can overfit the prompt.

[2535.7s - 2536.7s] So that's something we wanna avoid.

[2536.7s - 2538.1s] Like when we're giving it principles

[2538.1s - 2539.7s] about how it makes decisions,

[2539.7s - 2541.7s] we want it to stay principle-based.

[2541.7s - 2542.7s] We don't want it to be like,

[2542.7s - 2544.3s] I only do this when this happens.

[2544.3s - 2545.8s] Or when I see a chart like this, I do this.

[2545.8s - 2547.9s] It's like, that is the same thing as overfitting.

[2547.9s - 2550.3s] We wanna say, okay, I understand the principle

[2550.3s - 2552.0s] of what makes this a good trade.

[2552.0s - 2554.8s] And we gotta teach it to understand

[2554.8s - 2557.2s] that we're weighing dynamic variables

[2557.2s - 2560.5s] that is never a clear filtering system the same way.

[2561.3s - 2563.7s] The same way algorithm works, like just conditions.

[2563.7s - 2565.5s] We wanna basically teach it not to think like that.

[2565.5s - 2567.7s] We wanna have it think from first principles.

[2567.7s - 2569.7s] So there's a very specific way

[2569.7s - 2572.4s] that we're gonna devise our agents

[2572.4s - 2575.8s] so that they learn to think from a principle's perspective.

[2575.8s - 2577.1s] So yeah, that was a good question.

[2577.1s - 2578.0s] Cool.

[2578.0s - 2578.9s] So those were some of the main questions.

[2578.9s - 2580.3s] Any other questions, guys?

[2583.3s - 2586.0s] While we're on here, if there's anything else,

[2586.0s - 2588.6s] I'd love to jump on now and show,

[2588.6s - 2590.4s] if you have any questions about that,

[2590.4s - 2592.2s] but yeah, so that's the main idea.

[2592.2s - 2593.8s] These are some of the they're done running by the way.

[2593.8s - 2596.4s] So we'll see how these do.

[2596.4s - 2598.7s] This was the sector rotation breakouts.

[2598.7s - 2599.6s] I'm really excited about,

[2599.6s - 2602.0s] my back test was did phenomenal for this.

[2602.0s - 2603.3s] I was really excited about these.

[2603.3s - 2604.9s] So I'm running these live now.

[2604.9s - 2606.4s] This is the value investor.

[2607.3s - 2608.6s] I love the value investor.

[2608.6s - 2609.5s] I love the value investor.

[2609.5s - 2611.8s] Some of my best trades have been the value investor.

[2611.8s - 2612.9s] Yeah.

[2612.9s - 2614.7s] I don't know if you guys saw the ETF video

[2614.7s - 2615.7s] that I dropped recently.

[2615.7s - 2618.1s] It's in the course, the robotics ETF.

[2618.6s - 2621.9s] So there's a lot of categories here.

[2621.9s - 2624.3s] We have trading agents,

[2624.3s - 2625.9s] but then there's every type of agent.

[2625.9s - 2627.3s] We could have swing traders.

[2627.3s - 2628.9s] We could have day traders.

[2628.9s - 2630.5s] We could have investors.

[2630.5s - 2633.5s] So one of the things that I do is I asked the agents,

[2633.5s - 2634.7s] I had it, I don't know if you guys saw,

[2634.7s - 2637.2s] but I built a robotics ETF.

[2637.2s - 2641.6s] And basically what I did is I had the agents study

[2641.6s - 2643.1s] several different robotics companies

[2643.1s - 2645.9s] and determine a barbell strategy

[2645.9s - 2648.9s] for how I should invest in a certain ETF that I'm making.

[2648.9s - 2649.8s] So you guys can check it out.

[2649.8s - 2651.6s] It's in the course, but yeah,

[2651.6s - 2653.3s] very happy with the results for that.

[2653.3s - 2654.5s] I think in the last five months,

[2654.5s - 2657.4s] it was 40% or something on that particular portfolio.

[2657.4s - 2660.8s] I need to build a prop for strategies and so on.

[2660.8s - 2662.6s] So it says, are you planning to build prop from strategies

[2662.6s - 2663.4s] and sell them?

[2663.4s - 2664.7s] So I'm gonna be building prop from strategies,

[2664.7s - 2665.6s] but we're gonna be building,

[2665.6s - 2666.9s] like we're gonna build them together.

[2666.9s - 2668.9s] So that's the main idea.

[2668.9s - 2670.5s] So yeah, anything I build guys,

[2670.5s - 2671.4s] when you're in the course is like,

[2671.4s - 2672.6s] you get access to that, right?

[2672.6s - 2673.6s] That's kind of the idea here.

[2673.6s - 2675.1s] We're gonna be building together,

[2675.2s - 2676.5s] where this is a community.

[2676.5s - 2677.5s] I love doing this stuff.

[2677.5s - 2678.9s] Like I explained,

[2678.9s - 2680.9s] I can't stop myself from doing this research.

[2680.9s - 2681.9s] It's so much fun,

[2681.9s - 2683.2s] but I wanna do it with people.

[2683.2s - 2685.6s] It's so much more fun when we're together in a community.

[2685.6s - 2686.7s] And I'm like, hey, I learned this thing.

[2686.7s - 2687.9s] And you're like, hey, I learned this thing.

[2687.9s - 2691.7s] So that's what this is really all about.

[2691.7s - 2692.5s] And go put by the way,

[2692.5s - 2694.2s] you're already in this, just so you know,

[2694.2s - 2696.1s] you got the founders pass, so you're in this.

[2696.1s - 2697.8s] And it says, could you talk about token usage needed

[2697.8s - 2701.0s] in terms of money for these four weeks?

[2701.0s - 2704.7s] So I would recommend, as far as token usage,

[2704.7s - 2708.6s] you probably don't need to get anything too much.

[2708.6s - 2710.9s] So I didn't talk about cursor.

[2710.9s - 2714.6s] Cursor is, we can build agents with cursor.

[2714.6s - 2716.3s] It's basically the cloud code,

[2716.3s - 2719.2s] but it's, anyways, the point is it's much cheaper,

[2719.2s - 2720.4s] but it's not as smart.

[2720.4s - 2721.7s] So you gotta, you can play this game,

[2721.7s - 2723.1s] like if I just need to run some quick back test,

[2723.1s - 2724.3s] I can do it in cursor.

[2724.3s - 2726.2s] But not to get into that point is,

[2726.2s - 2727.5s] as far as pricing goes,

[2727.5s - 2730.5s] I would say just get started with a $20 plan

[2730.5s - 2732.1s] until you run out of tokens.

[2732.1s - 2734.1s] And then you bump up to the $100 plan,

[2734.1s - 2735.3s] $100 per month.

[2735.3s - 2736.9s] And that will probably be fine.

[2736.9s - 2739.6s] So with, keep in mind, the way this works

[2739.6s - 2745.9s] is it resets every, you can just go to status, status to usage.

[2747.4s - 2748.2s] Yeah.

[2748.2s - 2749.1s] So you can see my usage.

[2749.1s - 2754.1s] I have five days, it resets, I'm already at 26%.

[2754.6s - 2755.4s] Yeah.

[2755.4s - 2756.9s] You'll be fine, probably in the $100 plan.

[2756.9s - 2759.1s] I'd use a $200 plan because I'm like running

[2759.1s - 2760.6s] a bunch of agents all the time,

[2760.6s - 2763.7s] but you'll be surprised how much you can get out of $200 plan.

[2763.7s - 2764.9s] It's insane.

[2765.5s - 2767.9s] I would say start small and just upgrade if you need to,

[2767.9s - 2770.4s] but cool.

[2770.4s - 2771.2s] All right, guys.

[2771.2s - 2775.0s] Yeah, any other questions while we're here?

[2775.0s - 2778.9s] This is the insider scout finding the best conviction name.

[2778.9s - 2782.1s] So saying TxO for next.

[2782.1s - 2784.2s] And then here's another thing,

[2784.2s - 2787.5s] as far as like, how do we grade a trade?

[2787.5s - 2789.2s] This is something that I thought a lot about.

[2789.2s - 2791.1s] There's lots of different ways that you can think about it.

[2791.1s - 2794.1s] But the way that I grade a trade is,

[2794.1s - 2796.5s] first of all, it's, you know, how much,

[2796.5s - 2798.0s] I look at things in R, right?

[2798.0s - 2799.5s] So what is my risk to return?

[2799.5s - 2801.1s] I don't ever think about things in percentages.

[2801.1s - 2804.5s] Sometimes, but mostly I think in R,

[2804.5s - 2806.7s] so what does that risk to reward?

[2806.7s - 2809.5s] And then what you want to do is you want to grade a trade

[2809.5s - 2811.5s] based on its expected value.

[2811.5s - 2816.2s] So that's the total R potential times the percent chance

[2816.2s - 2819.4s] like that grade, sorry, that trade will succeed.

[2819.4s - 2822.5s] And it's a little bit slightly more complicated

[2822.5s - 2824.0s] for people who understand how that works.

[2824.0s - 2826.5s] It's not exactly what I said, but that's the idea.

[2826.5s - 2827.5s] And then, I know what I like to do

[2827.5s - 2829.4s] is the expected value per day.

[2829.4s - 2831.4s] So it's not just what the expected value of the trade is,

[2831.4s - 2834.4s] but how fast am I going to collect that expected value?

[2834.4s - 2836.1s] So that's how we grade these different trades.

[2836.1s - 2837.7s] So that's why this one is the number one,

[2837.7s - 2838.8s] because it has the highest conviction,

[2838.8s - 2841.8s] it has the highest expected value per day.

[2841.8s - 2843.6s] So I'm going to go ahead and let me place these trades.

[2843.6s - 2844.4s] I kind of like some of these.

[2844.4s - 2847.2s] So I'm going to go ahead and place my trading orders

[2847.2s - 2850.3s] on top three, actually I'm going to do top two.

[2850.3s - 2852.2s] Okay, I'm going to place those trades right now.

[2852.2s - 2855.1s] And again, I mentioned this earlier, but combining them

[2855.1s - 2858.3s] is also where I found a lot of questions here.

[2858.3s - 2859.8s] What's the schedule on the four weeks?

[2859.8s - 2860.6s] I'm not sure yet.

[2860.6s - 2861.5s] I'm going to ask everybody,

[2861.5s - 2863.9s] but it seems like 5 p.m. is a good time Eastern.

[2863.9s - 2865.9s] So I'll probably be doing the 5 p.m.

[2865.9s - 2867.1s] slot Eastern time.

[2867.1s - 2868.9s] But if I'll be flexible,

[2868.9s - 2871.3s] if people need an additional call or whatever,

[2871.3s - 2872.2s] I'm willing to jump on.

[2872.2s - 2873.1s] I love this stuff.

[2873.1s - 2874.6s] I want to talk about it all the time.

[2874.6s - 2876.1s] I'm more than happy to help whoever needs help

[2876.1s - 2878.3s] if you can't jump on at that specific time.

[2878.3s - 2880.1s] But yeah, it's all going to be recorded.

[2880.1s - 2883.9s] And I'll probably do something like record the main training

[2883.9s - 2886.2s] and then do live calls to actually help

[2886.2s - 2887.5s] almost like office hours where it's like,

[2887.5s - 2888.6s] hey, show me where you're getting stuck.

[2888.6s - 2889.8s] Let's build it together.

[2889.8s - 2890.9s] That's the idea.

[2890.9s - 2892.1s] But yeah, so like I was saying,

[2892.1s - 2894.9s] it's what I've noticed works really well is combining them.

[2894.9s - 2896.7s] You can't always just combine any random agent.

[2896.7s - 2899.8s] They have to have some complimentary pieces.

[2899.8s - 2901.7s] So I found combining the value investor

[2901.7s - 2903.0s] with the insider scout.

[2903.0s - 2905.2s] And I had this other one that pulled it up in a second.

[2905.2s - 2908.1s] It's the, I call it, I'm still testing it,

[2908.2s - 2911.8s] but it's called first principles, pull it up.

[2911.8s - 2913.9s] But basically it looks at the traits

[2913.9s - 2917.7s] from a first principles perspective.

[2917.7s - 2919.5s] So any idea you have, right?

[2919.5s - 2922.1s] And I love finding a really good idea on a YouTube video

[2922.1s - 2923.2s] and then grabbing that transcript,

[2923.2s - 2925.8s] turning it into an agent that start back testing it.

[2925.8s - 2926.8s] You can start testing it.

[2926.8s - 2927.6s] So let's see.

[2929.2s - 2931.2s] Yeah, I'm just going to have it hunt for some.

[2933.1s - 2943.2s] Let's do.

[2943.2s - 2951.5s] So these traits are going to to cancel them.

[2951.5s - 2955.0s] Anyways, I'm just showing again how some of these agents work.

[2955.0s - 2956.2s] Some can be very technical.

[2956.2s - 2958.0s] I'm working on some technical agents,

[2958.0s - 2959.3s] some are more fundamental.

[2959.3s - 2960.5s] And then you can also combine them.

[2960.5s - 2962.8s] One of the ones that I've been working on is a news agent.

[2962.8s - 2966.0s] It will look at the news and it will look for patterns with,

[2966.0s - 2968.6s] for example, some of the best traits I've taken is where,

[2968.6s - 2970.9s] and maybe you guys have had a similar experience

[2970.9s - 2974.3s] where I'm like watching something like in 2022,

[2974.3s - 2977.8s] I was watching crypto and it was at an all-time low

[2977.8s - 2979.7s] or was that a low, not an all-time low.

[2979.7s - 2982.2s] And there was bad news coming out consistently

[2982.2s - 2984.1s] and the price was not budging.

[2984.1s - 2985.1s] It wasn't going any lower.

[2985.1s - 2988.0s] And I'm like, why, like, all the sellers must be gone

[2988.0s - 2989.9s] because the price is not moving at all.

[2989.9s - 2992.4s] So then I bought there, it was like one of a really great purchase.

[2992.4s - 2994.4s] And I'm like, hey, let me make an agent

[2994.4s - 2995.4s] that does the same thing.

[2995.4s - 2999.1s] And I recently saw a video from a former hedge fund manager.

[2999.1s - 3002.0s] He calls it a failed news day or something like that.

[3002.0s - 3003.4s] But it's the same exact idea.

[3003.4s - 3005.7s] So I made an agent that would pull the news

[3005.7s - 3007.1s] on all these different tickers

[3007.1s - 3010.7s] and look for specifically when the lot of bad news

[3010.7s - 3012.9s] was coming out, but the price was not budging.

[3012.9s - 3015.5s] And then that's how we know there's a potential entry point.

[3015.5s - 3017.2s] So that's a really interesting idea.

[3017.2s - 3019.8s] But I'll come up with ideas like all the time,

[3019.8s - 3021.9s] and then I'll just jump on and start coding up

[3021.9s - 3023.0s] these different agents.

[3023.0s - 3024.8s] So it's so much fun once you learn how to do it

[3024.8s - 3026.7s] and you get the process down.

[3026.7s - 3028.3s] And you have the structure, right?

[3028.3s - 3029.7s] As I showed you here, there's like, okay,

[3029.7s - 3032.0s] I need the sandbox, I need the systems.

[3032.0s - 3035.0s] But once I get it, then you can take any idea,

[3035.0s - 3036.1s] you can think of it and build it out.

[3036.1s - 3037.5s] So cool.

[3037.5s - 3039.0s] All right, guys, I appreciate the time.

[3039.0s - 3040.9s] If there's no other questions, I'll wrap up here.

[3040.9s - 3044.1s] I'm excited to have you guys be a part of this.

[3044.1s - 3047.3s] Again, I'm most excited about doing this as a community.

[3047.3s - 3049.1s] As you can tell, I'm passionate about this,

[3049.1s - 3050.7s] but it's more fun to do with people

[3050.7s - 3052.1s] who are also passionate about it.

[3052.1s - 3055.1s] So yeah, we'd love to have you guys in there.

[3055.1s - 3056.2s] Just if you have any questions,

[3056.2s - 3059.5s] you can shoot me an email at mikeatafflaagents.ai

[3059.5s - 3060.5s] and we'll go from there.

[3060.5s - 3062.2s] So again, appreciate you guys,

[3062.2s - 3063.9s] excited to be on this journey with you.

[3063.9s - 3064.8s] And I'll talk to you soon.

[3064.8s - 3065.6s] Thank you.


---

## Clean Transcript

I guess we'll go ahead and get started now. I appreciate you guys jumping on again. If you guys have any questions, just go ahead and just drop it in the chat. So yeah, we'll dive into it. So today what we're going to be talking about is how to build a team of AI trading agents in Cloud Code. Let me just turn my camera off so you guys can focus. Without knowing how to code, and we're going to watch some live agents actually find trades for tomorrow, for example, and I'll show you how to build your own. All right, so the main idea here is that there's really a brand new way to trade. Okay, so there are two main methods. One is algorithmic, right? And then where there's discretionary. But now there's this new category, which is agentic. So we'll get into what that means in a second. But here's my promise to you, you can build a team of AI trading agents in Cloud Code that trade for you without knowing, without needing to know how to code. You just need the right frameworks. You need the right patterns and the right skills. And the skills are literally a Cloud Code skill. If you're not sure what that means, I'll explain that in a second. But once you have those things, it becomes easy, okay? It's going to look intimidating. I know Cloud Code can be intimidating. But as soon as you start using it, and you realize it's really not that hard, okay? So what this is like, I'm going to show you, this is like having a team of professional traders, like elite traders working for you 24-7, they never get emotional. And they're always watching the data and you don't have to pay them. You don't have to manage them. You don't have to do the work. And you can clone as many as you want, okay? For example, you can take a proven trader strategy and turn that into an agent. One I really liked building recently was Martin Luke. So Martin Luke, he's a 2025 US investing champion with a 969% return last year. And he is very generous with his strategy. He did like a four-hour trade line interview where he explains exactly how he does what he does. And there's a lot of source material where you can go and pull that. So then we can have agents that go and learn that strategy, back test that strategy, and then we forward test it, right? So we can do this with any type of trading strategy, with any timeframe, with any asset. If a human can do it, then an agent can do it. So that's the really exciting thing about this. So before, as I mentioned, there was really just algorithms. The old way was just number crunching. And now we have LLMs, right? We have intelligence. And now an agent can read the chart, it can read the news, and it can use discretion, it can use judgment. So what made algorithms difficult to work? They do work, and I'll explain that again in a second, but there wasn't much judgment, right? It's like you have a set of if-then conditions. And they can't, or they have a hard time weighing different dynamic factors. But what makes a good discretionary trader is that they can look at different variables that are not all just numbers, right? They might be looking at the news, or the macroeconomic climate, and then they're also looking at the technicals, and they can kind of pattern match to these different scenarios and weigh things differently. And that's now what agents can do, and they're only getting smarter. Like a year ago, they weren't really as good at trading, but they're just getting better. And in the past six months, they crossed this threshold, where now they're like getting exceptionally good at this, and they're only gonna get better and better. So this is a skill you have to learn. And the best part is again, we can see what they're thinking. This isn't a black box, we can actually see their reasoning. So if you guys don't know who I am, my name is Mike Andia. I was a robotics engineer, he used to work for Boeing. I did a thesis on modeling financial markets using mass spring systems. So I've been obsessed with this type of stuff for a long time. I've tried building every type of bot you could think of, even before there was AI and stuff. So I would buy hand, try to build crypto gridbots and stuff. And I actually scraped like 100 million transactions on the crypto market one time, and it took a long time as a long project. But I was trying to find the best crypto trader. So I was scraping all of that data. So I've done everything you should really think of as far as algorithms have gone. But I was always kind of disillusioned because I can never felt like I never could crack the code. I kept trying, like for years, when I think back to like some of the vacations that I've been on, I always have a time where I'm, there's me in the corner on my computer coding, even though I'm supposed to be having fun on vacation, I'm always trying to figure this out. Algorithmic trading is really like a game for hedge funds. It does work, and you can get it to work, but it's more of a game of patience. And you got to have your algorithms, you got to let them run, they're going to have drawdowns that is what it is, and you can try to stack the under corelet strategies. And that's how algorithmic trading works, right? But then LLMs arrived, right? This was like three or four years ago, chat GPD comes out at first, it was just text, but eventually there was images that you could input. Maybe you guys have tried this, where you go into chat GPT or Claude, and you take a screenshot of your chart, and you're like, is this a good trade or not? That's how it all started. And I was doing this several years ago, trying to see where's the edge with this thing? And I would try everything, and eventually I learned how to use the API, and I was pulling data from YouTube transcripts, like Stan Weinstein, I would get his method, and I would put it in as a system prompt, and then I would load in a bunch of images, and I would try to see, can it categorize traits properly? Is there any edge here? But at that time, it was really expensive. I would spend like $25 just to test 100 or so different images. So if I wanted to test thousands, it was just not really viable to really find a strategy that was gonna work. So fast forward a little bit, and after doing this for long enough, testing different things, I realized something. This is my first breakthrough, and this is what's called a supervisor. So this is where you guys should, I'll try to start dropping in vocabulary to understand. So a supervisor agent, and this is where I started, again, I found the first hints at where the real edge is with this, is when you take an algorithm, and you combine it with an LLM. So for example, let's say you have an algorithm that finds breakouts. So you have a if then statement, you have some kind of code that's looking for a specific set of conditions, and says, okay, this is a potential breakout. Now a regular algorithm would just take all those traits, but then you layer in a supervisor on top of it. This is where you have an LLM, look at that setup, and essentially grade that setup, using discretion, so using things that just the number crunching can't see. So we'll give it images of the charts on multiple timeframes. We'll give it, let's say, fundamental data. We'll give it whatever, any kind of data you wanna give it, you could give it GAM exposure, you could give it the macroeconomic data, you could give it other charts or other asset classes that maybe would give it hints on if this was a good trade or not. I'll talk about the sector rotation in a second. But the point is we take an algorithm and we layer it with an LLM, okay, and that's where I really start to see some edge with this process. But the second breakthrough came when cloud code came out. Because now I wasn't just taking a simple LLM process which is a large language model with just one snapshot. I was able to have essentially multiple snapshots where now you have an agent is looking at things like it has tools, so it's looking at different charts. It's pulling and doing its own research. Then it's making its own decisions about what tools it wants to use. So does it wanna go read the news now? Does it wanna pull economic data? And it's deciding, okay, it wants to look at the chart. Again, maybe it wants to look at a different timeframe. Maybe it wants to look at different indicators. So it's making its own decisions. So that's the difference between, let's say, an automated process and an agent process is where the agent actually makes its own decisions. And then yes, it could even place the orders for you. So this was the next level. And then the most recent phase is where we actually put all that together where the agent manages the whole process for us. So it's not just point in time decision-making, but then it's looping so that on whatever interval we want it to be looking at the chart, it's or it sets its own alerts as well. Then it will actually manage the trade. It will trail at stop. It will decide, hey, now is a good time to get out or no, let's actually let this trade play out and it can help us manage the trade. So those are like all the levels here. We have the just starting with an algorithm. Then we have supervisors, then we have agents and then we have a fully managed trade. So in the beginning, this looks complicated. If you're just getting started with Cloud Code, it's gonna look like a lot of Lego pieces all over the floor. But once we put it together into one beautiful piece of architecture, I'm gonna show you what that is, then you'll see that this is actually something that makes sense, okay? It's not that complicated and it's very simple. And the whole objective here of just like when you have all these Lego pieces and you wanna get to this end state where you have this satisfaction of, yes, I built the thing, that's what it feels like when you build an agent, a trading agent. We get it to consolidate into one command. And I'll show you examples of what this looks like, but this is the goal and this is the most satisfying part. When you do all the back testing and you have all the pieces in place and you have all the scripts and the Python scripts and the skills documented and you get it all consolidated into one single line. And once you have that, all you do and whatever interval that's every morning you come into your office and you just run this single command for whatever agent you wanna run. And that's where everything gets really fun, actually. And this is where I am now. I have a bunch of agents that are all packaged up like this, that have been tested and that I'm forward testing and using live. And this is for the first time that I'm consistently profitable and I have near zero time trading now. I spend all my time enjoying building these things and I have fun doing the research and finding out new agents to make, but I don't have to spend any time trading anymore. So we can really just build these once and use them forever. So I wanna show you some examples where actually again, I'm gonna do it live in a second to show you them actually running. But here's a quick example of one that I recently built. This should be in your course portal, by the way. Everybody should have access to this where they can see the sector rotation breakout build. You can see my entire process where I, I didn't even really know how it was gonna end. I documented the whole experience of finding the edge first with an algorithm, then we turn it agentic. So that would make more sense when you watch the video. But essentially what this one does is it first, it ranks the sectors. So it ranks the 11 market sectors by money flow at that point in time. And then it has a blind trader agent. It reads the charts, we anomalize the charts. I'll explain what that means later. Basically we remove any kind of hints so that the agent doesn't know what ticker it is. And then we allow the ticker, sorry, we allow the agent to make decision about the conviction on that trade. And it's doing this over 90 different stocks. It's scanning, looking for fresh breakouts. And then it determines the entry point, the buy point, or rather the target and the stop loss. Okay, so this is a sector rotation. I'm gonna do this live in a second so I can actually see how this works. This is another agent that I built a little while ago. This is one of my favorites. It combines value investing with technical analysis. And that's where I found these agents have so much edge because they're really good at understanding like first principles thinking. But then when you combine that with technical analysis, that's right now that's one of my best performing strategies is really leveraging the intelligence of these things. This is Manish Pabrai and he is one of the, I guess you could say an expert investor. Let's call him that. He's with friends with Warren Buffett and things like that. And what I did is I took his process. I took his transcript from one of his videos and I thought, hey, can we turn this into a process that an agent can use? So what it does is it scans the latest 13F filings for a value, basically it's looking for top value stocks. And it's looking for things like low PE, low BE, high, free cash flow, things like that. And then it's looking at multiple timeframes. It actually takes images of the charts. It scans them. It runs a two by four test of basically it has five signals that it's looking for. And then it outputs this thesis for you that a 10 year old could read. That's what I love about this is it makes it so simple to understand if this is a good investment. But then it also looks at charts, like I said, and it tries to find if this is a good entry point as well. So it's combining technicals with fundamentals. And then there's, and again, I'm gonna show you these live in a second. This one, the third, this is the last one, is the insider scout. What this one does is, I don't know if you guys are aware of Open Insider, but it's a website that has the SEC form for insider trading. And you can basically see when executives are placing, are buying their own stock or selling their own stock. Okay, now it does take some discretion to know, okay, who's the person buying the stock? Is this somebody who, this is a meaningful purchase or not? And that's where the agents excel. And then they take that, they combine that with technical analysis. They do research on the people buying, they do research on the companies. And then we have, we're looking for a catalyst plus the technicals. So that's the insider scout. So these are just examples of different agents that you can build, but ideally you see that this is a process that combines not just number crunching, right? We have number crunching in there, right? We have a scanner that's built in, we have technicals that are built in, but there's also that fundamental aspect of it as well. So let me go ahead and show you some examples of this now. So I'll go ahead and basically, I'm gonna go forward slash sector rotation breakouts. And we'll see that this is gonna start running the entire process. Now I don't have to do any coding here. I don't have to know how this thing works. I'm gonna go ahead and do real time in order to run this. Now in order to build this, obviously it takes some technical understanding, but that's what I'm gonna show you how to do. I'm gonna give you the skill sets to be able to do this and it's not that complicated in what you have the frameworks. So it's running right now, it's gonna start pulling the scans. And then once it gets to scans, it will actually make, so here's the scan outputs that we're getting, then it's gonna actually take images of the charts and it's gonna do the analysis. Okay, here's another one I'm gonna run in parallel, value investor, and then I'll also run the insider scout. Okay. So these are gonna run, I have a demo because this takes a few minutes and you can see we can pick, do we wanna look for positional trades, one of the first swing trades? So these are all things that you can program in. You can have a literally set of questions that you wanted to ask you as a user every time. And then it's as simple as that, there's you can program in the questions, you answer the questions, and then it goes and it does its thing, right? So here we're looking for the insider trading. What I also found is that when you combine agents, if I combine the insider scout and the VIC, they get even better. So you can also figure out which ones combine well, and we'll talk about that later. So this is running, I'm gonna show you a quick demo of what it looks like when you have this tied to an actual user interface. And that's part of the process is, we always wanna tie our agents to something that we can visually see, right? Okay, so this is the agent scanning right now. And now we're actually gonna be able to see visually what it's finding and what it's actually, why it's making those decisions, right? And we have all these different agents with the sector rotation running, value-messer, these are running, and we'll let them, and then here's this insider scout. So you see this one found five trades, this one found three. So we can look into it and we can, again, we wanna be able to read why is it making that decision? This isn't just a black box, we wanna be actually understand the decision that it's making. We can then visually see the chart and visually see like why it marked the chart the way it did, right? And here are a bunch of different breakouts that happened recently. This one you can see actually did it really well. See, had a great breakout here. So that's one example here is the value-messer. Again, the main idea is where we can read in, why is this a great investment or why is this a great trade, right? So each one will give you a thesis, it will give you its own way of marking up the chart. Whatever that agent specializes in, you can have it show those particular indicators. You can have the chart show you whatever you want it to show you. This is just an example of these agents, right? But the point is you can make this as customized as you want, you can have it highlight and explain whatever you wanna see the here, right? So then we can look at the insiders as well. Okay, so these are running out. Now let's look at the, see if we've got an actual response here. So here's the sector, sector rotation breakout. So these are the trades that is saying are great for tomorrow. See if the value-investor is coming up with anything now. And I'll explain this later, but you can also attach this to your broker, right? Now that's like you gotta do that safely and there's a safe way to do it obviously, but I'm gonna do forward slash place orders. And I'm gonna say let's take the two trades and I'll say max risk, let's just say $100, okay. So now it's gonna instantly place these orders on my account with a stop loss and all that. And obviously you can program, this is just another, again, forward slash command that we can program into however we want it to work. We can, whatever type of orders you want to be placed, however you want it, you can also give it additional parameters or again, that's fully customizable. But the point is you consolidate everything into these little commands like this and you can see how easy this becomes, right? I can run any agent I want in just one little phrase and I can go ahead and set these trades up. And they just end up asking me simple questions like this and it's that simple. You can also do this from your phone, remote control and you can run these agents from your phone as well. And then just not to get too complicated too fast, but you can also loop these agents. So I can say loop every one hour. And now these agents are gonna run every hour, you can run them every five minutes. So you can kind of see how these can become, once you get this process consolidated, it can start being automated as well. And these, you don't have to have them placing trades. I'm doing that here, just an example. You see the orders placed, but you could just have this set up as an alert. So the agent's job will be, hey, send me a message on WhatsApp or message in Slack or Discord, wherever you want that message to go. So the agent can be studying the chart every minute if you want, watching it all the time. And as soon as that agent sees a potential opportunity, you get that message on your phone and the agent explains exactly why it sees that opportunity in the way that you like to see the trade setup, it grades it for you, and that's the whole process. So you can see there's levels here of automation. It doesn't have to be, I'm gonna get into that in a second. This doesn't have to be something that is completely automated. You can be in as much control as you want, okay? So that's what I call co-pilot agent, where it does the majority of the heavy lifting, right? So it's not necessarily, like you just saw, it could place a trade if you want, but it could just filter things down, like you saw as well, it filtered it down to just a handful of trades, right? So rather than me having a look through 100 charts, now I'm just looking at three charts and I can read why these are good opportunities and I can go and spend five minutes looking at the things that actually matter, rather than my entire day, looking at a bunch of charts that weren't great to begin with, right? So that's what this is all about. It's really consolidating this into a simple process and managing your attention, right? And this is again, just showing, you could also do forward slash manage trade, where it will look at all your positions and it will go and deploy each agent and manage them on whatever time interval that you want. So again, it protects your attention. Your most valuable asset becomes your attention, right? Because now you no longer have to be doing so many things. The agents are gonna do the work for you, give you the best opportunities and then you can just spend the least amount of time on the most important opportunities and find those best setups. So it's like a curation and filtration process, specifically built for your trading style. And again, if you don't have a trading style, you can go and find those expert traders, like I showed you earlier. You can find people, you can find strategies that already work and turn them into agents. Okay, so now you might be thinking, how do you know an agent works? We're gonna back test our agents. So this is something that I'm gonna teach you guys. And the way that we back test is with a, what I call a sandbox. So back testing an algorithm is pretty easy. It's just an if then statements run it on some back tests. Back testing an agent is a bit more complicated, but I've packaged it and again into a simple command. And what we do is we essentially build what's called a data harness. So we take the data, we put it in a sandbox and we allow that agent to only look at the data in the sandbox and then make its decisions and work through that. So there's ways to do that where we can actually back test our agents. And then what we can do is we'll forward test the agent, right? So then we validate, hey, this idea has legs. Now let's forward test it and just basically have the agent paper trade. And once we see that, then we can start adding size to our and actually trading with the agent. Okay, so do you need to be technical? No, as long as you can do this, you can use agents, right? I'm gonna show you, I'm gonna build, I've already built the infrastructure, right? So I'm gonna give you the skills that literally they're called skills, their files, what you just saw that forward slash commands. These are called cloud code skills and they're packaged up so that it's gonna, does the heavy lifting for you? So you don't have to know how to do all these pieces. And again, as you just saw, we do run a forward slash command and we can get tomorrow set up. And that was just on the daily timeframe. You can do this on hourly timeframe, five minute time, whatever timeframe you want to do it on, you can run that command as much as you want. The only constraint to that is how much tokens is being used by your agent. And you can just get a max account for cloud. I use a max account and I have more than enough tokens. So will this work for me? Some people use prop firms or different brokers, things like that. At the end of the day, this is simply a tool, right? So you don't have to connect this to your, this doesn't have to be automated trading, right? It's just gonna be filtering trades for you. You'll get the trade and you can manually place your order. So no matter what account you're using, no matter what broker you're using, no matter what prop firm you're using, you can do this. Now, some of you might be, hey, I actually want to be automated. Then obviously you're gonna need prop from the allows for automation or you're gonna need a broker that has an API that you can access. So there's some different levels of automation here, but at the end of the day, anybody can use this on any account because you can think of it's like a tool, right? That doesn't have to plug directly into your broker or anything. Okay, so I just explained that. So the moment, again, the idea here is the moment you find a setup, it will alert you and then you can go and place your trades. And you get an alert like this wherever you'd want to get it. Here's a potential trade, it would show you the reasoning, you can click on it and you can understand like how it works, right? So whether that's WhatsApp or I could show you how to connect it to wherever you wanna get an alert. Okay, so what about funded accounts? Can it pass a challenge? And here's one of the things that's really interesting is you can build an agent that fully understands your proffirms. So again, this is for people who use funded accounts that fully understands the rules for your proffirm, right? So there's very specific rules. You can't have a certain amount of drawdown, you can't have a certain amount of losses each day and your wins even have to be within a certain, what they're looking for is very reliable trading, right? So you can build your agent and back test it to make sure it would pass the challenge and to make sure that it would actually get paid out, right? So the agent will study the criteria for whatever firm you're using and then it will learn that. And then as it's back to, as we're back testing it, it will run its results across the criteria and it will understand what actually success is and it will train it to learn how to trade the right way for that particular, for that particular proffirm, right? So that's, you can build, the point is you can do this for proffirm as you can do this for any kind of trading. If a human can do it, an agent can do it. And yeah, we're gonna do a whole series specifically on proffirms and funded accounts and things like that. It's something I'm really interested in diving deep into like specifically future stage trading. And yeah, I think that there's a lot of exciting agents that we can build there. Okay, so we talked about building some different agents, but the main idea here is that we don't want to just have one agent that's the start, it's not the goal. Once you trust one agent, we want to build the next one, right? And by the way, guys, I see some people in the chat. I'll ask you a question, I'll answer this in a second. But what we want to do here is we want to build multiple agents that are uncorrelated. I don't know if you guys know who Ray Dalio is, but he was, I think he was like the founder or CEO of Bridgewater, which was one of the most successful hedge funds. And he says the Holy Grail of investing is uncorrelated diversification, right? So it's not about having a lot of agents, it's about having the right number of agents that are uncorrelated. So that's the whole game here. And once we're able to start getting, we can back test our agents, then we can forward test them. We can actually get their results. We can compare their equity curves and their strategies and make sure they're uncorrelated. There's no point having agents that are correlated. They're, when they lose, they all lose together. That's not great, we're gonna not have a great, that's gonna, the whole point, what we're trying to do is minimize our drawdown and maximize our returns, right? And we can do that by having uncorrelated strategies. And this is especially effective for prop firms and things like that, because what they essentially want to see is a very small drawdown, and this is how you do it. So we're gonna spend time specifically on developing agents that are uncorrelated. And again, this is just an example. Here are several different equity curves, right? You can see a lot of variance, and they can all have a positive edge, ideally each strategy has a positive edge, but they have a lot of variance, some of them have drawdowns where the other ones, don't have drawdowns, that's what you want. One is doing well while the other one's not doing so well. And then the combined uncorrelated composite, I should say, of your portfolio looks much smoother when you combine uncorrelated strategies. So that's the whole idea. Cool, so hopefully, I know there's a lot. I'm gonna get into the questions here in a second. All right, so I'm really excited to dive in and show you something that I've been building. And I essentially took everything and broke this down into a very simple process that you can do. And you can build your first agent with me live, okay? So if that's cool, I'll go ahead and share it now. Now, it's called the Trading Agent Accelerator, and it's where you'll be able to build your first trading agent. And here's exactly what we're gonna do as we build it together. There's a four-step process. You can do it even in 30 days if you go through all the material quick enough. And here's exactly what we're doing. So step number one is we set up and find an edge. Okay, this is where we use what we call the backtest lab where you're gonna get fluent in clogged code, and then you're gonna pick a strategy and you're gonna backtest it. Using our algorithms and our processes, you'll be able to find an edge very quickly, and then you'll take that edge and we'll bring it into our next step, which is we're gonna build a proven agent. So it's gonna turn your winning strategy, your algorithm, into an agent. So it's gonna enhance the algorithm. It's gonna make it much smarter. So we're gonna add judgment and discretion on top of the algorithm, and you're gonna get that as well. It's called the Supervisor Lab. Then we're gonna start testing it, moving forward. We're gonna have every single day, we're gonna have your agent running live. We're just gonna be paper trading in the beginning, okay? And this is where we're gonna be using our automated trading platform. So you can just go ahead. You're gonna have the software plug in your agents and start testing them right away. Then the four step is gonna automate everything, and we're gonna start stacking on more agents, okay? And you can also just set it up so you get alerts onto your phone. So it doesn't have to be connected to your broker or anything like that. As I mentioned, first step, we're gonna set up and find an edge. And again, this is where you're just gonna get very fluid in Cloud Code. So I'm gonna break everything down for you. If you're not familiar with Cloud Code, it's gonna be very simple. I've taken people who have no idea how to use Cloud Code. And within one hour, get really comfortable. So we're gonna go through that. We're gonna pick your strategy and we're gonna back test it. So you'll have plenty of strategies. You can even find a strategy from a YouTube video or anything like that, and you can start testing them, okay? Next step, again, as I mentioned, we're gonna build the proven agent around this. As we take your strategy and we turn it into an agent, we sanitize the data, we package it into a skill, and all of that is gonna be done for you. We have a simple process called our supervisor lab, where it's gonna set up a supervisor agent for you. You just gotta follow the simple steps, okay? Then we're gonna forward test it, and again, you're gonna get our automated trading platform. So you're gonna have software to help you do this. You're gonna import your back test and your agents right in there. So you'll be ready to go. We have everything made for you. You can jump in and start forward testing your agents. Then we're gonna automate everything. So it just runs, even if you're not at your computer, it's running all the time, and then you can set it up. So it sends you an alert, and then you can decide what you wanna do with that trade, or you can, if you'd like to connect it to your broker, of course, we'd start with just paper trading, things like that, so you can actually have it happening through an API, okay? So that's the trading agent accelerator. It's a step-by-step guide to help you build your first agent. You're gonna go from zero to your first agent in as little as 30 days, okay? You'll have access to that program for three months, so you'll have access to me. We're gonna be building it together. And as you learn, you'll be able to stack on new agents and build different types of things. So that's the whole point of the program, but we're gonna go through all those steps together. Again, as I mentioned, we're gonna be including these additional pieces of software, essentially, and skills that you're gonna be getting. So you're gonna get the back-to-slab. It's not just the training. You're also getting these things that are gonna be really helpful and do the process with you. So you'll be able to make sure you get that first strategy back-aset. There won't be any look-ahead bias. We have all of our software that makes sure there's no problems in your code, and that you are in fact finding a viable strategy as you can do that very quickly. The next step is the agent lab, where we build your supervisor agent, that agent is gonna be where we take a proven algorithm, and we put an agent on top of it to supervise and improve the efficiency of that algorithm. So that is included, as I mentioned, and then you're also getting the automated training platform, the software that runs the agents, where you can build everything and slot them right in so that you can just get connected right away and hit deploy and your agents will be live. Now, as I mentioned, it'll be building this live with me. So I'm gonna have live calls. I even have office hours where you can talk to me one-on-one, where we can look at your agents, whatever help you need and also be doing lessons, so you can constantly improve the quality of your agents. And again, you're gonna be doing that with me live, okay? Now, next we wanted to include lots of bonuses so that you can get started even faster. So if you enroll in the next few days, you'll have access to these bonuses. Now, I do wanna mention that these bonuses do expire. So everything else I just mentioned, that's part of the core program, but these actually do expire the next couple of days. So here's what you're gonna get on top of everything. I just said, you're gonna get prop firm agents. So prop firm agents are designed specifically for people who are trading funded accounts and they are agents that understand the rules of prop firms, they understand the drawdown rules and they understand how to pass prop firm challenges and how to get funded and how to get payouts on a consistent basis. So they're designed for that process and will also show you if you're interested in how to sync up their trades so that you can have one agent that's actually trading on multiple funded accounts. So if you're familiar with a trade sinker or these different copy trader platforms, we'll show you how to connect those as well so you can have an agent that's actually connected to multiple prop firm accounts so you can maximize your performance like that. So again, you're going to be getting the prop from agents as a bonus when you join. You're also gonna be a champion agents, we're champion agents. This is where we show you how to take any professional trader with a verified track record and we're gonna show you how to clone their strategy into an agent so that you can learn how to build up a roster of the best traders in the world each one as an agent working for you 24-7. So you can go ahead, here's just a quick example and find great traders that have proven strategies, turn them into agents and then have those agents running for you. Okay, so that is champion agents. You're also gonna be getting liquidity agents. So these are agents that specialize in liquidity and order book data. They can read where real size is sitting and how price actually gets pushed. So this is really built for futures if that's what you're interested in. So you'll get an order book heat map and these agents specialize in liquidity and order book data. You're also gonna be getting options agents. So if you're interested in options trading, this would be for you and these agents specialize in pulling that type of data, running back to us on that type of data and building supervisors and agent processes around options. We're also gonna be adding equities agents. So if you're a stock trader, if you're interested in even positional trading or value investing, these agents are some of my favorite agents because there are just so many opportunities with equities, especially compounding the ability of agents to deeply research each of these stocks, to deeply find asymmetries and narratives and the first principles analysis and then layer in technical analysis and all of that. So definitely recommend you checking out the equity agents. This is one of my favorite types of trading with agents because there's so much ability for the agents to capitalize on what they're best at with equity. So definitely take a look at that. And then you're also gonna be getting the AI hedge fund. So the AI hedge fund is where we take the process that you're learning here, where you learn how to build your first agent and then we start stacking them with uncorrelated agents. As we talked about, the main idea here is what we wanna have agents that are uncorrelated. That's how you reduce your drawdown while maintaining your return. So the whole idea here is we wanna see you start adding uncorrelated agents to your roster, whether you wanna have 10 or 20 or even more agents in different assets, all working at the same time. Now you'll be able to do that with the AI hedge fund. So that's a separate more advanced training. This is where you learn how to start stacking in agents. This is really where you start thinking more like a portfolio manager of your own personal AI hedge fund. Okay, so as we already talked about this, every edge stacks into one. So we wanna find multiple strategies that have a positive expectancy. And again, what we look for is to smooth out that curve as we start stacking these strategies together. All right, so here's everything you're gonna get, the trading agent accelerator, you're getting the backtest lab, the agent lab, the automated trading platform, your building lab with me, you're also getting all these bonuses, the prop from agents, champion agents, liquidity agents, option agents, equities agents, and the AI hedge fund. Okay, so you're getting 12 month access to the trading agent accelerator and the AI hedge fund. This is where you're gonna learn how to build your first agent and then a whole hedge fund of uncorrelated agents. Okay, now it's 12 months access, as I said, for $13,500, you can break that into three payments of 4,500 each, such as 4,500 per month for three payments, or if you pay in full, you can save $3,500 and the price is just 10,000. Okay, you also get a special bonus for paying in full where we're gonna help you build personally your first agent. So it's done for you that first agent we build for you if you pay in full. All right, the other option is just three month access to the agent accelerator. This is just the accelerator where we help you build your first agent end to end. It's again, three month access, it's $6,000, three payments of $2,000 per month. And if you pay in full, you can save $1,000. So it's just $5,000 for that. So your two options are three month access to the trading agent accelerator. You get all the bonuses, paying in full as 5,000, or it's just three payments of 2,000 per month. Or if you want the best value, you can do 12 month access where you get the accelerator plus the AI hedge fund where you learn how to build and stack a full roster of agents. And if you pay in full, you also get the done for you agent where we build your first agent for you right away. And that's $10,000, or you can do three payments of 4,500 per month. So if you're on this page, you've likely already applied. Now, we will be reviewing your application. If you are approved, then we will go ahead and reach out to you and let you know that you've been approved, and you'll get a private link to enroll. So you can't actually purchase yet. We got to review your application and then you'll be able to go ahead and get that private link. I'm gonna go ahead and answer a couple of questions and we'll dive into that now. So real quick, let me just go through some of the questions that you might have. Do I need to know how to code? No, you need cloud code and willingness to follow the process, but I'm gonna give you, I'm gonna do the heavy lifting for you. I'm gonna make it simple and I'm gonna be there to guide you through it. So I've taken a lot of people who are like, I don't understand cloud code at all and I've showed them how to use it. And after one or two trainings, they're like, wow, this thing is actually pretty easy. And now they use it for their entire life. So one other thing you're gonna get out of this is you're gonna become a cloud code expert and you'll be able to automate not just your trading, but anything you wanna do in your life, basically, you'll have this superpower. Okay, what if your prop from doesn't allow automation? Like I talked about already, you'll get the alerts, right? So that's just a tool and then you can place it, trade yourself. How do I know the agents will actually work? Like we talked about, first we're gonna build on algorithm, the backtest them, then we're gonna do it on real data and we're gonna forward test them. And you're gonna use it as a co-pilot. So you can start small, risking just a small amount and then see it work over time. You're gonna have your dashboard that shows you the agent, the agent performance over time. So you'll be able to see all that. Okay, so that's pretty much it, guys. Stop staring at charts, build a team that trades for you. It's 30 days where you can build your first trading agent. And then once you learn how to do that, you'll be able to build as many as you want. So that's it. And then we stack the next one and the next one. And yeah, you can think of yourself now as a fund manager, right? You no longer have to sit there trading. Now you're picking what agents you want on your team, right? You're picking, these are the agents I want. These are the best traders. Let me get them on my team. They're gonna trade for me and I'm the fund manager. I'm like the coach, I determine who's on the field plane. All right, all right, I'm gonna jump into some questions. Just put them in the chat now. Appreciate you guys. If there's anything that you want me to show, I could jump back into Cloud Code if you guys have specific questions about that. But yeah, I'll dive into just what's on the screen now. Let's see. Okay, what are your hardware suggestions? Honestly, you don't need like super computer or anything like that. It doesn't really matter because the hardest part of this is gonna be running through Cloud Code, which is an API call to Enthropic, right? So they do all like, they do the hard part. Then we just get there. They're just sending us the data back. So you can think of it. Yeah, you can do this on any computer really. There will be some algorithmic pieces to this. But honestly, it's gonna be really lightweight. It shouldn't be a problem for pretty much any computer. Yes, we'll get a recording for this. Can you please show one example for platform rules using this agent like if it's, yeah, we're gonna dive into that as I mentioned. That's gonna be like a, we're gonna do a whole deep dive into pro firm agents and all that. I wanna take my time and really go into that. So yeah, that will all be in there. Okay, if we have a strategy which is well optimized, but there's more potential, would anywhere in the process, settings be, oh, further optimized, yeah. So yeah, how do we know, okay, basically how do we optimize the strategy? Yeah, absolutely. So in the AI trading floor, which is the program you guys all have access to, that's where you build out a team that can do algorithmic testing. So that's the first step. We're gonna do a, what's called a parameter sweep on any strategy that you have. So we'll be able to optimize it. Now, the key thing though, about optimization is that you don't want to, let me turn my camera back on, you don't wanna overfit, right? So when you're optimizing a strategy, it's kind of counterintuitive. And I put this in the course that you guys have. You can see it in there, you can see inside of the strategy basics and stuff, it goes through all this about how overfitting works, but you wanna make sure that you don't just optimize every little parameter so that it works just in your back testing, but then it fails miserably moving forward, right? You want a strategy that is very robust. That means that when you're optimizing it in backtest, you can, what we call perturb the variables. So you can move the variables a little bit and you still get a good result. So you don't want your strategy to only work if it's perfectly fine-tuned, right? We wanna find something that works in a broad range of parameters. So that's what we're gonna do when we're optimizing a strategy. We're actually looking for something that has a large range of variables that still work in the backtest. So this is another thing, like when we're building agents, we're not gonna, we can overfit the prompt as well. And the same way we can overfit a algorithm, we can overfit the prompt. So that's something we wanna avoid. Like when we're giving it principles about how it makes decisions, we want it to stay principle-based. We don't want it to be like, I only do this when this happens. Or when I see a chart like this, I do this. It's like, that is the same thing as overfitting. We wanna say, okay, I understand the principle of what makes this a good trade. And we gotta teach it to understand that we're weighing dynamic variables that is never a clear filtering system the same way. The same way algorithm works, like just conditions. We wanna basically teach it not to think like that. We wanna have it think from first principles. So there's a very specific way that we're gonna devise our agents so that they learn to think from a principle's perspective. So yeah, that was a good question. Cool. So those were some of the main questions. Any other questions, guys? While we're on here, if there's anything else, I'd love to jump on now and show, if you have any questions about that, but yeah, so that's the main idea. These are some of the they're done running by the way. So we'll see how these do. This was the sector rotation breakouts. I'm really excited about, my back test was did phenomenal for this. I was really excited about these. So I'm running these live now. This is the value investor. I love the value investor. I love the value investor. Some of my best trades have been the value investor. Yeah. I don't know if you guys saw the ETF video that I dropped recently. It's in the course, the robotics ETF. So there's a lot of categories here. We have trading agents, but then there's every type of agent. We could have swing traders. We could have day traders. We could have investors. So one of the things that I do is I asked the agents, I had it, I don't know if you guys saw, but I built a robotics ETF. And basically what I did is I had the agents study several different robotics companies and determine a barbell strategy for how I should invest in a certain ETF that I'm making. So you guys can check it out. It's in the course, but yeah, very happy with the results for that. I think in the last five months, it was 40% or something on that particular portfolio. I need to build a prop for strategies and so on. So it says, are you planning to build prop from strategies and sell them? So I'm gonna be building prop from strategies, but we're gonna be building, like we're gonna build them together. So that's the main idea. So yeah, anything I build guys, when you're in the course is like, you get access to that, right? That's kind of the idea here. We're gonna be building together, where this is a community. I love doing this stuff. Like I explained, I can't stop myself from doing this research. It's so much fun, but I wanna do it with people. It's so much more fun when we're together in a community. And I'm like, hey, I learned this thing. And you're like, hey, I learned this thing. So that's what this is really all about. And go put by the way, you're already in this, just so you know, you got the founders pass, so you're in this. And it says, could you talk about token usage needed in terms of money for these four weeks? So I would recommend, as far as token usage, you probably don't need to get anything too much. So I didn't talk about cursor. Cursor is, we can build agents with cursor. It's basically the cloud code, but it's, anyways, the point is it's much cheaper, but it's not as smart. So you gotta, you can play this game, like if I just need to run some quick back test, I can do it in cursor. But not to get into that point is, as far as pricing goes, I would say just get started with a $20 plan until you run out of tokens. And then you bump up to the $100 plan, $100 per month. And that will probably be fine. So with, keep in mind, the way this works is it resets every, you can just go to status, status to usage. Yeah. So you can see my usage. I have five days, it resets, I'm already at 26%. Yeah. You'll be fine, probably in the $100 plan. I'd use a $200 plan because I'm like running a bunch of agents all the time, but you'll be surprised how much you can get out of $200 plan. It's insane. I would say start small and just upgrade if you need to, but cool. All right, guys. Yeah, any other questions while we're here? This is the insider scout finding the best conviction name. So saying TxO for next. And then here's another thing, as far as like, how do we grade a trade? This is something that I thought a lot about. There's lots of different ways that you can think about it. But the way that I grade a trade is, first of all, it's, you know, how much, I look at things in R, right? So what is my risk to return? I don't ever think about things in percentages. Sometimes, but mostly I think in R, so what does that risk to reward? And then what you want to do is you want to grade a trade based on its expected value. So that's the total R potential times the percent chance like that grade, sorry, that trade will succeed. And it's a little bit slightly more complicated for people who understand how that works. It's not exactly what I said, but that's the idea. And then, I know what I like to do is the expected value per day. So it's not just what the expected value of the trade is, but how fast am I going to collect that expected value? So that's how we grade these different trades. So that's why this one is the number one, because it has the highest conviction, it has the highest expected value per day. So I'm going to go ahead and let me place these trades. I kind of like some of these. So I'm going to go ahead and place my trading orders on top three, actually I'm going to do top two. Okay, I'm going to place those trades right now. And again, I mentioned this earlier, but combining them is also where I found a lot of questions here. What's the schedule on the four weeks? I'm not sure yet. I'm going to ask everybody, but it seems like 5 p.m. is a good time Eastern. So I'll probably be doing the 5 p.m. slot Eastern time. But if I'll be flexible, if people need an additional call or whatever, I'm willing to jump on. I love this stuff. I want to talk about it all the time. I'm more than happy to help whoever needs help if you can't jump on at that specific time. But yeah, it's all going to be recorded. And I'll probably do something like record the main training and then do live calls to actually help almost like office hours where it's like, hey, show me where you're getting stuck. Let's build it together. That's the idea. But yeah, so like I was saying, it's what I've noticed works really well is combining them. You can't always just combine any random agent. They have to have some complimentary pieces. So I found combining the value investor with the insider scout. And I had this other one that pulled it up in a second. It's the, I call it, I'm still testing it, but it's called first principles, pull it up. But basically it looks at the traits from a first principles perspective. So any idea you have, right? And I love finding a really good idea on a YouTube video and then grabbing that transcript, turning it into an agent that start back testing it. You can start testing it. So let's see. Yeah, I'm just going to have it hunt for some. Let's do. So these traits are going to to cancel them. Anyways, I'm just showing again how some of these agents work. Some can be very technical. I'm working on some technical agents, some are more fundamental. And then you can also combine them. One of the ones that I've been working on is a news agent. It will look at the news and it will look for patterns with, for example, some of the best traits I've taken is where, and maybe you guys have had a similar experience where I'm like watching something like in 2022, I was watching crypto and it was at an all-time low or was that a low, not an all-time low. And there was bad news coming out consistently and the price was not budging. It wasn't going any lower. And I'm like, why, like, all the sellers must be gone because the price is not moving at all. So then I bought there, it was like one of a really great purchase. And I'm like, hey, let me make an agent that does the same thing. And I recently saw a video from a former hedge fund manager. He calls it a failed news day or something like that. But it's the same exact idea. So I made an agent that would pull the news on all these different tickers and look for specifically when the lot of bad news was coming out, but the price was not budging. And then that's how we know there's a potential entry point. So that's a really interesting idea. But I'll come up with ideas like all the time, and then I'll just jump on and start coding up these different agents. So it's so much fun once you learn how to do it and you get the process down. And you have the structure, right? As I showed you here, there's like, okay, I need the sandbox, I need the systems. But once I get it, then you can take any idea, you can think of it and build it out. So cool. All right, guys, I appreciate the time. If there's no other questions, I'll wrap up here. I'm excited to have you guys be a part of this. Again, I'm most excited about doing this as a community. As you can tell, I'm passionate about this, but it's more fun to do with people who are also passionate about it. So yeah, we'd love to have you guys in there. Just if you have any questions, you can shoot me an email at mikeatafflaagents.ai and we'll go from there. So again, appreciate you guys, excited to be on this journey with you. And I'll talk to you soon. Thank you.
