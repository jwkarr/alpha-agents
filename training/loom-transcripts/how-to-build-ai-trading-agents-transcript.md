# How To Build Ai Trading Agents — Transcript

**Source:** `loom-videos/how-to-build-ai-trading-agents.mp4`
**Duration:** 651.2s (10.9 min)
**Language:** en (prob 1.00)

---

[0.0s - 2.0s] I guess we'll go ahead and get started now.

[2.0s - 3.6s] I appreciate you guys jumping on again.

[3.6s - 4.4s] If you guys have any questions,

[4.4s - 7.4s] just go ahead and just drop it in the chat.

[7.4s - 9.3s] So, yeah, we'll dive into it.

[9.3s - 11.8s] So, today what we're going to be talking about is how to build

[11.8s - 16.0s] a team of AI trading agents in Cloud Code.

[16.0s - 18.0s] Let me just turn my camera off so you guys can focus.

[18.0s - 25.0s] Without knowing how to code, okay.

[25.0s - 28.4s] We're going to watch some live agents

[28.4s - 30.2s] actually find trades for tomorrow,

[30.2s - 33.2s] for example, and I'll show you how to build your own.

[35.4s - 39.1s] All right, so the main idea here is that there's really

[39.1s - 41.9s] a brand new way to trade.

[41.9s - 45.0s] Okay, so there are two main methods.

[45.0s - 46.7s] One is like algorithmic, right?

[46.7s - 48.7s] And then where there's discretionary.

[48.7s - 53.4s] But now there's this new category, which is agentic.

[53.4s - 55.7s] So we'll kind of get into what that means in a second.

[55.7s - 57.5s] But here's my promise to you,

[57.5s - 60.3s] you can build a team of AI trading agents in Cloud Code

[60.3s - 61.9s] that trade for you without knowing,

[61.9s - 63.3s] without needing to know how to code.

[63.3s - 64.8s] You just need the right frameworks.

[64.8s - 67.9s] You need the right patterns and the right skills.

[67.9s - 70.6s] And the skills are literally a Cloud Code skill.

[70.6s - 73.0s] That's a, well, if you're not sure what that means,

[73.0s - 74.5s] I'll explain that in a second.

[74.5s - 76.8s] But once you have those things, it becomes easy, okay?

[76.8s - 77.8s] It's going to look intimidating.

[77.8s - 80.6s] I know Cloud Code can be intimidating,

[80.6s - 82.7s] but as soon as you start using it,

[82.7s - 85.5s] and you realize it's really not that hard, okay?

[85.5s - 89.1s] So what this is like, I'm going to show you,

[89.1s - 92.2s] this is like having a team of professional traders,

[92.2s - 94.4s] like elite traders working for you 24-7.

[94.4s - 96.0s] They never get emotional,

[96.0s - 97.6s] and they're always watching the data,

[97.6s - 98.9s] and you don't have to pay them.

[98.9s - 99.9s] You don't have to manage them,

[99.9s - 101.2s] you don't have to do the work,

[101.2s - 103.3s] and you can clone as many as you want, okay?

[103.3s - 106.8s] So for example, you can take a proven trader strategy

[107.8s - 109.9s] and turn that into an agent.

[109.9s - 112.8s] One I really liked building recently was Martin Luke.

[112.8s - 116.3s] So Martin Luke, he's a 2025 US investing champion

[116.3s - 119.0s] with a 969% return last year.

[119.0s - 122.3s] And he is very generous with his strategy.

[122.3s - 125.7s] He did like a four-hour trade line interview

[125.7s - 128.2s] where he explains exactly how he does what he does.

[128.2s - 130.4s] And there's a lot of source material

[130.4s - 131.7s] where you can go and pull that.

[131.7s - 134.4s] So then we can have agents that go and learn that strategy,

[134.4s - 137.5s] back test that strategy, and then we forward test it, right?

[137.5s - 140.3s] So we can do this with any type of trading strategy,

[140.3s - 142.1s] with any timeframe, with any asset.

[142.1s - 145.3s] If a human can do it, then an agent can do it.

[145.3s - 147.9s] So that's the really exciting thing about this.

[147.9s - 150.5s] So before, as I mentioned,

[150.5s - 154.0s] there was really just algorithms.

[154.0s - 156.2s] The old way was just number crunching.

[157.1s - 160.9s] And now we have LLMs, right?

[160.9s - 164.3s] We have intelligence, and now an agent can read the chart,

[164.3s - 167.4s] it can read the news, and it can use discretion,

[167.4s - 168.7s] it can use judgment.

[168.7s - 172.1s] So what made algorithms difficult to work,

[172.1s - 174.2s] they do work, and I'll explain that again in a second,

[174.2s - 177.0s] but there wasn't much judgment, right?

[177.0s - 180.5s] It's like you have a set of if-then conditions.

[180.5s - 183.2s] And they can't, or they have a hard time

[183.2s - 185.5s] weighing different dynamic factors.

[185.5s - 188.2s] But what makes a good discretionary trader

[188.2s - 190.0s] is that they can look at different variables

[190.0s - 192.1s] that are not all just numbers, right?

[192.1s - 195.1s] They might be looking at the news or the macroeconomic climate,

[195.1s - 197.5s] and then they're also looking at the technicals,

[197.5s - 199.6s] and they can kind of pattern match

[199.6s - 202.2s] to these different scenarios and weigh things differently,

[202.2s - 204.4s] and that's now what agents can do,

[204.4s - 205.9s] and they're only getting smarter.

[205.9s - 209.8s] Like a year ago, they weren't really as good at trading,

[209.8s - 210.8s] but they're just getting better,

[210.8s - 214.3s] and in the past like six months, they crossed this threshold,

[214.3s - 217.9s] where now they're like getting exceptionally good at this,

[217.9s - 219.3s] and they're only getting better and better,

[219.3s - 221.5s] so this is a skill you have to learn.

[221.5s - 223.3s] And the best part is, again,

[223.3s - 225.0s] we can see what they're thinking.

[225.0s - 229.0s] This isn't a black box, we can actually see their reasoning.

[229.0s - 231.1s] So if you guys don't know who I am, my name is Mike Andia.

[231.1s - 234.7s] I was a robotics engineer, he used to work for Boeing.

[234.7s - 237.0s] I did a thesis on modeling financial markets

[237.0s - 239.2s] using mass-spring systems.

[239.2s - 243.7s] So I've been obsessed with this type of stuff for a long time.

[243.7s - 247.9s] I've tried building every type of bot you could think of,

[247.9s - 249.6s] even before there was AI and stuff.

[249.6s - 251.0s] So I would like buy hand,

[251.0s - 252.9s] try to build crypto gridbots and stuff,

[252.9s - 257.6s] and I actually scraped like 100 million transactions

[257.6s - 259.9s] on the crypto market one time,

[259.9s - 261.9s] and it took a long time as a long project,

[261.9s - 263.9s] but I was trying to find the best crypto trader.

[263.9s - 265.9s] So I was like scraping all of that data.

[265.9s - 267.5s] So I've done everything you really think of

[267.5s - 269.9s] as far as algorithms have gone.

[269.9s - 271.8s] But I was always kind of disillusioned

[271.8s - 275.1s] because I can never like, felt like I never could crack the code.

[275.1s - 277.3s] I kept trying, I mean, like for years,

[277.3s - 279.6s] when I think back to like some of the vacations that I've been on,

[279.6s - 282.4s] I always have a time where there's me in the corner

[282.4s - 283.8s] on my computer coding,

[283.8s - 285.6s] even though I'm supposed to be having fun on vacation,

[285.6s - 288.5s] like I'm always trying to figure this out.

[288.5s - 290.9s] But you know, algorithmic trading

[290.9s - 292.2s] is really like a game for hedge funds.

[292.2s - 295.0s] It does work and you can get it to work,

[295.0s - 297.5s] but it's more of like a game of patience

[297.5s - 298.5s] and you got to have your algorithms,

[298.5s - 299.5s] you got to let them run,

[299.5s - 301.1s] they're going to have drawdowns that is what it is

[301.1s - 303.3s] and you try to stack it on the core legit strategies.

[303.3s - 305.3s] And that's how algorithmic trading works, right?

[305.3s - 307.9s] But then LLM's arrived, right?

[307.9s - 310.6s] This was like three or four years ago,

[310.6s - 313.5s] chat GPD comes out at first, it was just text,

[313.5s - 315.6s] but eventually there was images that you could input.

[315.6s - 316.6s] Maybe you guys have tried this

[316.6s - 318.6s] where you go into like chat GPT or Claude

[318.6s - 321.0s] and you take a screenshot of your chart

[321.0s - 323.6s] and you're like, is this a good trade or not?

[323.6s - 325.2s] You know, that's how it all started.

[325.2s - 327.9s] And I was doing this several years ago,

[327.9s - 330.9s] trying to see where's the edge with this thing?

[330.9s - 332.9s] And I would try everything and eventually I learned

[332.9s - 335.7s] how to use the API and I was pulling data

[335.7s - 339.3s] from YouTube transcripts, like Stan Weinstein,

[339.3s - 341.4s] I would get his method and I would put it in

[341.4s - 345.8s] as a system prompt and I would load in a bunch of images

[345.8s - 347.5s] and I would try to see, you know,

[347.5s - 350.4s] can it categorize trades properly?

[350.4s - 351.7s] Is there any edge here?

[351.7s - 353.3s] But at that time it was really expensive.

[353.3s - 356.7s] I would spend like $25 just to test a hundred

[356.7s - 358.7s] or so different images.

[358.7s - 360.7s] So if I wanted to test thousands,

[360.7s - 362.7s] it was just not really viable

[362.7s - 365.4s] to really find a strategy that was gonna work.

[366.8s - 369.3s] So fast forward a little bit.

[369.3s - 371.0s] And after doing this for long enough,

[371.0s - 372.8s] testing different things, I realized something.

[372.8s - 374.0s] This is my first breakthrough

[374.0s - 375.5s] and this is what's called a supervisor.

[375.5s - 377.1s] So this is where you guys should,

[377.1s - 379.9s] I'll try to start dropping in like vocabulary to understand.

[379.9s - 382.7s] So a supervisor agent, and this is where I started,

[382.7s - 384.6s] again, I found the first hints

[384.6s - 387.2s] at like where the real edge isn't with this,

[387.2s - 389.3s] is when you take an algorithm

[389.3s - 391.3s] and you combine it with an LLM.

[391.3s - 394.4s] So for example, let's say you have an algorithm

[394.4s - 396.5s] that finds breakouts.

[396.5s - 399.1s] So you have a if then statement, right?

[399.1s - 401.7s] You have some kind of code that's looking

[401.7s - 403.8s] for a specific set of conditions and says,

[403.8s - 405.4s] okay, this is a potential breakup.

[405.4s - 407.9s] Now a regular algorithm would just take all those traits,

[407.9s - 411.5s] but then you layer in a supervisor on top of it.

[411.5s - 415.8s] This is where you have an LLM, look at that setup

[415.8s - 418.7s] and essentially grade that setup using discretion.

[418.7s - 421.9s] So using things that the just the number crunching can't see.

[421.9s - 424.8s] So we'll give it images of the charts on multiple timeframes.

[424.8s - 427.1s] We'll give it, let's say, fundamental data.

[427.1s - 430.6s] We'll give it whatever any kind of data you wanna give it,

[430.6s - 433.2s] you could give it a gamma exposure,

[433.2s - 435.3s] you could give it the macroeconomic data,

[435.3s - 439.2s] you could give it other charts or other asset classes

[439.2s - 440.9s] that maybe would give it hints on

[440.9s - 442.2s] if this was a good trade or not.

[442.2s - 444.7s] Like I'll talk about the sector rotation in a second.

[445.7s - 447.9s] But the point is we take an algorithm

[447.9s - 449.8s] and we layer it with an LLM, okay?

[449.8s - 451.4s] And that's where I really start to see

[451.4s - 453.7s] some edge with this process.

[453.7s - 458.7s] But the second breakthrough came when cloud code came out

[458.8s - 463.4s] because now I wasn't just taking a simple LLM process

[463.4s - 466.7s] or large language model with through just one snapshot.

[466.7s - 470.3s] I was able to have essentially multiple snapshots

[470.3s - 473.4s] where now you have an agent is looking at things

[473.4s - 474.4s] like it has tools.

[474.4s - 475.8s] So it's looking at different charts.

[475.8s - 477.9s] It's pulling and doing its own research.

[477.9s - 479.6s] Then it's making its own decisions

[479.6s - 481.0s] about what tools it wants to use.

[481.0s - 482.5s] So does it wanna go read the news now?

[482.5s - 484.4s] Does it wanna pull economic data?

[484.4s - 486.9s] And it's deciding, okay, it wants to look at the chart.

[486.9s - 488.9s] Again, maybe it wants to look at a different timeframe.

[488.9s - 490.8s] Maybe it wants to look at different indicators.

[490.8s - 493.3s] So it's making its own decisions.

[493.3s - 494.8s] So that's the difference between, let's say,

[494.8s - 498.1s] an automated process and an agent process

[498.1s - 500.5s] is where the agent actually makes its own decisions.

[500.5s - 502.3s] And then yes, it could even place the orders for you.

[502.3s - 504.5s] So this was the next level.

[504.5s - 507.6s] And then the most recent phase

[507.6s - 509.2s] is where we actually put all that together

[509.2s - 512.7s] where the agent manages the whole process for us.

[512.7s - 515.4s] So it's not just point in time decision-making,

[515.4s - 520.1s] but then it's looping so that on whatever interval

[520.1s - 524.2s] we want it to be looking at the chart or it sets its own

[524.2s - 527.1s] alerts as well, then it will actually manage the trade.

[527.1s - 528.6s] It will trail it, stop it, we'll decide,

[528.6s - 529.7s] hey, now is a good time to get out

[529.7s - 532.1s] or no, let's actually let this trade play out

[532.1s - 534.1s] and it can help us manage the trade.

[534.1s - 536.3s] So those are like all the levels here.

[536.3s - 538.6s] We have the, just starting with an algorithm,

[538.6s - 541.0s] then we have supervisors, then we have agents

[541.0s - 544.1s] and then we have a fully managed trade.

[544.1s - 547.6s] So in the beginning, this looks complicated.

[547.6s - 549.5s] Like if you're just getting started with Cloud Code,

[549.5s - 551.0s] it's gonna look like, you know,

[551.0s - 553.2s] a lot of Lego pieces all over the floor.

[554.1s - 557.2s] But once we put it together

[557.2s - 559.1s] into one beautiful piece of architecture,

[559.1s - 560.4s] I'm gonna show you what that is,

[560.4s - 562.3s] then you'll see that this is actually something

[562.3s - 564.4s] that makes sense, okay?

[564.4s - 567.7s] It's not that complicated and it's very simple.

[567.7s - 570.4s] And the whole objective here of just like

[570.4s - 572.1s] when you have all these Lego pieces

[572.1s - 574.5s] and you wanna get to this end state

[574.5s - 576.6s] where you have this satisfaction of like,

[576.6s - 579.0s] yes, I built the thing, that's what it feels like

[579.0s - 581.2s] when you build an agent, a trading agent.

[581.2s - 584.7s] We get it to consolidate into one command.

[584.7s - 587.0s] And I'll show you examples of what this looks like,

[587.0s - 587.8s] but this is the goal

[587.8s - 589.1s] and this is like the most satisfying part.

[589.1s - 590.5s] When you do all the back testing

[590.5s - 592.2s] and you have all the pieces in place

[592.2s - 593.8s] and you have all the scripts and the Python scripts

[593.8s - 597.1s] and the skills documented

[597.1s - 601.0s] and you get it all consolidated into one single line.

[601.0s - 603.7s] And once you have that, all you do

[603.7s - 605.5s] and whatever interval that's every morning you come

[605.5s - 608.4s] into your office and you just run this single command

[608.4s - 610.3s] for whatever agent you wanna run.

[610.3s - 614.8s] And that's where everything gets really fun actually.

[614.8s - 615.9s] And this is where I am now.

[615.9s - 619.7s] I have a bunch of agents that are all packaged up like this

[619.7s - 621.9s] that have been tested and that I'm forward testing

[621.9s - 623.4s] and using live.

[623.4s - 624.7s] And this is for the first time

[624.7s - 627.0s] that I'm consistently profitable

[627.0s - 630.6s] and I have like near zero time trading now.

[630.6s - 633.5s] I spend all my time enjoying building these things

[633.5s - 635.4s] and I have fun doing the research

[635.4s - 638.4s] and finding out new agents to make.

[638.4s - 641.4s] But I don't have to spend like anytime trading anymore.

[641.4s - 645.3s] So we can really just build these once and use them forever.

[645.3s - 648.3s] So I wanna show you some examples where actually

[648.3s - 649.4s] I'm gonna do it live in a second

[649.4s - 651.1s] to show you them actually running.


---

## Clean Transcript

I guess we'll go ahead and get started now. I appreciate you guys jumping on again. If you guys have any questions, just go ahead and just drop it in the chat. So, yeah, we'll dive into it. So, today what we're going to be talking about is how to build a team of AI trading agents in Cloud Code. Let me just turn my camera off so you guys can focus. Without knowing how to code, okay. We're going to watch some live agents actually find trades for tomorrow, for example, and I'll show you how to build your own. All right, so the main idea here is that there's really a brand new way to trade. Okay, so there are two main methods. One is like algorithmic, right? And then where there's discretionary. But now there's this new category, which is agentic. So we'll kind of get into what that means in a second. But here's my promise to you, you can build a team of AI trading agents in Cloud Code that trade for you without knowing, without needing to know how to code. You just need the right frameworks. You need the right patterns and the right skills. And the skills are literally a Cloud Code skill. That's a, well, if you're not sure what that means, I'll explain that in a second. But once you have those things, it becomes easy, okay? It's going to look intimidating. I know Cloud Code can be intimidating, but as soon as you start using it, and you realize it's really not that hard, okay? So what this is like, I'm going to show you, this is like having a team of professional traders, like elite traders working for you 24-7. They never get emotional, and they're always watching the data, and you don't have to pay them. You don't have to manage them, you don't have to do the work, and you can clone as many as you want, okay? So for example, you can take a proven trader strategy and turn that into an agent. One I really liked building recently was Martin Luke. So Martin Luke, he's a 2025 US investing champion with a 969% return last year. And he is very generous with his strategy. He did like a four-hour trade line interview where he explains exactly how he does what he does. And there's a lot of source material where you can go and pull that. So then we can have agents that go and learn that strategy, back test that strategy, and then we forward test it, right? So we can do this with any type of trading strategy, with any timeframe, with any asset. If a human can do it, then an agent can do it. So that's the really exciting thing about this. So before, as I mentioned, there was really just algorithms. The old way was just number crunching. And now we have LLMs, right? We have intelligence, and now an agent can read the chart, it can read the news, and it can use discretion, it can use judgment. So what made algorithms difficult to work, they do work, and I'll explain that again in a second, but there wasn't much judgment, right? It's like you have a set of if-then conditions. And they can't, or they have a hard time weighing different dynamic factors. But what makes a good discretionary trader is that they can look at different variables that are not all just numbers, right? They might be looking at the news or the macroeconomic climate, and then they're also looking at the technicals, and they can kind of pattern match to these different scenarios and weigh things differently, and that's now what agents can do, and they're only getting smarter. Like a year ago, they weren't really as good at trading, but they're just getting better, and in the past like six months, they crossed this threshold, where now they're like getting exceptionally good at this, and they're only getting better and better, so this is a skill you have to learn. And the best part is, again, we can see what they're thinking. This isn't a black box, we can actually see their reasoning. So if you guys don't know who I am, my name is Mike Andia. I was a robotics engineer, he used to work for Boeing. I did a thesis on modeling financial markets using mass-spring systems. So I've been obsessed with this type of stuff for a long time. I've tried building every type of bot you could think of, even before there was AI and stuff. So I would like buy hand, try to build crypto gridbots and stuff, and I actually scraped like 100 million transactions on the crypto market one time, and it took a long time as a long project, but I was trying to find the best crypto trader. So I was like scraping all of that data. So I've done everything you really think of as far as algorithms have gone. But I was always kind of disillusioned because I can never like, felt like I never could crack the code. I kept trying, I mean, like for years, when I think back to like some of the vacations that I've been on, I always have a time where there's me in the corner on my computer coding, even though I'm supposed to be having fun on vacation, like I'm always trying to figure this out. But you know, algorithmic trading is really like a game for hedge funds. It does work and you can get it to work, but it's more of like a game of patience and you got to have your algorithms, you got to let them run, they're going to have drawdowns that is what it is and you try to stack it on the core legit strategies. And that's how algorithmic trading works, right? But then LLM's arrived, right? This was like three or four years ago, chat GPD comes out at first, it was just text, but eventually there was images that you could input. Maybe you guys have tried this where you go into like chat GPT or Claude and you take a screenshot of your chart and you're like, is this a good trade or not? You know, that's how it all started. And I was doing this several years ago, trying to see where's the edge with this thing? And I would try everything and eventually I learned how to use the API and I was pulling data from YouTube transcripts, like Stan Weinstein, I would get his method and I would put it in as a system prompt and I would load in a bunch of images and I would try to see, you know, can it categorize trades properly? Is there any edge here? But at that time it was really expensive. I would spend like $25 just to test a hundred or so different images. So if I wanted to test thousands, it was just not really viable to really find a strategy that was gonna work. So fast forward a little bit. And after doing this for long enough, testing different things, I realized something. This is my first breakthrough and this is what's called a supervisor. So this is where you guys should, I'll try to start dropping in like vocabulary to understand. So a supervisor agent, and this is where I started, again, I found the first hints at like where the real edge isn't with this, is when you take an algorithm and you combine it with an LLM. So for example, let's say you have an algorithm that finds breakouts. So you have a if then statement, right? You have some kind of code that's looking for a specific set of conditions and says, okay, this is a potential breakup. Now a regular algorithm would just take all those traits, but then you layer in a supervisor on top of it. This is where you have an LLM, look at that setup and essentially grade that setup using discretion. So using things that the just the number crunching can't see. So we'll give it images of the charts on multiple timeframes. We'll give it, let's say, fundamental data. We'll give it whatever any kind of data you wanna give it, you could give it a gamma exposure, you could give it the macroeconomic data, you could give it other charts or other asset classes that maybe would give it hints on if this was a good trade or not. Like I'll talk about the sector rotation in a second. But the point is we take an algorithm and we layer it with an LLM, okay? And that's where I really start to see some edge with this process. But the second breakthrough came when cloud code came out because now I wasn't just taking a simple LLM process or large language model with through just one snapshot. I was able to have essentially multiple snapshots where now you have an agent is looking at things like it has tools. So it's looking at different charts. It's pulling and doing its own research. Then it's making its own decisions about what tools it wants to use. So does it wanna go read the news now? Does it wanna pull economic data? And it's deciding, okay, it wants to look at the chart. Again, maybe it wants to look at a different timeframe. Maybe it wants to look at different indicators. So it's making its own decisions. So that's the difference between, let's say, an automated process and an agent process is where the agent actually makes its own decisions. And then yes, it could even place the orders for you. So this was the next level. And then the most recent phase is where we actually put all that together where the agent manages the whole process for us. So it's not just point in time decision-making, but then it's looping so that on whatever interval we want it to be looking at the chart or it sets its own alerts as well, then it will actually manage the trade. It will trail it, stop it, we'll decide, hey, now is a good time to get out or no, let's actually let this trade play out and it can help us manage the trade. So those are like all the levels here. We have the, just starting with an algorithm, then we have supervisors, then we have agents and then we have a fully managed trade. So in the beginning, this looks complicated. Like if you're just getting started with Cloud Code, it's gonna look like, you know, a lot of Lego pieces all over the floor. But once we put it together into one beautiful piece of architecture, I'm gonna show you what that is, then you'll see that this is actually something that makes sense, okay? It's not that complicated and it's very simple. And the whole objective here of just like when you have all these Lego pieces and you wanna get to this end state where you have this satisfaction of like, yes, I built the thing, that's what it feels like when you build an agent, a trading agent. We get it to consolidate into one command. And I'll show you examples of what this looks like, but this is the goal and this is like the most satisfying part. When you do all the back testing and you have all the pieces in place and you have all the scripts and the Python scripts and the skills documented and you get it all consolidated into one single line. And once you have that, all you do and whatever interval that's every morning you come into your office and you just run this single command for whatever agent you wanna run. And that's where everything gets really fun actually. And this is where I am now. I have a bunch of agents that are all packaged up like this that have been tested and that I'm forward testing and using live. And this is for the first time that I'm consistently profitable and I have like near zero time trading now. I spend all my time enjoying building these things and I have fun doing the research and finding out new agents to make. But I don't have to spend like anytime trading anymore. So we can really just build these once and use them forever. So I wanna show you some examples where actually I'm gonna do it live in a second to show you them actually running.
