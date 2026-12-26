# Build Uncorrelated Trading Agents — Transcript

**Source:** `loom-videos/build-uncorrelated-trading-agents.mp4`
**Duration:** 476.3s (7.9 min)
**Language:** en (prob 1.00)

---

[0.0s - 5.8s] So, we kind of talked about building, you know, some different agents, but the main idea here

[5.8s - 11.2s] is that we don't want to just have one agent, that's the start, it's not the goal.

[11.2s - 15.6s] Once you trust one agent, we want to build the next one, right, and by the way, guys,

[15.6s - 21.0s] I see some people in the chat, that's a good question, I'll answer this in a second.

[21.0s - 26.4s] But what we want to do here is we want to build multiple agents that are uncorrelated.

[26.4s - 32.1s] I don't know if you guys know who Ray Dalio is, but he was, I think he was like the founder

[32.1s - 35.4s] or CEO of Bridgewater, which was one of the most successful hedge funds.

[35.4s - 41.3s] And he says the Holy Grail of investing is uncorrelated diversification, right?

[41.3s - 47.0s] So it's not about having a lot of agents, it's about having the right number of agents

[47.0s - 49.8s] that are uncorrelated.

[49.8s - 51.2s] So that's the whole game here.

[51.2s - 55.7s] And once we're able to start getting, we can back test our agents, then we can forward

[55.7s - 60.1s] test them, we can actually get, you know, their results, we can compare their equity

[60.1s - 63.2s] curves and their strategies and make sure they're uncorrelated.

[63.2s - 69.0s] There's no point having agents that are correlated there when they lose, they all lose together.

[69.0s - 70.0s] That's not great.

[70.0s - 73.7s] We're going to not have a great, you know, that's going to, the whole point what we're

[73.7s - 77.5s] trying to do is minimize our drawdown and maximize our returns, right?

[77.5s - 81.2s] And we can do that by having uncorrelated strategies.

[81.3s - 86.8s] This is especially effective for prop firms and things like that, because what they essentially

[86.8s - 92.0s] want to see is a very small drawdown, and this is how you do it.

[92.0s - 98.8s] So we're going to spend time specifically on developing agents that are uncorrelated.

[98.8s - 100.3s] And again, this is an example.

[100.3s - 102.7s] Here are several different equity curves, right?

[102.7s - 108.7s] You can see like a lot of variance, and they can all have a positive edge, ideally each

[108.7s - 111.0s] strategy has a positive edge, but they have a lot of variance.

[111.0s - 113.7s] Some of them have drawdowns where the other ones don't have drawdowns.

[113.7s - 114.7s] That's what you want.

[114.7s - 117.1s] One's doing well while the other one's not doing so well.

[117.1s - 129.3s] And then the combined uncorrelated like composite, I should say, of your portfolio looks much smoother

[129.3s - 130.7s] when you combine uncorrelated strategies.

[130.7s - 132.7s] So that's the whole idea.

[132.7s - 133.7s] Cool.

[133.7s - 138.9s] So hopefully, I know there's a lot I'm going to get into the questions here in a second.

[138.9s - 142.9s] Let's see.

[142.9s - 143.9s] Yeah.

[143.9s - 144.9s] I'm recording this.

[144.9s - 148.3s] I'm going to dive into this in a second into your questions.

[148.3s - 149.5s] But I've been working on something.

[149.5s - 153.2s] Is it OK if I show you guys what I've been working on?

[153.2s - 157.8s] I want to show you this basically a process where I'm going to build this with you guys

[157.8s - 160.6s] over a 30-day period, so a four-week process.

[160.6s - 163.2s] It's called the Trading Agent Accelerator.

[163.2s - 167.7s] It's where you build your first trading agent in 30 days, and we're going to build it together.

[167.7s - 171.0s] We're going to go through the whole process of what I just talked about.

[171.0s - 177.4s] So the first week is going to be setting up and finding an agent, finding that edge.

[177.4s - 181.5s] So whether you have a strategy or you want to find a strategy, we're going to do that.

[181.5s - 185.8s] And the first step is for you to get fluent in cloud codes, we're going to walk through.

[185.8s - 187.2s] I'm going to make it super simple.

[187.2s - 188.8s] So you totally understand cloud code.

[188.8s - 192.1s] There's no, you're not, you know, intimidated with that at all.

[192.1s - 195.9s] And then we're going to go through and we're going to start backtesting with just algorithms.

[195.9s - 200.9s] So the simplest process, no agents to begin with, we're going to backtest with algorithms

[200.9s - 206.4s] and just prove that there's an edge in your ideal strategy, even if it's a very small edge.

[206.4s - 209.3s] You just want to see it with an algorithm, that there's a very small edge at least,

[209.3s - 213.0s] and then we're going to significantly enhance that with agents.

[213.0s - 216.2s] So then week two is where we start to build and prove the agent.

[216.2s - 219.0s] We're going to turn our winning strategy into a real agent.

[219.0s - 220.0s] We're going to package it up.

[220.0s - 222.0s] We're going to create the sandbox that I showed you.

[222.0s - 224.6s] We're going to sanitize the data and we're going to build that skill.

[224.6s - 227.3s] And then we're going to basically backtest the agent itself.

[227.3s - 229.7s] So we're going from algorithmic to agentic.

[229.9s - 232.1s] Week three is where we're going to forward test it.

[232.1s - 235.1s] So now you're actually using it or paper trading it with it, essentially,

[235.1s - 240.1s] having that agent go through, trade each day, and now you're creating its log.

[240.1s - 243.3s] You're going to create something that looks like a dashboard where you can actually see

[243.3s - 244.1s] the agents trades.

[244.1s - 246.8s] You can track the result of each agent because you want to be able to see,

[246.8s - 248.8s] you know, what is the return on each agent, right?

[248.8s - 250.1s] What's the equity curve for each agent?

[250.1s - 252.7s] You want to have a dashboard where you can see all your agents.

[252.7s - 255.0s] And then week four is just going to be how to automate it.

[255.0s - 257.1s] If you want to automate the alerts, how to set it up.

[257.1s - 260.5s] So, you know, you get the alert to your phone, how it's set it up.

[260.5s - 265.6s] So you have the broker connected if you want to go that route and how to start looking

[265.6s - 269.7s] for strategies that are uncorrelated, we can build that portfolio of uncorrelated strategies.

[271.4s - 274.3s] So again, just real quick, I'll speed through this week one.

[274.3s - 278.2s] We find the edge with, you know, get seven cloud code, find the edge.

[278.2s - 282.4s] Week two, we build it out with our agent with a sandbox that I talked about.

[282.6s - 284.8s] We build out this skill week three.

[284.8s - 285.9s] We do the forward testing.

[286.0s - 289.1s] We see what's actually working on paper, what the returns are looking like.

[289.4s - 294.3s] And then week, week four, we automate it and we get the alert set up so that whenever

[294.3s - 297.1s] there's a good trade, you're able to take that trade.

[297.1s - 299.2s] So you don't have to be staring at the computer all the time.

[299.3s - 301.8s] You know, your agent is constantly looking for the things that you would be

[301.8s - 304.3s] looking for or the things that a professional trader will be looking for.

[304.6s - 307.9s] Grading those setups, you already have done the back testing, you know, it's working.

[308.2s - 309.8s] And now you're just waiting for that alert.

[310.2s - 311.9s] And this isn't a black box alert.

[311.9s - 313.9s] This is an alert that you can literally read exactly

[313.9s - 316.2s] why it's making that decision and you've already back tested it.

[316.2s - 319.5s] You're not blind faith, trusting in any of these signals, the signal that you

[319.5s - 323.1s] built that you understand and that you can trust in because you've validated it

[323.1s - 327.8s] with data with an algorithm with an agent and you actually understand the entire process.

[328.3s - 332.8s] So this is about empowering you guys to be able to not take anybody's word for it.

[332.8s - 336.0s] There's so many people who say, here's my trading strategies, do it, and you're

[336.0s - 336.8s] going to make a million dollars.

[336.8s - 341.7s] Like, well, let's actually learn how to, you know, validate these ideas and prove

[341.7s - 343.2s] what actually has edge or doesn't.

[344.8s - 348.6s] So the first step of this process or what's included here is a 30, the 30 day

[348.6s - 350.4s] trading agent accelerator.

[350.4s - 353.3s] Again, when I just talked about that whole training, we're going to get the back

[353.3s - 353.9s] test harness.

[353.9s - 356.7s] This is where you're going to get the skills, the sandbox process.

[356.9s - 358.2s] You're going to have the drop in skills.

[358.4s - 359.2s] You're going to get all that.

[359.5s - 362.2s] And then the forward test co-pilot, I'm going to give you the skill for that.

[362.3s - 366.0s] So forward slash, you know, co-pilot skill, you're going to be able to learn how to

[366.2s - 368.3s] you're going to get basically all these packages up ready to go.

[368.8s - 370.4s] Autopilot deployment kits.

[370.4s - 372.9s] So this is where you're going to, you know, get that whole alert system.

[373.0s - 374.3s] Again, I'm going to make it very simple.

[374.3s - 377.6s] So you can just plug and play integrate with whatever alert system you want to use,

[377.8s - 382.8s] whether that's discord or Slack or, you know, telegram or whatever, what's up.

[382.9s - 384.0s] I'm going to show you how to connect it up.

[384.0s - 385.6s] So you can just get the alerts wherever you want them.

[386.1s - 389.2s] And then the prop firm agents, we're going to spend some time specifically on this.

[389.8s - 390.8s] We're going to go into detail.

[390.8s - 394.7s] I just want to get, you know, kind of some feedback from everybody because

[395.2s - 398.1s] different people use different prop firms and different strategies and stuff.

[398.1s - 401.9s] But we're going to build out several different types of agents here.

[401.9s - 404.6s] We're probably going to focus first on futures day trading.

[405.8s - 407.3s] And then all of this is going to be built live with me.

[407.3s - 408.9s] So we're going to be jumping on live calls.

[408.9s - 409.5s] We're going to be building.

[409.5s - 410.6s] I'm going to help you go through it.

[410.6s - 412.8s] So if you get stuck on something, I'm going to show you how to do it.

[412.9s - 415.2s] I'll be there with you guiding you through this whole process.

[416.6s - 419.0s] And then we're also going to add in the uncorrelated stacking roadmap.

[419.0s - 422.0s] So you're going to know which strategies actually work together,

[422.1s - 424.4s] which strategies actually are uncorrelated.

[424.6s - 424.9s] Okay.

[424.9s - 429.1s] So these are all the processes that are getting incorporated into this in

[429.1s - 431.2s] this 30 days, this four weeks training.

[432.0s - 432.3s] Okay.

[432.3s - 433.5s] So that's everything that you're getting.

[434.7s - 435.1s] Here it is.

[435.1s - 437.3s] One more time, the 30 day training, you're getting the backtest harness

[437.3s - 440.1s] forward test code pilot system, the autopilot and deployment kit.

[440.3s - 442.8s] So you get the alerts, the prop firm agents that we're going to dive into

[443.0s - 445.9s] and you're building live with me and the uncorrelated stacking roadmap.

[446.3s - 450.0s] So the price to join the accelerator is $2,000.

[450.4s - 454.1s] Again, we're going to build your first agent in cloud code, no coding needed.

[454.2s - 455.3s] I'm going to give you everything.

[455.4s - 459.5s] You're going to get the sanitization skill, the backtest, forward test, the prop firm

[459.5s - 462.8s] agents, and you're building with me and the uncorrelated stacking.

[463.3s - 465.4s] But right now we're doing 50% off.

[465.6s - 469.0s] So it is just 997 to join the accelerator.

[469.3s - 474.3s] If you want to join, you can go to alphaagents.ai forward slash go and we can, and

[474.3s - 475.2s] you can get started.

[475.9s - 476.3s] So


---

## Clean Transcript

So, we kind of talked about building, you know, some different agents, but the main idea here is that we don't want to just have one agent, that's the start, it's not the goal. Once you trust one agent, we want to build the next one, right, and by the way, guys, I see some people in the chat, that's a good question, I'll answer this in a second. But what we want to do here is we want to build multiple agents that are uncorrelated. I don't know if you guys know who Ray Dalio is, but he was, I think he was like the founder or CEO of Bridgewater, which was one of the most successful hedge funds. And he says the Holy Grail of investing is uncorrelated diversification, right? So it's not about having a lot of agents, it's about having the right number of agents that are uncorrelated. So that's the whole game here. And once we're able to start getting, we can back test our agents, then we can forward test them, we can actually get, you know, their results, we can compare their equity curves and their strategies and make sure they're uncorrelated. There's no point having agents that are correlated there when they lose, they all lose together. That's not great. We're going to not have a great, you know, that's going to, the whole point what we're trying to do is minimize our drawdown and maximize our returns, right? And we can do that by having uncorrelated strategies. This is especially effective for prop firms and things like that, because what they essentially want to see is a very small drawdown, and this is how you do it. So we're going to spend time specifically on developing agents that are uncorrelated. And again, this is an example. Here are several different equity curves, right? You can see like a lot of variance, and they can all have a positive edge, ideally each strategy has a positive edge, but they have a lot of variance. Some of them have drawdowns where the other ones don't have drawdowns. That's what you want. One's doing well while the other one's not doing so well. And then the combined uncorrelated like composite, I should say, of your portfolio looks much smoother when you combine uncorrelated strategies. So that's the whole idea. Cool. So hopefully, I know there's a lot I'm going to get into the questions here in a second. Let's see. Yeah. I'm recording this. I'm going to dive into this in a second into your questions. But I've been working on something. Is it OK if I show you guys what I've been working on? I want to show you this basically a process where I'm going to build this with you guys over a 30-day period, so a four-week process. It's called the Trading Agent Accelerator. It's where you build your first trading agent in 30 days, and we're going to build it together. We're going to go through the whole process of what I just talked about. So the first week is going to be setting up and finding an agent, finding that edge. So whether you have a strategy or you want to find a strategy, we're going to do that. And the first step is for you to get fluent in cloud codes, we're going to walk through. I'm going to make it super simple. So you totally understand cloud code. There's no, you're not, you know, intimidated with that at all. And then we're going to go through and we're going to start backtesting with just algorithms. So the simplest process, no agents to begin with, we're going to backtest with algorithms and just prove that there's an edge in your ideal strategy, even if it's a very small edge. You just want to see it with an algorithm, that there's a very small edge at least, and then we're going to significantly enhance that with agents. So then week two is where we start to build and prove the agent. We're going to turn our winning strategy into a real agent. We're going to package it up. We're going to create the sandbox that I showed you. We're going to sanitize the data and we're going to build that skill. And then we're going to basically backtest the agent itself. So we're going from algorithmic to agentic. Week three is where we're going to forward test it. So now you're actually using it or paper trading it with it, essentially, having that agent go through, trade each day, and now you're creating its log. You're going to create something that looks like a dashboard where you can actually see the agents trades. You can track the result of each agent because you want to be able to see, you know, what is the return on each agent, right? What's the equity curve for each agent? You want to have a dashboard where you can see all your agents. And then week four is just going to be how to automate it. If you want to automate the alerts, how to set it up. So, you know, you get the alert to your phone, how it's set it up. So you have the broker connected if you want to go that route and how to start looking for strategies that are uncorrelated, we can build that portfolio of uncorrelated strategies. So again, just real quick, I'll speed through this week one. We find the edge with, you know, get seven cloud code, find the edge. Week two, we build it out with our agent with a sandbox that I talked about. We build out this skill week three. We do the forward testing. We see what's actually working on paper, what the returns are looking like. And then week, week four, we automate it and we get the alert set up so that whenever there's a good trade, you're able to take that trade. So you don't have to be staring at the computer all the time. You know, your agent is constantly looking for the things that you would be looking for or the things that a professional trader will be looking for. Grading those setups, you already have done the back testing, you know, it's working. And now you're just waiting for that alert. And this isn't a black box alert. This is an alert that you can literally read exactly why it's making that decision and you've already back tested it. You're not blind faith, trusting in any of these signals, the signal that you built that you understand and that you can trust in because you've validated it with data with an algorithm with an agent and you actually understand the entire process. So this is about empowering you guys to be able to not take anybody's word for it. There's so many people who say, here's my trading strategies, do it, and you're going to make a million dollars. Like, well, let's actually learn how to, you know, validate these ideas and prove what actually has edge or doesn't. So the first step of this process or what's included here is a 30, the 30 day trading agent accelerator. Again, when I just talked about that whole training, we're going to get the back test harness. This is where you're going to get the skills, the sandbox process. You're going to have the drop in skills. You're going to get all that. And then the forward test co-pilot, I'm going to give you the skill for that. So forward slash, you know, co-pilot skill, you're going to be able to learn how to you're going to get basically all these packages up ready to go. Autopilot deployment kits. So this is where you're going to, you know, get that whole alert system. Again, I'm going to make it very simple. So you can just plug and play integrate with whatever alert system you want to use, whether that's discord or Slack or, you know, telegram or whatever, what's up. I'm going to show you how to connect it up. So you can just get the alerts wherever you want them. And then the prop firm agents, we're going to spend some time specifically on this. We're going to go into detail. I just want to get, you know, kind of some feedback from everybody because different people use different prop firms and different strategies and stuff. But we're going to build out several different types of agents here. We're probably going to focus first on futures day trading. And then all of this is going to be built live with me. So we're going to be jumping on live calls. We're going to be building. I'm going to help you go through it. So if you get stuck on something, I'm going to show you how to do it. I'll be there with you guiding you through this whole process. And then we're also going to add in the uncorrelated stacking roadmap. So you're going to know which strategies actually work together, which strategies actually are uncorrelated. Okay. So these are all the processes that are getting incorporated into this in this 30 days, this four weeks training. Okay. So that's everything that you're getting. Here it is. One more time, the 30 day training, you're getting the backtest harness forward test code pilot system, the autopilot and deployment kit. So you get the alerts, the prop firm agents that we're going to dive into and you're building live with me and the uncorrelated stacking roadmap. So the price to join the accelerator is $2,000. Again, we're going to build your first agent in cloud code, no coding needed. I'm going to give you everything. You're going to get the sanitization skill, the backtest, forward test, the prop firm agents, and you're building with me and the uncorrelated stacking. But right now we're doing 50% off. So it is just 997 to join the accelerator. If you want to join, you can go to alphaagents.ai forward slash go and we can, and you can get started. So
