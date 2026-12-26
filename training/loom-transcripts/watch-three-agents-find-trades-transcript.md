# Watch Three Agents Find Trades — Transcript

**Source:** `loom-videos/watch-three-agents-find-trades.mp4`
**Duration:** 522.3s (8.7 min)
**Language:** en (prob 1.00)

---

[0.0s - 4.8s] But here's a quick example of one that I recently built. This should be in your course

[5.2s - 11.0s] Portal by the way, everybody should have access this where they can see the the sector rotation breakout build you can see my entire

[11.0s - 18.6s] Process where I I didn't even really know how it was gonna end I documented the whole experience of finding the edge

[18.7s - 22.7s] First with an algorithm then we turn it agentic so that'll make more sense when you watch the video

[22.7s - 27.2s] But essentially what this one does is it first it ranks the sectors

[27.5s - 32.1s] so it ranks the 11 market sectors by money flow at that point in time and

[32.6s - 37.1s] Then it has a blind trader agent. It reads the charts

[37.1s - 39.7s] We anomalize the charts. I'll explain what that means later

[40.0s - 44.3s] Basically we remove any kind of hints so that the agent doesn't know what ticker it is

[44.3s - 47.2s] And then we allow the ticker or sorry

[47.2s - 52.9s] We allow the agent to make decision about the conviction on that trade and it's doing this over 90 different stocks

[52.9s - 58.6s] It's scanning looking for fresh breakouts, and then it determines the entry point the buy point

[59.3s - 64.8s] Or rather the the sorry the target and the the stop loss. Okay, so this is a sector rotation

[64.8s - 67.0s] I'm gonna do this live in a second to actually see what this how this works

[67.4s - 71.5s] This is another agent that I built a little while ago. This is one of my favorites

[71.6s - 76.5s] It combines value investing with technical analysis and that's where I found

[77.1s - 82.5s] These agents have so much edge because they're really good at understanding like first principles thinking

[82.5s - 85.9s] But then when you can block when you combine that with technical analysis, that's

[86.5s - 88.5s] Right now. That's like one of my best

[89.2s - 94.0s] Performing strategies is like really leveraging the intelligence of these things so

[94.8s - 101.1s] This is money pop right and he is one of the I guess you could say like get expert investor

[101.1s - 104.7s] Let's call him that he's like he was friends with a these friends with Warren Buffett and things like that and

[105.6s - 107.2s] What I did is I took his process

[107.2s - 109.3s] I took his transcript from one of his videos

[109.5s - 115.8s] And I thought hey, can we turn this into a process that an agent can use so what it does is it scans the latest

[117.7s - 120.1s] Thirteen F filings for a value

[120.8s - 123.4s] basically, it's looking for like top value stocks and

[124.0s - 128.4s] It's looking for things like low PE low BE high free cash flow

[128.9s - 136.3s] and things like that and then it's looking at multiple timeframes it actually takes images of the charts it scans them it runs a

[136.3s - 138.3s] 2x4 test of

[138.5s - 143.7s] Basically, it has like a five signals that it's looking for and then it outputs this

[144.4s - 147.2s] Thesis for you that a 10 year old could read that's what I love about this

[147.2s - 151.2s] It's it makes it so so simple to understand if this is a good investment

[151.2s - 155.7s] But then it also looks at charts like I said and it tries to find if this is a good entry point as well

[155.7s - 158.0s] So it's combining technicals with fundamentals

[158.0s - 162.8s] And then there's and I'm gonna show you these live in a second this one the third

[162.9s - 169.2s] This is the last one is the insider scout that what this one does is I don't know if you guys are aware of open insider

[169.2s - 175.6s] But it's a website that has the SEC SEC form for insider trading trading and you can basically see when

[176.6s - 182.1s] Executives are placing you know are buying their own stock or selling their own stock

[182.5s - 185.6s] Okay, now it does take some discretion to know okay

[185.6s - 191.5s] Who's the person buying the stock is this somebody who is this a meaningful purchase or not and that's where the agents excel?

[191.5s - 195.0s] And then they they take that they combine that with technical analysis

[195.4s - 201.5s] They do research on the people buying they do research on the companies and then we have we're looking for a catalyst plus the technicals

[201.7s - 210.5s] So that's the insider scout so these are just examples of different agents that you can build but ideally you see that this is a process that combines

[211.4s - 215.7s] Not just number crunching right we we have number crunching in there, right?

[215.7s - 220.1s] We have a scanner that's built in we have technicals that are built in but there's also that

[220.7s - 226.6s] Fundamental aspect of it as well. So let me go ahead and show you some examples of this now

[227.2s - 232.0s] So I'll go ahead and basically I'm gonna go forward slash

[232.7s - 234.1s] sector

[234.1s - 235.6s] rotation

[235.6s - 242.6s] Breakouts and we'll see that this is gonna start running the entire process now. I don't have to do any coding here. I don't have to

[243.4s - 246.8s] Know how this thing works. I'm gonna go ahead and do real time

[247.9s - 251.1s] In order to run this now in order to build this obviously it takes some

[251.9s - 253.9s] Tom some technical

[253.9s - 257.0s] You know understanding, but that's what I I'm gonna show you how to do

[257.0s - 261.4s] I'm gonna give you the skill sets to be able to do this and it's not that complicated once you have the frameworks

[262.6s - 266.6s] So it's running right now. It's gonna start pulling the the the scans

[267.4s - 273.4s] And then once it gets a scans it will actually make so here's the here's the scan outputs. We're getting then it's gonna actually take

[274.5s - 279.4s] Images of the charts and it's gonna do the analysis. Okay. Here's another one. I'm gonna run in parallel

[281.7s - 283.7s] value investor

[283.7s - 286.6s] And then I'll also run the insider scout

[288.7s - 289.8s] Okay

[289.8s - 291.4s] So these are gonna run

[291.4s - 296.6s] I have a demo because this takes a few minutes and you can see we can pick do we want to look for positional trades?

[296.6s - 297.4s] We want to look for swing trades

[297.4s - 303.3s] So these are all things that you can program in you can have a literally set of questions that you want to ask you as a user

[303.3s - 309.1s] Every time and then it's as simple as that like there's you can you can program and the questions you answer the questions

[309.1s - 311.1s] And then it goes and it does its thing, right?

[311.5s - 313.5s] So here we're looking for

[315.5s - 322.5s] The the insider trading what I also found is that when you combine agents so like if I combine the insider scout and the Vic

[322.8s - 328.1s] They get even better. So you can also figure out like which ones combine well and we'll talk about that later

[328.2s - 333.8s] So this is running. I'm gonna show you quick a quick demo of what it looks like when you have this

[334.4s - 337.9s] tied to an actual like user interface

[338.9s - 345.3s] And that's that's part of the process is like we always want to tie our agents to something that we can visually see, right?

[346.9s - 348.2s] Okay, so

[348.2s - 354.5s] This is the agent scanning right now and now we're actually gonna be able to see visually what it's finding and what it's actually

[355.0s - 359.1s] Why it's making those decisions, right? And we have all these different agents with the sector rotation running

[360.3s - 361.9s] value message

[361.9s - 365.3s] These are running and we'll let them and then here's this insider scout

[365.6s - 368.4s] So you see this one found five trades. It's about three

[368.5s - 375.0s] So we can look into it and we can again, we want to be able to read why is it making that decision?

[375.0s - 376.0s] This isn't just a black box

[376.0s - 382.2s] We want to be actually understand the decision that it's making we can then visually see the chart and visually see like why it marked

[382.2s - 385.9s] The chart the way it did right and here are a bunch of different breakouts that have been recently

[387.2s - 391.1s] This one you can see actually did it really well. See you had a great breakout here

[392.1s - 395.1s] So that's one example here is the value investor

[396.2s - 403.0s] Again, the main idea is where we can read in why why is this a great investment or why is this a great trade, right?

[403.1s - 408.1s] So each one will give you a thesis it will give you its own way of marking the chart

[408.1s - 412.9s] Whatever that agent specializes in you can have it, you know, show those particular indicators

[412.9s - 415.7s] So you can have the chart show you whatever you want it to show you

[415.7s - 417.7s] This is just an example of these agents, right?

[418.2s - 421.3s] But the point is you can make this as customized as you want

[421.5s - 426.1s] You can have it highlight and explain whatever you want to see the here, right?

[427.0s - 437.9s] So then we can look at the insider as well. Okay, so these are running out now. Let's look at the see if we've got an actual

[438.3s - 440.3s] response here, so here's the sector

[441.1s - 447.1s] Sector rotation breakout, so these are the trades that is saying are great for tomorrow see if the

[448.5s - 450.5s] Value investors going up with anything now

[451.7s - 454.7s] And I'll explain this later, but you can also

[455.5s - 460.6s] Attach this to your broker right now. That's like you got to do that safely and there's a safe way to do it

[460.6s - 466.2s] Obviously, but I'm gonna do forward slash place orders and I'm gonna say let's

[467.2s - 469.0s] Take the two

[469.0s - 470.4s] trades

[470.4s - 474.1s] And I'll say max risk. Let's just say a hundred dollars

[475.3s - 476.4s] Okay

[476.4s - 481.0s] So now it's gonna instantly place these orders on my account with a stop loss and all that

[481.7s - 488.9s] And obviously you can program. This is just another again forward slash command, right that we can program into however we want it to work

[489.2s - 491.2s] We can you know, whatever type of?

[491.8s - 496.9s] You know orders you want to be placed however you want it you can also give it additional parameters or again

[496.9s - 497.9s] That's fully customizable

[497.9s - 504.1s] But the point is you can solidate everything into these little commands like this and you can see how easy this becomes

[504.1s - 510.2s] I can run any agent I want in just one little phrase and I can go ahead and

[510.4s - 514.0s] Set these trades up and they just end up asking me simple questions like this

[514.7s - 518.1s] And it's that simple you could also do this from your phone remote

[518.6s - 522.0s] Control and you can run these agents from your phone as well. And then


---

## Clean Transcript

But here's a quick example of one that I recently built. This should be in your course Portal by the way, everybody should have access this where they can see the the sector rotation breakout build you can see my entire Process where I I didn't even really know how it was gonna end I documented the whole experience of finding the edge First with an algorithm then we turn it agentic so that'll make more sense when you watch the video But essentially what this one does is it first it ranks the sectors so it ranks the 11 market sectors by money flow at that point in time and Then it has a blind trader agent. It reads the charts We anomalize the charts. I'll explain what that means later Basically we remove any kind of hints so that the agent doesn't know what ticker it is And then we allow the ticker or sorry We allow the agent to make decision about the conviction on that trade and it's doing this over 90 different stocks It's scanning looking for fresh breakouts, and then it determines the entry point the buy point Or rather the the sorry the target and the the stop loss. Okay, so this is a sector rotation I'm gonna do this live in a second to actually see what this how this works This is another agent that I built a little while ago. This is one of my favorites It combines value investing with technical analysis and that's where I found These agents have so much edge because they're really good at understanding like first principles thinking But then when you can block when you combine that with technical analysis, that's Right now. That's like one of my best Performing strategies is like really leveraging the intelligence of these things so This is money pop right and he is one of the I guess you could say like get expert investor Let's call him that he's like he was friends with a these friends with Warren Buffett and things like that and What I did is I took his process I took his transcript from one of his videos And I thought hey, can we turn this into a process that an agent can use so what it does is it scans the latest Thirteen F filings for a value basically, it's looking for like top value stocks and It's looking for things like low PE low BE high free cash flow and things like that and then it's looking at multiple timeframes it actually takes images of the charts it scans them it runs a 2x4 test of Basically, it has like a five signals that it's looking for and then it outputs this Thesis for you that a 10 year old could read that's what I love about this It's it makes it so so simple to understand if this is a good investment But then it also looks at charts like I said and it tries to find if this is a good entry point as well So it's combining technicals with fundamentals And then there's and I'm gonna show you these live in a second this one the third This is the last one is the insider scout that what this one does is I don't know if you guys are aware of open insider But it's a website that has the SEC SEC form for insider trading trading and you can basically see when Executives are placing you know are buying their own stock or selling their own stock Okay, now it does take some discretion to know okay Who's the person buying the stock is this somebody who is this a meaningful purchase or not and that's where the agents excel? And then they they take that they combine that with technical analysis They do research on the people buying they do research on the companies and then we have we're looking for a catalyst plus the technicals So that's the insider scout so these are just examples of different agents that you can build but ideally you see that this is a process that combines Not just number crunching right we we have number crunching in there, right? We have a scanner that's built in we have technicals that are built in but there's also that Fundamental aspect of it as well. So let me go ahead and show you some examples of this now So I'll go ahead and basically I'm gonna go forward slash sector rotation Breakouts and we'll see that this is gonna start running the entire process now. I don't have to do any coding here. I don't have to Know how this thing works. I'm gonna go ahead and do real time In order to run this now in order to build this obviously it takes some Tom some technical You know understanding, but that's what I I'm gonna show you how to do I'm gonna give you the skill sets to be able to do this and it's not that complicated once you have the frameworks So it's running right now. It's gonna start pulling the the the scans And then once it gets a scans it will actually make so here's the here's the scan outputs. We're getting then it's gonna actually take Images of the charts and it's gonna do the analysis. Okay. Here's another one. I'm gonna run in parallel value investor And then I'll also run the insider scout Okay So these are gonna run I have a demo because this takes a few minutes and you can see we can pick do we want to look for positional trades? We want to look for swing trades So these are all things that you can program in you can have a literally set of questions that you want to ask you as a user Every time and then it's as simple as that like there's you can you can program and the questions you answer the questions And then it goes and it does its thing, right? So here we're looking for The the insider trading what I also found is that when you combine agents so like if I combine the insider scout and the Vic They get even better. So you can also figure out like which ones combine well and we'll talk about that later So this is running. I'm gonna show you quick a quick demo of what it looks like when you have this tied to an actual like user interface And that's that's part of the process is like we always want to tie our agents to something that we can visually see, right? Okay, so This is the agent scanning right now and now we're actually gonna be able to see visually what it's finding and what it's actually Why it's making those decisions, right? And we have all these different agents with the sector rotation running value message These are running and we'll let them and then here's this insider scout So you see this one found five trades. It's about three So we can look into it and we can again, we want to be able to read why is it making that decision? This isn't just a black box We want to be actually understand the decision that it's making we can then visually see the chart and visually see like why it marked The chart the way it did right and here are a bunch of different breakouts that have been recently This one you can see actually did it really well. See you had a great breakout here So that's one example here is the value investor Again, the main idea is where we can read in why why is this a great investment or why is this a great trade, right? So each one will give you a thesis it will give you its own way of marking the chart Whatever that agent specializes in you can have it, you know, show those particular indicators So you can have the chart show you whatever you want it to show you This is just an example of these agents, right? But the point is you can make this as customized as you want You can have it highlight and explain whatever you want to see the here, right? So then we can look at the insider as well. Okay, so these are running out now. Let's look at the see if we've got an actual response here, so here's the sector Sector rotation breakout, so these are the trades that is saying are great for tomorrow see if the Value investors going up with anything now And I'll explain this later, but you can also Attach this to your broker right now. That's like you got to do that safely and there's a safe way to do it Obviously, but I'm gonna do forward slash place orders and I'm gonna say let's Take the two trades And I'll say max risk. Let's just say a hundred dollars Okay So now it's gonna instantly place these orders on my account with a stop loss and all that And obviously you can program. This is just another again forward slash command, right that we can program into however we want it to work We can you know, whatever type of? You know orders you want to be placed however you want it you can also give it additional parameters or again That's fully customizable But the point is you can solidate everything into these little commands like this and you can see how easy this becomes I can run any agent I want in just one little phrase and I can go ahead and Set these trades up and they just end up asking me simple questions like this And it's that simple you could also do this from your phone remote Control and you can run these agents from your phone as well. And then
