# Team Of Ai Trading Agents — Transcript

**Source:** `webinars/team-of-ai-trading-agents.mp4`
**Duration:** 3010.0s (50.2 min)
**Language:** en (prob 1.00)

---

[0.0s - 2.0s] I guess we'll go ahead and get started now.

[2.0s - 3.5s] I appreciate you guys jumping on again.

[3.5s - 4.4s] If you guys have any questions,

[4.4s - 7.4s] just go ahead and just drop it in the chat.

[7.4s - 9.2s] So yeah, we'll dive into it.

[9.2s - 11.7s] So today, what we're going to be talking about is how to build

[11.7s - 15.9s] a team of AI trading agents in Cloud Code.

[15.9s - 18.0s] Let me just turn my camera off so you guys can focus.

[18.0s - 24.9s] Without knowing how to code,

[24.9s - 28.7s] and we're going to watch some live agents actually

[28.7s - 30.9s] find trades for tomorrow, for example,

[30.9s - 35.7s] and I'll show you how to build your own.

[35.7s - 38.7s] So the main idea here is that there's

[38.7s - 41.8s] a really a brand new way to trade.

[41.8s - 44.9s] So there are two main methods.

[44.9s - 48.4s] One is algorithmic, and then where there's discretionary.

[48.4s - 53.3s] But now there's this new category, which is agentic.

[53.3s - 55.5s] So we'll kind of get into what that means in a second.

[55.5s - 57.2s] But here's my promise to you,

[57.2s - 59.5s] you can build a team of AI trading agents in

[59.5s - 61.8s] Cloud Code that trade for you without knowing,

[61.8s - 63.2s] without needing to know how to code.

[63.2s - 64.6s] You just need the right frameworks.

[64.7s - 67.9s] You need the right patterns and the right skills.

[67.9s - 70.4s] And the skills are literally a Cloud Code skill.

[70.4s - 72.9s] If you're not sure what that means,

[72.9s - 74.3s] I'll explain that in a second.

[74.3s - 76.7s] But once you have those things, it becomes easy.

[76.7s - 77.7s] It's going to look intimidating.

[77.7s - 80.5s] I know Cloud Code can be intimidating.

[80.5s - 82.5s] But as soon as you start using it,

[82.5s - 85.4s] and you realize it's really not that hard.

[85.4s - 88.9s] So what this is like, I'm going to show you,

[88.9s - 92.1s] this is like having a team of professional traders,

[92.1s - 94.3s] like elite traders working for you 24-7.

[94.3s - 95.9s] They never get emotional,

[95.9s - 97.5s] and they're always watching the data,

[97.5s - 98.8s] and you don't have to pay them.

[98.8s - 99.8s] You don't have to manage them.

[99.8s - 101.1s] You don't have to do the work.

[101.1s - 103.1s] And you can clone as many as you want.

[103.1s - 106.7s] Okay, so for example, you can take a proven trader strategy

[107.7s - 109.9s] and turn that into an agent.

[109.9s - 112.7s] One I really liked building recently was Martin Luke.

[112.7s - 116.2s] So Martin Luke, he's a 2025 US investing champion

[116.2s - 118.9s] with a 969% return last year.

[118.9s - 122.3s] And he is very generous with his strategy.

[122.3s - 125.6s] He did like a four-hour trade line interview

[125.6s - 128.1s] where he explains exactly how he does what he does.

[128.1s - 130.3s] And there's a lot of source material

[130.3s - 131.5s] where you can go and pull that.

[131.5s - 134.3s] So then we can have agents that go and learn that strategy,

[134.3s - 137.4s] back test that strategy, and then we forward test it, right?

[137.4s - 140.2s] So we can do this with any type of trading strategy,

[140.2s - 142.1s] with any timeframe, with any asset.

[142.1s - 145.2s] If a human can do it, then an agent can do it.

[145.2s - 147.8s] So that's the really exciting thing about this.

[147.8s - 150.5s] So before, as I mentioned,

[150.5s - 153.9s] there was really just algorithms.

[153.9s - 156.1s] The old way was just number crunching.

[157.1s - 160.9s] And now we have LLMs, right?

[160.9s - 162.5s] We have intelligence.

[162.5s - 164.2s] And now an agent can read the chart,

[164.2s - 167.3s] it can read the news, and it can use discretion,

[167.3s - 168.7s] it can use judgment.

[168.7s - 172.0s] So what made algorithms difficult to work,

[172.0s - 174.1s] they do work, and I'll explain that again in a second,

[174.1s - 176.9s] but there wasn't much judgment, right?

[176.9s - 180.4s] It's like you have a set of if-then conditions.

[180.4s - 183.1s] And they can't, or they have a hard time

[183.1s - 185.5s] weighing different dynamic factors.

[185.5s - 188.1s] But what makes a good discretionary trader

[188.1s - 189.9s] is that they can look at different variables

[189.9s - 192.1s] that are not all just numbers, right?

[192.1s - 193.4s] They might be looking at the news,

[193.4s - 195.0s] or the macroeconomic climate,

[195.0s - 197.4s] and then they're also looking at the technicals,

[197.4s - 199.5s] and they can kind of pattern match

[199.5s - 202.1s] to these different scenarios and weigh things differently.

[202.1s - 204.3s] And that's now what agents can do,

[204.3s - 205.8s] and they're only getting smarter.

[205.8s - 209.7s] Like a year ago, they weren't really as good at trading,

[209.7s - 210.7s] but they're just getting better,

[210.7s - 214.2s] and in the past like six months, they crossed this threshold,

[214.2s - 217.9s] where now they're getting exceptionally good at this,

[217.9s - 219.2s] and they're only getting better and better.

[219.2s - 221.4s] So this is a skill you have to learn.

[221.4s - 223.2s] And the best part is, again,

[223.2s - 224.9s] we can see what they're thinking.

[224.9s - 228.9s] This isn't a black box, we can actually see their reasoning.

[228.9s - 231.0s] So if you guys don't know who I am, my name is Mike Andia.

[231.0s - 233.5s] I was a robotics engineer,

[233.5s - 234.6s] I used to work for Boeing,

[234.6s - 236.9s] I did a thesis on modeling financial markets

[236.9s - 238.7s] using mass-spring systems.

[239.1s - 243.6s] So I've been obsessed with this type of stuff for a long time.

[243.6s - 247.9s] I've tried building every type of bot you could think of,

[247.9s - 249.5s] even before there was AI and stuff.

[249.5s - 250.9s] So I would like buy hand,

[250.9s - 252.9s] try to build crypto gridbots and stuff.

[252.9s - 257.6s] And I actually scraped like 100 million transactions

[257.6s - 259.8s] on the crypto market one time,

[259.8s - 261.8s] and it took a long time as a long project,

[261.8s - 263.9s] but I was trying to find the best crypto trader.

[263.9s - 265.8s] So I was like scraping all of that data.

[265.8s - 267.5s] So I've done everything you really think of

[267.5s - 269.8s] as far as algorithms have gone.

[269.8s - 271.7s] But I was always kind of disillusioned

[271.7s - 275.0s] because I can never like felt like I never could crack the code.

[275.0s - 277.2s] I kept trying, I mean, like for years,

[277.2s - 279.5s] I think back to like some of the vacations that I've been on,

[279.5s - 282.3s] I always have a time where there's me in the corner

[282.3s - 283.7s] on my computer coding,

[283.7s - 285.5s] even though I'm supposed to be having fun on vacation,

[285.5s - 288.4s] like I'm always trying to figure this out.

[288.4s - 290.8s] But you know, algorithmic trading

[290.8s - 292.1s] is really like a game for hedge funds.

[292.1s - 294.9s] It does work and you can get it to work,

[294.9s - 297.3s] but it's more of like a game of patience.

[297.3s - 298.3s] And you got to have your algorithms,

[298.3s - 299.4s] you got to let them run.

[299.4s - 300.9s] They're going to have drawdowns that is what it is.

[300.9s - 303.2s] And you try to stack it on a core legit strategies.

[303.2s - 305.2s] And that's how algorithmic trading works, right?

[305.2s - 307.8s] But then LLMs arrived, right?

[307.8s - 310.5s] This was like three or four years ago,

[310.5s - 313.4s] chat GBD comes out at first, it was just text,

[313.4s - 315.5s] but eventually there was images that you could input.

[315.5s - 316.5s] Maybe you guys have tried this

[316.5s - 318.5s] where you go into like chat GBT or Claude

[318.5s - 320.9s] and you take a screenshot of your chart

[320.9s - 323.5s] and you're like, is this a good trade or not?

[323.5s - 325.1s] You know, that's how it all started.

[325.1s - 327.7s] And I was doing this several years ago,

[327.7s - 330.7s] trying to see where's the edge with this thing?

[330.7s - 332.0s] And I would try everything

[332.0s - 334.1s] and eventually I learned how to use the API

[334.1s - 337.8s] and I was pulling data from YouTube transcripts,

[337.8s - 340.0s] like Stan Weinstein, I would get his method

[340.0s - 342.2s] and I would put it in as a system prompt

[342.2s - 345.7s] and I would load in a bunch of images

[345.7s - 347.3s] and I would try to see, you know,

[347.3s - 350.3s] can it categorize trades properly?

[350.3s - 351.6s] Is there any edge here?

[351.6s - 353.1s] But at that time it was really expensive.

[353.1s - 356.6s] I would spend like $25 just to test a hundred

[356.6s - 358.6s] or so different images.

[358.6s - 360.5s] So if I wanted to test thousands,

[360.5s - 362.5s] it was just not really viable

[362.5s - 365.3s] to really find a strategy that was gonna work.

[366.7s - 369.2s] So fast forward a little bit

[369.2s - 370.9s] and after doing this for long enough,

[370.9s - 372.7s] testing different things, I realized something.

[372.7s - 373.9s] This is my first breakthrough

[373.9s - 375.4s] and this is what's called a supervisor.

[375.4s - 377.0s] So this is where you guys should,

[377.0s - 379.8s] I'll try to start dropping in like vocabulary to understand.

[379.8s - 382.6s] So a supervisor agent and this is where I started,

[382.7s - 384.5s] again, I found the first hints

[384.5s - 387.1s] at like where the real edge isn't with this,

[387.1s - 389.3s] is when you take an algorithm

[389.3s - 391.2s] and you combine it with an LLM.

[391.2s - 394.3s] So for example, let's say you have an algorithm

[394.3s - 396.4s] that finds breakouts.

[396.4s - 399.0s] So you have a if then statement, right?

[399.0s - 400.7s] You have some kind of code

[400.7s - 403.3s] that's looking for a specific set of conditions

[403.3s - 405.3s] and says, okay, this is a potential breakup.

[405.3s - 407.7s] Now a regular algorithm would just take all those traits,

[407.7s - 411.4s] but then you layer in a supervisor on top of it.

[411.4s - 415.7s] This is where you have an LLM, look at that set up

[415.7s - 418.6s] and essentially grade that set up using discretion.

[418.6s - 421.8s] So using things that the just the number crunching can't see.

[421.8s - 424.7s] So we'll give it images of the charts on multiple timeframes.

[424.7s - 427.0s] We'll give it, let's say, fundamental data.

[427.0s - 430.4s] We'll give it whatever any kind of data you wanna give it,

[430.4s - 433.0s] you could give it a gamma exposure,

[433.0s - 435.2s] you could give it the macroeconomic data,

[435.2s - 439.1s] you could give it other charts or other asset classes

[439.1s - 440.8s] that maybe would give it hints on

[440.8s - 442.1s] if this was a good trait or not.

[442.1s - 445.6s] Like I'll talk about the sector rotation in a second.

[445.6s - 447.7s] But the point is we take an algorithm

[447.7s - 449.7s] and we layer it with an LLM, okay?

[449.7s - 451.3s] And that's where I really start to see

[451.3s - 453.6s] some edge with this process.

[453.6s - 458.6s] But the second breakthrough came when cloud code came out,

[458.7s - 463.3s] because now I wasn't just taking a simple LLM process

[463.3s - 466.6s] or large language model with through just one snapshot.

[466.6s - 470.1s] I was able to have essentially multiple snapshots

[470.1s - 473.2s] where now you have an agent is looking at things

[473.2s - 474.2s] like it has tools.

[474.2s - 475.7s] So it's looking at different charts.

[475.7s - 477.8s] It's pulling and doing its own research.

[477.8s - 479.5s] Then it's making its own decisions

[479.5s - 480.8s] about what tools it wants to use.

[480.8s - 482.4s] So does it wanna go read the news now?

[482.4s - 484.3s] Does it wanna pull economic data?

[484.3s - 486.7s] And it's deciding, okay, it wants to look at the chart.

[486.7s - 488.8s] Again, maybe it wants to look at a different timeframe.

[488.8s - 490.7s] Maybe it wants to look at different indicators.

[490.7s - 493.1s] So it's making its own decisions.

[493.1s - 494.7s] So that's the difference between, let's say,

[494.7s - 497.9s] an automated process and an agent process

[497.9s - 500.3s] is where the agent actually makes its own decisions.

[500.3s - 502.2s] And then yes, it could even place the orders for you.

[502.2s - 504.3s] So this was the next level.

[504.3s - 508.4s] And then the most recent phases where we actually put

[508.4s - 510.8s] all that together, where the agent manages

[510.8s - 512.5s] the whole process for us.

[512.5s - 515.3s] So it's not just point in time decision-making,

[515.3s - 520.0s] but then it's looping so that on whatever interval

[520.0s - 522.1s] we want it to be looking at the chart,

[522.1s - 525.3s] or it sets its own alerts as well,

[525.3s - 527.0s] then it will actually manage the trade.

[527.0s - 528.0s] It will trail it, stop it.

[528.0s - 529.6s] It will decide, hey, now is a good time to get out,

[529.6s - 532.1s] or no, let's actually let this trade play out,

[532.1s - 534.0s] and it can help us manage the trade.

[534.0s - 536.3s] So those are like all the levels here.

[536.3s - 538.5s] We have the, just starting with an algorithm,

[538.5s - 540.9s] then we have supervisors, then we have agents,

[540.9s - 544.0s] and then we have a fully managed trade.

[544.0s - 547.5s] So in the beginning, this looks complicated.

[547.5s - 549.4s] Like if you're just getting started with cloud code,

[549.4s - 550.9s] it's gonna look like, you know,

[550.9s - 553.0s] a lot of Lego pieces all over the floor.

[554.0s - 556.3s] But once we put it together,

[557.1s - 558.9s] into one beautiful piece of architecture,

[558.9s - 560.3s] I'm gonna show you what that is,

[560.3s - 562.2s] then you'll see that this is actually something

[562.2s - 564.3s] that makes sense, okay?

[564.3s - 567.6s] It's not that complicated and it's very simple.

[567.6s - 569.7s] And the whole objective here,

[569.7s - 572.0s] of just like when you have all these Lego pieces,

[572.0s - 574.4s] and you wanna get to this end state,

[574.4s - 576.4s] where you have this satisfaction of like,

[576.4s - 577.7s] yes, I built the thing,

[577.7s - 579.9s] that's what it feels like when you build an agent,

[579.9s - 584.6s] a trading agent, we get it to consolidate into one command.

[584.6s - 586.9s] And I'll show you examples of what this looks like,

[586.9s - 587.7s] but this is the goal,

[587.7s - 589.0s] and this is like the most satisfying part,

[589.0s - 590.3s] when you do all the back testing,

[590.3s - 592.1s] and you have all the pieces in place,

[592.1s - 593.7s] and you have all the scripts and the Python scripts

[593.7s - 596.9s] and the skills documented,

[596.9s - 600.9s] and you get it all consolidated into one single line.

[600.9s - 603.6s] And once you have that, all you do,

[603.6s - 605.4s] and whatever interval that's every morning you come

[605.4s - 608.3s] into your office and you just run this single command

[608.3s - 610.2s] for whatever agent you wanna run.

[610.2s - 614.7s] And that's where everything gets really fun actually.

[614.7s - 615.7s] And this is where I am now.

[615.7s - 619.5s] I have a bunch of agents that are all packaged up like this,

[619.5s - 621.8s] that have been tested and that I'm forward testing

[621.8s - 624.5s] and using live, and this is for the first time

[624.5s - 626.8s] that I'm consistently profitable,

[626.8s - 630.4s] and I have like near zero time trading now.

[630.4s - 633.3s] I spend all my time enjoying building these things,

[633.3s - 635.2s] and I have fun doing the research

[635.2s - 638.2s] and finding out new agents to make,

[638.2s - 641.2s] but I don't have to spend like any time trading anymore.

[641.2s - 645.1s] So we can really just build these once and use them forever.

[645.1s - 648.8s] So I wanna show you some examples where actually I'm gonna do it live

[648.8s - 651.3s] in a second to show you them actually running.

[651.3s - 654.6s] But here's a quick example of one that I recently built.

[654.6s - 657.4s] This should be in your course portal, by the way.

[657.4s - 658.8s] Everybody should have access to this

[658.8s - 661.3s] where they can see the sector rotation breakout build.

[661.3s - 665.7s] You can see my entire process where I didn't even really know

[665.7s - 666.6s] how it was gonna end.

[666.6s - 669.9s] I documented the whole experience of finding the edge

[669.9s - 672.4s] first with an algorithm, then we turn it agentic.

[672.4s - 673.9s] So that'll make more sense when you watch the video,

[673.9s - 676.9s] but essentially what this one does is it first,

[676.9s - 678.9s] it ranks the sectors.

[678.9s - 682.2s] So it ranks the 11 market sectors by money flow

[682.2s - 683.8s] at that point in time.

[683.8s - 687.0s] And then it has a blind trader agent.

[687.0s - 689.9s] It reads the charts, we anomalize the charts,

[689.9s - 691.2s] I'll explain what that means later.

[691.2s - 693.1s] Basically we remove any kind of hints

[693.1s - 696.0s] so that the agent doesn't know what ticker it is.

[696.0s - 698.2s] And then we allow the ticker, sorry,

[698.2s - 700.0s] we allow the agent to make decision

[700.0s - 702.0s] about the conviction on that trade.

[702.0s - 704.1s] And it's doing this over 90 different stocks.

[704.1s - 706.6s] It's scanning, looking for fresh breakouts.

[706.6s - 710.7s] And then it determines the entry point, the buy point,

[710.7s - 714.5s] or rather the target and the stop loss.

[714.5s - 715.9s] Okay, so this is the sector rotation.

[715.9s - 716.8s] I'm gonna do this live in a second

[716.8s - 718.8s] so I can actually see how this works.

[718.8s - 721.7s] This is another agent that I built a little while ago.

[721.7s - 723.1s] This is one of my favorites.

[723.1s - 726.7s] It combines value investing with technical analysis.

[726.7s - 730.5s] And that's where I found these agents have so much edge

[730.5s - 732.3s] because they're really good at understanding

[732.3s - 733.8s] like first principles thinking.

[733.8s - 736.7s] But then when you combine that with technical analysis,

[736.7s - 741.3s] that's right now that's like one of my best performing strategies

[741.3s - 744.8s] is like really leveraging the intelligence of these things.

[744.8s - 747.9s] So this is Manish Pabrai,

[747.9s - 751.0s] and he is one of the, I guess you could say,

[751.0s - 752.5s] like an expert investor, let's call him that.

[752.5s - 756.3s] He was friends with Warren Buffett and things like that.

[756.3s - 758.2s] And what I did is I took his process,

[758.2s - 760.9s] I took his transcript from one of his videos

[760.9s - 763.2s] and I thought, hey, can we turn this into a process

[763.2s - 764.4s] that an agent can use?

[764.4s - 769.4s] So what it does is it scans the latest 13F filings

[769.7s - 774.3s] for a value, basically it's looking for like top value stocks.

[775.3s - 778.0s] And it's looking for things like low PE, low BE,

[778.0s - 781.2s] high free cash flow, things like that.

[781.2s - 783.5s] And then it's looking at multiple timeframes,

[783.5s - 787.0s] it actually takes images of the charts, it scans them,

[787.0s - 791.4s] it runs a two by four test of basically it has like a five

[791.4s - 793.3s] signals that it's looking for.

[793.3s - 796.4s] And then it outputs this thesis for you

[796.4s - 797.5s] that a 10 year old could read.

[797.5s - 800.0s] That's what I love about this is it makes it so,

[800.0s - 802.6s] so simple to understand if this is a good investment.

[802.6s - 804.4s] But then it also looks at charts, like I said,

[804.4s - 806.7s] and it tries to find if this is a good entry point as well.

[806.7s - 810.0s] So it's combining technicals with fundamentals.

[810.0s - 811.8s] And then there's, and I'm gonna show you these live

[811.8s - 814.5s] in a second, this one, the third, this is the last one

[814.5s - 818.2s] is the insider scout, what this one does is,

[818.2s - 820.3s] I don't know if you guys are aware of Open Insider,

[820.3s - 823.3s] but it's a website that has the SEC form

[823.3s - 826.5s] for insider trading, and you can basically see

[826.5s - 831.5s] when executives are buying their own stock

[832.3s - 834.5s] or selling their own stock, okay.

[834.5s - 836.4s] Now it does take some discretion to know,

[836.4s - 837.9s] okay, who's the person buying the stock?

[837.9s - 841.4s] Is this somebody who, is this a meaningful purchase or not?

[841.4s - 842.6s] And that's where the agents excel.

[842.6s - 845.3s] And then they take that, they combine that

[845.3s - 848.3s] with technical analysis, they do research on the people buying,

[848.3s - 849.9s] they do research on the companies,

[849.9s - 853.1s] and then we're looking for a catalyst plus the technicals.

[853.1s - 854.9s] So that's the insider scout.

[854.9s - 857.3s] So these are just examples of different agents

[857.3s - 859.5s] that you can build, but ideally you see

[859.5s - 862.8s] that this is a process that combines

[862.8s - 864.5s] not just number crunching, right?

[864.5s - 866.8s] We have number crunching in there, right?

[866.8s - 868.5s] We have a scanner that's built in,

[868.5s - 870.1s] we have technicals that are built in,

[870.1s - 874.7s] but there's also that fundamental aspect of it as well.

[874.7s - 880.3s] So let me go ahead and show you some examples of this now.

[880.3s - 882.0s] So I'll go ahead and basically,

[882.0s - 887.0s] I'm gonna go forward slash sector rotation breakouts,

[888.1s - 889.9s] and we'll see that this is gonna start

[889.9s - 891.0s] running the entire process.

[891.0s - 893.1s] Now I don't have to do any coding here,

[893.1s - 896.3s] I don't have to know how this thing works,

[896.3s - 900.2s] I'm gonna go ahead and do real time in order to run this.

[900.2s - 901.6s] Now in order to build this, obviously,

[901.6s - 906.4s] it takes some technical understanding,

[906.4s - 908.0s] but that's what I'm gonna show you how to do.

[908.0s - 910.6s] I'm gonna give you the skill sets to be able to do this,

[910.6s - 911.5s] and it's not that complicated

[911.5s - 913.0s] once you have the frameworks.

[913.9s - 915.1s] So it's running right now,

[915.1s - 918.8s] it's gonna start pulling the scans,

[918.8s - 919.7s] and then once it gets to scans,

[919.7s - 921.1s] it will actually make,

[921.1s - 923.4s] so here's the scan outputs that we're getting,

[923.4s - 926.9s] then it's gonna actually take images of the charts,

[926.9s - 928.4s] and it's gonna do the analysis.

[928.4s - 933.0s] Okay, here's another one I'm gonna run in parallel,

[933.0s - 934.0s] while you investor,

[935.2s - 940.0s] and then I'll also run the insider scout.

[940.0s - 942.5s] Okay, so these are gonna run,

[942.5s - 945.0s] I have a demo because this takes a few minutes,

[945.0s - 946.1s] and you can see we can pick,

[946.1s - 947.7s] do we wanna look for positional trades,

[947.7s - 948.7s] wanna look for swing trades?

[948.7s - 950.5s] So these are all things that you can program in.

[950.5s - 952.6s] You can have a literally set of questions

[952.6s - 955.4s] that you wanted to ask you as a user every time,

[955.4s - 957.3s] and then it's as simple as that,

[957.3s - 959.4s] like you can program in the questions,

[959.4s - 960.3s] you answer the questions,

[960.3s - 962.9s] then it goes and it does its thing, right?

[962.9s - 967.9s] So here we're looking for the insider trading.

[968.5s - 970.9s] What I also found is that when you combine agents,

[970.9s - 974.2s] so if I combine the insider scout and the VIC,

[974.2s - 975.4s] they get even better.

[975.4s - 978.4s] So you can also figure out which ones combine well,

[978.4s - 979.6s] and we'll talk about that later.

[979.6s - 982.9s] So this is running, I'm gonna show you a quick demo

[982.9s - 985.7s] of what it looks like when you have this

[985.7s - 989.2s] tied to an actual user interface,

[990.5s - 992.4s] and that's part of the process is like,

[992.4s - 994.0s] we always wanna tie our agents

[994.0s - 996.6s] to something that we can visually see, right?

[998.2s - 1001.3s] Okay, so this is the agent scanning right now,

[1001.3s - 1003.4s] and now we're actually gonna be able to see visually

[1003.4s - 1006.3s] what it's finding and what it's actually,

[1006.3s - 1008.1s] why it's making those decisions, right?

[1008.1s - 1009.1s] And we have all these different agents

[1009.1s - 1011.5s] where the sector rotation running,

[1011.5s - 1014.5s] value-messer, these are running,

[1014.5s - 1017.0s] and we'll let them, and then here's this insider scout.

[1017.0s - 1019.9s] So you see this one found five trades, this one found three.

[1019.9s - 1022.6s] So we can look into it, and we can, again,

[1022.6s - 1026.0s] we wanna be able to read why is it making that decision?

[1026.0s - 1027.1s] This isn't just a black box,

[1027.1s - 1029.7s] we wanna be actually understand the decision that it's making.

[1029.7s - 1031.7s] We can then visually see the chart,

[1031.7s - 1034.4s] and visually see like why it marked the chart the way it did,

[1034.4s - 1036.0s] right, and here are a bunch of different breakouts

[1036.0s - 1039.5s] that happened recently, this one you can see,

[1039.5s - 1041.0s] actually did really, really well,

[1041.0s - 1043.6s] see if you had a great breakout here.

[1043.6s - 1046.3s] So that's one example here is the value-investor.

[1047.5s - 1049.5s] Again, the main idea is where we can read

[1049.5s - 1052.2s] and why is this a great investment,

[1052.2s - 1054.4s] or why is this a great trade, right?

[1054.4s - 1056.5s] So each one will give you a thesis,

[1056.5s - 1059.1s] it will give you its own way of marking up the chart,

[1059.1s - 1061.6s] whatever that agent specializes in,

[1061.6s - 1064.1s] you can have it show those particular indicators.

[1064.1s - 1066.7s] So you can have the chart show you whatever you want it to show you.

[1066.7s - 1069.5s] This is just an example of these agents, right?

[1069.5s - 1072.9s] But the point is you can make this as customized as you want,

[1072.9s - 1075.0s] you can have it highlight and explain

[1075.0s - 1077.4s] whatever you wanna see here, right?

[1078.3s - 1081.9s] So then we can look at the insiders as well.

[1081.9s - 1086.4s] Okay, so these are running out.

[1086.4s - 1087.5s] Now let's look at the,

[1087.5s - 1089.7s] see if we've got an actual response here.

[1089.7s - 1093.2s] So here's the sector rotation breakout.

[1093.2s - 1097.6s] So these are the trades that is saying are great for tomorrow.

[1097.6s - 1101.6s] See if the value-investor is going up with anything now.

[1102.7s - 1104.4s] And I'll explain this later,

[1104.4s - 1108.3s] but you can also attach this to your broker, right?

[1108.3s - 1110.8s] Now that's, like you gotta do that safely,

[1110.8s - 1112.4s] there's a safe way to do it, obviously.

[1112.4s - 1116.0s] But I'm gonna do forward slash place orders,

[1116.0s - 1121.0s] and I'm gonna say let's take the two trades,

[1121.7s - 1126.7s] and I'll say max risk, let's just say $100, okay.

[1127.7s - 1131.0s] So now it's gonna instantly place these orders on my account

[1131.0s - 1132.9s] with the stop loss and all that.

[1132.9s - 1134.1s] And obviously you can program,

[1134.1s - 1137.1s] this is just another, again, forward slash command, right?

[1137.1s - 1140.5s] That we can program into however we want it to work.

[1140.5s - 1144.5s] We can, whatever type of orders you want to be placed,

[1144.5s - 1145.3s] however you want it.

[1145.3s - 1147.1s] You can also give it additional parameters,

[1147.1s - 1149.1s] or again, that's fully customizable.

[1149.1s - 1151.5s] But the point is you consolidate everything

[1151.5s - 1153.9s] into these little commands like this,

[1153.9s - 1155.4s] and you can see how easy this becomes, right?

[1155.4s - 1160.1s] I can run any agent I want in just one little phrase,

[1160.1s - 1162.8s] and I can go ahead and set these trades up.

[1162.8s - 1166.2s] And they just end up asking me simple questions like this,

[1166.2s - 1167.0s] and it's that simple.

[1167.0s - 1170.2s] You can also do this from your phone, remote control,

[1170.2s - 1172.7s] and you can run these agents from your phone as well.

[1172.7s - 1175.4s] And then just not to get too complicated too fast,

[1175.4s - 1176.8s] but you can also loop these agents.

[1176.8s - 1180.8s] So I can say loop every one hour.

[1180.8s - 1183.0s] And now these agents are gonna run every hour,

[1183.0s - 1184.5s] you can run them every five minutes.

[1184.5s - 1187.1s] So you can kind of see how these can become,

[1187.1s - 1189.3s] once you get this process consolidated,

[1189.3s - 1191.6s] it can start being automated as well.

[1191.6s - 1193.7s] And these, you don't have to have them placing trades,

[1193.7s - 1195.5s] I'm doing that here, just an example.

[1195.5s - 1197.0s] You can see the orders placed.

[1197.0s - 1199.9s] But you could just have this set up

[1199.9s - 1201.1s] as an alert.

[1201.1s - 1203.1s] So the agent's job will be,

[1203.1s - 1206.1s] hey, send me a message on WhatsApp or message in Slack

[1206.1s - 1208.9s] or Discord, wherever you want that message to go.

[1208.9s - 1212.3s] So the agent can be studying the chart every minute

[1212.3s - 1214.4s] if you want, watching it all the time.

[1214.4s - 1217.1s] And as soon as that agent sees a potential opportunity,

[1217.1s - 1218.5s] you get that message on your phone,

[1218.5s - 1221.5s] and the agent explains exactly why it sees that opportunity

[1221.5s - 1223.5s] in the way that you like to see the trade setup,

[1223.5s - 1226.9s] it grades it for you, and that's the whole process.

[1226.9s - 1229.2s] So you can see there's levels here of automation.

[1229.2s - 1230.5s] It doesn't have to be,

[1230.5s - 1232.5s] and I'm gonna get into that in a second.

[1232.5s - 1235.1s] It doesn't have to be something that is completely automated.

[1235.1s - 1237.9s] You can be in as much control as you want.

[1237.9s - 1240.4s] So that's what I call co-pilot agent,

[1240.4s - 1244.0s] where it does the majority of the heavy lifting.

[1244.0s - 1247.7s] So it's not necessarily,

[1247.7s - 1250.3s] like you just saw it could place a trades if you want,

[1250.3s - 1252.1s] but it could just filter things down,

[1252.1s - 1253.9s] like you saw as well,

[1253.9s - 1256.9s] it filtered it down to just a handful of trades.

[1256.9s - 1259.2s] So rather than me having a look through 100 charts,

[1259.2s - 1260.9s] now I'm just looking at three charts,

[1260.9s - 1262.7s] and I can read why these are good opportunities,

[1262.7s - 1265.0s] and I can go and spend five minutes

[1265.0s - 1267.3s] looking at the things that actually matter,

[1267.3s - 1269.1s] rather than my entire day,

[1269.1s - 1270.6s] looking at a bunch of charts that weren't great

[1270.6s - 1271.8s] to begin with, right?

[1271.8s - 1273.8s] So that's what this is all about.

[1273.8s - 1278.3s] It's really consolidating this into a simple process

[1278.3s - 1281.2s] and managing your attention, right?

[1281.2s - 1282.2s] And this is, again, just showing

[1282.2s - 1284.0s] you could also do forward slash manage trade,

[1284.0s - 1285.8s] where it will look at all your positions,

[1285.8s - 1288.4s] and it will go and deploy each agent

[1288.4s - 1291.0s] and manage them on whatever time interval that you want.

[1292.2s - 1294.0s] So again, it protects your attention,

[1294.0s - 1296.4s] your most valuable asset becomes your attention, right?

[1296.4s - 1300.1s] Because now you no longer have to be doing so many things,

[1300.1s - 1302.1s] the agents are gonna do their work for you,

[1302.1s - 1303.5s] give you the best opportunities,

[1303.5s - 1306.2s] and then you can just spend the least amount of time

[1306.2s - 1308.6s] on the most important opportunities

[1308.6s - 1310.1s] and find those best setups.

[1310.1s - 1312.3s] So it's like a curation and filtration process,

[1312.3s - 1314.4s] specifically built for your trading style.

[1314.4s - 1316.6s] And again, if you don't have a trading style,

[1316.6s - 1318.4s] you can go and find those expert traders,

[1318.4s - 1320.1s] like I showed you earlier.

[1320.1s - 1321.7s] You can find people, you can find strategies

[1321.7s - 1323.9s] that already work and turn them into agents.

[1325.2s - 1327.1s] Okay, so now you might be thinking,

[1327.1s - 1328.9s] well, how do you know an agent works?

[1328.9s - 1332.5s] Well, we're gonna back test our agents.

[1332.5s - 1336.2s] So this is something that I'm gonna teach you guys.

[1336.2s - 1339.9s] And the way that we back test is with a,

[1339.9s - 1342.2s] what I call a sandbox.

[1342.2s - 1347.2s] So back testing and algorithm is pretty easy.

[1347.2s - 1348.1s] It's just an, you know,

[1348.1s - 1350.1s] if that same ends to run it on some back test.

[1350.1s - 1353.5s] Back testing an agent is a bit more complicated,

[1353.5s - 1356.7s] but I've packaged it and again into a simple command.

[1356.7s - 1359.9s] And what we do is we essentially build

[1359.9s - 1361.4s] what's called a data harness.

[1361.4s - 1364.0s] So we take the data, we put it in a sandbox

[1364.0s - 1365.8s] and we allow that agent to only look at the data

[1365.8s - 1367.9s] in the sandbox and then make its decisions

[1367.9s - 1368.7s] and work through that.

[1368.7s - 1370.1s] So there's ways to do that

[1370.2s - 1373.1s] where we can actually back test our agents.

[1373.1s - 1375.7s] And then what we can do is we'll forward test the agent.

[1375.7s - 1379.4s] So then we validate, hey, this idea has legs.

[1379.4s - 1380.9s] Now let's forward test it

[1380.9s - 1383.5s] and just basically have the agent paper trade.

[1383.5s - 1384.4s] And once we see that,

[1384.4s - 1385.7s] then we can start adding size to our,

[1385.7s - 1388.1s] and actually trading with the agent.

[1388.1s - 1389.9s] Okay, so do you need to be technical?

[1390.9s - 1392.4s] No, I mean, as long as you can do this,

[1392.4s - 1395.9s] you can use agents, right?

[1395.9s - 1399.3s] I'm gonna show you, I've already built the infrastructure.

[1399.3s - 1402.8s] Right, so I'm gonna give you like the skills

[1402.8s - 1404.4s] that literally they're called skills,

[1404.4s - 1407.8s] their files, what you just saw that forward slash commands.

[1407.8s - 1409.5s] These are called cloud code skills

[1409.5s - 1410.8s] and they're packaged up

[1410.8s - 1414.2s] so that it's gonna, does the heavy lifting for you?

[1414.2s - 1419.7s] So you don't have to know how to do all these pieces.

[1419.7s - 1422.0s] And again, as you just saw,

[1422.0s - 1423.6s] we do run a forward slash command

[1423.6s - 1425.1s] and we can get tomorrow set up.

[1425.1s - 1427.1s] And that was just on the daily timeframe.

[1427.1s - 1429.9s] You can do this on hourly timeframe, five minute time,

[1429.9s - 1431.1s] whatever timeframe you wanna do it on,

[1431.1s - 1433.3s] you can run that command as much as you want.

[1433.3s - 1436.4s] The only constraint to that is how much tokens

[1436.4s - 1439.1s] is being used by your agent.

[1439.1s - 1442.5s] And you can just get a max account for cloud.

[1442.5s - 1444.9s] I use a max account and I have more than enough tokens.

[1446.0s - 1447.2s] So will this work for me?

[1447.2s - 1450.4s] Some people use prop firms or different brokers,

[1450.4s - 1452.0s] things like that.

[1452.0s - 1454.5s] At the end of the day, this is simply a tool, right?

[1454.5s - 1458.9s] So you don't have to connect this to your,

[1459.8s - 1461.5s] it doesn't have to be automated trading, right?

[1461.5s - 1464.3s] It's just gonna be filtering trades for you.

[1464.3s - 1466.4s] You'll get the trade and you can manually place your order.

[1466.4s - 1469.0s] So no matter what account you're using,

[1469.0s - 1470.4s] no matter what broker you're using,

[1470.4s - 1473.3s] no matter what prop firm you're using, you can do this.

[1473.3s - 1475.4s] Now, some of you might be,

[1475.4s - 1477.4s] hey, I actually want to be automated,

[1477.4s - 1479.3s] then obviously you're gonna need a prop

[1479.3s - 1481.1s] from that allows for automation

[1481.1s - 1484.7s] or you're gonna need a broker that has an API that you can access.

[1484.7s - 1488.0s] So there's like different levels of automation here,

[1488.0s - 1489.7s] but at the end of the day,

[1489.7s - 1491.5s] anybody can use this on any account

[1491.5s - 1494.1s] because you can think of it's like a tool, right?

[1494.1s - 1496.9s] It doesn't have to plug directly into your broker anything.

[1498.4s - 1500.5s] Okay, so I kind of just explained that.

[1501.7s - 1503.7s] So the moment, again, the idea here is the moment

[1503.7s - 1505.0s] you find a setup, it will alert you

[1505.0s - 1507.8s] and then you can go and place your trades.

[1507.8s - 1510.5s] And you get an alert like this wherever you'd want to get it.

[1511.9s - 1514.3s] Here's a potential trade, it would show you the reasoning,

[1514.3s - 1516.0s] you can click on it and you can understand

[1516.0s - 1517.2s] how it works, right?

[1518.4s - 1520.7s] So whether that's WhatsApp or I could show you

[1520.7s - 1525.5s] how to connect it to wherever you want to get an alert.

[1525.5s - 1527.6s] Okay, so what about funded accounts?

[1527.6s - 1529.6s] Can it pass the challenge?

[1529.6s - 1531.6s] And here's one of the things that's really interesting

[1531.6s - 1534.3s] is like you can build an agent

[1534.3s - 1537.9s] that fully understands your prop firms.

[1537.9s - 1540.4s] So again, this is for people who use like funded accounts

[1540.4s - 1543.5s] that fully understands the rules for your prop firm, right?

[1543.5s - 1547.3s] So there's very specific rules.

[1547.3s - 1549.1s] You know, you can't have a certain amount of drawdown,

[1549.1s - 1550.9s] you can't have a certain amount of losses each day

[1550.9s - 1555.0s] and your wins even have to be within a certain,

[1555.0s - 1557.8s] what they're looking for is very reliable trading, right?

[1557.8s - 1560.2s] So you can build your agent and back test it

[1560.2s - 1563.2s] to make sure it would pass the challenge

[1563.2s - 1566.2s] and to make sure that it would actually get paid out, right?

[1566.2s - 1570.9s] So the agent will study the criteria

[1570.9s - 1574.8s] for whatever firm you're using and then it will learn that.

[1574.8s - 1578.0s] And then as it's back, as we're back testing it,

[1578.0s - 1581.4s] it will run its results across the criteria

[1581.4s - 1584.0s] and it will understand what actually success is.

[1584.0s - 1587.6s] And it will train it to learn how to trade the right way

[1587.6s - 1591.3s] for that particular, for that particular prop firm, right?

[1591.3s - 1593.5s] So that's a, you can build,

[1593.5s - 1594.9s] the point is you can do this for prop firms,

[1594.9s - 1596.3s] you can do this for any kind of trading.

[1596.3s - 1598.6s] If a human can do it, an agent can do it.

[1598.6s - 1600.0s] And yeah, we're gonna do a whole series

[1600.0s - 1602.6s] specifically on prop firms and funded accounts

[1602.6s - 1604.2s] and things like that.

[1604.2s - 1606.0s] It's something I'm really interested in,

[1606.0s - 1609.2s] diving deep into like specifically futures day trading.

[1609.2s - 1614.1s] And yeah, I think that there's a lot of exciting agents

[1614.1s - 1617.2s] that we can build there.

[1617.2s - 1622.2s] Okay, so we kind of talked about building some different agents.

[1622.2s - 1626.1s] But the main idea here is that we don't wanna just have

[1626.1s - 1629.2s] one agent, that's the start, it's not the goal.

[1629.2s - 1633.1s] Once you trust one agent, we wanna build the next one, right?

[1633.1s - 1636.2s] By the way, guys, I see some people in the chat.

[1636.2s - 1637.0s] That's a good question.

[1637.0s - 1639.0s] I'll answer this in a second.

[1639.0s - 1643.4s] But what we wanna do here is we wanna build multiple agents

[1643.4s - 1644.9s] that are uncorrelated.

[1644.9s - 1646.9s] I don't know if you guys know who Ray Dalio is,

[1646.9s - 1650.3s] but he was, I think he was like the founder

[1650.3s - 1652.8s] or CEO of Bridgewater, which was one of the most successful

[1652.8s - 1653.6s] hedge funds.

[1653.6s - 1657.8s] And he says the Holy Grail of investing is uncorrelated

[1657.8s - 1659.3s] diversification, right?

[1659.3s - 1661.7s] So it's not about having a lot of agents,

[1661.8s - 1665.2s] it's about having the right number of agents

[1665.2s - 1666.8s] that are uncorrelated.

[1667.8s - 1669.2s] So that's the whole game here.

[1669.2s - 1671.6s] And once we're able to start getting,

[1671.6s - 1674.4s] we can back test our agents, then we can forward test them.

[1674.4s - 1676.8s] We can actually get their results.

[1676.8s - 1680.0s] We can compare their equity curves and their strategies

[1680.0s - 1681.7s] and make sure they're uncorrelated.

[1681.7s - 1684.6s] There's no point having agents that are correlated.

[1684.6s - 1686.8s] When they lose, they all lose together.

[1686.8s - 1688.0s] That's not great.

[1688.0s - 1689.5s] We're gonna not have a great,

[1689.5s - 1692.1s] that's gonna, the whole point what we're trying to do

[1692.1s - 1695.4s] is minimize our drawdown and maximize our returns, right?

[1695.4s - 1699.1s] And we can do that by having uncorrelated strategies.

[1699.1s - 1702.3s] And this is especially effective for prop firms

[1702.3s - 1704.9s] and things like that because what they essentially

[1704.9s - 1709.9s] wanna see is a very small drawdown and this is how you do it.

[1709.9s - 1713.5s] So we're gonna spend time specifically on developing agents

[1713.5s - 1716.7s] that are uncorrelated.

[1716.7s - 1718.2s] And again, this is an example.

[1718.2s - 1720.7s] Here are several different equity curves, right?

[1720.7s - 1723.0s] You can see like a lot of variance.

[1723.0s - 1726.1s] They can all have a positive edge.

[1726.1s - 1727.9s] Ideally, each strategy has a positive edge,

[1727.9s - 1728.9s] but they have a lot of variance.

[1728.9s - 1730.6s] Some of them have drawdowns where the other ones

[1730.6s - 1731.6s] don't have drawdowns.

[1731.6s - 1732.4s] That's what you want.

[1732.4s - 1735.0s] One is doing well while the other one's not doing so well.

[1735.0s - 1740.0s] And then the combined uncorrelated like composite,

[1742.2s - 1745.8s] I should say, of your portfolio looks much smoother

[1747.2s - 1748.6s] when you combine uncorrelated strategies.

[1748.6s - 1749.9s] So that's the whole idea.

[1750.8s - 1754.6s] Cool, so hopefully I know there's a lot.

[1754.6s - 1756.9s] I'm gonna get into the questions here in a second.

[1756.9s - 1761.2s] Let's see.

[1761.2s - 1762.9s] Yeah, guys, so I am recording this.

[1762.9s - 1765.2s] I'm gonna dive into this in a second,

[1765.2s - 1766.2s] into your questions.

[1766.2s - 1767.4s] But I've been working on something.

[1767.4s - 1771.2s] Is it okay if I show you guys what I've been working on?

[1771.2s - 1772.5s] I wanna show you this,

[1772.5s - 1775.1s] basically a process where I'm gonna build this

[1775.1s - 1777.1s] with you guys over a 30-day period.

[1777.1s - 1779.0s] It's a four-week process.

[1779.0s - 1781.7s] It's called the Trading Agent Accelerator.

[1781.7s - 1784.8s] It's where you build your first trading agent in 30 days,

[1784.8s - 1786.0s] and we're gonna build it together.

[1786.0s - 1787.4s] We're gonna go through the whole process

[1787.4s - 1788.9s] of what I just talked about.

[1788.9s - 1792.9s] So the first week is gonna be setting up and finding an agent,

[1794.1s - 1795.4s] finding that edge.

[1795.4s - 1796.7s] So whether you have a strategy

[1796.7s - 1798.4s] or you wanna find a strategy,

[1798.4s - 1799.4s] we're gonna do that.

[1799.4s - 1803.1s] And the first step is for you to get fluent in cloud codes.

[1803.1s - 1804.0s] We're gonna walk through.

[1804.0s - 1805.4s] I'm gonna make it super simple.

[1805.4s - 1806.7s] So you totally understand cloud code.

[1806.7s - 1810.0s] There's no, you're not intimidated with that at all.

[1810.0s - 1811.1s] And then we're gonna go through

[1811.1s - 1813.8s] and we're gonna start back-testing with just algorithms.

[1813.8s - 1815.6s] So the simplest process,

[1815.6s - 1817.6s] no agents to begin with.

[1817.6s - 1819.2s] We're gonna back-test with algorithms

[1819.2s - 1823.3s] and just prove that there's an edge in your ideal strategy.

[1823.3s - 1824.6s] Even if it's a very small edge.

[1824.6s - 1826.1s] You just wanna see it with an algorithm

[1826.1s - 1827.4s] that there's a very small edge at least.

[1827.4s - 1831.2s] And then we're gonna significantly enhance that with agents.

[1831.2s - 1833.4s] So then week two is where we start to build

[1833.4s - 1834.4s] and prove the agent.

[1834.4s - 1837.3s] We're gonna turn a winning strategy into a real agent.

[1837.3s - 1838.1s] We're gonna package it up.

[1838.1s - 1840.3s] We're gonna create the sandbox that I showed you.

[1840.3s - 1841.5s] We're gonna sanitize the data

[1841.5s - 1842.8s] and we're gonna build that skill.

[1842.8s - 1845.6s] And then we're gonna basically back-test the agent itself.

[1845.6s - 1848.0s] So we're going from algorithmic to agentic.

[1848.0s - 1850.1s] Week three is where we're gonna forward-test it.

[1850.1s - 1852.4s] So now you're actually using it or paper-trading it

[1852.4s - 1855.2s] with it, essentially having that agent go through,

[1855.2s - 1856.7s] trade each day.

[1856.7s - 1858.1s] And now you're creating its log,

[1858.1s - 1860.5s] you're gonna create something that looks like a dashboard

[1860.5s - 1862.1s] where you can actually see the agents' trades.

[1862.1s - 1863.8s] You can track the result of each agent

[1863.8s - 1865.1s] because you wanna be able to see

[1865.1s - 1866.7s] what is the return on each agent, right?

[1866.7s - 1868.1s] What's the equity curve for each agent?

[1868.1s - 1869.5s] You wanna have a dashboard

[1869.5s - 1870.7s] where you can see all your agents.

[1870.7s - 1873.0s] And then week four is just gonna be how to automate it.

[1873.0s - 1874.4s] If you wanna automate the alerts,

[1874.4s - 1877.7s] how to set it up so you get the alerts to your phone,

[1877.7s - 1881.0s] how to set it up so you have the broker connected

[1881.0s - 1882.1s] if you wanna go that route

[1882.1s - 1884.3s] and how to start looking for strategies

[1884.3s - 1885.6s] that are uncorrelated.

[1885.6s - 1888.4s] We can build that portfolio of uncorrelated strategies.

[1889.4s - 1891.8s] So again, just real quick, I'll speed through this.

[1891.8s - 1894.0s] Week one, we find the edge.

[1894.0s - 1896.1s] We get seven cloud code, find the edge.

[1896.1s - 1898.9s] Week two, we build it out with our agent,

[1898.9s - 1900.6s] with a sandbox that I talked about,

[1900.6s - 1902.3s] we build out this skill.

[1902.3s - 1903.9s] Week three, we do the forward testing.

[1903.9s - 1905.8s] We see what's actually working on paper,

[1905.8s - 1907.4s] what the returns are looking like.

[1907.4s - 1909.9s] And then week four, we automate it.

[1909.9s - 1913.1s] We get the alert set up so that whenever there's a good trade,

[1913.1s - 1915.1s] you're able to take that trade.

[1915.1s - 1917.3s] So you don't have to be staring at the computer all the time.

[1917.3s - 1918.9s] You know, your agent is constantly looking

[1918.9s - 1920.3s] for the things that you would be looking for

[1920.3s - 1922.5s] or the things that a professional trader will be looking for.

[1922.5s - 1924.3s] Grading those setups, you already have done the back test

[1924.3s - 1926.1s] and you know it's working.

[1926.1s - 1928.2s] And now you're just waiting for that alert.

[1928.2s - 1929.8s] And this isn't a black box alert.

[1929.8s - 1931.4s] This is an alert that you can literally read

[1931.4s - 1933.0s] exactly why it's making that decision

[1933.0s - 1934.1s] and you've already back tested it.

[1934.1s - 1936.6s] You're not blind faith trusting in any of these signals.

[1936.6s - 1939.0s] It's a signal that you built, that you understand

[1939.0s - 1941.0s] and that you can trust in because you validated it

[1941.0s - 1944.0s] with data with an algorithm, with an agent

[1944.0s - 1946.2s] and you actually understand the entire process.

[1946.2s - 1947.7s] So this is about empowering you guys

[1947.7s - 1950.6s] to be able to not take anybody's word for it.

[1950.6s - 1951.5s] There's so many people who say,

[1951.5s - 1953.6s] here's my trading strategies, do it

[1953.6s - 1954.7s] and you're gonna make a million dollars.

[1954.7s - 1958.1s] Like, well, let's actually learn how to validate

[1958.1s - 1961.3s] these ideas and prove what actually has entered dozen.

[1962.7s - 1964.2s] So the first step of this process

[1964.2s - 1968.3s] or what's included here is the 30-day trading agent accelerator.

[1968.3s - 1970.5s] Again, when I just talked about that whole training,

[1970.5s - 1971.7s] we're gonna get the back test harness.

[1971.7s - 1973.3s] This is where you're gonna get the skills,

[1973.3s - 1976.3s] the sandbox process, you're gonna have the drop-in skills,

[1976.3s - 1977.4s] you're gonna get all that.

[1977.4s - 1978.9s] And then the forward test co-pilot,

[1978.9s - 1980.2s] I'm gonna give you the skill for that.

[1980.2s - 1982.9s] So forward slash, you know, co-pilot skill,

[1982.9s - 1984.1s] you're gonna be able to learn how to,

[1984.1s - 1986.7s] you're gonna get basically all these packages up ready to go.

[1986.7s - 1988.3s] Autopilot deployment kits,

[1988.3s - 1990.9s] so this is where you're gonna get that whole alert system.

[1990.9s - 1992.1s] Again, I'm gonna make it very simple,

[1992.1s - 1994.3s] so you can just plug and play, integrate with whatever

[1994.3s - 1995.7s] alert system you wanna use,

[1995.7s - 2000.2s] whether that's Discord or Slack or Telegram or whatever,

[2000.2s - 2001.9s] what's up, I'm gonna show you how to connect it up

[2001.9s - 2003.9s] so you can just get the alerts wherever you want them.

[2003.9s - 2005.0s] And then the prop firm agents,

[2005.0s - 2007.7s] we're gonna spend some time specifically on this.

[2007.7s - 2008.7s] We're gonna go into detail.

[2008.7s - 2012.3s] I just wanna get kind of some feedback from everybody

[2012.3s - 2015.1s] because people use different prop firms

[2015.1s - 2015.9s] and different strategies and stuff,

[2015.9s - 2019.7s] but we're gonna build out several different types of agents here.

[2019.7s - 2022.6s] We're probably gonna focus first on future day trading.

[2023.7s - 2025.1s] And then all of this is gonna be built live with me.

[2025.1s - 2026.7s] So we're gonna be jumping on live calls,

[2026.7s - 2028.5s] we're gonna be building, I'm gonna help you go through it.

[2028.5s - 2029.6s] So if you get stuck on something,

[2029.6s - 2030.7s] I'm gonna show you how to do it.

[2030.7s - 2034.5s] I'll be there with you guiding you through this whole process.

[2034.5s - 2035.5s] And then we're also gonna add

[2035.5s - 2036.9s] in the uncorrelated stacking roadmap.

[2036.9s - 2040.0s] So you're gonna know which strategies actually work together,

[2040.0s - 2042.5s] which strategies actually are uncorrelated.

[2042.5s - 2044.2s] Okay, so these are all the processes

[2044.2s - 2046.9s] that are getting incorporated into this,

[2046.9s - 2049.9s] in this 30 days, this four weeks training.

[2049.9s - 2052.5s] Okay, so that's everything that you're getting.

[2052.5s - 2054.1s] Here it is, one more time, the 30 day training,

[2054.1s - 2055.1s] you're getting the back test harness,

[2055.1s - 2056.7s] Thor test code pilot system,

[2056.7s - 2058.1s] the autopilot and deployment kit.

[2058.1s - 2059.9s] So you get the alerts, the prop firm agents

[2059.9s - 2062.1s] that we're gonna dive into and you're building live with me

[2062.1s - 2064.1s] and the uncorrelated stacking roadmap.

[2064.1s - 2068.2s] So the price to join the accelerator is $2,000.

[2068.2s - 2070.6s] Again, we're gonna build your first agent in cloud code,

[2070.6s - 2072.1s] no coding needed.

[2072.1s - 2073.3s] I'm gonna give you everything.

[2073.3s - 2075.3s] You're gonna get the sanitization skill,

[2075.3s - 2078.0s] the back test, the forward test, the prop firm agents

[2078.0s - 2081.1s] and you're building with me in the uncorrelated stacking.

[2081.1s - 2083.4s] But right now we're doing 50% off.

[2083.4s - 2087.1s] So it is just 997 to join the accelerator.

[2087.1s - 2091.5s] If you wanna join, you can go to alphaagents.ai forward slash go

[2091.5s - 2093.7s] and you can get started.

[2093.7s - 2097.1s] So I'm gonna go ahead and answer a couple of questions

[2097.1s - 2098.5s] and we'll dive into that now.

[2100.0s - 2103.0s] So real quick, let me just go through some of the questions

[2103.0s - 2104.7s] you might have.

[2104.7s - 2106.5s] Do I need to know how to code?

[2106.5s - 2111.4s] No, you need cloud code and willingness to follow the process

[2111.4s - 2114.8s] but I'm gonna give you, I'm gonna do the heavy lifting for you.

[2114.8s - 2116.9s] I'm gonna make it simple and I'm gonna be there

[2116.9s - 2118.4s] to guide you through it, okay?

[2118.4s - 2120.1s] So I've taken a lot of people who are like,

[2120.1s - 2121.3s] I don't understand cloud code at all

[2121.3s - 2122.5s] and I've showed them how to use it.

[2122.5s - 2124.3s] And after one or two trainings, they're like,

[2124.3s - 2126.5s] wow, this thing is actually pretty easy.

[2126.5s - 2128.5s] And now they use it for like their entire life.

[2128.5s - 2131.6s] So one other thing you're gonna get out of this

[2131.6s - 2133.3s] is you're gonna become a cloud code expert

[2133.3s - 2135.3s] and you'll be able to automate not just your trading

[2135.3s - 2136.7s] but anything you wanna do in your life,

[2136.7s - 2139.1s] basically you'll have this super power.

[2139.1s - 2141.4s] Okay, what if your prop from doesn't allow automation?

[2141.4s - 2142.6s] Like I talked about already?

[2142.6s - 2143.7s] You'll get the alerts, right?

[2143.7s - 2146.9s] So that's just a tool and then you can place a trade yourself.

[2146.9s - 2148.3s] How do I know the agents will actually work?

[2148.3s - 2149.9s] Like we talked about, first we're gonna build

[2149.9s - 2151.7s] on algorithm, the backtest them.

[2151.7s - 2152.7s] Then we're gonna do it on real data

[2152.7s - 2153.8s] and we're gonna forward test them.

[2153.8s - 2155.5s] Then you're gonna use it as a co-pilot.

[2155.5s - 2157.6s] So you can start small, risking just a small amount

[2157.6s - 2158.7s] and then see it work over time.

[2158.7s - 2159.7s] You're gonna have your dashboard

[2159.7s - 2163.9s] that shows you the agent performance over time.

[2163.9s - 2165.3s] So you'll be able to see all that.

[2165.3s - 2167.2s] What happens after the 30 days, you keep everything,

[2167.2s - 2168.0s] all the agents you build,

[2168.0s - 2169.7s] all the trading materials, everything else,

[2169.7s - 2172.5s] everything you created, you get to keep all of it.

[2172.5s - 2175.1s] And it's just that 30 days is specifically

[2175.1s - 2178.3s] for like the live trainings that we're gonna be doing together

[2178.3s - 2180.6s] but you get to keep obviously all the everything that you got.

[2180.6s - 2181.9s] Okay, is it a subscription?

[2181.9s - 2184.5s] No, it's not, it's just a one time payment.

[2184.5s - 2186.7s] Okay, so that's pretty much it guys.

[2186.7s - 2189.2s] Stop staring at charts, build a team that trades for you.

[2190.8s - 2193.3s] It's 30 days where you can build your first trading agent.

[2193.3s - 2194.4s] And then once you learn how to do that,

[2194.4s - 2196.2s] you'll be able to build as many as you want.

[2196.2s - 2197.4s] So that's it.

[2197.4s - 2199.1s] And then we stack the next one and the next one.

[2199.1s - 2200.8s] And yeah, you can think of yourself now

[2200.8s - 2202.2s] as a fund manager, right?

[2202.2s - 2204.7s] You no longer have to sit there trading.

[2204.7s - 2208.3s] Now you're picking what agents you want on your team, right?

[2208.3s - 2209.9s] You're picking, these are the agents I want.

[2209.9s - 2210.7s] These are the best traders.

[2210.7s - 2211.7s] Let me get them on my team.

[2211.7s - 2213.4s] They're gonna trade for me and I'm the fund manager.

[2213.4s - 2214.5s] I'm like the coach.

[2214.5s - 2216.6s] I determine who's on the field play, right?

[2216.6s - 2220.0s] So, all right, I'm gonna jump into some questions.

[2220.0s - 2222.1s] Just put them in the chat now.

[2222.1s - 2222.9s] Appreciate you guys.

[2222.9s - 2225.1s] If there's anything that you want me to show,

[2225.1s - 2226.1s] I could jump back into Cloud Code

[2226.1s - 2229.3s] if you guys have specific questions about that.

[2229.3s - 2231.6s] But yeah, I'll dive into just what's on the screen now.

[2231.6s - 2233.9s] So, let's see.

[2233.9s - 2236.4s] Okay, what are your hardware suggestions?

[2236.4s - 2239.3s] Honestly, you don't need like a super computer

[2239.3s - 2240.6s] or anything like that.

[2240.6s - 2243.9s] It doesn't really matter because the hardest part of this

[2243.9s - 2246.7s] is gonna be running through Cloud Code,

[2246.7s - 2250.6s] which is an API call to anthropic, right?

[2250.6s - 2254.2s] So, they do all, like, they do the hard part.

[2254.2s - 2256.2s] Then we just get there, like they're just sending us

[2256.2s - 2257.1s] the data back.

[2257.1s - 2258.4s] So, you can think of it.

[2258.4s - 2260.4s] Yeah, you can do this on any computer, really.

[2262.7s - 2266.1s] There will be some algorithmic pieces to this.

[2266.1s - 2267.7s] But honestly, it's gonna be really lightweight.

[2267.7s - 2270.8s] It shouldn't be a problem for pretty much any computer.

[2270.8s - 2272.9s] Yes, we'll get a recording for this.

[2272.9s - 2275.1s] Can you please show one example for prop firm rules

[2275.1s - 2278.0s] using this agent like, yeah, we're gonna dive into that.

[2278.0s - 2279.8s] As I mentioned, that's gonna be like,

[2279.8s - 2282.8s] we're gonna do a whole deep dive into prop firm agents

[2282.8s - 2283.7s] and all that.

[2283.7s - 2288.1s] So, you know, I wanna take my time and like really,

[2288.1s - 2289.2s] you know, go into that.

[2289.2s - 2291.2s] So, yeah, that will all be in there.

[2291.2s - 2294.3s] Okay, if we have a strategy, which is well optimized,

[2294.3s - 2296.1s] but there's more potential,

[2296.1s - 2298.6s] would anywhere in the process,

[2299.9s - 2302.2s] settings be, oh, further optimized, yeah.

[2302.2s - 2304.9s] So, yeah, how do we know like, okay,

[2304.9s - 2306.5s] basically how do we optimize the strategy?

[2306.5s - 2307.8s] Yeah, absolutely.

[2307.8s - 2309.3s] So, in the AI trading floor,

[2309.3s - 2312.1s] which is the program you guys all have access to,

[2312.1s - 2315.9s] that's where you build out a team

[2315.9s - 2317.8s] that can do algorithmic testing.

[2317.8s - 2318.7s] So, that's the first step.

[2318.7s - 2323.6s] We're gonna do a, what's called a parameter sweep

[2323.6s - 2326.3s] on any strategy that you have.

[2326.3s - 2327.4s] So, we'll be able to optimize it.

[2327.4s - 2330.3s] Now, the key thing though, about optimization

[2330.3s - 2333.3s] is that you don't want to,

[2333.3s - 2335.4s] let me turn my camera back on,

[2335.4s - 2337.6s] you don't wanna overfit, right?

[2337.6s - 2340.1s] So, when you're optimizing a strategy,

[2340.1s - 2341.2s] it's kind of counterintuitive.

[2341.2s - 2342.7s] And I put this in the course that you guys have.

[2342.7s - 2344.7s] You can see it in there.

[2344.7s - 2348.2s] You can see inside of the strategy basics and stuff.

[2348.2s - 2350.6s] It goes through all this about like how overfitting works.

[2350.6s - 2355.2s] But you wanna make sure that you don't just optimize

[2355.2s - 2356.5s] like every little parameter

[2356.5s - 2358.3s] so that it works just in your back testing,

[2358.3s - 2360.9s] but then it fails miserably moving forward, right?

[2360.9s - 2363.3s] You want a strategy that is very robust.

[2363.3s - 2367.2s] That means that when you're optimizing it in back test,

[2367.2s - 2371.8s] you can, what we call like perturb the variables.

[2371.8s - 2374.6s] So, you can move the variables a little bit

[2374.6s - 2376.3s] and you still get a good result.

[2376.3s - 2378.5s] So, you don't want your strategy to only work

[2378.5s - 2380.5s] if it's like perfectly fine-tuned, right?

[2380.5s - 2383.0s] We wanna find something that works

[2383.0s - 2385.9s] in a broad range of parameters.

[2385.9s - 2386.8s] So, that's what we're gonna do

[2386.8s - 2388.4s] when we're optimizing a strategy.

[2388.4s - 2390.2s] We're actually looking for something

[2390.2s - 2395.1s] that has a large range of variables

[2395.1s - 2397.5s] that still work in the back test.

[2397.5s - 2398.3s] So, this is another thing.

[2398.3s - 2400.2s] Like when we're building agents,

[2400.2s - 2404.5s] we're not gonna, we can overfit the prompt as well.

[2404.5s - 2407.1s] And the same way we can overfit a algorithm,

[2407.1s - 2408.1s] we can overfit the prompt.

[2408.1s - 2409.1s] So, that's something we wanna avoid.

[2409.1s - 2410.7s] So, like when we're giving it principles

[2410.7s - 2412.3s] about how it makes decisions,

[2412.3s - 2414.2s] we want it to stay principle-based.

[2414.2s - 2415.3s] We don't want it to be like,

[2415.3s - 2416.8s] I only do this when this happens.

[2416.8s - 2418.3s] Or when I see a chart like this, I do this.

[2418.3s - 2420.5s] It's like, that is the same thing as overfitting.

[2420.5s - 2422.8s] We wanna say, okay, I understand the principle

[2422.8s - 2424.5s] of what makes this a good trade.

[2424.5s - 2427.6s] And we gotta teach it to understand

[2427.6s - 2429.9s] that we're weighing dynamic variables,

[2429.9s - 2433.5s] that is never a clear like filtering system,

[2433.5s - 2436.4s] the same way, it's not the same way algorithm works,

[2436.4s - 2437.5s] like just conditions.

[2437.5s - 2439.3s] We wanna basically teach it not to think like that.

[2439.3s - 2441.8s] We wanna have it think from first principles.

[2441.8s - 2443.8s] So, there's a very specific way

[2443.8s - 2446.4s] that we're gonna devise our agents,

[2446.4s - 2449.8s] so that they learn to think from a principles perspective.

[2449.8s - 2453.6s] So, yeah, that was a good question.

[2453.6s - 2454.4s] Cool.

[2454.4s - 2455.4s] So, those were some of the main questions.

[2455.4s - 2456.7s] Any other questions, guys?

[2460.4s - 2463.1s] While we're on here, if there's anything else,

[2463.1s - 2465.8s] I'd love to jump on now and show,

[2467.5s - 2469.2s] if you have any questions about that.

[2469.2s - 2471.1s] But yeah, so that's the main idea.

[2471.1s - 2472.7s] These are some of the they're done running, by the way.

[2472.7s - 2475.3s] So, we'll see how these do.

[2475.3s - 2477.6s] This was the sector rotation breakouts,

[2477.6s - 2478.5s] which I'm really excited about.

[2478.5s - 2480.8s] My back test was did phenomenal for this.

[2480.8s - 2482.7s] I was really excited about these.

[2482.7s - 2484.1s] So, I'm running these live now.

[2485.7s - 2487.2s] This is the value investor.

[2488.2s - 2490.4s] I love the value investor.

[2490.4s - 2491.3s] I love the value investor.

[2491.3s - 2493.7s] Some of my best trades have been the value investor.

[2496.0s - 2497.2s] Yeah.

[2497.2s - 2498.9s] I don't know if you guys saw the ETF video

[2498.9s - 2499.9s] that I dropped recently.

[2499.9s - 2502.3s] It's in the course, the robotics ETF.

[2502.8s - 2506.3s] So, there's a lot of categories here.

[2506.3s - 2510.6s] We have trading agents,

[2510.6s - 2512.2s] but then there's every type of agent.

[2512.2s - 2514.9s] We could have swing traders, we could have day traders,

[2516.1s - 2517.7s] we could have investors.

[2517.7s - 2520.9s] So, one of the things that I do is I asked the agents,

[2520.9s - 2522.4s] I had it, I don't know if you guys saw,

[2522.4s - 2524.8s] but I've built a robotics ETF.

[2524.8s - 2526.7s] And basically, what I did is,

[2526.7s - 2531.4s] I had the agents study several different robotics companies

[2531.4s - 2534.3s] and determine a barbell strategy

[2534.3s - 2537.4s] for how I should invest in a certain ETF that I'm making.

[2537.4s - 2540.2s] So, you guys can check it out, it's in the course,

[2540.2s - 2542.7s] but yeah, very happy with the results for that.

[2542.7s - 2543.8s] I think in the last five months,

[2543.8s - 2548.6s] it was like 40% or something on that particular portfolio.

[2548.6s - 2552.3s] I need to build a prop for strategies and so on.

[2552.3s - 2553.7s] So, it says, are you planning to build prop

[2553.7s - 2554.5s] from strategies and sell them?

[2554.5s - 2556.2s] So, I'm gonna be building prop from strategies,

[2556.2s - 2559.7s] but we're gonna build them together, you know?

[2559.7s - 2561.1s] So, that's the main idea.

[2562.4s - 2564.1s] So, yeah, anything I build, guys,

[2564.1s - 2565.0s] when you're in the course is like,

[2565.0s - 2566.1s] you get access to that, right?

[2566.1s - 2569.0s] So, that's kind of the idea here.

[2569.0s - 2571.8s] We're gonna be building together, where this is a community.

[2571.8s - 2574.3s] I love doing this stuff, like I explained,

[2574.3s - 2576.5s] I can't stop myself from like doing this research,

[2576.5s - 2579.2s] it's so much fun, but I wanna do it with people.

[2579.2s - 2580.9s] Like, it's so much more fun when we're together

[2580.9s - 2582.8s] in a community and I'm like, hey, I learned this thing

[2582.8s - 2584.4s] and you're like, hey, I learned this thing.

[2584.4s - 2588.2s] So, that's what this is really all about.

[2588.2s - 2590.1s] And Gopo, by the way, you're already in this,

[2590.1s - 2592.0s] just so you know, like you got the founders pass,

[2592.0s - 2593.2s] so you're in this.

[2594.4s - 2596.1s] And it says, can you talk about token usage needed

[2596.1s - 2599.3s] in terms of money for these four weeks?

[2599.3s - 2603.0s] So, I would recommend as far as token usage,

[2603.0s - 2607.9s] you probably don't need to get anything too much.

[2607.9s - 2610.5s] So, I didn't talk about like, cursor.

[2610.5s - 2613.1s] Cursor is, you know, it's a,

[2613.1s - 2615.6s] we can build agents with cursor.

[2615.6s - 2618.6s] It's basically the cloud code, but it's, anyway,

[2618.6s - 2621.7s] some point is it's much cheaper, but it's not a smart.

[2621.7s - 2624.3s] So, you gotta like, you can kind of play like this game.

[2624.3s - 2626.0s] Like, well, if I just need to run some quick back test,

[2626.0s - 2629.1s] I can do it in cursor, but not to get into that point is,

[2629.1s - 2631.4s] as far as pricing goes, I would say just get started

[2631.4s - 2635.5s] with like the $20 plan until you run out of tokens.

[2635.5s - 2638.7s] And then you bump up to the $100 plan, $100 per month.

[2638.7s - 2640.2s] And that will probably be fine.

[2640.2s - 2643.1s] So, with, keep in mind, like the way this works

[2643.1s - 2645.6s] is it resets every, you can just go to status.

[2647.2s - 2652.0s] Status to usage.

[2652.1s - 2653.4s] Yeah, so you can see my usage.

[2653.4s - 2658.4s] I have five days, it resets, I'm already at 26%.

[2659.6s - 2664.6s] So, yeah, I mean, you'll be fine, probably in a $100 plan.

[2665.5s - 2667.9s] I use a $200 plan because I'm like running

[2667.9s - 2670.9s] a bunch of agents all the time, but you'll be surprised

[2670.9s - 2672.5s] how much you can get out of $200 plan.

[2672.5s - 2674.5s] Like, it's insane, yeah.

[2674.5s - 2678.2s] So, I would say start small and just upgrade if you need to,

[2678.2s - 2680.7s] but cool.

[2680.7s - 2682.9s] All right, guys, yeah, any other questions

[2682.9s - 2689.6s] while we're here, this is the insider scout

[2690.7s - 2692.2s] finding the best conviction name.

[2692.2s - 2695.6s] So, saying TxO for next.

[2695.6s - 2698.4s] And then here's another thing, as far as like,

[2698.4s - 2700.5s] how do we grade a trade?

[2702.1s - 2703.8s] This is something that I've thought a lot about,

[2703.8s - 2706.1s] like there's lots of different ways that you can think about it.

[2706.1s - 2710.3s] But the way that I grade a trade is, first of all,

[2711.2s - 2713.2s] I look at things in R, right?

[2713.2s - 2714.7s] So, what is my risk to return?

[2714.7s - 2717.3s] I don't ever think about things in percentages.

[2717.3s - 2721.0s] I mean, sometimes, but mostly I think in R,

[2721.0s - 2723.1s] so what does that risk to reward?

[2723.1s - 2725.9s] And then what you wanna do is you wanna grade a trade

[2725.9s - 2727.9s] based on its expected value.

[2727.9s - 2732.6s] So, that's the total R potential times the percent chance,

[2732.6s - 2736.1s] like that that grade, sorry, that that trade will succeed.

[2736.1s - 2739.6s] And it's a little bit slightly more complicated

[2739.6s - 2741.2s] for people who understand how that works.

[2741.2s - 2743.5s] It's not exactly what I said, but that's the idea.

[2744.9s - 2748.2s] And then what I like to do is the expected value per day.

[2748.2s - 2750.2s] So, it's not just what the expected value of the trade is,

[2750.2s - 2753.2s] but how fast am I gonna collect that expected value?

[2753.2s - 2754.9s] So, that's how we grade these different trades.

[2754.9s - 2756.4s] So, that's why this one is the number one,

[2756.4s - 2757.6s] because it has the highest conviction,

[2757.6s - 2760.6s] it has the highest expected value per day.

[2760.6s - 2762.3s] So, I'm gonna go ahead and let me place these trades.

[2762.3s - 2763.2s] I kind of like some of these.

[2763.2s - 2766.0s] So, I'm gonna go ahead and place my trading orders

[2766.0s - 2769.0s] on top three, actually I'm gonna do top two.

[2769.1s - 2771.8s] Okay, I'm gonna place those trades right now.

[2771.8s - 2772.8s] And again, I mentioned this earlier,

[2772.8s - 2777.1s] but combining them is also where I found a lot of edge.

[2777.1s - 2777.9s] I was like, question here,

[2777.9s - 2779.3s] what's the schedule in the four weeks?

[2779.3s - 2780.8s] I'm not sure yet, I'm gonna ask everybody,

[2780.8s - 2783.7s] but it seems like 5 p.m. is a good time Eastern.

[2783.7s - 2786.2s] So, I'll probably be doing like the 5 p.m.

[2786.2s - 2789.7s] slot Eastern time, but you know, if I'll be flexible,

[2789.7s - 2792.3s] if people need like an additional call or whatever,

[2792.3s - 2794.6s] like I'm willing to jump on, I love this stuff.

[2794.6s - 2796.9s] So, like I wanna talk about it all the time.

[2796.9s - 2798.8s] So, you know, I'm more than happy to help

[2798.8s - 2800.5s] whoever needs help if you can't jump on

[2800.5s - 2803.2s] at that specific time, but yeah,

[2803.2s - 2804.7s] it's all gonna be recorded.

[2804.7s - 2808.4s] And I'll probably do something like record the main training

[2808.4s - 2811.0s] and then do live calls to like actually help

[2811.0s - 2812.4s] like almost like office hours where it's like,

[2812.4s - 2813.4s] hey, show me where you're getting stuck.

[2813.4s - 2814.7s] Let's build it together.

[2814.7s - 2816.3s] You know, that's the idea.

[2816.3s - 2818.6s] But yeah, so like I was saying,

[2818.6s - 2821.3s] it's what I've noticed works really well is combining them.

[2821.3s - 2823.2s] You can't always just combine any random agent.

[2823.2s - 2827.1s] They have to have some complimentary pieces.

[2827.1s - 2829.0s] So, I found combining the value investor

[2829.0s - 2830.3s] with the insider scout.

[2830.3s - 2832.6s] And I had this other one that pulled it up in a second.

[2832.6s - 2835.9s] It's the, I call it, I'm still testing it,

[2835.9s - 2837.3s] but it's called first principles.

[2839.8s - 2841.2s] Pull it up.

[2841.2s - 2843.3s] But basically it looks at the traits

[2843.3s - 2847.1s] from a first principles perspective.

[2847.1s - 2848.9s] So, any idea you have, right?

[2848.9s - 2851.7s] And I love finding like a really good idea on a YouTube video

[2851.7s - 2852.7s] and then grabbing that transcript,

[2852.7s - 2855.3s] turning it into an agent that start back testing it.

[2855.3s - 2856.4s] You can start testing it.

[2856.4s - 2857.2s] So, let's see.

[2857.2s - 2862.3s] Yeah, I'm just gonna have it hunt for some.

[2864.5s - 2878.3s] Let's do these traits are gonna do the cancel.

[2883.8s - 2887.0s] Anyways, you know, I'm just kind of showing again

[2887.0s - 2888.6s] how some of these agents work.

[2888.6s - 2889.7s] Some can be very technical.

[2889.7s - 2891.6s] I'm working on some technical agents,

[2891.6s - 2892.9s] some are more fundamental.

[2892.9s - 2894.0s] And then you can also combine them.

[2894.0s - 2895.8s] So like one of the ones that I've been working on

[2895.8s - 2896.7s] is a news agent.

[2896.7s - 2898.2s] It will look at the news

[2898.2s - 2902.5s] and it will look for patterns with, for example,

[2902.5s - 2904.1s] like some of the best traits I've taken

[2904.1s - 2905.8s] is where, and maybe you guys have had

[2905.8s - 2909.6s] a similar experience where I'm like watching something,

[2909.6s - 2912.4s] like in 2022, I was watching crypto

[2912.4s - 2915.4s] and it was at an all time low or was at a low,

[2915.4s - 2916.5s] not an all time low.

[2916.5s - 2919.5s] And there was bad news coming out consistently.

[2919.5s - 2921.5s] And like the price was not bludging.

[2921.5s - 2922.7s] Like it wasn't going any lower.

[2922.7s - 2925.6s] And I'm like, why, like all the sellers must be gone

[2925.6s - 2927.4s] because the price is not moving at all.

[2927.4s - 2928.3s] So then I bought there.

[2928.3s - 2931.3s] It was like one of the really great purchase.

[2931.3s - 2933.4s] And I'm like, hey, well, let me make an agent

[2933.4s - 2934.4s] that does the same thing.

[2934.4s - 2938.1s] And I recently saw a video from a former hedge fund manager.

[2938.1s - 2941.0s] He calls it a failed news day or something like that.

[2941.0s - 2942.4s] It was the same exact idea.

[2942.4s - 2944.8s] So I made an agent that would pull the news

[2944.8s - 2946.2s] on all these different tickers

[2946.2s - 2948.8s] and look for specifically when the,

[2948.8s - 2950.3s] like a lot of bad news was coming out,

[2950.3s - 2952.0s] but the price was not budging.

[2952.0s - 2953.2s] And then that's how we know

[2953.2s - 2954.8s] there's a potential entry point.

[2954.8s - 2956.8s] So that's a really interesting idea.

[2956.8s - 2959.4s] But I'll come up with ideas like all the time.

[2959.4s - 2961.6s] And then I'll just jump on and start coding up

[2961.6s - 2963.1s] these different agents.

[2963.1s - 2965.1s] So it's so much fun once you learn how to do it

[2965.1s - 2966.9s] and you get the process down.

[2966.9s - 2969.1s] And you have the structure, right?

[2969.1s - 2970.5s] As I showed you here, there's like, okay,

[2970.5s - 2972.8s] I need the sandbox, I need the systems.

[2972.8s - 2976.1s] But once I get it, then you can take any idea

[2976.1s - 2977.4s] you can think of it and build it out.

[2977.4s - 2978.8s] So cool.

[2978.8s - 2980.3s] All right, guys, I appreciate the time.

[2980.3s - 2981.2s] If there's no other questions,

[2981.2s - 2982.2s] I'll wrap up here.

[2982.2s - 2985.4s] I'm excited to have you guys be a part of this.

[2985.4s - 2988.3s] Again, I'm most excited about doing this as a community.

[2988.3s - 2991.4s] I, you know, as you can tell, I'm passionate about this,

[2991.4s - 2993.0s] but it's more fun to do with people

[2993.0s - 2994.4s] who are also passionate about it.

[2994.4s - 2997.9s] So yeah, we'd love to have you guys in there.

[2997.9s - 2999.1s] Just, if you have any questions,

[2999.1s - 3002.4s] you can shoot me an email at mikeatalfleagents.ai

[3002.4s - 3003.7s] and we'll go from there.

[3003.7s - 3006.3s] So again, appreciate you guys excited to be on this journey

[3006.3s - 3007.9s] with you and I'll talk to you soon.

[3007.9s - 3008.8s] Take care.


---

## Clean Transcript

I guess we'll go ahead and get started now. I appreciate you guys jumping on again. If you guys have any questions, just go ahead and just drop it in the chat. So yeah, we'll dive into it. So today, what we're going to be talking about is how to build a team of AI trading agents in Cloud Code. Let me just turn my camera off so you guys can focus. Without knowing how to code, and we're going to watch some live agents actually find trades for tomorrow, for example, and I'll show you how to build your own. So the main idea here is that there's a really a brand new way to trade. So there are two main methods. One is algorithmic, and then where there's discretionary. But now there's this new category, which is agentic. So we'll kind of get into what that means in a second. But here's my promise to you, you can build a team of AI trading agents in Cloud Code that trade for you without knowing, without needing to know how to code. You just need the right frameworks. You need the right patterns and the right skills. And the skills are literally a Cloud Code skill. If you're not sure what that means, I'll explain that in a second. But once you have those things, it becomes easy. It's going to look intimidating. I know Cloud Code can be intimidating. But as soon as you start using it, and you realize it's really not that hard. So what this is like, I'm going to show you, this is like having a team of professional traders, like elite traders working for you 24-7. They never get emotional, and they're always watching the data, and you don't have to pay them. You don't have to manage them. You don't have to do the work. And you can clone as many as you want. Okay, so for example, you can take a proven trader strategy and turn that into an agent. One I really liked building recently was Martin Luke. So Martin Luke, he's a 2025 US investing champion with a 969% return last year. And he is very generous with his strategy. He did like a four-hour trade line interview where he explains exactly how he does what he does. And there's a lot of source material where you can go and pull that. So then we can have agents that go and learn that strategy, back test that strategy, and then we forward test it, right? So we can do this with any type of trading strategy, with any timeframe, with any asset. If a human can do it, then an agent can do it. So that's the really exciting thing about this. So before, as I mentioned, there was really just algorithms. The old way was just number crunching. And now we have LLMs, right? We have intelligence. And now an agent can read the chart, it can read the news, and it can use discretion, it can use judgment. So what made algorithms difficult to work, they do work, and I'll explain that again in a second, but there wasn't much judgment, right? It's like you have a set of if-then conditions. And they can't, or they have a hard time weighing different dynamic factors. But what makes a good discretionary trader is that they can look at different variables that are not all just numbers, right? They might be looking at the news, or the macroeconomic climate, and then they're also looking at the technicals, and they can kind of pattern match to these different scenarios and weigh things differently. And that's now what agents can do, and they're only getting smarter. Like a year ago, they weren't really as good at trading, but they're just getting better, and in the past like six months, they crossed this threshold, where now they're getting exceptionally good at this, and they're only getting better and better. So this is a skill you have to learn. And the best part is, again, we can see what they're thinking. This isn't a black box, we can actually see their reasoning. So if you guys don't know who I am, my name is Mike Andia. I was a robotics engineer, I used to work for Boeing, I did a thesis on modeling financial markets using mass-spring systems. So I've been obsessed with this type of stuff for a long time. I've tried building every type of bot you could think of, even before there was AI and stuff. So I would like buy hand, try to build crypto gridbots and stuff. And I actually scraped like 100 million transactions on the crypto market one time, and it took a long time as a long project, but I was trying to find the best crypto trader. So I was like scraping all of that data. So I've done everything you really think of as far as algorithms have gone. But I was always kind of disillusioned because I can never like felt like I never could crack the code. I kept trying, I mean, like for years, I think back to like some of the vacations that I've been on, I always have a time where there's me in the corner on my computer coding, even though I'm supposed to be having fun on vacation, like I'm always trying to figure this out. But you know, algorithmic trading is really like a game for hedge funds. It does work and you can get it to work, but it's more of like a game of patience. And you got to have your algorithms, you got to let them run. They're going to have drawdowns that is what it is. And you try to stack it on a core legit strategies. And that's how algorithmic trading works, right? But then LLMs arrived, right? This was like three or four years ago, chat GBD comes out at first, it was just text, but eventually there was images that you could input. Maybe you guys have tried this where you go into like chat GBT or Claude and you take a screenshot of your chart and you're like, is this a good trade or not? You know, that's how it all started. And I was doing this several years ago, trying to see where's the edge with this thing? And I would try everything and eventually I learned how to use the API and I was pulling data from YouTube transcripts, like Stan Weinstein, I would get his method and I would put it in as a system prompt and I would load in a bunch of images and I would try to see, you know, can it categorize trades properly? Is there any edge here? But at that time it was really expensive. I would spend like $25 just to test a hundred or so different images. So if I wanted to test thousands, it was just not really viable to really find a strategy that was gonna work. So fast forward a little bit and after doing this for long enough, testing different things, I realized something. This is my first breakthrough and this is what's called a supervisor. So this is where you guys should, I'll try to start dropping in like vocabulary to understand. So a supervisor agent and this is where I started, again, I found the first hints at like where the real edge isn't with this, is when you take an algorithm and you combine it with an LLM. So for example, let's say you have an algorithm that finds breakouts. So you have a if then statement, right? You have some kind of code that's looking for a specific set of conditions and says, okay, this is a potential breakup. Now a regular algorithm would just take all those traits, but then you layer in a supervisor on top of it. This is where you have an LLM, look at that set up and essentially grade that set up using discretion. So using things that the just the number crunching can't see. So we'll give it images of the charts on multiple timeframes. We'll give it, let's say, fundamental data. We'll give it whatever any kind of data you wanna give it, you could give it a gamma exposure, you could give it the macroeconomic data, you could give it other charts or other asset classes that maybe would give it hints on if this was a good trait or not. Like I'll talk about the sector rotation in a second. But the point is we take an algorithm and we layer it with an LLM, okay? And that's where I really start to see some edge with this process. But the second breakthrough came when cloud code came out, because now I wasn't just taking a simple LLM process or large language model with through just one snapshot. I was able to have essentially multiple snapshots where now you have an agent is looking at things like it has tools. So it's looking at different charts. It's pulling and doing its own research. Then it's making its own decisions about what tools it wants to use. So does it wanna go read the news now? Does it wanna pull economic data? And it's deciding, okay, it wants to look at the chart. Again, maybe it wants to look at a different timeframe. Maybe it wants to look at different indicators. So it's making its own decisions. So that's the difference between, let's say, an automated process and an agent process is where the agent actually makes its own decisions. And then yes, it could even place the orders for you. So this was the next level. And then the most recent phases where we actually put all that together, where the agent manages the whole process for us. So it's not just point in time decision-making, but then it's looping so that on whatever interval we want it to be looking at the chart, or it sets its own alerts as well, then it will actually manage the trade. It will trail it, stop it. It will decide, hey, now is a good time to get out, or no, let's actually let this trade play out, and it can help us manage the trade. So those are like all the levels here. We have the, just starting with an algorithm, then we have supervisors, then we have agents, and then we have a fully managed trade. So in the beginning, this looks complicated. Like if you're just getting started with cloud code, it's gonna look like, you know, a lot of Lego pieces all over the floor. But once we put it together, into one beautiful piece of architecture, I'm gonna show you what that is, then you'll see that this is actually something that makes sense, okay? It's not that complicated and it's very simple. And the whole objective here, of just like when you have all these Lego pieces, and you wanna get to this end state, where you have this satisfaction of like, yes, I built the thing, that's what it feels like when you build an agent, a trading agent, we get it to consolidate into one command. And I'll show you examples of what this looks like, but this is the goal, and this is like the most satisfying part, when you do all the back testing, and you have all the pieces in place, and you have all the scripts and the Python scripts and the skills documented, and you get it all consolidated into one single line. And once you have that, all you do, and whatever interval that's every morning you come into your office and you just run this single command for whatever agent you wanna run. And that's where everything gets really fun actually. And this is where I am now. I have a bunch of agents that are all packaged up like this, that have been tested and that I'm forward testing and using live, and this is for the first time that I'm consistently profitable, and I have like near zero time trading now. I spend all my time enjoying building these things, and I have fun doing the research and finding out new agents to make, but I don't have to spend like any time trading anymore. So we can really just build these once and use them forever. So I wanna show you some examples where actually I'm gonna do it live in a second to show you them actually running. But here's a quick example of one that I recently built. This should be in your course portal, by the way. Everybody should have access to this where they can see the sector rotation breakout build. You can see my entire process where I didn't even really know how it was gonna end. I documented the whole experience of finding the edge first with an algorithm, then we turn it agentic. So that'll make more sense when you watch the video, but essentially what this one does is it first, it ranks the sectors. So it ranks the 11 market sectors by money flow at that point in time. And then it has a blind trader agent. It reads the charts, we anomalize the charts, I'll explain what that means later. Basically we remove any kind of hints so that the agent doesn't know what ticker it is. And then we allow the ticker, sorry, we allow the agent to make decision about the conviction on that trade. And it's doing this over 90 different stocks. It's scanning, looking for fresh breakouts. And then it determines the entry point, the buy point, or rather the target and the stop loss. Okay, so this is the sector rotation. I'm gonna do this live in a second so I can actually see how this works. This is another agent that I built a little while ago. This is one of my favorites. It combines value investing with technical analysis. And that's where I found these agents have so much edge because they're really good at understanding like first principles thinking. But then when you combine that with technical analysis, that's right now that's like one of my best performing strategies is like really leveraging the intelligence of these things. So this is Manish Pabrai, and he is one of the, I guess you could say, like an expert investor, let's call him that. He was friends with Warren Buffett and things like that. And what I did is I took his process, I took his transcript from one of his videos and I thought, hey, can we turn this into a process that an agent can use? So what it does is it scans the latest 13F filings for a value, basically it's looking for like top value stocks. And it's looking for things like low PE, low BE, high free cash flow, things like that. And then it's looking at multiple timeframes, it actually takes images of the charts, it scans them, it runs a two by four test of basically it has like a five signals that it's looking for. And then it outputs this thesis for you that a 10 year old could read. That's what I love about this is it makes it so, so simple to understand if this is a good investment. But then it also looks at charts, like I said, and it tries to find if this is a good entry point as well. So it's combining technicals with fundamentals. And then there's, and I'm gonna show you these live in a second, this one, the third, this is the last one is the insider scout, what this one does is, I don't know if you guys are aware of Open Insider, but it's a website that has the SEC form for insider trading, and you can basically see when executives are buying their own stock or selling their own stock, okay. Now it does take some discretion to know, okay, who's the person buying the stock? Is this somebody who, is this a meaningful purchase or not? And that's where the agents excel. And then they take that, they combine that with technical analysis, they do research on the people buying, they do research on the companies, and then we're looking for a catalyst plus the technicals. So that's the insider scout. So these are just examples of different agents that you can build, but ideally you see that this is a process that combines not just number crunching, right? We have number crunching in there, right? We have a scanner that's built in, we have technicals that are built in, but there's also that fundamental aspect of it as well. So let me go ahead and show you some examples of this now. So I'll go ahead and basically, I'm gonna go forward slash sector rotation breakouts, and we'll see that this is gonna start running the entire process. Now I don't have to do any coding here, I don't have to know how this thing works, I'm gonna go ahead and do real time in order to run this. Now in order to build this, obviously, it takes some technical understanding, but that's what I'm gonna show you how to do. I'm gonna give you the skill sets to be able to do this, and it's not that complicated once you have the frameworks. So it's running right now, it's gonna start pulling the scans, and then once it gets to scans, it will actually make, so here's the scan outputs that we're getting, then it's gonna actually take images of the charts, and it's gonna do the analysis. Okay, here's another one I'm gonna run in parallel, while you investor, and then I'll also run the insider scout. Okay, so these are gonna run, I have a demo because this takes a few minutes, and you can see we can pick, do we wanna look for positional trades, wanna look for swing trades? So these are all things that you can program in. You can have a literally set of questions that you wanted to ask you as a user every time, and then it's as simple as that, like you can program in the questions, you answer the questions, then it goes and it does its thing, right? So here we're looking for the insider trading. What I also found is that when you combine agents, so if I combine the insider scout and the VIC, they get even better. So you can also figure out which ones combine well, and we'll talk about that later. So this is running, I'm gonna show you a quick demo of what it looks like when you have this tied to an actual user interface, and that's part of the process is like, we always wanna tie our agents to something that we can visually see, right? Okay, so this is the agent scanning right now, and now we're actually gonna be able to see visually what it's finding and what it's actually, why it's making those decisions, right? And we have all these different agents where the sector rotation running, value-messer, these are running, and we'll let them, and then here's this insider scout. So you see this one found five trades, this one found three. So we can look into it, and we can, again, we wanna be able to read why is it making that decision? This isn't just a black box, we wanna be actually understand the decision that it's making. We can then visually see the chart, and visually see like why it marked the chart the way it did, right, and here are a bunch of different breakouts that happened recently, this one you can see, actually did really, really well, see if you had a great breakout here. So that's one example here is the value-investor. Again, the main idea is where we can read and why is this a great investment, or why is this a great trade, right? So each one will give you a thesis, it will give you its own way of marking up the chart, whatever that agent specializes in, you can have it show those particular indicators. So you can have the chart show you whatever you want it to show you. This is just an example of these agents, right? But the point is you can make this as customized as you want, you can have it highlight and explain whatever you wanna see here, right? So then we can look at the insiders as well. Okay, so these are running out. Now let's look at the, see if we've got an actual response here. So here's the sector rotation breakout. So these are the trades that is saying are great for tomorrow. See if the value-investor is going up with anything now. And I'll explain this later, but you can also attach this to your broker, right? Now that's, like you gotta do that safely, there's a safe way to do it, obviously. But I'm gonna do forward slash place orders, and I'm gonna say let's take the two trades, and I'll say max risk, let's just say $100, okay. So now it's gonna instantly place these orders on my account with the stop loss and all that. And obviously you can program, this is just another, again, forward slash command, right? That we can program into however we want it to work. We can, whatever type of orders you want to be placed, however you want it. You can also give it additional parameters, or again, that's fully customizable. But the point is you consolidate everything into these little commands like this, and you can see how easy this becomes, right? I can run any agent I want in just one little phrase, and I can go ahead and set these trades up. And they just end up asking me simple questions like this, and it's that simple. You can also do this from your phone, remote control, and you can run these agents from your phone as well. And then just not to get too complicated too fast, but you can also loop these agents. So I can say loop every one hour. And now these agents are gonna run every hour, you can run them every five minutes. So you can kind of see how these can become, once you get this process consolidated, it can start being automated as well. And these, you don't have to have them placing trades, I'm doing that here, just an example. You can see the orders placed. But you could just have this set up as an alert. So the agent's job will be, hey, send me a message on WhatsApp or message in Slack or Discord, wherever you want that message to go. So the agent can be studying the chart every minute if you want, watching it all the time. And as soon as that agent sees a potential opportunity, you get that message on your phone, and the agent explains exactly why it sees that opportunity in the way that you like to see the trade setup, it grades it for you, and that's the whole process. So you can see there's levels here of automation. It doesn't have to be, and I'm gonna get into that in a second. It doesn't have to be something that is completely automated. You can be in as much control as you want. So that's what I call co-pilot agent, where it does the majority of the heavy lifting. So it's not necessarily, like you just saw it could place a trades if you want, but it could just filter things down, like you saw as well, it filtered it down to just a handful of trades. So rather than me having a look through 100 charts, now I'm just looking at three charts, and I can read why these are good opportunities, and I can go and spend five minutes looking at the things that actually matter, rather than my entire day, looking at a bunch of charts that weren't great to begin with, right? So that's what this is all about. It's really consolidating this into a simple process and managing your attention, right? And this is, again, just showing you could also do forward slash manage trade, where it will look at all your positions, and it will go and deploy each agent and manage them on whatever time interval that you want. So again, it protects your attention, your most valuable asset becomes your attention, right? Because now you no longer have to be doing so many things, the agents are gonna do their work for you, give you the best opportunities, and then you can just spend the least amount of time on the most important opportunities and find those best setups. So it's like a curation and filtration process, specifically built for your trading style. And again, if you don't have a trading style, you can go and find those expert traders, like I showed you earlier. You can find people, you can find strategies that already work and turn them into agents. Okay, so now you might be thinking, well, how do you know an agent works? Well, we're gonna back test our agents. So this is something that I'm gonna teach you guys. And the way that we back test is with a, what I call a sandbox. So back testing and algorithm is pretty easy. It's just an, you know, if that same ends to run it on some back test. Back testing an agent is a bit more complicated, but I've packaged it and again into a simple command. And what we do is we essentially build what's called a data harness. So we take the data, we put it in a sandbox and we allow that agent to only look at the data in the sandbox and then make its decisions and work through that. So there's ways to do that where we can actually back test our agents. And then what we can do is we'll forward test the agent. So then we validate, hey, this idea has legs. Now let's forward test it and just basically have the agent paper trade. And once we see that, then we can start adding size to our, and actually trading with the agent. Okay, so do you need to be technical? No, I mean, as long as you can do this, you can use agents, right? I'm gonna show you, I've already built the infrastructure. Right, so I'm gonna give you like the skills that literally they're called skills, their files, what you just saw that forward slash commands. These are called cloud code skills and they're packaged up so that it's gonna, does the heavy lifting for you? So you don't have to know how to do all these pieces. And again, as you just saw, we do run a forward slash command and we can get tomorrow set up. And that was just on the daily timeframe. You can do this on hourly timeframe, five minute time, whatever timeframe you wanna do it on, you can run that command as much as you want. The only constraint to that is how much tokens is being used by your agent. And you can just get a max account for cloud. I use a max account and I have more than enough tokens. So will this work for me? Some people use prop firms or different brokers, things like that. At the end of the day, this is simply a tool, right? So you don't have to connect this to your, it doesn't have to be automated trading, right? It's just gonna be filtering trades for you. You'll get the trade and you can manually place your order. So no matter what account you're using, no matter what broker you're using, no matter what prop firm you're using, you can do this. Now, some of you might be, hey, I actually want to be automated, then obviously you're gonna need a prop from that allows for automation or you're gonna need a broker that has an API that you can access. So there's like different levels of automation here, but at the end of the day, anybody can use this on any account because you can think of it's like a tool, right? It doesn't have to plug directly into your broker anything. Okay, so I kind of just explained that. So the moment, again, the idea here is the moment you find a setup, it will alert you and then you can go and place your trades. And you get an alert like this wherever you'd want to get it. Here's a potential trade, it would show you the reasoning, you can click on it and you can understand how it works, right? So whether that's WhatsApp or I could show you how to connect it to wherever you want to get an alert. Okay, so what about funded accounts? Can it pass the challenge? And here's one of the things that's really interesting is like you can build an agent that fully understands your prop firms. So again, this is for people who use like funded accounts that fully understands the rules for your prop firm, right? So there's very specific rules. You know, you can't have a certain amount of drawdown, you can't have a certain amount of losses each day and your wins even have to be within a certain, what they're looking for is very reliable trading, right? So you can build your agent and back test it to make sure it would pass the challenge and to make sure that it would actually get paid out, right? So the agent will study the criteria for whatever firm you're using and then it will learn that. And then as it's back, as we're back testing it, it will run its results across the criteria and it will understand what actually success is. And it will train it to learn how to trade the right way for that particular, for that particular prop firm, right? So that's a, you can build, the point is you can do this for prop firms, you can do this for any kind of trading. If a human can do it, an agent can do it. And yeah, we're gonna do a whole series specifically on prop firms and funded accounts and things like that. It's something I'm really interested in, diving deep into like specifically futures day trading. And yeah, I think that there's a lot of exciting agents that we can build there. Okay, so we kind of talked about building some different agents. But the main idea here is that we don't wanna just have one agent, that's the start, it's not the goal. Once you trust one agent, we wanna build the next one, right? By the way, guys, I see some people in the chat. That's a good question. I'll answer this in a second. But what we wanna do here is we wanna build multiple agents that are uncorrelated. I don't know if you guys know who Ray Dalio is, but he was, I think he was like the founder or CEO of Bridgewater, which was one of the most successful hedge funds. And he says the Holy Grail of investing is uncorrelated diversification, right? So it's not about having a lot of agents, it's about having the right number of agents that are uncorrelated. So that's the whole game here. And once we're able to start getting, we can back test our agents, then we can forward test them. We can actually get their results. We can compare their equity curves and their strategies and make sure they're uncorrelated. There's no point having agents that are correlated. When they lose, they all lose together. That's not great. We're gonna not have a great, that's gonna, the whole point what we're trying to do is minimize our drawdown and maximize our returns, right? And we can do that by having uncorrelated strategies. And this is especially effective for prop firms and things like that because what they essentially wanna see is a very small drawdown and this is how you do it. So we're gonna spend time specifically on developing agents that are uncorrelated. And again, this is an example. Here are several different equity curves, right? You can see like a lot of variance. They can all have a positive edge. Ideally, each strategy has a positive edge, but they have a lot of variance. Some of them have drawdowns where the other ones don't have drawdowns. That's what you want. One is doing well while the other one's not doing so well. And then the combined uncorrelated like composite, I should say, of your portfolio looks much smoother when you combine uncorrelated strategies. So that's the whole idea. Cool, so hopefully I know there's a lot. I'm gonna get into the questions here in a second. Let's see. Yeah, guys, so I am recording this. I'm gonna dive into this in a second, into your questions. But I've been working on something. Is it okay if I show you guys what I've been working on? I wanna show you this, basically a process where I'm gonna build this with you guys over a 30-day period. It's a four-week process. It's called the Trading Agent Accelerator. It's where you build your first trading agent in 30 days, and we're gonna build it together. We're gonna go through the whole process of what I just talked about. So the first week is gonna be setting up and finding an agent, finding that edge. So whether you have a strategy or you wanna find a strategy, we're gonna do that. And the first step is for you to get fluent in cloud codes. We're gonna walk through. I'm gonna make it super simple. So you totally understand cloud code. There's no, you're not intimidated with that at all. And then we're gonna go through and we're gonna start back-testing with just algorithms. So the simplest process, no agents to begin with. We're gonna back-test with algorithms and just prove that there's an edge in your ideal strategy. Even if it's a very small edge. You just wanna see it with an algorithm that there's a very small edge at least. And then we're gonna significantly enhance that with agents. So then week two is where we start to build and prove the agent. We're gonna turn a winning strategy into a real agent. We're gonna package it up. We're gonna create the sandbox that I showed you. We're gonna sanitize the data and we're gonna build that skill. And then we're gonna basically back-test the agent itself. So we're going from algorithmic to agentic. Week three is where we're gonna forward-test it. So now you're actually using it or paper-trading it with it, essentially having that agent go through, trade each day. And now you're creating its log, you're gonna create something that looks like a dashboard where you can actually see the agents' trades. You can track the result of each agent because you wanna be able to see what is the return on each agent, right? What's the equity curve for each agent? You wanna have a dashboard where you can see all your agents. And then week four is just gonna be how to automate it. If you wanna automate the alerts, how to set it up so you get the alerts to your phone, how to set it up so you have the broker connected if you wanna go that route and how to start looking for strategies that are uncorrelated. We can build that portfolio of uncorrelated strategies. So again, just real quick, I'll speed through this. Week one, we find the edge. We get seven cloud code, find the edge. Week two, we build it out with our agent, with a sandbox that I talked about, we build out this skill. Week three, we do the forward testing. We see what's actually working on paper, what the returns are looking like. And then week four, we automate it. We get the alert set up so that whenever there's a good trade, you're able to take that trade. So you don't have to be staring at the computer all the time. You know, your agent is constantly looking for the things that you would be looking for or the things that a professional trader will be looking for. Grading those setups, you already have done the back test and you know it's working. And now you're just waiting for that alert. And this isn't a black box alert. This is an alert that you can literally read exactly why it's making that decision and you've already back tested it. You're not blind faith trusting in any of these signals. It's a signal that you built, that you understand and that you can trust in because you validated it with data with an algorithm, with an agent and you actually understand the entire process. So this is about empowering you guys to be able to not take anybody's word for it. There's so many people who say, here's my trading strategies, do it and you're gonna make a million dollars. Like, well, let's actually learn how to validate these ideas and prove what actually has entered dozen. So the first step of this process or what's included here is the 30-day trading agent accelerator. Again, when I just talked about that whole training, we're gonna get the back test harness. This is where you're gonna get the skills, the sandbox process, you're gonna have the drop-in skills, you're gonna get all that. And then the forward test co-pilot, I'm gonna give you the skill for that. So forward slash, you know, co-pilot skill, you're gonna be able to learn how to, you're gonna get basically all these packages up ready to go. Autopilot deployment kits, so this is where you're gonna get that whole alert system. Again, I'm gonna make it very simple, so you can just plug and play, integrate with whatever alert system you wanna use, whether that's Discord or Slack or Telegram or whatever, what's up, I'm gonna show you how to connect it up so you can just get the alerts wherever you want them. And then the prop firm agents, we're gonna spend some time specifically on this. We're gonna go into detail. I just wanna get kind of some feedback from everybody because people use different prop firms and different strategies and stuff, but we're gonna build out several different types of agents here. We're probably gonna focus first on future day trading. And then all of this is gonna be built live with me. So we're gonna be jumping on live calls, we're gonna be building, I'm gonna help you go through it. So if you get stuck on something, I'm gonna show you how to do it. I'll be there with you guiding you through this whole process. And then we're also gonna add in the uncorrelated stacking roadmap. So you're gonna know which strategies actually work together, which strategies actually are uncorrelated. Okay, so these are all the processes that are getting incorporated into this, in this 30 days, this four weeks training. Okay, so that's everything that you're getting. Here it is, one more time, the 30 day training, you're getting the back test harness, Thor test code pilot system, the autopilot and deployment kit. So you get the alerts, the prop firm agents that we're gonna dive into and you're building live with me and the uncorrelated stacking roadmap. So the price to join the accelerator is $2,000. Again, we're gonna build your first agent in cloud code, no coding needed. I'm gonna give you everything. You're gonna get the sanitization skill, the back test, the forward test, the prop firm agents and you're building with me in the uncorrelated stacking. But right now we're doing 50% off. So it is just 997 to join the accelerator. If you wanna join, you can go to alphaagents.ai forward slash go and you can get started. So I'm gonna go ahead and answer a couple of questions and we'll dive into that now. So real quick, let me just go through some of the questions you might have. Do I need to know how to code? No, you need cloud code and willingness to follow the process but I'm gonna give you, I'm gonna do the heavy lifting for you. I'm gonna make it simple and I'm gonna be there to guide you through it, okay? So I've taken a lot of people who are like, I don't understand cloud code at all and I've showed them how to use it. And after one or two trainings, they're like, wow, this thing is actually pretty easy. And now they use it for like their entire life. So one other thing you're gonna get out of this is you're gonna become a cloud code expert and you'll be able to automate not just your trading but anything you wanna do in your life, basically you'll have this super power. Okay, what if your prop from doesn't allow automation? Like I talked about already? You'll get the alerts, right? So that's just a tool and then you can place a trade yourself. How do I know the agents will actually work? Like we talked about, first we're gonna build on algorithm, the backtest them. Then we're gonna do it on real data and we're gonna forward test them. Then you're gonna use it as a co-pilot. So you can start small, risking just a small amount and then see it work over time. You're gonna have your dashboard that shows you the agent performance over time. So you'll be able to see all that. What happens after the 30 days, you keep everything, all the agents you build, all the trading materials, everything else, everything you created, you get to keep all of it. And it's just that 30 days is specifically for like the live trainings that we're gonna be doing together but you get to keep obviously all the everything that you got. Okay, is it a subscription? No, it's not, it's just a one time payment. Okay, so that's pretty much it guys. Stop staring at charts, build a team that trades for you. It's 30 days where you can build your first trading agent. And then once you learn how to do that, you'll be able to build as many as you want. So that's it. And then we stack the next one and the next one. And yeah, you can think of yourself now as a fund manager, right? You no longer have to sit there trading. Now you're picking what agents you want on your team, right? You're picking, these are the agents I want. These are the best traders. Let me get them on my team. They're gonna trade for me and I'm the fund manager. I'm like the coach. I determine who's on the field play, right? So, all right, I'm gonna jump into some questions. Just put them in the chat now. Appreciate you guys. If there's anything that you want me to show, I could jump back into Cloud Code if you guys have specific questions about that. But yeah, I'll dive into just what's on the screen now. So, let's see. Okay, what are your hardware suggestions? Honestly, you don't need like a super computer or anything like that. It doesn't really matter because the hardest part of this is gonna be running through Cloud Code, which is an API call to anthropic, right? So, they do all, like, they do the hard part. Then we just get there, like they're just sending us the data back. So, you can think of it. Yeah, you can do this on any computer, really. There will be some algorithmic pieces to this. But honestly, it's gonna be really lightweight. It shouldn't be a problem for pretty much any computer. Yes, we'll get a recording for this. Can you please show one example for prop firm rules using this agent like, yeah, we're gonna dive into that. As I mentioned, that's gonna be like, we're gonna do a whole deep dive into prop firm agents and all that. So, you know, I wanna take my time and like really, you know, go into that. So, yeah, that will all be in there. Okay, if we have a strategy, which is well optimized, but there's more potential, would anywhere in the process, settings be, oh, further optimized, yeah. So, yeah, how do we know like, okay, basically how do we optimize the strategy? Yeah, absolutely. So, in the AI trading floor, which is the program you guys all have access to, that's where you build out a team that can do algorithmic testing. So, that's the first step. We're gonna do a, what's called a parameter sweep on any strategy that you have. So, we'll be able to optimize it. Now, the key thing though, about optimization is that you don't want to, let me turn my camera back on, you don't wanna overfit, right? So, when you're optimizing a strategy, it's kind of counterintuitive. And I put this in the course that you guys have. You can see it in there. You can see inside of the strategy basics and stuff. It goes through all this about like how overfitting works. But you wanna make sure that you don't just optimize like every little parameter so that it works just in your back testing, but then it fails miserably moving forward, right? You want a strategy that is very robust. That means that when you're optimizing it in back test, you can, what we call like perturb the variables. So, you can move the variables a little bit and you still get a good result. So, you don't want your strategy to only work if it's like perfectly fine-tuned, right? We wanna find something that works in a broad range of parameters. So, that's what we're gonna do when we're optimizing a strategy. We're actually looking for something that has a large range of variables that still work in the back test. So, this is another thing. Like when we're building agents, we're not gonna, we can overfit the prompt as well. And the same way we can overfit a algorithm, we can overfit the prompt. So, that's something we wanna avoid. So, like when we're giving it principles about how it makes decisions, we want it to stay principle-based. We don't want it to be like, I only do this when this happens. Or when I see a chart like this, I do this. It's like, that is the same thing as overfitting. We wanna say, okay, I understand the principle of what makes this a good trade. And we gotta teach it to understand that we're weighing dynamic variables, that is never a clear like filtering system, the same way, it's not the same way algorithm works, like just conditions. We wanna basically teach it not to think like that. We wanna have it think from first principles. So, there's a very specific way that we're gonna devise our agents, so that they learn to think from a principles perspective. So, yeah, that was a good question. Cool. So, those were some of the main questions. Any other questions, guys? While we're on here, if there's anything else, I'd love to jump on now and show, if you have any questions about that. But yeah, so that's the main idea. These are some of the they're done running, by the way. So, we'll see how these do. This was the sector rotation breakouts, which I'm really excited about. My back test was did phenomenal for this. I was really excited about these. So, I'm running these live now. This is the value investor. I love the value investor. I love the value investor. Some of my best trades have been the value investor. Yeah. I don't know if you guys saw the ETF video that I dropped recently. It's in the course, the robotics ETF. So, there's a lot of categories here. We have trading agents, but then there's every type of agent. We could have swing traders, we could have day traders, we could have investors. So, one of the things that I do is I asked the agents, I had it, I don't know if you guys saw, but I've built a robotics ETF. And basically, what I did is, I had the agents study several different robotics companies and determine a barbell strategy for how I should invest in a certain ETF that I'm making. So, you guys can check it out, it's in the course, but yeah, very happy with the results for that. I think in the last five months, it was like 40% or something on that particular portfolio. I need to build a prop for strategies and so on. So, it says, are you planning to build prop from strategies and sell them? So, I'm gonna be building prop from strategies, but we're gonna build them together, you know? So, that's the main idea. So, yeah, anything I build, guys, when you're in the course is like, you get access to that, right? So, that's kind of the idea here. We're gonna be building together, where this is a community. I love doing this stuff, like I explained, I can't stop myself from like doing this research, it's so much fun, but I wanna do it with people. Like, it's so much more fun when we're together in a community and I'm like, hey, I learned this thing and you're like, hey, I learned this thing. So, that's what this is really all about. And Gopo, by the way, you're already in this, just so you know, like you got the founders pass, so you're in this. And it says, can you talk about token usage needed in terms of money for these four weeks? So, I would recommend as far as token usage, you probably don't need to get anything too much. So, I didn't talk about like, cursor. Cursor is, you know, it's a, we can build agents with cursor. It's basically the cloud code, but it's, anyway, some point is it's much cheaper, but it's not a smart. So, you gotta like, you can kind of play like this game. Like, well, if I just need to run some quick back test, I can do it in cursor, but not to get into that point is, as far as pricing goes, I would say just get started with like the $20 plan until you run out of tokens. And then you bump up to the $100 plan, $100 per month. And that will probably be fine. So, with, keep in mind, like the way this works is it resets every, you can just go to status. Status to usage. Yeah, so you can see my usage. I have five days, it resets, I'm already at 26%. So, yeah, I mean, you'll be fine, probably in a $100 plan. I use a $200 plan because I'm like running a bunch of agents all the time, but you'll be surprised how much you can get out of $200 plan. Like, it's insane, yeah. So, I would say start small and just upgrade if you need to, but cool. All right, guys, yeah, any other questions while we're here, this is the insider scout finding the best conviction name. So, saying TxO for next. And then here's another thing, as far as like, how do we grade a trade? This is something that I've thought a lot about, like there's lots of different ways that you can think about it. But the way that I grade a trade is, first of all, I look at things in R, right? So, what is my risk to return? I don't ever think about things in percentages. I mean, sometimes, but mostly I think in R, so what does that risk to reward? And then what you wanna do is you wanna grade a trade based on its expected value. So, that's the total R potential times the percent chance, like that that grade, sorry, that that trade will succeed. And it's a little bit slightly more complicated for people who understand how that works. It's not exactly what I said, but that's the idea. And then what I like to do is the expected value per day. So, it's not just what the expected value of the trade is, but how fast am I gonna collect that expected value? So, that's how we grade these different trades. So, that's why this one is the number one, because it has the highest conviction, it has the highest expected value per day. So, I'm gonna go ahead and let me place these trades. I kind of like some of these. So, I'm gonna go ahead and place my trading orders on top three, actually I'm gonna do top two. Okay, I'm gonna place those trades right now. And again, I mentioned this earlier, but combining them is also where I found a lot of edge. I was like, question here, what's the schedule in the four weeks? I'm not sure yet, I'm gonna ask everybody, but it seems like 5 p.m. is a good time Eastern. So, I'll probably be doing like the 5 p.m. slot Eastern time, but you know, if I'll be flexible, if people need like an additional call or whatever, like I'm willing to jump on, I love this stuff. So, like I wanna talk about it all the time. So, you know, I'm more than happy to help whoever needs help if you can't jump on at that specific time, but yeah, it's all gonna be recorded. And I'll probably do something like record the main training and then do live calls to like actually help like almost like office hours where it's like, hey, show me where you're getting stuck. Let's build it together. You know, that's the idea. But yeah, so like I was saying, it's what I've noticed works really well is combining them. You can't always just combine any random agent. They have to have some complimentary pieces. So, I found combining the value investor with the insider scout. And I had this other one that pulled it up in a second. It's the, I call it, I'm still testing it, but it's called first principles. Pull it up. But basically it looks at the traits from a first principles perspective. So, any idea you have, right? And I love finding like a really good idea on a YouTube video and then grabbing that transcript, turning it into an agent that start back testing it. You can start testing it. So, let's see. Yeah, I'm just gonna have it hunt for some. Let's do these traits are gonna do the cancel. Anyways, you know, I'm just kind of showing again how some of these agents work. Some can be very technical. I'm working on some technical agents, some are more fundamental. And then you can also combine them. So like one of the ones that I've been working on is a news agent. It will look at the news and it will look for patterns with, for example, like some of the best traits I've taken is where, and maybe you guys have had a similar experience where I'm like watching something, like in 2022, I was watching crypto and it was at an all time low or was at a low, not an all time low. And there was bad news coming out consistently. And like the price was not bludging. Like it wasn't going any lower. And I'm like, why, like all the sellers must be gone because the price is not moving at all. So then I bought there. It was like one of the really great purchase. And I'm like, hey, well, let me make an agent that does the same thing. And I recently saw a video from a former hedge fund manager. He calls it a failed news day or something like that. It was the same exact idea. So I made an agent that would pull the news on all these different tickers and look for specifically when the, like a lot of bad news was coming out, but the price was not budging. And then that's how we know there's a potential entry point. So that's a really interesting idea. But I'll come up with ideas like all the time. And then I'll just jump on and start coding up these different agents. So it's so much fun once you learn how to do it and you get the process down. And you have the structure, right? As I showed you here, there's like, okay, I need the sandbox, I need the systems. But once I get it, then you can take any idea you can think of it and build it out. So cool. All right, guys, I appreciate the time. If there's no other questions, I'll wrap up here. I'm excited to have you guys be a part of this. Again, I'm most excited about doing this as a community. I, you know, as you can tell, I'm passionate about this, but it's more fun to do with people who are also passionate about it. So yeah, we'd love to have you guys in there. Just, if you have any questions, you can shoot me an email at mikeatalfleagents.ai and we'll go from there. So again, appreciate you guys excited to be on this journey with you and I'll talk to you soon. Take care.
