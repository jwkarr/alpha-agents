# Institutional Trading Secrets — Transcript

**Source:** `webinars/institutional-trading-secrets.mp4`
**Duration:** 3768.7s (62.8 min)
**Language:** en (prob 1.00)

---

[4.2s - 5.2s] All right.

[5.2s - 6.2s] So how do we find an edge?

[6.2s - 9.1s] How do we the professionals find edge in the first place?

[9.1s - 14.4s] And I'm going to dive into kind of the process for what we can do to do our research and how

[14.4s - 20.0s] we can use AI agents to do that research for us, and then how we can extract insights from

[20.0s - 24.6s] those, let's say, research papers in this case and turn them into trading strategies.

[24.6s - 25.6s] All right.

[25.6s - 31.0s] So I don't know if you have tried to source a strategy before, a lot of things that I used

[31.0s - 34.7s] to do, and they worked, don't get me wrong, as you can kind of go on YouTube, and you can

[34.7s - 37.7s] find different people who have different strategies.

[37.7s - 39.5s] This guy is actually amazing.

[39.5s - 45.4s] I'll talk about him later, but you know, I'll go and watch different YouTube channels.

[45.4s - 50.1s] And from there, what we can do, I'll just give a quick example, that we can actually grab

[50.1s - 58.4s] the YouTube video, okay, and let me just dive in here.

[58.4s - 60.7s] And we can do something called study strategy.

[60.7s - 66.5s] So this is a skill that I've developed, which inside of Cloud Code familiar with skills, basically

[66.5s - 72.4s] it's a package of Python files, package of markdown files.

[72.4s - 78.5s] But the point is there's a process or an SOP, or we could just call it a recipe.

[78.5s - 83.0s] So there's a recipe for how we can extract information from this YouTube video, and all

[83.0s - 88.4s] I got to do is do forward slash study strategy, and it will go ahead and do that.

[88.4s - 89.4s] It will do the recipe.

[89.4s - 92.2s] So right now it's going to download the actual video.

[92.2s - 96.2s] It's going to get the transcript from the video, and then it's going to do some more research.

[96.2s - 98.4s] It's going to take screenshots from the video.

[98.4s - 100.9s] There's a whole big process that it's going to do.

[100.9s - 104.4s] And then from there, it can turn that into a strategy.

[104.4s - 109.8s] Okay, so it's going to analyze the criteria of the strategy and things like that.

[109.8s - 111.2s] Now this is a great way to get started.

[111.2s - 115.5s] You know, like I said, we can use YouTube videos.

[115.5s - 121.6s] But when you think about what, where do the professionals get their strategies from?

[121.6s - 127.8s] And they don't get them from YouTube, where they get their strategies is they actually

[127.8s - 132.0s] most of them look through research papers, okay?

[132.0s - 138.4s] And most of them look specifically in the social science research network, where you can find

[138.4s - 145.2s] all these different trading papers that go through research and how they found different

[145.2s - 146.7s] edge in the market.

[146.7s - 149.8s] So when you think about it, this just makes so much sense.

[149.8s - 153.7s] Why would we not go to the first principles analysis?

[153.7s - 158.1s] People who are literally doing research, doing a PhD on this, rather than watching some YouTube

[158.1s - 162.4s] video, that's usually some kind of secondhand knowledge.

[162.4s - 163.4s] It's not necessary.

[163.4s - 167.7s] It's more like analogous thinking, but this is, we're actually getting to the source of

[167.7s - 168.9s] the information.

[168.9s - 173.4s] So what we can do is we can go and we can study these papers, and of course I'll show you

[173.4s - 178.6s] we can actually have an AI agent study the papers, and we can extract the main ideas

[178.6s - 179.6s] from these papers.

[179.6s - 185.0s] Now, what we want to do is not just copy one-for-one the trading strategy.

[185.0s - 189.1s] So in this one, for example, is talking about inter-day momentum, opening range breakouts,

[189.1s - 195.7s] and they concluded that opening range breakouts work specifically with these criteria, okay?

[195.7s - 200.6s] The high of the 930 to 10 o'clock range.

[200.6s - 206.0s] And with a stop at a 1 to 2 hour profit, flat by 1530, okay?

[206.0s - 212.0s] And then a long only beats long and short, okay?

[212.0s - 218.5s] Now what we can do from this is we can of course turn this exact strategy into an AI agent,

[218.5s - 220.3s] and I'll show that in a second.

[220.3s - 227.3s] But what's more powerful than that is actually trying to understand the fundamental reason for

[227.3s - 231.7s] the opportunity in the first place.

[231.7s - 236.2s] What is the principle behind this actually working?

[236.2s - 241.6s] And it turns out there's an actual reason why, and it's essentially the imbalance of the market

[241.6s - 247.4s] that happens overnight, where you can consider it like a bunch of traffic is built up, people

[247.4s - 251.6s] can't trade overnight, so a lot of the orders get pushed right in the morning.

[251.6s - 254.4s] So there's a principle behind it, okay?

[254.4s - 260.5s] So they've also found this another paper, VWAP trend trading, where this was actually

[260.5s - 261.5s] quite simple.

[261.5s - 263.8s] It's pretty amazing how simple this is.

[263.8s - 271.1s] But one minute close above VWAP, you go along, one minute close below, you go short

[271.1s - 273.5s] from the session open anchored VWAP.

[273.5s - 278.0s] And the crazy thing is that this is the return of that strategy.

[278.0s - 283.7s] It was like 641%, and this is the asset QQQ, fine hold.

[283.7s - 284.7s] So pretty insane.

[284.7s - 289.5s] And the reason why was because there were a lot of institutions that were using this algorithm.

[289.5s - 292.7s] So you could just piggyback off of what they were doing already.

[292.7s - 297.0s] So there's, we can look for the underlying principles, okay?

[297.0s - 301.5s] Here's just one last one I'll do real quick, post earnings announcement drift.

[301.5s - 305.1s] This is interesting, and this has been around for a very long time.

[305.1s - 311.2s] After earnings come out, if there's a positive surprise, then the stock will obviously have

[311.2s - 313.6s] that like gap day on the earnings.

[313.6s - 318.0s] But then it will drift slowly up over the next 10 to 60 days.

[318.0s - 319.1s] Why does that happen?

[319.1s - 320.1s] And it keeps happening.

[320.1s - 322.6s] It's been again, it's happened for 60 years.

[322.6s - 325.2s] You'd think why doesn't this get arbitrage away?

[325.2s - 332.3s] Well, the reason behind it is because there's a structural reason, there's a constraint,

[332.3s - 333.6s] and that's what we want to take advantage of.

[333.6s - 341.3s] This isn't simply a informational advantage, is a structural inefficiency in the market.

[341.3s - 346.8s] So for example, the reason why is because, well, if you have lots of capital coming into

[346.8s - 352.7s] a stock or an equity in this, whatever it is, and it's a lot of institutions want to get

[352.7s - 357.4s] into this trade, they simply cannot buy their entire position at one moment.

[357.4s - 359.8s] They have to spread out that trade.

[359.8s - 364.2s] There's a structural inefficiency in the market, which you can capitalize on as a trader.

[364.2s - 371.8s] Maybe what we can do is say, okay, now I have a bias about this potential, this asset.

[371.8s - 372.9s] I know it's going to drift.

[372.9s - 374.2s] So how can I trade that now?

[374.2s - 378.2s] Maybe I can do VCP setups on it and trade breakouts or whatever it may be, right?

[378.2s - 384.0s] So we look for not just the trading strategy, but we look for the why behind the trading

[384.0s - 385.0s] strategy.

[385.3s - 393.9s] And once we understand the why, we can then diverge into many different ideas, okay?

[393.9s - 400.9s] So again, this is almost like we take the entire strategy or the paper and we converge

[400.9s - 407.5s] into a why, and then from the why we can diverge into many different possible strategies, okay?

[407.5s - 408.8s] So we have convergent and divergent thinking.

[408.8s - 412.3s] Now, we can go and read all these papers, but obviously this can take a really long time.

[412.3s - 416.2s] So let's figure out how we can use AI agents to do this for us.

[416.2s - 417.2s] All right.

[417.2s - 420.0s] So I'm going to go ahead and do a quick example.

[420.0s - 422.7s] Here was it's studying, still studying that previous video.

[422.7s - 426.5s] I'm going to stop that and I'm just going to open up a new cloud code here, open cloud

[426.5s - 427.5s] code.

[427.5s - 428.5s] We'll see a fresh one.

[428.5s - 433.1s] And what I'm going to do now is I've already pulled a bunch of research papers, but you

[433.1s - 441.5s] can literally ask Claude to search SSRN and you can get a bunch of papers.

[441.5s - 450.0s] I'll just pull up a few here, okay, here's several different papers.

[450.0s - 454.3s] So you're going to get these PDFs, basically, when you ask Claude to do this research, and

[454.3s - 457.2s] you can have it search in many different places, I'll just pull up the actual source file real

[457.2s - 459.1s] quick.

[459.1s - 467.8s] And when you have a PDF, it's a little tricky because, you know, we can't, it's not exactly

[467.8s - 470.8s] like just, Claude can't read this 100% right away.

[470.8s - 476.1s] So what we have to do is we do study strategy, same idea, and then I'm going to go ahead and

[476.1s - 477.7s] copy the path.

[477.7s - 482.1s] And I will just let Claude know exactly what I want it to study.

[482.1s - 484.1s] So it's just literally the name of the file.

[484.1s - 486.8s] And now it's going to go ahead and study this document.

[486.8s - 494.5s] And what it's going to do is it's actually going to create a little folder, it's a little

[494.5s - 500.8s] packet of information, and inside that packet of information, it's going to study that strategy

[500.8s - 507.2s] and it's going to create images, it's going to take screenshots of every single page, it's

[507.2s - 513.0s] going to try to extract the text from that PDF, and then it's going to come up with a folder

[513.0s - 518.7s] of the strategy itself, and it's going to have many different files that explain in a lot

[518.7s - 522.0s] of detail exactly how the strategy works, okay.

[522.0s - 528.8s] So we go from a research paper to a broken down file that we can then use for creating

[528.8s - 532.7s] agents to trade, right, so let me just close this.

[532.7s - 537.0s] So I've already done this, I'll stop this, and we can just look at a couple of examples.

[537.0s - 541.6s] Here is the strategy, the paper that we were looking at, here are all the pages, just like

[541.6s - 545.5s] I just said, it will actually take an image of every single page.

[545.5s - 549.4s] So then we extract all of that, again, the skill just does all this for us, and that's

[549.4s - 552.3s] the beauty of building skills and cloud code.

[552.3s - 555.6s] If you're not familiar with how that works, I'll show you in a bit.

[555.6s - 563.9s] And then we get this strategy folder, and you can see we have all of these, this nice

[563.9s - 567.9s] documentation of exactly how the strategy works.

[567.9s - 570.8s] Now of course, I'm not going to go ahead and read all these pages, we don't have to do that,

[570.8s - 578.1s] but the point is the entire criteria, the entire strategy is broken down for now cloud to understand.

[578.1s - 582.0s] So so far, we've used one skill, right, we use study strategy.

[582.0s - 590.1s] Now I'm going to show you another skill we can use, just hold this up, okay.

[590.1s - 595.7s] So we used the study strategy skill, and we got, so forward slash study strategy, and we

[595.7s - 599.8s] got this packet, this folder, right?

[599.8s - 601.5s] Now I'm going to do this pretty much the same process.

[601.5s - 607.7s] Now I'm going to do something called forward slash, and it's called create, I'll just show

[607.7s - 613.9s] you here, and do forward slash create discretionary agent.

[613.9s - 615.9s] So what is a discretionary agent?

[615.9s - 622.4s] Well discretionary agent is an agent trader who's going to follow a strategy.

[622.4s - 628.9s] Now it's agentic, meaning it's going to spawn as an agent, and then it will follow that criteria,

[628.9s - 635.7s] it might go and do research, it might study the news, it might look up some charts, it

[635.7s - 642.9s] might go and pull some data from different data providers, and then it might actually

[642.9s - 645.5s] take a screenshot or, you know, render charts and look at it.

[645.5s - 652.4s] So it's going to do whatever is required in the strategy, it's going to follow the criteria,

[652.4s - 658.0s] the same way a human would, it's going to go to websites, look up things, study different,

[658.0s - 662.2s] whatever you wanted to do as far as you can imagine, it can basically do, it can compare

[662.2s - 667.1s] different assets, it can, you know, scrape data from different websites, whatever you want

[667.1s - 668.1s] to do.

[668.1s - 670.8s] So it's fully agentic, fully able to follow a process.

[670.8s - 676.0s] So this is not an algorithm, this is not an algorithm, this is an agent that's acting

[676.0s - 679.4s] like a human trader, okay, and how do we make that?

[679.4s - 684.5s] Well, we have a skill that does all that for us, now there's a lot of intelligence packed

[684.5s - 689.5s] into this one skill, but the beauty is once you create something like this, which I'll show

[689.5s - 692.3s] you how to do, then all you have to do is just run this.

[692.3s - 698.7s] So now I'm going to go ahead and just point it at the folder that has the strategy documents.

[698.7s - 703.7s] So actually I'll just pick the strategy folder, and then I'll just paste it, the same exact

[703.7s - 709.7s] thing that you just saw me do, I just, I'm just pointing the agent at the folder, okay.

[709.7s - 715.0s] Now this is going to go and do a very long process, it's going to build out all the criteria

[715.0s - 720.1s] for this strategy, it's going to test the strategy, it's going to have multiple agents

[720.1s - 725.5s] go and verify that's able to pull all the information properly, then it's going to build it into its

[725.5s - 729.9s] own skill, and it goes through this very long chain, but the beauty is that you don't

[729.9s - 734.5s] have to build that chain, Claude will build that for you, right?

[734.5s - 740.1s] So that's what this is all about, learning how to use these skills to package up information

[740.1s - 743.5s] so that we can then turn them into agents.

[743.5s - 750.3s] So here's just a quick example, I'll show you, here's one of the agents that is running

[750.3s - 754.9s] that I just ran earlier, I'll run it later just in more detail, but just a quick little screen,

[754.9s - 760.0s] this one's called the value investor, and I just do the same exact thing, VIC, I run

[760.0s - 765.0s] it like I just showed you forward slash, and it will do the entire process and it will give

[765.0s - 768.3s] us trades just like this.

[768.3s - 771.5s] And I'll show you later how it's connected, I can connect to my broker and just instantly

[771.5s - 776.5s] take these trades, I'll show you, but we'll get to that, but I want to show you the actual

[776.5s - 780.8s] trade log, so here are some trades from this value investor, so these are just some of the

[780.8s - 787.0s] positions that it had, these are 12 positions right now, 66% win rate, this is the cumulative

[787.0s - 789.8s] percent, if you just add all these up.

[789.8s - 796.0s] So a really nice, you can see the losses are very tiny compared to the wins, so a great

[796.0s - 800.6s] trading strategy that I've been using very consistently, very happy with it, and the beautiful

[800.6s - 805.1s] thing about this entire strategy is that I don't have to do anything, I literally will

[805.1s - 812.1s] just go, in the morning, I can run this, forward slash VIC, and that will just run the

[812.1s - 813.1s] entire process.

[813.1s - 820.2s] I have other agents that I'll talk about, insider, scout, there's several discretionary agents,

[820.2s - 823.8s] that's what I like to do all the time, I'll build new discretionary agents, here's the

[823.8s - 828.7s] overnight agent, there's all kinds of agents, here's the earnings agent, here's the triple

[828.7s - 832.0s] pullback agent, and how do I get these?

[832.0s - 838.6s] Well, these are all based on research documents, and I like to use YouTube videos as well, but

[838.6s - 842.9s] just like the process you just saw, I'll pull lots of research, turn them into agents, okay?

[842.9s - 847.3s] Now those agents will start running for me, then I can track their trades, then those agents

[847.3s - 851.6s] can see what's working, what's not working, and it will create a feedback loop, just like

[851.6s - 856.8s] a regular trader does, these agents work the same way, so they'll use a feedback loop, and

[856.8s - 861.6s] they will improve their trading, and they journal every day, and then once you see an agent

[861.6s - 865.5s] that you really like, it's performing really well, then you can start putting more size,

[865.5s - 866.5s] and you can start trading that agent.

[866.5s - 870.6s] Of course, we're basically paper trading, watching these agents perform, then we can start

[870.6s - 872.8s] stacking them together as they do better and better.

[872.8s - 878.5s] So that's the whole idea, let me just see if I have any, my charts are open right here real

[878.5s - 886.2s] quick, I don't think I have them, okay, anyways, let's dive in, let's see, I just kind of want

[886.2s - 891.9s] to show some of these, but I'll get into kind of just some more details now, if you guys

[891.9s - 896.1s] have any questions, let me know I'm trying to answer at the end, but today we're going

[896.1s - 903.0s] to be talking about how to build a team of AI trading agents in cloud code without having

[903.0s - 907.6s] to know how to code, as you saw there, I didn't have to dive into all like a bunch of code

[907.6s - 913.8s] or anything, I simply had to be able to, you know, write in plain English in cloud.

[913.8s - 916.9s] So and I'll show you, we're actually run some agents, we'll run some more agents, and we'll

[916.9s - 920.2s] pick some trades for tomorrow, and I'll show you actually placing those trades.

[920.2s - 924.6s] So if you stay to the end of this, I'll send you that study strategy skill so that you can

[924.6s - 928.7s] point it at whatever kind of file or research that you have.

[928.7s - 932.3s] Just make sure you let me know that you're still here in the chat, and I'll send it to

[932.3s - 933.3s] you later.

[933.3s - 939.0s] All right, so there's a brand new way to trade, AI trading agents built in cloud code.

[939.0s - 947.0s] Now this is brand new, this did not exist 18 months ago, okay, nobody is really using this.

[947.0s - 951.7s] People are starting to catch on, but this is very early, and in five to 10 years, or not

[951.7s - 956.6s] even three to five years, this is going to be the way everybody trades, but you are early

[956.6s - 958.2s] if you're learning this now.

[958.2s - 962.6s] So here's my big promise to you, you can build a team of AI trading agents in cloud code that

[962.6s - 966.0s] trade for you without you having to know how to code.

[966.0s - 969.7s] All right, it's a very simple process, as long as you're willing to learn, this is something

[969.7s - 972.0s] that anybody can do.

[972.0s - 975.5s] And when you do this, it's like you hire, it's like you're hiring the best professional traders

[975.5s - 980.5s] there are the very top elite traders, but they're working for you 24 seven, they never

[980.5s - 981.5s] get emotional.

[981.5s - 983.9s] They're always watching the data and you don't have to pay them.

[983.9s - 985.2s] You don't have to manage them.

[985.2s - 986.7s] You don't have to do the work.

[986.7s - 990.7s] You can just clone as many as you want, just like I just showed, we're cloning those strategies.

[990.7s - 997.1s] You can also take professional traders, like for example, here's Martin Luke, 969% return

[997.1s - 1003.0s] last year, and he does many, many interviews talking about exactly what he does, his strategy.

[1003.0s - 1009.5s] He's very generous with his information and you can go and pull this, those YouTube videos

[1009.5s - 1013.4s] the same way I just showed you, give them to the study strategy skill.

[1013.4s - 1017.3s] It will create an entire document packet of how his trading strategy works.

[1017.3s - 1022.6s] We pass it to the discretionary agent and that turns it into a trading agent that we can run

[1022.6s - 1024.1s] all the time every single day.

[1024.1s - 1027.4s] We just got to click a few buttons and it's running for us automatically, but we can do

[1027.4s - 1029.6s] this with any kind of trading agent.

[1029.6s - 1033.1s] And of course, we can then, those agents will track their trades.

[1033.1s - 1036.1s] So we can just see their performance, we can see their trade log.

[1036.1s - 1038.9s] So we don't have to guess that if this is going to work or not, we'll have proof right

[1038.9s - 1041.2s] in front of us.

[1041.2s - 1046.6s] So before all of this, there were just algorithms, right?

[1046.6s - 1048.4s] Now we have intelligence.

[1048.4s - 1054.3s] So the old automation could only follow rules, it was a number crunching calculator, right?

[1054.3s - 1059.4s] But now we have agents that can recharge, read the news, they can weigh setups, they can

[1059.4s - 1062.6s] reason out loud in plain English, right?

[1062.6s - 1064.4s] This isn't some AI black box.

[1064.4s - 1068.7s] This is a large language model that you can see exactly why it's taking the trade and you

[1068.7s - 1069.7s] have transparency.

[1069.7s - 1070.7s] Okay.

[1070.7s - 1071.7s] So just a bit on me.

[1071.7s - 1072.7s] My name is Mike.

[1072.7s - 1076.4s] I am a robotics engineer by trade.

[1076.4s - 1079.0s] Now I run my own business.

[1079.0s - 1083.8s] And I wrote my thesis when I was at university on a modeling financial market, choosing mass

[1083.8s - 1084.8s] spring systems.

[1085.2s - 1090.6s] So I've been interested in trading and quantitative analysis for a very long time.

[1090.6s - 1095.3s] I was joke like over the last 10 years on pretty much every vacation that I've been on.

[1095.3s - 1099.7s] There's a moment where I'm like in the hotel room coding up some new strategy when I should

[1099.7s - 1100.7s] be having fun.

[1100.7s - 1101.7s] It's just like, I love this stuff.

[1101.7s - 1105.3s] I can't get away from it for better or for worse.

[1105.3s - 1107.2s] It's just something that's a passion of mine.

[1107.2s - 1109.5s] So I've been doing this for a very long time.

[1109.5s - 1114.1s] And that's why when, you know, AI agents came out.

[1114.2s - 1120.5s] I was so excited about the opportunities because with trading algorithms, they, they work and

[1120.5s - 1121.7s] hedge funds use them.

[1121.7s - 1122.7s] But that's also the problem.

[1122.7s - 1124.7s] Like they're very difficult to find edge.

[1124.7s - 1131.8s] You can imagine if you have hundreds of millions, billions of dollars of compute trying to solve

[1131.8s - 1134.9s] the same problem you're trying to solve, well, it's going to be very difficult to find

[1134.9s - 1135.9s] an edge.

[1135.9s - 1136.9s] Right.

[1136.9s - 1142.3s] Now again, they exist and especially on longer time horizons, there's even, you know, better

[1142.3s - 1149.7s] edges with algorithms, but ultimately it's a expensive and difficult and slow game to play.

[1149.7s - 1153.3s] And it's been arbitrage or wait, a lot of that edge has been arbitrage or wait, because

[1153.3s - 1157.2s] if you can just have a computer, solve it for you, then it's just a game of who has the

[1157.2s - 1158.2s] most compute.

[1158.2s - 1159.8s] Now, here's an example of an algorithm.

[1159.8s - 1164.8s] If you don't know exactly what that means, it's essentially just a set of if then conditions.

[1164.8s - 1168.2s] If the price closes above the moving average, buy it.

[1168.2s - 1174.5s] So here's an example, price closes above, boom, we entered the trade and then price closes

[1174.5s - 1175.5s] below it.

[1175.5s - 1176.5s] We exit this case.

[1176.5s - 1177.7s] It worked great.

[1177.7s - 1180.2s] Now it works until it doesn't, right?

[1180.2s - 1182.7s] It only knows this is all the information it has.

[1182.7s - 1185.9s] So if it's a choppy scenario, you're going to get chopped out.

[1185.9s - 1191.4s] And then obviously this is why algorithms work sometimes, sometimes they don't because

[1191.4s - 1194.8s] it only has a very small piece of context.

[1194.8s - 1195.8s] Okay.

[1195.8s - 1200.7s] Now, the next step after algorithms were large language models, now we had something that we

[1200.7s - 1204.5s] could actually do a little bit more with and just a calculator.

[1204.5s - 1209.7s] Large language models were, you know, almost like a word calculator, if you will, instead

[1209.7s - 1211.3s] of a number calculator.

[1211.3s - 1213.0s] And maybe you all did this.

[1213.0s - 1217.9s] I know I did when chat GPT first came out and it started allowing you to put images in.

[1217.9s - 1222.8s] I would put the image of a bunch of charts and say, like, should I take this trade, right?

[1222.8s - 1225.4s] And you if you've done that before, you probably learned that's not really the best way

[1225.4s - 1227.2s] to do this.

[1227.2s - 1233.4s] And I was trying so hard, I'm like, there's got to be a way to, you know, use chat GPT and

[1233.4s - 1237.8s] you know, give it information and figure out, get some edge doing that.

[1237.8s - 1238.8s] And I tried everything.

[1238.8s - 1243.7s] I remember when the API came out, I spent like hundreds of dollars sending all these images

[1243.7s - 1248.6s] into a chat GPT and trying to back test it like that, and it was just really expensive

[1248.6s - 1249.6s] and slow.

[1249.6s - 1252.9s] So I was like, man, what is, what is a better way to do this?

[1252.9s - 1257.7s] There's got to be like, what if I used an algorithm and chat GPT, right?

[1257.7s - 1259.8s] Well, if I use an algorithm and the large language model.

[1259.8s - 1265.8s] So basically I was trying these different things and I was realizing that I was doing

[1265.8s - 1266.8s] it all wrong.

[1266.8s - 1271.9s] I kept feeding chat GPT or the large language models, Claude, right?

[1271.9s - 1275.8s] I kept feeding it just these numbers, like price volume indicators.

[1275.8s - 1276.8s] I was giving it charts.

[1276.8s - 1281.2s] I was giving it images of charts, but that's at the end of the day, it's really just a picture

[1281.2s - 1283.1s] presentation of the numbers anyway.

[1283.1s - 1291.3s] So I wasn't really, you know, taking advantage of the real power of the inference of LLMs of

[1291.3s - 1292.3s] the large language models.

[1292.3s - 1294.9s] I was really just asking it to do arithmetic.

[1294.9s - 1300.3s] I was asking an analyst, a reader, the best reader in the world to do arithmetic.

[1300.3s - 1301.7s] It didn't make sense.

[1301.7s - 1304.6s] So this is what I was doing wrong.

[1304.6s - 1308.5s] This is what I see most people do wrong is they think about it like a calculator.

[1308.5s - 1309.7s] It's not a calculator, right?

[1309.8s - 1311.7s] We've had calculators for so long.

[1311.7s - 1314.9s] If you're going to use a large language model like a calculator, you're going to get the

[1314.9s - 1317.7s] same results as if you were just trying to create algorithms, right?

[1317.7s - 1324.5s] So it's the other thing that like an analyst, an analyst that's able to make good discretionary

[1324.5s - 1331.1s] trades that are able to weigh different things, not just the numbers, but weigh the qualitative

[1331.1s - 1334.3s] situation, have situational awareness about the trade, right?

[1334.3s - 1335.5s] So that's what this is all about.

[1335.5s - 1337.2s] It can, an algorithm, right?

[1337.2s - 1339.7s] It can't do these things, can't read the news.

[1339.7s - 1341.5s] It can't read the filings.

[1341.5s - 1344.2s] It can't weigh the macroclimate.

[1344.2s - 1346.7s] It can't know why a stock is moving.

[1346.7s - 1347.7s] It knows that it is moving.

[1347.7s - 1351.7s] It just doesn't, it doesn't know why it's moving and it can't change its mind when the

[1351.7s - 1352.7s] reasons break, right?

[1352.7s - 1355.9s] Can't say, Hey, I have a thesis and now it's invalidated.

[1355.9s - 1360.8s] It's a, it's a very simple process, but with an agent, we can do all these things.

[1360.8s - 1362.8s] So this is essentially what happened.

[1362.8s - 1368.9s] We had this world of technical analysts, all making writing code and things like that.

[1368.9s - 1371.5s] Then we have this world of the fundamental analysts.

[1371.5s - 1374.9s] They're doing the reading, looking into the fundamentals.

[1374.9s - 1379.7s] And these two worlds never really collided, at least as a retail trader, it was really

[1379.7s - 1383.9s] difficult to do both of these things and get, and get really good at both of these things.

[1383.9s - 1390.3s] But once AI agents came on the scene, we had finally a way to automate, not just the technical

[1390.3s - 1391.9s] analysis, but the fundamental analysis.

[1391.9s - 1397.6s] And we finally had this pairing that we simply could never build with, you know, automations

[1397.6s - 1398.6s] before.

[1398.6s - 1404.1s] So this has opened up brand new opportunities for the retail trader, for people like you

[1404.1s - 1407.0s] and me.

[1407.0s - 1413.9s] So my first breakthrough with AI agents was when I realized, okay, I got to somehow combine

[1413.9s - 1416.6s] the algorithm with the agent.

[1416.6s - 1418.8s] So I call this the supervisor.

[1418.8s - 1422.2s] And basically, it's where we have the same process, we have an algorithm.

[1422.2s - 1427.0s] Once we cross that, in this case, moving average, we don't just buy it.

[1427.0s - 1437.1s] Okay, what we do is we tell a supervisor agent to now inspect this chart, to inspect the data,

[1437.1s - 1445.3s] to inspect even the broader macro environment, to have all kinds of additional, right, analysis

[1445.3s - 1449.1s] that gets paired on top of purely the algorithmic triggers.

[1449.1s - 1453.1s] And now we have kind of the two worlds coming together, and it can say, hey, you know what

[1453.1s - 1458.5s] this great, this trade has a great, great of B plus, take it if you want, but maybe use

[1458.5s - 1459.5s] half size.

[1459.5s - 1460.5s] Okay.

[1460.5s - 1465.1s] Now, then when we have a trade like this, where, you know, our algorithm would say, all right,

[1465.1s - 1467.6s] let's go ahead and enter the trade.

[1467.6s - 1471.5s] Now this scenario does the analysis again, but maybe it sees, you know what, there's some

[1471.5s - 1472.6s] red flags here.

[1472.6s - 1474.1s] This is a C set up.

[1474.1s - 1475.5s] I would skip this one.

[1475.5s - 1479.5s] And then that's how we can avoid some of those mistakes that the algorithm would have made

[1479.5s - 1480.5s] alone.

[1480.5s - 1481.5s] Okay.

[1481.5s - 1484.2s] So this is where we start pairing the two worlds together.

[1484.2s - 1485.2s] That was step number one.

[1485.2s - 1491.1s] Now, step number two, the next breakthrough was when cloud code came out, and we didn't

[1491.1s - 1495.8s] just have an LLM anymore that we could just kind of send like a little packet of information

[1495.8s - 1497.3s] and get like a response back.

[1497.3s - 1503.4s] Now we have these agents that can do lots of work for many minutes or hours even, right?

[1503.4s - 1506.5s] And now it's not just one little snapshot point in time.

[1506.5s - 1509.5s] It's actually this agent that's making decisions.

[1509.5s - 1514.5s] It's able to get the chart data, go ahead and do research, go look at the economic data,

[1514.5s - 1517.7s] read the news and place orders and manage the trade.

[1517.7s - 1522.1s] We have this full system now that just did not exist.

[1522.1s - 1526.1s] And that we're like on the edge, if you're learning how to do this.

[1526.1s - 1530.9s] And then of course, we can kind of take it to fully managed trades where you have that

[1530.9s - 1537.5s] AI agent, not just making the decision, but then it's also spawning after alerts and

[1537.5s - 1542.4s] deciding, hey, should I change my stop-loss, should I trail my stop-loss, should I change

[1542.4s - 1545.2s] my take-profit is actually able to manage the trade as well.

[1545.2s - 1553.8s] So we go from entry, we're basically scanning the market, determining our entry and then managing

[1553.8s - 1559.6s] the trade, the full system we can now do with agents.

[1559.6s - 1564.2s] And here's just some examples of random ones that I'll show you some more later.

[1564.2s - 1570.1s] But as I've talked about earlier, the insider scout, it scrapes today's SEC filings, it checks

[1570.1s - 1571.6s] every open market buy.

[1571.6s - 1577.0s] It studies the CEOs on the board, it weighs whether the size of that, of those insider

[1577.0s - 1578.0s] buys, right?

[1578.0s - 1582.1s] Because this is for like when executives purchase their own stocks, it weighs, is that

[1582.1s - 1586.9s] a meaningful purchase and it hunts for this week's catalyst inside that stock.

[1586.9s - 1589.7s] So it's trying to look up all these confluences.

[1589.7s - 1593.2s] And then on top of that, it reads the chart, looks for confirmation and then grades those

[1593.2s - 1594.2s] setups.

[1594.2s - 1599.7s] It'll be the value investor that does a process where it's looking at what are some of the top

[1599.7s - 1604.9s] investors buying right now, and then it digs through the balance sheets of those companies.

[1604.9s - 1610.4s] And it looks for companies that are structurally cheap that really have no reason to be priced

[1610.4s - 1612.7s] where they are looking for basically value trades.

[1612.7s - 1616.8s] And then it looks at the technicals and looks for entries that we can take today.

[1616.8s - 1620.7s] Okay, these work tremendously so far.

[1620.7s - 1621.7s] I'm very happy with them.

[1621.7s - 1625.9s] And again, this is because we're combining these two worlds of technical analysis with

[1625.9s - 1627.1s] fundamentals.

[1627.1s - 1631.4s] And then we have different agents like I talked about where we can have an agent that is using

[1631.4s - 1636.7s] the same process of a professional trader, the Martin Luke pullback system, and we have

[1636.7s - 1639.2s] all his criteria that we can have an agent to.

[1639.2s - 1640.2s] Okay.

[1640.3s - 1644.7s] When you're first getting started with this, I know it can be a little overwhelming.

[1644.7s - 1646.6s] It can feel complicated.

[1646.6s - 1651.9s] And it's like, imagine I just took a bunch of Lego pieces and threw them on the table.

[1651.9s - 1654.1s] And I was like, okay, I want you to build this house.

[1654.1s - 1656.6s] You'd be like, what the heck am I supposed to do with this?

[1656.6s - 1661.4s] But if I gave you a manual and said, here's step one, here's step two.

[1661.4s - 1665.2s] And here's how you build the, you know, the sub components and eventually you can see how

[1665.2s - 1666.2s] you get to this.

[1666.2s - 1668.7s] You're like, okay, that's actually not that hard, you know, like I'm sure we've all built

[1668.7s - 1670.9s] Lego Legos before, right?

[1670.9s - 1674.6s] Once you have a manual and you have the steps, it's actually pretty easy.

[1674.6s - 1679.6s] And once you have that final product, that final piece of beautiful architecture, I like

[1679.6s - 1681.3s] to say, it's quite satisfying.

[1681.3s - 1683.5s] And that's what I love building.

[1683.5s - 1688.0s] I like, I love the process of building these agents because we go from, Hey, what's this

[1688.0s - 1689.0s] idea?

[1689.0s - 1690.0s] What's this strategy?

[1690.0s - 1691.0s] What's this criteria?

[1691.0s - 1695.6s] And we build it down all the way into this little slash command, right?

[1695.6s - 1699.8s] There's one command that we can run every morning that will just start monitoring the

[1699.8s - 1700.8s] market for us.

[1700.8s - 1703.7s] So we'll start looking for the trade setups that we are interested in, right?

[1703.7s - 1704.7s] And it's really that simple.

[1704.7s - 1707.7s] And now they do all the analysis for me.

[1707.7s - 1714.3s] They manage my portfolio and, you know, I'm, I'm for the first time, like consistently profitable.

[1714.3s - 1720.7s] And the ironic thing is I spend near zero time trading, like I just, I spend my time because

[1720.7s - 1725.1s] it's fun building the agents, but I don't, I don't spend time trading, right?

[1725.1s - 1726.1s] And that's the, that's the best part.

[1726.1s - 1727.8s] I can spend my time looking for edge.

[1727.8s - 1731.9s] I can spend my time, you know, doing research or having the agency research with building agents

[1731.9s - 1733.8s] that are able to do the research.

[1733.8s - 1735.1s] And then they just run for me.

[1735.1s - 1740.1s] And now I'm just building up this portfolio of different strategies, ideally they're uncorrelated

[1740.1s - 1741.1s] strategies.

[1741.1s - 1743.0s] I'm able to stack all these different agents.

[1743.0s - 1745.2s] But I don't have to, I'm never looking at a chart now.

[1745.2s - 1747.7s] The agents are doing all that for me, right?

[1747.7s - 1749.1s] So that's what makes us so much fun.

[1749.1s - 1753.5s] That's like where trading is going with the think of ourselves as portfolio managers.

[1753.5s - 1758.4s] How are we managing this, our capital, we're not, we don't have to be the player on the

[1758.4s - 1759.4s] field.

[1759.4s - 1760.4s] We're more of like the coach, right?

[1760.4s - 1762.2s] Putting the roster together.

[1762.2s - 1764.3s] So we'll do a couple live real quick.

[1764.3s - 1768.4s] I know I showed some earlier, I'll just, you know, do some quick demos.

[1768.4s - 1771.6s] And here are just some more examples, sector rotation breakouts.

[1771.6s - 1776.1s] This one, what it will do is it will rank the sectors, the 11 sectors and it finds where

[1776.1s - 1781.5s] the basically picks a top three by money flow, scans for breakouts, and then it scores

[1781.5s - 1784.5s] each one, and then it builds a watch list for me.

[1784.5s - 1785.5s] Okay.

[1785.5s - 1789.8s] The value investor, one of my favorites, as I mentioned earlier, we already kind of talked

[1789.8s - 1790.8s] about this.

[1790.8s - 1794.3s] It looks at the looks of what some of the best investors are buying.

[1794.3s - 1799.8s] It looks for a low priced earnings ratio and a low price to book value.

[1799.8s - 1805.4s] And then it comes up with from first principles, what are the best potential options for today?

[1805.4s - 1806.4s] All right.

[1806.4s - 1807.4s] Then we have the insider scout.

[1807.4s - 1813.4s] I don't know if you guys are familiar with Open Insider, just go real quick.

[1813.4s - 1814.4s] It's down today.

[1814.4s - 1815.4s] Okay.

[1815.4s - 1821.8s] So Open Insider basically is a website where all of the transactions from executives and

[1821.8s - 1823.5s] things like that are getting posted.

[1823.5s - 1828.0s] So we can see who's purchasing their own stocks.

[1828.0s - 1834.0s] This is kind of like insider trading, if you will, but it's disclosed.

[1834.0s - 1837.9s] So then we can go and have an agent, you know, pull all that data.

[1837.9s - 1843.4s] There's not even an API that agents actually scraping that data is able to do things like that.

[1843.4s - 1848.8s] Then it's able to study each one of those companies that look interesting and goes deep

[1848.8s - 1853.0s] into, again, their fundamentals, the executive team and things like that, and comes up with

[1853.0s - 1856.3s] a grade and gives us its studies at chart as well.

[1856.3s - 1860.2s] And if there's a catalyst behind that move, and then we also have other things like liquidity

[1860.2s - 1865.4s] agents that can study and see the liquidity, can pull liquidity data, look for opening

[1865.4s - 1868.4s] range breakouts, you know, whatever you're trading, whether I know I've been talking about

[1868.4s - 1869.4s] some equities.

[1869.4s - 1872.5s] Obviously you can do this for pretty much any asset class, it's all the same idea.

[1872.5s - 1878.3s] As long as the agent can pull data, can, you know, study the chart, do research, which

[1878.3s - 1881.0s] all the agents can do, then you can do this for anything.

[1881.0s - 1884.4s] So here's just a quick example of the opening range breakout.

[1884.4s - 1889.2s] Find some breakouts, looks at the heat map of the liquidity, and then it does some calculations

[1889.2s - 1896.4s] in terms of which are the potential best trade setups, and then it gives you a ranked score.

[1896.4s - 1904.8s] So I'll go ahead and really quick just do some examples here.

[1904.8s - 1919.7s] Okay, so I'll run this, let's do this, see.

[1919.7s - 1935.4s] Here's just a quick demo while we're waiting for some of that.

[1935.4s - 1938.6s] So this is what it will look like when you're running them, and I'll just run these.

[1938.6s - 1943.0s] They take a few minutes to run, so I don't want to bore you, but I'll, here's just a quick

[1943.0s - 1944.0s] demo.

[1944.0s - 1948.6s] Basically, we'll start getting trades populating as they start to see what potential trades

[1948.6s - 1952.6s] are for that day, and then we can get something that looks like this, however you want to

[1952.6s - 1953.6s] see your trade setup.

[1953.6s - 1955.8s] You can have it, you can see the grade.

[1955.8s - 1960.6s] So here it's saying this is a take, it has four out of five stars, and then we can see

[1960.6s - 1963.2s] the chart, and we can also see why.

[1963.2s - 1965.0s] Why is this a good trade?

[1965.0s - 1969.5s] So it's giving us in plain English what the main reasons are for its decision-making.

[1969.5s - 1973.4s] We can also see, you know, why it's passing on certain trades, right?

[1973.4s - 1975.5s] What was not good about this trade?

[1975.5s - 1979.6s] And of course, you can see in the chart, it can give us all kinds of information, and

[1979.6s - 1984.2s] you can set this up, however you want, you can completely customize this to your trading

[1984.2s - 1989.3s] style, and we can have, you know, we have different, here's just a bunch of different

[1989.3s - 1993.5s] agents that are running, and we can see their different strategies, and again, why they pass

[1993.5s - 1995.6s] on some and why they took others.

[1995.6s - 1999.6s] So let's go ahead and I'll just run some of this.

[1999.6s - 2009.8s] I'll go ahead and do insider scout, and just a quick note, it's always good to label your

[2009.8s - 2016.6s] chats, so it's very easy to see what's what.

[2016.6s - 2022.3s] Okay, so these are running live right now.

[2022.3s - 2025.7s] I ran this a couple of minutes before the call, just in case, because I know this, this

[2025.7s - 2029.5s] takes a few minutes again, so I'll just jump to the point, and we can see the final right

[2029.5s - 2030.5s] list.

[2030.5s - 2037.6s] So it does all this work, you can see here it's reading the PNG files, in other words, it's

[2037.6s - 2043.5s] taking screenshots of the chart, it's doing all this research, searching through the web,

[2043.5s - 2048.4s] pulling in all this different data, and again, actually looking at the charts and making its

[2048.4s - 2056.5s] analysis, and then we have our ranked list, okay, here's our A tier trade, Uber, CEO made

[2056.5s - 2065.1s] a big purchase, okay, our next ticker, RSG, and again, this is for educational purposes,

[2065.1s - 2068.3s] this is not financial advice.

[2068.3s - 2075.9s] Now that I have Uber as a clean A, and we have the reasons why, I'm going to go ahead and

[2075.9s - 2081.2s] say place, trade your orders, it's just the broker that I use, and I'm going to go ahead

[2081.2s - 2087.5s] and say enter Uber, and you can then give your parameters, in this case, I'll just say

[2087.5s - 2097.9s] max risk of, let's say, $250, okay, as my R, okay, so now I can just place that trade.

[2097.9s - 2101.4s] Now if I want to place several trades, I can pretty much do the same thing, there's only

[2101.4s - 2104.9s] two trades here, so I wouldn't, and I really only like this A, I don't want to take this

[2104.9s - 2109.5s] B, but if there was, let's say, five trades that I liked, it's the same process, I would

[2109.5s - 2116.6s] just say place, trading orders, I would say enter, top five trades, and it would take the

[2116.6s - 2122.4s] same amount of time, it's like you could instantly place your trades, no matter how many trades

[2122.4s - 2133.0s] there are, it's really satisfying, okay, cool, so placing that order, let's see the value

[2133.0s - 2149.0s] investor, still running here, see if I'd written it earlier, okay, so we have a couple

[2149.0s - 2164.9s] trades here, here we can actually see the trades, I think that I was looking for, let's see,

[2164.9s - 2170.9s] let me go ahead and take this trade as well, so I'll just say forward slash place, trade

[2170.9s - 2182.5s] your orders, you HS, and I'll say max risk, let's do again, $250, as my R, good, and there

[2182.5s - 2189.1s] we go, so I'm entering those trades, so it's really that simple, okay, like as many agents

[2189.1s - 2194.5s] as you want, you can run them, they can do this for you, you can have them working, you

[2194.5s - 2199.0s] know, kind of like, like we're doing now just once a day, or you can have them running throughout

[2199.0s - 2204.0s] the day, however you want to set that up, so it's really that simple, as long as you can

[2204.0s - 2209.2s] do that, open up Cloud Code and run a command, then you can do this, okay, now I want to be

[2209.2s - 2216.7s] clear, like what I'm showing here is, I trust these agents, okay, I, you know, been trading

[2216.7s - 2220.7s] these agents, I know their performance, so I'm very happy with just letting them do this,

[2220.7s - 2224.6s] and that doesn't mean you have to do that and you should not do that when you're getting

[2224.6s - 2228.0s] started, okay, of course, when you're just getting started, you're going to use it more

[2228.0s - 2235.1s] like a co-pilot, what that means is, you'll have the trading agents scan through many different

[2235.1s - 2240.1s] stocks, go through the criteria, and just like you saw, it gave me like a ranked list,

[2240.1s - 2243.6s] now you can then personally go and study the stocks yourself, you can personally go and look

[2243.6s - 2248.1s] at those charts and make your own decision, okay, so you don't have to just do what I did,

[2248.1s - 2252.9s] automate it like that, you can use this as a way to filter your trades, so now instead

[2252.9s - 2257.7s] of having to look at 100 charts, right, you can just look at the three that matter, and

[2257.7s - 2261.4s] you can know, look, the technical analysis already done, fundamental analysis already done,

[2261.4s - 2265.0s] I have the reasons why this trade is good, I can see if there's a catalyst I can see,

[2265.0s - 2269.2s] all the potential principles behind what makes this a good trade set up, now I can make my

[2269.2s - 2273.8s] final analysis, so it's kind of like the 80-20 principle where you can just do the most important

[2273.8s - 2280.7s] parts, and as I mentioned, of course, we can then turn that into a managed trade, so once

[2280.7s - 2285.9s] you enter, then the agent can still take over and manage this trade from there, okay, the

[2285.9s - 2290.1s] big idea here is that it protects your attention, your attention is your most valuable asset,

[2290.1s - 2295.6s] so the agent watches every few seconds, and it can push, you know, important things to

[2295.6s - 2299.2s] you only what matters, so you don't have to spend your time staring at the charts, it's

[2299.2s - 2304.4s] watching the charts for you, and you can just spend your time on the best setups, all right,

[2304.4s - 2311.5s] so that's my main idea, now we can back test some of these agents, some of them are more,

[2311.5s - 2315.7s] the more complicated the agent, the more we're going to focus on just forward testing it, and

[2315.7s - 2320.0s] doing a forward loop where the agent just gets better and better as it journals, and it

[2320.0s - 2324.3s] sees what worked and what didn't, it will just improve itself, but other agents, if it's

[2324.3s - 2329.2s] a more simple agent, if we're able to package that agent up and just take a screenshot,

[2329.2s - 2333.9s] like I showed you earlier, like the supervisor, supervisors are less complicated than fully

[2333.9s - 2338.9s] full agents like I just showed, so there is a way to back test a supervisor agent if

[2338.9s - 2342.2s] you want to do that as well, so then I have a skill for that if you were interested in

[2342.2s - 2346.3s] learning about how to do that, then I'll show you how to do that, so you can back test the

[2346.7s - 2350.3s] agents, but the main idea is that we're going to build agents, we want to forward test them,

[2350.3s - 2354.1s] and we build a real trust with them because they're going to paper trade, and we're going to

[2354.1s - 2360.6s] actually see the results, okay, so do you need to be technical? No, as long as you can do what

[2360.6s - 2366.2s] I just showed you, you can run a command like this, then you can do this, okay, you just have to have

[2366.2s - 2373.3s] a learner's mentality, you just have to be able to be enthusiastic about learning cloud code,

[2373.4s - 2379.5s] and I promise you you can learn this, I've had people that were my students that knew nothing

[2379.5s - 2385.7s] about cloud code, one of my friends was a police officer and he didn't really use a computer that

[2385.7s - 2392.0s] much, and we sat down for an hour and he became like a master at cloud code, now he's building

[2392.0s - 2396.9s] all kinds of things with it, and just some other students we have, you know, younger people,

[2396.9s - 2401.1s] older people, people who said, you know what, I don't think I'm going to be able to learn this,

[2401.1s - 2404.4s] and now they're, you know, impressing me with all the different agents they're building, so

[2405.0s - 2411.4s] it really is possible to learn, you just have to, you know, take the time, but I break it down just

[2411.4s - 2417.1s] like the Lego pieces, Lego pieces all over the place will feel confusing, but if you are willing

[2417.1s - 2422.1s] to just look at the manual and follow the steps, it's really not that hard, and it's really satisfying

[2422.1s - 2425.9s] when you get your agent to a point like this, where all you got to do is just run it every day.

[2426.9s - 2431.7s] All right, so we went through, showed some setups, will this work for me, some people

[2432.6s - 2436.7s] kind of question like, well, if I have an agent that's running, like what if I have prop firms and

[2436.7s - 2443.7s] things like that, so this, you can use it like a tool, okay, it doesn't have to be automated at all,

[2444.6s - 2449.8s] and on the other end of the spectrum, it can be completely automated, just what's best for you,

[2449.8s - 2455.1s] now if you're using like prop firms and things like that, then again, you can just use this as a

[2455.2s - 2460.1s] tool, okay, so you can have agents that are connected to your broker, or you can just have

[2460.1s - 2464.5s] agents that simply alert you, okay, you get an alert on your phone, and it says here's a trade

[2464.5s - 2467.9s] setup, check it out, and then you can make your decision, you can place a trade manually, so you

[2467.9s - 2474.8s] can be in as much control as you want, or as automated as you want, and here's just an example, like

[2474.8s - 2478.3s] you get an alert, it says here's a trade, and then you can go and check it out for yourself, like

[2478.3s - 2485.5s] just like a regular tool would. All right, so it doesn't matter, you know, who you are, what you

[2485.5s - 2492.9s] trade, whether you trade equities, futures, options, cryptoforks, it's all the same principles,

[2492.9s - 2496.8s] right, we're just building an agent that's going to trade like a discretionary trader,

[2496.8s - 2500.3s] it's going to look at charts, it's going to look at fundamental analysis, it's going to do

[2500.3s - 2505.1s] quantitative and qualitative analysis, and come up with decision and manage the trade,

[2505.1s - 2509.6s] okay, and that's pretty much all trading. So again, if you're using funded accounts,

[2509.6s - 2514.1s] it can help you pass challenges, it can help you make better decisions, right, it can help you

[2514.1s - 2520.0s] find better setups, right, so that's a big idea here, and it can watch, you know, the rules for you,

[2520.0s - 2526.2s] and you can watch for alerts, so it can be like your co-pilot, again, if you have, you know,

[2526.2s - 2530.0s] I'll talk about this later, but if you have prop firms that allow automation, then of course,

[2530.0s - 2535.5s] then you can just kind of use it to help you automate trades as well. Okay, so we kind of talked

[2535.5s - 2542.5s] about building one agent in the process of that, but that's not the goal, okay, that's where we start,

[2542.5s - 2547.1s] but if you are familiar, have you, if you ever heard our Ray Dalio, he built

[2547.1s - 2553.7s] Bridgewater, and he is one of the best hedge fund managers like in the world or he was,

[2554.7s - 2562.1s] he's retired, but he always talks about the holy grail of investing being an uncorrelated,

[2562.1s - 2568.8s] diversified streams of investments, so you want to have at least his number is seven,

[2568.9s - 2577.2s] you can have at least seven uncorrelated investments or trading strategies, then that is how you can

[2577.9s - 2583.6s] significantly reduce your drawdown while maintaining your returns, and that's really the

[2583.6s - 2589.7s] entire game of trading. We want to have good returns and we want to minimize the volatility of those

[2589.7s - 2595.6s] returns, and the key to doing that is you need uncorrelated strategies. You don't want one strategy

[2595.6s - 2600.0s] that is trend following, and then another strategy that's also trend following, that's

[2600.0s - 2604.8s] basically the same strategy, right? So we want uncorrelated strategies. So here's an example

[2604.8s - 2610.0s] where we have maybe one equity curve goes up and down, the other one kind of does the reverse,

[2610.0s - 2614.5s] right? And when you add up all these curves together, you end up with something that looks really nice

[2614.5s - 2619.2s] and smooth. This is the composite equity curve. This is what your actual equity curve looks like

[2619.8s - 2625.8s] when you have many different strategies working for you. They don't all have to be perfect. And

[2625.8s - 2631.3s] that's what took me so long to figure out. I was always trying to build the perfect strategy. I spent

[2631.3s - 2637.6s] years testing, trying always trying to get one strategy to be amazing in every market environment

[2637.6s - 2643.0s] all the time. Like that's doesn't it's not reality, but it doesn't matter. I realized it's so much

[2643.0s - 2647.6s] easier. Like this game actually becomes easy when you realize, Oh, it's not about having one

[2647.6s - 2653.6s] strategy. I just need to have multiple strategies that all have some edge and all aren't correlated

[2653.6s - 2659.2s] so that when one's not working, the other ones are working and vice versa. And the main game is just

[2659.2s - 2665.9s] how do I make my overall portfolio a smooth equity curve? And this is how the professionals do it.

[2666.8s - 2670.8s] So I'm excited to show you something. Can I show you something that I've been building? It took me

[2671.4s - 2678.2s] a long time to put all this together. But I put it into one guided program. It's 30 days where you and

[2678.2s - 2684.1s] me build your first real agent together. So it's called the trading agent accelerator,

[2684.1s - 2687.7s] where you build your first trading agent in 30 days. And here's exactly what we're going to build

[2687.7s - 2694.3s] together. So in the first week, we're going to help you find a strategy. And we're going to test it

[2694.3s - 2700.5s] to see if there's any just initial edge through some back testing. And then from there, we turn it

[2700.5s - 2705.2s] into an agent. Okay, so we do the process I just showed you. I'm going to give you all the tools.

[2705.2s - 2708.2s] I'm going to give you the infrastructure. So it's kind of like I'm giving you the

[2708.2s - 2712.5s] Ferrari. It's already it's already been built. You just got to learn how to drive it. But you don't

[2712.5s - 2717.9s] you don't need to know how the engine works, although I'm going to show you how the engine works. So I

[2717.9s - 2723.9s] have, you know, all of the trainings that say, Hey, here's what's happening underneath the hood.

[2723.9s - 2728.3s] But if you don't care, here's how you drive it. So you can get started right away. But as you

[2728.3s - 2732.3s] learn more and more, you'll be able to do more and you can, you know, understand a little bit more

[2732.3s - 2737.4s] about how the car works. So we're going to build the agent. Then we're going to start forward testing

[2737.4s - 2741.4s] it. We're going to see the actual trades live. We're going to get it journaling its trades. We're

[2741.4s - 2745.3s] going to see the feedback loop. The agent will get better and better over time. And then when

[2745.3s - 2750.7s] you're comfortable with it, you can start actually going from paper trading to real trading, again,

[2750.7s - 2756.3s] at your own discretion. But the point is you'll see that you'll have proof you'll be able to see,

[2756.3s - 2760.5s] Hey, this thing is working or if it's not working, we'll build other agents, right? We're going to keep

[2760.5s - 2764.9s] iterating. The point is that you'll be able to see proof before you have to take any risk, right?

[2764.9s - 2769.2s] And then we automate that process. And the next step and the last step is we stack them. So we have

[2769.2s - 2772.9s] one agent that starts working. Well, now we get the next one, right? And we want to start finding more

[2772.9s - 2777.7s] more agents that are all working and ideally, they're uncorrelated. Does it make sense to have

[2777.7s - 2784.5s] agents that have this have a correlated equity, equity curve? We want them to have uncorrelated

[2784.6s - 2790.8s] equity curves. So again, real quick, first step, we're going to find that a fine setup. We're going

[2790.8s - 2795.9s] to help you find an edge and you're going to become fluent in cloud code. So I'm going to walk you

[2795.9s - 2802.0s] through fully understanding how cloud code works. We're going to break it down. I have a background

[2802.0s - 2810.1s] in robotics in your system, system design, as well as software engineering. So you get kind of a

[2810.1s - 2814.6s] professional perspective, but I make it really simple to understand. So you know that everything

[2814.6s - 2819.8s] you're building and everything you're getting is up to the best practices. And I'm going to teach

[2819.8s - 2824.8s] you all of that again, in one hour, you'll be fully able to start building things. And by the end of

[2824.8s - 2828.6s] the first week, you'll feel like a cloud code expert. Okay, then we're going to pick your

[2828.6s - 2831.2s] we're going to pick your strategies, we're going to start back testing them. And then we're

[2831.2s - 2836.0s] going to prove your strategy works by forward testing it. We're going to actually build the agent,

[2836.0s - 2839.3s] we're going to see it journal, we're going to see its trades that is taking, we're going to build

[2839.3s - 2843.9s] trust with the agent. And then when we're ready, we'll go ahead and we'll actually trade it live,

[2843.9s - 2848.3s] we'll get the trade log, and then we can automate it, right? We can automate that trading system.

[2848.3s - 2853.7s] We can get either alerts on your phone, or you can connect it to your broker, if you want to do

[2853.7s - 2859.6s] that, and you can actually have it trade automatically. And then we stack multiple agents together.

[2859.6s - 2864.4s] Okay, that's the whole idea. That's a 30 day trading agent accelerator,

[2864.4s - 2869.4s] four week system where I'm going to be there coaching you along the way, you're going to get my,

[2869.4s - 2872.8s] again, the systems that infrastructure and give you the skills that you just saw,

[2872.8s - 2879.6s] where it's as simple as forward slash xyz forward slash backtest forward slash supervisor forward slash

[2879.6s - 2883.8s] great discretionary agent study strategy, you're going to get all that so you're going to have the

[2883.8s - 2887.1s] infrastructure. And then you just have to learn again how to drive the cars, we're going to do the

[2887.1s - 2893.2s] back testing, the forward testing, the autopilot, that's all simply commands that you'll be able to get

[2893.2s - 2897.6s] and start using right away. We also focus on prop firms. I know a lot of people are interested

[2897.6s - 2901.9s] in that. So we do take time to go through, have your interest in futures. We show you how to build

[2901.9s - 2905.9s] agents specifically for that. We talk about the different setups that you can do for things like

[2905.9s - 2910.5s] that. And of course, this is going to be building live with me. So there's a live call that you'll get

[2910.5s - 2916.1s] on once a week is recorded, of course, where you can ask any questions that you have. And also,

[2916.1s - 2921.7s] there's a discord group. There's a community of lots of people who are, you know, passionate about

[2921.8s - 2925.0s] this, we're all building. So as soon as you have a question, you put in that group, people will answer

[2925.0s - 2930.8s] use a really positive great community, and you'll be a part of that. And of course, we're going to talk

[2930.8s - 2935.6s] about the unstorrelated stacking roadmap. We don't just want to build one agent, right? We want to

[2935.6s - 2941.2s] build multiple agents. That's the whole idea here. So that's what we're going to do. We're going to

[2941.2s - 2947.2s] show you how to build agents that are not correlated. Okay. So that's everything. Here's everything

[2947.3s - 2952.8s] one more time you're going to get 30-day trading agent accelerator to value $2,997.

[2952.8s - 2957.4s] The backtest harness, the data, the sanitization skill pack, where it's basically we make sure

[2957.4s - 2961.9s] you're able to backtest in a way that doesn't cheat. It has no look ahead bias, right? Because

[2961.9s - 2967.5s] the whole point here is we need to make sure the backtest is working properly, value there $1,500.

[2967.5s - 2972.5s] Then the forward test co-pilot system, where we start testing it, that we see the agents start

[2972.5s - 2976.4s] trading, you're going to get that software in that package value there of $997.

[2976.5s - 2981.0s] Then the auto-pilot deployment kit, we're going to be able to turn these agents, make them

[2981.0s - 2987.2s] auto basically on automated system, value of $1,500 in the prop firm agents. Again, we're going to go

[2987.2s - 2991.1s] through all the different agents, how to build specifically for prop firms in those setups,

[2991.1s - 2994.7s] a value there of $1,500. And then you're going to build with me. So you're going to get

[2994.7s - 2999.3s] me on live calls and you'll also be able to ask me questions in the Discord. We have a separate

[2999.3s - 3003.2s] specific channel for weekly questions where you can shoot a lume video, share your screen,

[3003.3s - 3006.9s] I shoot a lume video back, share my screen and help you walk through it. And then, of course,

[3006.9s - 3014.4s] the uncorrelated second roadmap, total value of $997 there. So all that's together, valued at

[3014.4s - 3021.6s] over $10,000. Now to date, the price is $2,000 to join this phenomenal price. But on this

[3021.6s - 3029.9s] webinar, you can get it for 50% off or $997. So you can join the trading agent accelerator today

[3029.9s - 3036.8s] for $997. You can just go to alpha agents.com forward slash go. And I'll actually put

[3037.5s - 3042.3s] the link in the chat because we have a special code. I think if you go there now,

[3042.9s - 3047.6s] it will be that price. So let's see, I'll just put this link in the chat real quick

[3048.3s - 3056.2s] for today. So you can go into the chat right now. You can see that just try this real quick.

[3060.3s - 3065.9s] So actually, if you go to alphaages.ai forward slash go and you scroll the bottom,

[3065.9s - 3071.9s] if it says have a code here, you put 0 9 1 0, which is today's date and apply that. And then

[3071.9s - 3076.7s] you can get access to the 50% off. And again, I also just put it in the chat. If you just go to the

[3076.7s - 3081.4s] chat, you can go directly to the page. But if you go to alpha agents.ai forward slash go,

[3081.4s - 3086.5s] you scroll the bottom where it says enter code, you put 0 9 10, which is today's date,

[3086.5s - 3092.4s] quick apply. And then you get access to that. All right. So let's see if any other questions.

[3093.9s - 3098.6s] So I'm going to slow down and just make sure I answer everybody's questions here. Some people,

[3098.6s - 3103.5s] you know, I think, well, hey, do I need to know how to code? And you don't need to know how to

[3103.5s - 3108.8s] code. You just need to be willing to learn to load code, which is not not coding. It's just learning

[3108.8s - 3114.1s] how to use God code and a willingness to follow the process to run an agent. You just type

[3114.2s - 3118.6s] forward slash the skill that you're going to run, right? The agent does all the heavy lifting,

[3118.6s - 3123.9s] you just have to direct it. Okay. What if my prop firm doesn't allow automation, we kind of touched

[3123.9s - 3129.2s] on this, then you don't have to automate it. The agents can alert you when it has a trade.

[3129.9s - 3134.9s] And you can see the reasoning and you can place it yourself. And that's kind of what makes this

[3134.9s - 3138.5s] a tool rather than just a fully automated system. If you want to do that, of course, you can kind

[3138.5s - 3143.7s] of use it as a copilot like we talked about. How do I know that the agent actually works? Well,

[3143.7s - 3150.2s] you don't have to trust anything. The whole point is the agent is going to place paper trades.

[3150.2s - 3153.3s] It's going to journal. You're going to have a software where you can see the agent journaling

[3153.3s - 3159.3s] its trades. And then you can see the returns and you can see how the agent is improving itself.

[3159.3s - 3163.2s] And when you see an agent that's doing really well, then you can start considering, okay,

[3163.2s - 3167.7s] let me trade that one live, right? But you don't have to do that until you'll have the full log of

[3167.7s - 3171.3s] the trades. Okay, what happens after the 30 days? We get to keep everything, you get to keep

[3171.3s - 3174.8s] your agents. Of course, it's all happening on your computer. There's going to be cloud code on

[3174.8s - 3178.8s] your computer. You're going to have access to all this. And one of the really cool things is

[3178.8s - 3182.6s] as you go through this process, you're going to learn how to build things like, well,

[3182.6s - 3187.0s] maybe there's a certain indicator I really like, and you'll learn how to use cloud code to have

[3187.0s - 3193.5s] that indicator. And people in the program oftentimes end up getting rid of so many subscriptions

[3193.5s - 3198.6s] because they realize they can just build pretty much everything that they want for all their trading.

[3198.7s - 3202.9s] So it ends up saving them a lot of money for subscriptions. And by the way, this is not a

[3202.9s - 3209.6s] subscription. It's just a one time payment. Alright, so you can stop staring at charts.

[3210.2s - 3216.3s] It's time to build a team that trades for you. You spent years trading by hand. I know I have

[3216.9s - 3223.9s] glued to the screen, fighting your own emotions. But now that completely is no longer relevant.

[3224.3s - 3229.8s] We don't have to trade with emotions anymore. We can have the agent doing the analysis,

[3229.8s - 3235.9s] managing the trade, and making those decisions for us. We are just deciding what strategies are

[3235.9s - 3240.0s] we deploying? Are they uncorrelated? Where are we finding our edge? How are we sourcing our edge?

[3240.0s - 3245.7s] How are we testing our agents? We become more of the portfolio manager. And in 30 days,

[3245.7s - 3248.9s] you're going to learn how to build your AI trading team that's going to do the watching,

[3248.9s - 3254.5s] the reasoning, and the work for you. So now it's time to start stacking those agents. It's not

[3254.5s - 3259.8s] just about having one. You want to have a whole team of agents, you know, one agent becomes a team,

[3259.8s - 3264.8s] and then a team becomes your fund. You're a fund manager. Now I tell you have to think about

[3264.8s - 3269.3s] this is the new way of trading. We're no longer have to stare at the charts. We now we have to build

[3269.3s - 3273.9s] out our roster of agents. So if you're interested in this, go ahead. If you finally want to stop

[3273.9s - 3278.4s] trading with emotions, you finally want to stop having to stare at the screen all the time.

[3278.4s - 3283.5s] If you finally want to have more consistent trading, then you have to learn how to trade

[3283.5s - 3287.9s] with agents. This is the number one skill for traders starting this year. It's going to get

[3288.5s - 3292.0s] more and more advanced. There's going to be more and more things that are going to give

[3292.0s - 3298.3s] you edge. This is going to be a moment in history where retail traders are actually able to compete

[3298.3s - 3303.7s] with institutions now. This is what institutions do. Just like I just showed you, they will go and

[3303.8s - 3308.2s] they used to study strategies like this. They would look at papers and they would study and they would

[3308.2s - 3314.4s] have a team of people who would source these ideas. Then they would turn this strategy into code.

[3314.4s - 3319.4s] And people couldn't do that before. The average retail trader just couldn't keep up with that. Now

[3319.4s - 3324.2s] we can have an agent that's able to study a hundred different research papers and test

[3324.2s - 3329.2s] hundreds of different strategies all at night while we're sleeping. So now we can finally compete.

[3329.2s - 3332.8s] And this is the time to do it. And this is how you're going to learn how to do it. So go ahead and

[3332.8s - 3338.2s] join. Go to alpha agents dot AI forward slash go. And then you can just or it's in the chat. You

[3338.2s - 3342.3s] can just click the link in the chat. But if you do go to alpha agents dot com forward slash go

[3342.3s - 3347.6s] sorry, it's alpha agents dot AI keeps saying dot com. It's alpha agents dot AI forward slash go.

[3348.3s - 3358.3s] And the code here is 0 9 1 0 0 9 10 September 10 apply and you'll be good to go. All right.

[3358.3s - 3362.6s] So if there's any other questions, let me know if not, maybe I'll show a couple more demos,

[3362.7s - 3367.6s] but I think we're gonna wrap up here in a second. If you are interested, go ahead and get in now.

[3367.6s - 3376.1s] Again, it's 50% off and you're and you can jump in, you know, this week, we get stoned. All right.

[3376.1s - 3385.7s] So a couple of questions. Okay. Somebody said I have a list of 50 SSR and papers. How do I go

[3385.7s - 3390.3s] from zero to automated training on those papers? That's basically what this course teaches you.

[3390.3s - 3395.0s] Okay. How do you take a strategy? How do you take an idea? And how do you turn it into

[3395.8s - 3400.9s] in actual trading agent, right? And then how do we turn that into an automated process?

[3401.6s - 3402.8s] So that's everything you're gonna learn.

[3405.2s - 3409.0s] How much time it took you to find single profit strategy papers don't necessarily translate to

[3409.0s - 3415.8s] edge. Yeah. The main idea is not that we're taking this paper and trying to get an edge from these

[3416.4s - 3423.7s] specific criteria. Okay. We have a system called the backtest lab, which goes through like eight

[3423.8s - 3427.8s] stages of backtesting anything. Essentially, you can give it any strategy and it will backtest.

[3429.2s - 3435.8s] It does an insane amount of research and then it will go through, it will test everything. It does

[3435.8s - 3441.2s] in sample test. It does an out of sample test and it will keep searching for edge, trying to

[3441.2s - 3448.2s] optimize that performance of that in sample backtest until it finds something that kind of hits your

[3448.2s - 3453.1s] target. And then it does it out of sample. But that process is pretty much completely automated.

[3453.1s - 3456.0s] And then once you find several of those, you can turn them into discretionary agents or

[3456.0s - 3461.7s] you can just trade them live. So it doesn't take long to find a strategy that has an edge

[3461.7s - 3468.4s] because the agents are so fast. I mean, you can have it literally test 100 ideas in just a couple

[3468.4s - 3473.2s] days. That was like not possible before. I mean, honestly, you could have them do it overnight

[3473.2s - 3481.6s] if you wanted to. It's really, it's really amazing how quickly you can test ideas now. Okay. What is

[3481.6s - 3489.6s] the difference between this and AI trading floor? Okay, the AI trading floor is the kind of like

[3489.6s - 3495.5s] beginner program. I think most of the people here probably have the AI trading floor. And that is

[3495.5s - 3501.2s] the kind of starter, right? You learn how to do some backtest. That is only algorithms, right? So

[3501.2s - 3507.4s] AI trading floor is how you build algos. And it's it's kind of like teaching you how to use

[3507.4s - 3514.4s] basic cloud code to make some algorithms. Now this is building with AI agents, right? So we

[3514.4s - 3526.1s] talked about earlier where just jump here, we have algorithms, right? So that's what the AI

[3526.1s - 3530.8s] trading floor teaches you how to build algorithms. We use AI agents to help us find algorithms.

[3532.0s - 3538.8s] But this program, the agent accelerator is about how do we actually build agents?

[3538.8s - 3544.3s] So we're using algorithms, but we use agents on top of them, right? We build discretionary

[3544.3s - 3553.4s] agents that are able to do things like this. We build the agents, as I showed earlier, they're able

[3553.4s - 3561.0s] to find our actual trades and are able to do research, right? Totally different, you know,

[3561.0s - 3567.7s] totally different world as far as the capability of an algorithm versus an agent, right? So that's

[3567.8s - 3578.3s] the difference here. I think any guys, what you're getting here is I'll just go through it one more

[3578.3s - 3585.6s] time. The 30 day trading agent accelerator, we're going to learn how to do the backtest, how to do

[3585.6s - 3590.7s] the forward test with your agents, how to deploy them on autopilot. Also, if you want to do the

[3590.7s - 3594.2s] copilot system, we're going to talk about proffirms and future trading. If you're interested in that,

[3594.2s - 3599.7s] it's going to be live trading, or I should say a live training every week. And you'll also have

[3600.3s - 3605.6s] a full course curriculum so that you can go through at your own pace as well. And we're also going to

[3605.6s - 3613.3s] talk about how to find multiple agents that are uncorrelated. The discord is during the course. If

[3613.3s - 3624.2s] you want to continue to be part of the discord, you can afterwards. Okay, let's see. So during it,

[3624.2s - 3628.6s] you have access to me for 30 days. And then if you want to continue to be it, you can continue

[3628.6s - 3633.7s] to be in the program after for additional fee, but you'll get everything that we talked about here

[3633.8s - 3639.6s] for, you know, this price 30 days, you'll learn how to build your agency won't need any more help

[3639.6s - 3643.4s] after that. You can be in there. Of course, if you enjoy the community, but you're getting

[3643.4s - 3651.7s] everything you need in this program. All right. Cool. I think I answered everything. If you have

[3651.7s - 3655.9s] any other questions, let me know. Excited to see what you guys build site to have you in the trading

[3655.9s - 3663.1s] agent accelerator. This is the time to learn this skill. This is this is changing trading, and this

[3663.1s - 3667.9s] forever going to be different. You're just going to hear more and more about how to build agents

[3667.9s - 3672.7s] with, you know, trading strategies. But the truth is, you're going to hear a lot of that stuff from

[3672.7s - 3677.4s] people who don't know what they're talking about. It's going to be somebody who opens up an AI agent,

[3677.4s - 3684.2s] goes into Chachi BT and says, you know, can you find your strategy for me? Can you can you is this a

[3684.2s - 3690.7s] good trade, right? What we're doing here is more of like a professional process where we have a

[3690.7s - 3698.2s] systematic approach to finding an edge, testing it, deploying it live, seeing the loop happen,

[3698.2s - 3703.6s] journaling it, all that happens automatically with the agent system that we have. And then we can see

[3704.3s - 3710.2s] the actual trade log. The agent will then be able to read its own trade log over several days and

[3710.2s - 3715.8s] weeks of trading and optimize itself and improve as it goes. So it's like a real trader, and it comes

[3715.8s - 3719.4s] with the software to do that. And we're going to teach you how to use Cloud Code to connect to

[3719.4s - 3724.9s] all that. And you have access to everything there. So again, if you guys are interested, if you want

[3724.9s - 3729.8s] to learn how to finally stop staring at the charts, if you want to learn how to finally stop dealing

[3729.8s - 3735.4s] with your emotions, having those inconsistent trading, I know how that feels. But this has changed everything

[3735.4s - 3742.2s] for me. And if you're, if you want to join, go ahead and go to alpha agents.ai forward slash go.

[3743.1s - 3750.9s] And then you can, you'll see the code, it says, if you have a code, you say 0 9 1 0 for today's date,

[3750.9s - 3758.1s] apply, and then you'll be able to get the discount for today. All right, guys, appreciate everybody's time.

[3758.1s - 3763.4s] Appreciate the questions excited to see you in the agent trading accelerator. And yeah, hopefully

[3763.4s - 3766.6s] see you in there. If you have any other questions, go ahead and email me and I'll talk to you soon.

[3766.6s - 3767.7s] Take care guys.


---

## Clean Transcript

All right. So how do we find an edge? How do we the professionals find edge in the first place? And I'm going to dive into kind of the process for what we can do to do our research and how we can use AI agents to do that research for us, and then how we can extract insights from those, let's say, research papers in this case and turn them into trading strategies. All right. So I don't know if you have tried to source a strategy before, a lot of things that I used to do, and they worked, don't get me wrong, as you can kind of go on YouTube, and you can find different people who have different strategies. This guy is actually amazing. I'll talk about him later, but you know, I'll go and watch different YouTube channels. And from there, what we can do, I'll just give a quick example, that we can actually grab the YouTube video, okay, and let me just dive in here. And we can do something called study strategy. So this is a skill that I've developed, which inside of Cloud Code familiar with skills, basically it's a package of Python files, package of markdown files. But the point is there's a process or an SOP, or we could just call it a recipe. So there's a recipe for how we can extract information from this YouTube video, and all I got to do is do forward slash study strategy, and it will go ahead and do that. It will do the recipe. So right now it's going to download the actual video. It's going to get the transcript from the video, and then it's going to do some more research. It's going to take screenshots from the video. There's a whole big process that it's going to do. And then from there, it can turn that into a strategy. Okay, so it's going to analyze the criteria of the strategy and things like that. Now this is a great way to get started. You know, like I said, we can use YouTube videos. But when you think about what, where do the professionals get their strategies from? And they don't get them from YouTube, where they get their strategies is they actually most of them look through research papers, okay? And most of them look specifically in the social science research network, where you can find all these different trading papers that go through research and how they found different edge in the market. So when you think about it, this just makes so much sense. Why would we not go to the first principles analysis? People who are literally doing research, doing a PhD on this, rather than watching some YouTube video, that's usually some kind of secondhand knowledge. It's not necessary. It's more like analogous thinking, but this is, we're actually getting to the source of the information. So what we can do is we can go and we can study these papers, and of course I'll show you we can actually have an AI agent study the papers, and we can extract the main ideas from these papers. Now, what we want to do is not just copy one-for-one the trading strategy. So in this one, for example, is talking about inter-day momentum, opening range breakouts, and they concluded that opening range breakouts work specifically with these criteria, okay? The high of the 930 to 10 o'clock range. And with a stop at a 1 to 2 hour profit, flat by 1530, okay? And then a long only beats long and short, okay? Now what we can do from this is we can of course turn this exact strategy into an AI agent, and I'll show that in a second. But what's more powerful than that is actually trying to understand the fundamental reason for the opportunity in the first place. What is the principle behind this actually working? And it turns out there's an actual reason why, and it's essentially the imbalance of the market that happens overnight, where you can consider it like a bunch of traffic is built up, people can't trade overnight, so a lot of the orders get pushed right in the morning. So there's a principle behind it, okay? So they've also found this another paper, VWAP trend trading, where this was actually quite simple. It's pretty amazing how simple this is. But one minute close above VWAP, you go along, one minute close below, you go short from the session open anchored VWAP. And the crazy thing is that this is the return of that strategy. It was like 641%, and this is the asset QQQ, fine hold. So pretty insane. And the reason why was because there were a lot of institutions that were using this algorithm. So you could just piggyback off of what they were doing already. So there's, we can look for the underlying principles, okay? Here's just one last one I'll do real quick, post earnings announcement drift. This is interesting, and this has been around for a very long time. After earnings come out, if there's a positive surprise, then the stock will obviously have that like gap day on the earnings. But then it will drift slowly up over the next 10 to 60 days. Why does that happen? And it keeps happening. It's been again, it's happened for 60 years. You'd think why doesn't this get arbitrage away? Well, the reason behind it is because there's a structural reason, there's a constraint, and that's what we want to take advantage of. This isn't simply a informational advantage, is a structural inefficiency in the market. So for example, the reason why is because, well, if you have lots of capital coming into a stock or an equity in this, whatever it is, and it's a lot of institutions want to get into this trade, they simply cannot buy their entire position at one moment. They have to spread out that trade. There's a structural inefficiency in the market, which you can capitalize on as a trader. Maybe what we can do is say, okay, now I have a bias about this potential, this asset. I know it's going to drift. So how can I trade that now? Maybe I can do VCP setups on it and trade breakouts or whatever it may be, right? So we look for not just the trading strategy, but we look for the why behind the trading strategy. And once we understand the why, we can then diverge into many different ideas, okay? So again, this is almost like we take the entire strategy or the paper and we converge into a why, and then from the why we can diverge into many different possible strategies, okay? So we have convergent and divergent thinking. Now, we can go and read all these papers, but obviously this can take a really long time. So let's figure out how we can use AI agents to do this for us. All right. So I'm going to go ahead and do a quick example. Here was it's studying, still studying that previous video. I'm going to stop that and I'm just going to open up a new cloud code here, open cloud code. We'll see a fresh one. And what I'm going to do now is I've already pulled a bunch of research papers, but you can literally ask Claude to search SSRN and you can get a bunch of papers. I'll just pull up a few here, okay, here's several different papers. So you're going to get these PDFs, basically, when you ask Claude to do this research, and you can have it search in many different places, I'll just pull up the actual source file real quick. And when you have a PDF, it's a little tricky because, you know, we can't, it's not exactly like just, Claude can't read this 100% right away. So what we have to do is we do study strategy, same idea, and then I'm going to go ahead and copy the path. And I will just let Claude know exactly what I want it to study. So it's just literally the name of the file. And now it's going to go ahead and study this document. And what it's going to do is it's actually going to create a little folder, it's a little packet of information, and inside that packet of information, it's going to study that strategy and it's going to create images, it's going to take screenshots of every single page, it's going to try to extract the text from that PDF, and then it's going to come up with a folder of the strategy itself, and it's going to have many different files that explain in a lot of detail exactly how the strategy works, okay. So we go from a research paper to a broken down file that we can then use for creating agents to trade, right, so let me just close this. So I've already done this, I'll stop this, and we can just look at a couple of examples. Here is the strategy, the paper that we were looking at, here are all the pages, just like I just said, it will actually take an image of every single page. So then we extract all of that, again, the skill just does all this for us, and that's the beauty of building skills and cloud code. If you're not familiar with how that works, I'll show you in a bit. And then we get this strategy folder, and you can see we have all of these, this nice documentation of exactly how the strategy works. Now of course, I'm not going to go ahead and read all these pages, we don't have to do that, but the point is the entire criteria, the entire strategy is broken down for now cloud to understand. So so far, we've used one skill, right, we use study strategy. Now I'm going to show you another skill we can use, just hold this up, okay. So we used the study strategy skill, and we got, so forward slash study strategy, and we got this packet, this folder, right? Now I'm going to do this pretty much the same process. Now I'm going to do something called forward slash, and it's called create, I'll just show you here, and do forward slash create discretionary agent. So what is a discretionary agent? Well discretionary agent is an agent trader who's going to follow a strategy. Now it's agentic, meaning it's going to spawn as an agent, and then it will follow that criteria, it might go and do research, it might study the news, it might look up some charts, it might go and pull some data from different data providers, and then it might actually take a screenshot or, you know, render charts and look at it. So it's going to do whatever is required in the strategy, it's going to follow the criteria, the same way a human would, it's going to go to websites, look up things, study different, whatever you wanted to do as far as you can imagine, it can basically do, it can compare different assets, it can, you know, scrape data from different websites, whatever you want to do. So it's fully agentic, fully able to follow a process. So this is not an algorithm, this is not an algorithm, this is an agent that's acting like a human trader, okay, and how do we make that? Well, we have a skill that does all that for us, now there's a lot of intelligence packed into this one skill, but the beauty is once you create something like this, which I'll show you how to do, then all you have to do is just run this. So now I'm going to go ahead and just point it at the folder that has the strategy documents. So actually I'll just pick the strategy folder, and then I'll just paste it, the same exact thing that you just saw me do, I just, I'm just pointing the agent at the folder, okay. Now this is going to go and do a very long process, it's going to build out all the criteria for this strategy, it's going to test the strategy, it's going to have multiple agents go and verify that's able to pull all the information properly, then it's going to build it into its own skill, and it goes through this very long chain, but the beauty is that you don't have to build that chain, Claude will build that for you, right? So that's what this is all about, learning how to use these skills to package up information so that we can then turn them into agents. So here's just a quick example, I'll show you, here's one of the agents that is running that I just ran earlier, I'll run it later just in more detail, but just a quick little screen, this one's called the value investor, and I just do the same exact thing, VIC, I run it like I just showed you forward slash, and it will do the entire process and it will give us trades just like this. And I'll show you later how it's connected, I can connect to my broker and just instantly take these trades, I'll show you, but we'll get to that, but I want to show you the actual trade log, so here are some trades from this value investor, so these are just some of the positions that it had, these are 12 positions right now, 66% win rate, this is the cumulative percent, if you just add all these up. So a really nice, you can see the losses are very tiny compared to the wins, so a great trading strategy that I've been using very consistently, very happy with it, and the beautiful thing about this entire strategy is that I don't have to do anything, I literally will just go, in the morning, I can run this, forward slash VIC, and that will just run the entire process. I have other agents that I'll talk about, insider, scout, there's several discretionary agents, that's what I like to do all the time, I'll build new discretionary agents, here's the overnight agent, there's all kinds of agents, here's the earnings agent, here's the triple pullback agent, and how do I get these? Well, these are all based on research documents, and I like to use YouTube videos as well, but just like the process you just saw, I'll pull lots of research, turn them into agents, okay? Now those agents will start running for me, then I can track their trades, then those agents can see what's working, what's not working, and it will create a feedback loop, just like a regular trader does, these agents work the same way, so they'll use a feedback loop, and they will improve their trading, and they journal every day, and then once you see an agent that you really like, it's performing really well, then you can start putting more size, and you can start trading that agent. Of course, we're basically paper trading, watching these agents perform, then we can start stacking them together as they do better and better. So that's the whole idea, let me just see if I have any, my charts are open right here real quick, I don't think I have them, okay, anyways, let's dive in, let's see, I just kind of want to show some of these, but I'll get into kind of just some more details now, if you guys have any questions, let me know I'm trying to answer at the end, but today we're going to be talking about how to build a team of AI trading agents in cloud code without having to know how to code, as you saw there, I didn't have to dive into all like a bunch of code or anything, I simply had to be able to, you know, write in plain English in cloud. So and I'll show you, we're actually run some agents, we'll run some more agents, and we'll pick some trades for tomorrow, and I'll show you actually placing those trades. So if you stay to the end of this, I'll send you that study strategy skill so that you can point it at whatever kind of file or research that you have. Just make sure you let me know that you're still here in the chat, and I'll send it to you later. All right, so there's a brand new way to trade, AI trading agents built in cloud code. Now this is brand new, this did not exist 18 months ago, okay, nobody is really using this. People are starting to catch on, but this is very early, and in five to 10 years, or not even three to five years, this is going to be the way everybody trades, but you are early if you're learning this now. So here's my big promise to you, you can build a team of AI trading agents in cloud code that trade for you without you having to know how to code. All right, it's a very simple process, as long as you're willing to learn, this is something that anybody can do. And when you do this, it's like you hire, it's like you're hiring the best professional traders there are the very top elite traders, but they're working for you 24 seven, they never get emotional. They're always watching the data and you don't have to pay them. You don't have to manage them. You don't have to do the work. You can just clone as many as you want, just like I just showed, we're cloning those strategies. You can also take professional traders, like for example, here's Martin Luke, 969% return last year, and he does many, many interviews talking about exactly what he does, his strategy. He's very generous with his information and you can go and pull this, those YouTube videos the same way I just showed you, give them to the study strategy skill. It will create an entire document packet of how his trading strategy works. We pass it to the discretionary agent and that turns it into a trading agent that we can run all the time every single day. We just got to click a few buttons and it's running for us automatically, but we can do this with any kind of trading agent. And of course, we can then, those agents will track their trades. So we can just see their performance, we can see their trade log. So we don't have to guess that if this is going to work or not, we'll have proof right in front of us. So before all of this, there were just algorithms, right? Now we have intelligence. So the old automation could only follow rules, it was a number crunching calculator, right? But now we have agents that can recharge, read the news, they can weigh setups, they can reason out loud in plain English, right? This isn't some AI black box. This is a large language model that you can see exactly why it's taking the trade and you have transparency. Okay. So just a bit on me. My name is Mike. I am a robotics engineer by trade. Now I run my own business. And I wrote my thesis when I was at university on a modeling financial market, choosing mass spring systems. So I've been interested in trading and quantitative analysis for a very long time. I was joke like over the last 10 years on pretty much every vacation that I've been on. There's a moment where I'm like in the hotel room coding up some new strategy when I should be having fun. It's just like, I love this stuff. I can't get away from it for better or for worse. It's just something that's a passion of mine. So I've been doing this for a very long time. And that's why when, you know, AI agents came out. I was so excited about the opportunities because with trading algorithms, they, they work and hedge funds use them. But that's also the problem. Like they're very difficult to find edge. You can imagine if you have hundreds of millions, billions of dollars of compute trying to solve the same problem you're trying to solve, well, it's going to be very difficult to find an edge. Right. Now again, they exist and especially on longer time horizons, there's even, you know, better edges with algorithms, but ultimately it's a expensive and difficult and slow game to play. And it's been arbitrage or wait, a lot of that edge has been arbitrage or wait, because if you can just have a computer, solve it for you, then it's just a game of who has the most compute. Now, here's an example of an algorithm. If you don't know exactly what that means, it's essentially just a set of if then conditions. If the price closes above the moving average, buy it. So here's an example, price closes above, boom, we entered the trade and then price closes below it. We exit this case. It worked great. Now it works until it doesn't, right? It only knows this is all the information it has. So if it's a choppy scenario, you're going to get chopped out. And then obviously this is why algorithms work sometimes, sometimes they don't because it only has a very small piece of context. Okay. Now, the next step after algorithms were large language models, now we had something that we could actually do a little bit more with and just a calculator. Large language models were, you know, almost like a word calculator, if you will, instead of a number calculator. And maybe you all did this. I know I did when chat GPT first came out and it started allowing you to put images in. I would put the image of a bunch of charts and say, like, should I take this trade, right? And you if you've done that before, you probably learned that's not really the best way to do this. And I was trying so hard, I'm like, there's got to be a way to, you know, use chat GPT and you know, give it information and figure out, get some edge doing that. And I tried everything. I remember when the API came out, I spent like hundreds of dollars sending all these images into a chat GPT and trying to back test it like that, and it was just really expensive and slow. So I was like, man, what is, what is a better way to do this? There's got to be like, what if I used an algorithm and chat GPT, right? Well, if I use an algorithm and the large language model. So basically I was trying these different things and I was realizing that I was doing it all wrong. I kept feeding chat GPT or the large language models, Claude, right? I kept feeding it just these numbers, like price volume indicators. I was giving it charts. I was giving it images of charts, but that's at the end of the day, it's really just a picture presentation of the numbers anyway. So I wasn't really, you know, taking advantage of the real power of the inference of LLMs of the large language models. I was really just asking it to do arithmetic. I was asking an analyst, a reader, the best reader in the world to do arithmetic. It didn't make sense. So this is what I was doing wrong. This is what I see most people do wrong is they think about it like a calculator. It's not a calculator, right? We've had calculators for so long. If you're going to use a large language model like a calculator, you're going to get the same results as if you were just trying to create algorithms, right? So it's the other thing that like an analyst, an analyst that's able to make good discretionary trades that are able to weigh different things, not just the numbers, but weigh the qualitative situation, have situational awareness about the trade, right? So that's what this is all about. It can, an algorithm, right? It can't do these things, can't read the news. It can't read the filings. It can't weigh the macroclimate. It can't know why a stock is moving. It knows that it is moving. It just doesn't, it doesn't know why it's moving and it can't change its mind when the reasons break, right? Can't say, Hey, I have a thesis and now it's invalidated. It's a, it's a very simple process, but with an agent, we can do all these things. So this is essentially what happened. We had this world of technical analysts, all making writing code and things like that. Then we have this world of the fundamental analysts. They're doing the reading, looking into the fundamentals. And these two worlds never really collided, at least as a retail trader, it was really difficult to do both of these things and get, and get really good at both of these things. But once AI agents came on the scene, we had finally a way to automate, not just the technical analysis, but the fundamental analysis. And we finally had this pairing that we simply could never build with, you know, automations before. So this has opened up brand new opportunities for the retail trader, for people like you and me. So my first breakthrough with AI agents was when I realized, okay, I got to somehow combine the algorithm with the agent. So I call this the supervisor. And basically, it's where we have the same process, we have an algorithm. Once we cross that, in this case, moving average, we don't just buy it. Okay, what we do is we tell a supervisor agent to now inspect this chart, to inspect the data, to inspect even the broader macro environment, to have all kinds of additional, right, analysis that gets paired on top of purely the algorithmic triggers. And now we have kind of the two worlds coming together, and it can say, hey, you know what this great, this trade has a great, great of B plus, take it if you want, but maybe use half size. Okay. Now, then when we have a trade like this, where, you know, our algorithm would say, all right, let's go ahead and enter the trade. Now this scenario does the analysis again, but maybe it sees, you know what, there's some red flags here. This is a C set up. I would skip this one. And then that's how we can avoid some of those mistakes that the algorithm would have made alone. Okay. So this is where we start pairing the two worlds together. That was step number one. Now, step number two, the next breakthrough was when cloud code came out, and we didn't just have an LLM anymore that we could just kind of send like a little packet of information and get like a response back. Now we have these agents that can do lots of work for many minutes or hours even, right? And now it's not just one little snapshot point in time. It's actually this agent that's making decisions. It's able to get the chart data, go ahead and do research, go look at the economic data, read the news and place orders and manage the trade. We have this full system now that just did not exist. And that we're like on the edge, if you're learning how to do this. And then of course, we can kind of take it to fully managed trades where you have that AI agent, not just making the decision, but then it's also spawning after alerts and deciding, hey, should I change my stop-loss, should I trail my stop-loss, should I change my take-profit is actually able to manage the trade as well. So we go from entry, we're basically scanning the market, determining our entry and then managing the trade, the full system we can now do with agents. And here's just some examples of random ones that I'll show you some more later. But as I've talked about earlier, the insider scout, it scrapes today's SEC filings, it checks every open market buy. It studies the CEOs on the board, it weighs whether the size of that, of those insider buys, right? Because this is for like when executives purchase their own stocks, it weighs, is that a meaningful purchase and it hunts for this week's catalyst inside that stock. So it's trying to look up all these confluences. And then on top of that, it reads the chart, looks for confirmation and then grades those setups. It'll be the value investor that does a process where it's looking at what are some of the top investors buying right now, and then it digs through the balance sheets of those companies. And it looks for companies that are structurally cheap that really have no reason to be priced where they are looking for basically value trades. And then it looks at the technicals and looks for entries that we can take today. Okay, these work tremendously so far. I'm very happy with them. And again, this is because we're combining these two worlds of technical analysis with fundamentals. And then we have different agents like I talked about where we can have an agent that is using the same process of a professional trader, the Martin Luke pullback system, and we have all his criteria that we can have an agent to. Okay. When you're first getting started with this, I know it can be a little overwhelming. It can feel complicated. And it's like, imagine I just took a bunch of Lego pieces and threw them on the table. And I was like, okay, I want you to build this house. You'd be like, what the heck am I supposed to do with this? But if I gave you a manual and said, here's step one, here's step two. And here's how you build the, you know, the sub components and eventually you can see how you get to this. You're like, okay, that's actually not that hard, you know, like I'm sure we've all built Lego Legos before, right? Once you have a manual and you have the steps, it's actually pretty easy. And once you have that final product, that final piece of beautiful architecture, I like to say, it's quite satisfying. And that's what I love building. I like, I love the process of building these agents because we go from, Hey, what's this idea? What's this strategy? What's this criteria? And we build it down all the way into this little slash command, right? There's one command that we can run every morning that will just start monitoring the market for us. So we'll start looking for the trade setups that we are interested in, right? And it's really that simple. And now they do all the analysis for me. They manage my portfolio and, you know, I'm, I'm for the first time, like consistently profitable. And the ironic thing is I spend near zero time trading, like I just, I spend my time because it's fun building the agents, but I don't, I don't spend time trading, right? And that's the, that's the best part. I can spend my time looking for edge. I can spend my time, you know, doing research or having the agency research with building agents that are able to do the research. And then they just run for me. And now I'm just building up this portfolio of different strategies, ideally they're uncorrelated strategies. I'm able to stack all these different agents. But I don't have to, I'm never looking at a chart now. The agents are doing all that for me, right? So that's what makes us so much fun. That's like where trading is going with the think of ourselves as portfolio managers. How are we managing this, our capital, we're not, we don't have to be the player on the field. We're more of like the coach, right? Putting the roster together. So we'll do a couple live real quick. I know I showed some earlier, I'll just, you know, do some quick demos. And here are just some more examples, sector rotation breakouts. This one, what it will do is it will rank the sectors, the 11 sectors and it finds where the basically picks a top three by money flow, scans for breakouts, and then it scores each one, and then it builds a watch list for me. Okay. The value investor, one of my favorites, as I mentioned earlier, we already kind of talked about this. It looks at the looks of what some of the best investors are buying. It looks for a low priced earnings ratio and a low price to book value. And then it comes up with from first principles, what are the best potential options for today? All right. Then we have the insider scout. I don't know if you guys are familiar with Open Insider, just go real quick. It's down today. Okay. So Open Insider basically is a website where all of the transactions from executives and things like that are getting posted. So we can see who's purchasing their own stocks. This is kind of like insider trading, if you will, but it's disclosed. So then we can go and have an agent, you know, pull all that data. There's not even an API that agents actually scraping that data is able to do things like that. Then it's able to study each one of those companies that look interesting and goes deep into, again, their fundamentals, the executive team and things like that, and comes up with a grade and gives us its studies at chart as well. And if there's a catalyst behind that move, and then we also have other things like liquidity agents that can study and see the liquidity, can pull liquidity data, look for opening range breakouts, you know, whatever you're trading, whether I know I've been talking about some equities. Obviously you can do this for pretty much any asset class, it's all the same idea. As long as the agent can pull data, can, you know, study the chart, do research, which all the agents can do, then you can do this for anything. So here's just a quick example of the opening range breakout. Find some breakouts, looks at the heat map of the liquidity, and then it does some calculations in terms of which are the potential best trade setups, and then it gives you a ranked score. So I'll go ahead and really quick just do some examples here. Okay, so I'll run this, let's do this, see. Here's just a quick demo while we're waiting for some of that. So this is what it will look like when you're running them, and I'll just run these. They take a few minutes to run, so I don't want to bore you, but I'll, here's just a quick demo. Basically, we'll start getting trades populating as they start to see what potential trades are for that day, and then we can get something that looks like this, however you want to see your trade setup. You can have it, you can see the grade. So here it's saying this is a take, it has four out of five stars, and then we can see the chart, and we can also see why. Why is this a good trade? So it's giving us in plain English what the main reasons are for its decision-making. We can also see, you know, why it's passing on certain trades, right? What was not good about this trade? And of course, you can see in the chart, it can give us all kinds of information, and you can set this up, however you want, you can completely customize this to your trading style, and we can have, you know, we have different, here's just a bunch of different agents that are running, and we can see their different strategies, and again, why they pass on some and why they took others. So let's go ahead and I'll just run some of this. I'll go ahead and do insider scout, and just a quick note, it's always good to label your chats, so it's very easy to see what's what. Okay, so these are running live right now. I ran this a couple of minutes before the call, just in case, because I know this, this takes a few minutes again, so I'll just jump to the point, and we can see the final right list. So it does all this work, you can see here it's reading the PNG files, in other words, it's taking screenshots of the chart, it's doing all this research, searching through the web, pulling in all this different data, and again, actually looking at the charts and making its analysis, and then we have our ranked list, okay, here's our A tier trade, Uber, CEO made a big purchase, okay, our next ticker, RSG, and again, this is for educational purposes, this is not financial advice. Now that I have Uber as a clean A, and we have the reasons why, I'm going to go ahead and say place, trade your orders, it's just the broker that I use, and I'm going to go ahead and say enter Uber, and you can then give your parameters, in this case, I'll just say max risk of, let's say, $250, okay, as my R, okay, so now I can just place that trade. Now if I want to place several trades, I can pretty much do the same thing, there's only two trades here, so I wouldn't, and I really only like this A, I don't want to take this B, but if there was, let's say, five trades that I liked, it's the same process, I would just say place, trading orders, I would say enter, top five trades, and it would take the same amount of time, it's like you could instantly place your trades, no matter how many trades there are, it's really satisfying, okay, cool, so placing that order, let's see the value investor, still running here, see if I'd written it earlier, okay, so we have a couple trades here, here we can actually see the trades, I think that I was looking for, let's see, let me go ahead and take this trade as well, so I'll just say forward slash place, trade your orders, you HS, and I'll say max risk, let's do again, $250, as my R, good, and there we go, so I'm entering those trades, so it's really that simple, okay, like as many agents as you want, you can run them, they can do this for you, you can have them working, you know, kind of like, like we're doing now just once a day, or you can have them running throughout the day, however you want to set that up, so it's really that simple, as long as you can do that, open up Cloud Code and run a command, then you can do this, okay, now I want to be clear, like what I'm showing here is, I trust these agents, okay, I, you know, been trading these agents, I know their performance, so I'm very happy with just letting them do this, and that doesn't mean you have to do that and you should not do that when you're getting started, okay, of course, when you're just getting started, you're going to use it more like a co-pilot, what that means is, you'll have the trading agents scan through many different stocks, go through the criteria, and just like you saw, it gave me like a ranked list, now you can then personally go and study the stocks yourself, you can personally go and look at those charts and make your own decision, okay, so you don't have to just do what I did, automate it like that, you can use this as a way to filter your trades, so now instead of having to look at 100 charts, right, you can just look at the three that matter, and you can know, look, the technical analysis already done, fundamental analysis already done, I have the reasons why this trade is good, I can see if there's a catalyst I can see, all the potential principles behind what makes this a good trade set up, now I can make my final analysis, so it's kind of like the 80-20 principle where you can just do the most important parts, and as I mentioned, of course, we can then turn that into a managed trade, so once you enter, then the agent can still take over and manage this trade from there, okay, the big idea here is that it protects your attention, your attention is your most valuable asset, so the agent watches every few seconds, and it can push, you know, important things to you only what matters, so you don't have to spend your time staring at the charts, it's watching the charts for you, and you can just spend your time on the best setups, all right, so that's my main idea, now we can back test some of these agents, some of them are more, the more complicated the agent, the more we're going to focus on just forward testing it, and doing a forward loop where the agent just gets better and better as it journals, and it sees what worked and what didn't, it will just improve itself, but other agents, if it's a more simple agent, if we're able to package that agent up and just take a screenshot, like I showed you earlier, like the supervisor, supervisors are less complicated than fully full agents like I just showed, so there is a way to back test a supervisor agent if you want to do that as well, so then I have a skill for that if you were interested in learning about how to do that, then I'll show you how to do that, so you can back test the agents, but the main idea is that we're going to build agents, we want to forward test them, and we build a real trust with them because they're going to paper trade, and we're going to actually see the results, okay, so do you need to be technical? No, as long as you can do what I just showed you, you can run a command like this, then you can do this, okay, you just have to have a learner's mentality, you just have to be able to be enthusiastic about learning cloud code, and I promise you you can learn this, I've had people that were my students that knew nothing about cloud code, one of my friends was a police officer and he didn't really use a computer that much, and we sat down for an hour and he became like a master at cloud code, now he's building all kinds of things with it, and just some other students we have, you know, younger people, older people, people who said, you know what, I don't think I'm going to be able to learn this, and now they're, you know, impressing me with all the different agents they're building, so it really is possible to learn, you just have to, you know, take the time, but I break it down just like the Lego pieces, Lego pieces all over the place will feel confusing, but if you are willing to just look at the manual and follow the steps, it's really not that hard, and it's really satisfying when you get your agent to a point like this, where all you got to do is just run it every day. All right, so we went through, showed some setups, will this work for me, some people kind of question like, well, if I have an agent that's running, like what if I have prop firms and things like that, so this, you can use it like a tool, okay, it doesn't have to be automated at all, and on the other end of the spectrum, it can be completely automated, just what's best for you, now if you're using like prop firms and things like that, then again, you can just use this as a tool, okay, so you can have agents that are connected to your broker, or you can just have agents that simply alert you, okay, you get an alert on your phone, and it says here's a trade setup, check it out, and then you can make your decision, you can place a trade manually, so you can be in as much control as you want, or as automated as you want, and here's just an example, like you get an alert, it says here's a trade, and then you can go and check it out for yourself, like just like a regular tool would. All right, so it doesn't matter, you know, who you are, what you trade, whether you trade equities, futures, options, cryptoforks, it's all the same principles, right, we're just building an agent that's going to trade like a discretionary trader, it's going to look at charts, it's going to look at fundamental analysis, it's going to do quantitative and qualitative analysis, and come up with decision and manage the trade, okay, and that's pretty much all trading. So again, if you're using funded accounts, it can help you pass challenges, it can help you make better decisions, right, it can help you find better setups, right, so that's a big idea here, and it can watch, you know, the rules for you, and you can watch for alerts, so it can be like your co-pilot, again, if you have, you know, I'll talk about this later, but if you have prop firms that allow automation, then of course, then you can just kind of use it to help you automate trades as well. Okay, so we kind of talked about building one agent in the process of that, but that's not the goal, okay, that's where we start, but if you are familiar, have you, if you ever heard our Ray Dalio, he built Bridgewater, and he is one of the best hedge fund managers like in the world or he was, he's retired, but he always talks about the holy grail of investing being an uncorrelated, diversified streams of investments, so you want to have at least his number is seven, you can have at least seven uncorrelated investments or trading strategies, then that is how you can significantly reduce your drawdown while maintaining your returns, and that's really the entire game of trading. We want to have good returns and we want to minimize the volatility of those returns, and the key to doing that is you need uncorrelated strategies. You don't want one strategy that is trend following, and then another strategy that's also trend following, that's basically the same strategy, right? So we want uncorrelated strategies. So here's an example where we have maybe one equity curve goes up and down, the other one kind of does the reverse, right? And when you add up all these curves together, you end up with something that looks really nice and smooth. This is the composite equity curve. This is what your actual equity curve looks like when you have many different strategies working for you. They don't all have to be perfect. And that's what took me so long to figure out. I was always trying to build the perfect strategy. I spent years testing, trying always trying to get one strategy to be amazing in every market environment all the time. Like that's doesn't it's not reality, but it doesn't matter. I realized it's so much easier. Like this game actually becomes easy when you realize, Oh, it's not about having one strategy. I just need to have multiple strategies that all have some edge and all aren't correlated so that when one's not working, the other ones are working and vice versa. And the main game is just how do I make my overall portfolio a smooth equity curve? And this is how the professionals do it. So I'm excited to show you something. Can I show you something that I've been building? It took me a long time to put all this together. But I put it into one guided program. It's 30 days where you and me build your first real agent together. So it's called the trading agent accelerator, where you build your first trading agent in 30 days. And here's exactly what we're going to build together. So in the first week, we're going to help you find a strategy. And we're going to test it to see if there's any just initial edge through some back testing. And then from there, we turn it into an agent. Okay, so we do the process I just showed you. I'm going to give you all the tools. I'm going to give you the infrastructure. So it's kind of like I'm giving you the Ferrari. It's already it's already been built. You just got to learn how to drive it. But you don't you don't need to know how the engine works, although I'm going to show you how the engine works. So I have, you know, all of the trainings that say, Hey, here's what's happening underneath the hood. But if you don't care, here's how you drive it. So you can get started right away. But as you learn more and more, you'll be able to do more and you can, you know, understand a little bit more about how the car works. So we're going to build the agent. Then we're going to start forward testing it. We're going to see the actual trades live. We're going to get it journaling its trades. We're going to see the feedback loop. The agent will get better and better over time. And then when you're comfortable with it, you can start actually going from paper trading to real trading, again, at your own discretion. But the point is you'll see that you'll have proof you'll be able to see, Hey, this thing is working or if it's not working, we'll build other agents, right? We're going to keep iterating. The point is that you'll be able to see proof before you have to take any risk, right? And then we automate that process. And the next step and the last step is we stack them. So we have one agent that starts working. Well, now we get the next one, right? And we want to start finding more more agents that are all working and ideally, they're uncorrelated. Does it make sense to have agents that have this have a correlated equity, equity curve? We want them to have uncorrelated equity curves. So again, real quick, first step, we're going to find that a fine setup. We're going to help you find an edge and you're going to become fluent in cloud code. So I'm going to walk you through fully understanding how cloud code works. We're going to break it down. I have a background in robotics in your system, system design, as well as software engineering. So you get kind of a professional perspective, but I make it really simple to understand. So you know that everything you're building and everything you're getting is up to the best practices. And I'm going to teach you all of that again, in one hour, you'll be fully able to start building things. And by the end of the first week, you'll feel like a cloud code expert. Okay, then we're going to pick your we're going to pick your strategies, we're going to start back testing them. And then we're going to prove your strategy works by forward testing it. We're going to actually build the agent, we're going to see it journal, we're going to see its trades that is taking, we're going to build trust with the agent. And then when we're ready, we'll go ahead and we'll actually trade it live, we'll get the trade log, and then we can automate it, right? We can automate that trading system. We can get either alerts on your phone, or you can connect it to your broker, if you want to do that, and you can actually have it trade automatically. And then we stack multiple agents together. Okay, that's the whole idea. That's a 30 day trading agent accelerator, four week system where I'm going to be there coaching you along the way, you're going to get my, again, the systems that infrastructure and give you the skills that you just saw, where it's as simple as forward slash xyz forward slash backtest forward slash supervisor forward slash great discretionary agent study strategy, you're going to get all that so you're going to have the infrastructure. And then you just have to learn again how to drive the cars, we're going to do the back testing, the forward testing, the autopilot, that's all simply commands that you'll be able to get and start using right away. We also focus on prop firms. I know a lot of people are interested in that. So we do take time to go through, have your interest in futures. We show you how to build agents specifically for that. We talk about the different setups that you can do for things like that. And of course, this is going to be building live with me. So there's a live call that you'll get on once a week is recorded, of course, where you can ask any questions that you have. And also, there's a discord group. There's a community of lots of people who are, you know, passionate about this, we're all building. So as soon as you have a question, you put in that group, people will answer use a really positive great community, and you'll be a part of that. And of course, we're going to talk about the unstorrelated stacking roadmap. We don't just want to build one agent, right? We want to build multiple agents. That's the whole idea here. So that's what we're going to do. We're going to show you how to build agents that are not correlated. Okay. So that's everything. Here's everything one more time you're going to get 30-day trading agent accelerator to value $2,997. The backtest harness, the data, the sanitization skill pack, where it's basically we make sure you're able to backtest in a way that doesn't cheat. It has no look ahead bias, right? Because the whole point here is we need to make sure the backtest is working properly, value there $1,500. Then the forward test co-pilot system, where we start testing it, that we see the agents start trading, you're going to get that software in that package value there of $997. Then the auto-pilot deployment kit, we're going to be able to turn these agents, make them auto basically on automated system, value of $1,500 in the prop firm agents. Again, we're going to go through all the different agents, how to build specifically for prop firms in those setups, a value there of $1,500. And then you're going to build with me. So you're going to get me on live calls and you'll also be able to ask me questions in the Discord. We have a separate specific channel for weekly questions where you can shoot a lume video, share your screen, I shoot a lume video back, share my screen and help you walk through it. And then, of course, the uncorrelated second roadmap, total value of $997 there. So all that's together, valued at over $10,000. Now to date, the price is $2,000 to join this phenomenal price. But on this webinar, you can get it for 50% off or $997. So you can join the trading agent accelerator today for $997. You can just go to alpha agents.com forward slash go. And I'll actually put the link in the chat because we have a special code. I think if you go there now, it will be that price. So let's see, I'll just put this link in the chat real quick for today. So you can go into the chat right now. You can see that just try this real quick. So actually, if you go to alphaages.ai forward slash go and you scroll the bottom, if it says have a code here, you put 0 9 1 0, which is today's date and apply that. And then you can get access to the 50% off. And again, I also just put it in the chat. If you just go to the chat, you can go directly to the page. But if you go to alpha agents.ai forward slash go, you scroll the bottom where it says enter code, you put 0 9 10, which is today's date, quick apply. And then you get access to that. All right. So let's see if any other questions. So I'm going to slow down and just make sure I answer everybody's questions here. Some people, you know, I think, well, hey, do I need to know how to code? And you don't need to know how to code. You just need to be willing to learn to load code, which is not not coding. It's just learning how to use God code and a willingness to follow the process to run an agent. You just type forward slash the skill that you're going to run, right? The agent does all the heavy lifting, you just have to direct it. Okay. What if my prop firm doesn't allow automation, we kind of touched on this, then you don't have to automate it. The agents can alert you when it has a trade. And you can see the reasoning and you can place it yourself. And that's kind of what makes this a tool rather than just a fully automated system. If you want to do that, of course, you can kind of use it as a copilot like we talked about. How do I know that the agent actually works? Well, you don't have to trust anything. The whole point is the agent is going to place paper trades. It's going to journal. You're going to have a software where you can see the agent journaling its trades. And then you can see the returns and you can see how the agent is improving itself. And when you see an agent that's doing really well, then you can start considering, okay, let me trade that one live, right? But you don't have to do that until you'll have the full log of the trades. Okay, what happens after the 30 days? We get to keep everything, you get to keep your agents. Of course, it's all happening on your computer. There's going to be cloud code on your computer. You're going to have access to all this. And one of the really cool things is as you go through this process, you're going to learn how to build things like, well, maybe there's a certain indicator I really like, and you'll learn how to use cloud code to have that indicator. And people in the program oftentimes end up getting rid of so many subscriptions because they realize they can just build pretty much everything that they want for all their trading. So it ends up saving them a lot of money for subscriptions. And by the way, this is not a subscription. It's just a one time payment. Alright, so you can stop staring at charts. It's time to build a team that trades for you. You spent years trading by hand. I know I have glued to the screen, fighting your own emotions. But now that completely is no longer relevant. We don't have to trade with emotions anymore. We can have the agent doing the analysis, managing the trade, and making those decisions for us. We are just deciding what strategies are we deploying? Are they uncorrelated? Where are we finding our edge? How are we sourcing our edge? How are we testing our agents? We become more of the portfolio manager. And in 30 days, you're going to learn how to build your AI trading team that's going to do the watching, the reasoning, and the work for you. So now it's time to start stacking those agents. It's not just about having one. You want to have a whole team of agents, you know, one agent becomes a team, and then a team becomes your fund. You're a fund manager. Now I tell you have to think about this is the new way of trading. We're no longer have to stare at the charts. We now we have to build out our roster of agents. So if you're interested in this, go ahead. If you finally want to stop trading with emotions, you finally want to stop having to stare at the screen all the time. If you finally want to have more consistent trading, then you have to learn how to trade with agents. This is the number one skill for traders starting this year. It's going to get more and more advanced. There's going to be more and more things that are going to give you edge. This is going to be a moment in history where retail traders are actually able to compete with institutions now. This is what institutions do. Just like I just showed you, they will go and they used to study strategies like this. They would look at papers and they would study and they would have a team of people who would source these ideas. Then they would turn this strategy into code. And people couldn't do that before. The average retail trader just couldn't keep up with that. Now we can have an agent that's able to study a hundred different research papers and test hundreds of different strategies all at night while we're sleeping. So now we can finally compete. And this is the time to do it. And this is how you're going to learn how to do it. So go ahead and join. Go to alpha agents dot AI forward slash go. And then you can just or it's in the chat. You can just click the link in the chat. But if you do go to alpha agents dot com forward slash go sorry, it's alpha agents dot AI keeps saying dot com. It's alpha agents dot AI forward slash go. And the code here is 0 9 1 0 0 9 10 September 10 apply and you'll be good to go. All right. So if there's any other questions, let me know if not, maybe I'll show a couple more demos, but I think we're gonna wrap up here in a second. If you are interested, go ahead and get in now. Again, it's 50% off and you're and you can jump in, you know, this week, we get stoned. All right. So a couple of questions. Okay. Somebody said I have a list of 50 SSR and papers. How do I go from zero to automated training on those papers? That's basically what this course teaches you. Okay. How do you take a strategy? How do you take an idea? And how do you turn it into in actual trading agent, right? And then how do we turn that into an automated process? So that's everything you're gonna learn. How much time it took you to find single profit strategy papers don't necessarily translate to edge. Yeah. The main idea is not that we're taking this paper and trying to get an edge from these specific criteria. Okay. We have a system called the backtest lab, which goes through like eight stages of backtesting anything. Essentially, you can give it any strategy and it will backtest. It does an insane amount of research and then it will go through, it will test everything. It does in sample test. It does an out of sample test and it will keep searching for edge, trying to optimize that performance of that in sample backtest until it finds something that kind of hits your target. And then it does it out of sample. But that process is pretty much completely automated. And then once you find several of those, you can turn them into discretionary agents or you can just trade them live. So it doesn't take long to find a strategy that has an edge because the agents are so fast. I mean, you can have it literally test 100 ideas in just a couple days. That was like not possible before. I mean, honestly, you could have them do it overnight if you wanted to. It's really, it's really amazing how quickly you can test ideas now. Okay. What is the difference between this and AI trading floor? Okay, the AI trading floor is the kind of like beginner program. I think most of the people here probably have the AI trading floor. And that is the kind of starter, right? You learn how to do some backtest. That is only algorithms, right? So AI trading floor is how you build algos. And it's it's kind of like teaching you how to use basic cloud code to make some algorithms. Now this is building with AI agents, right? So we talked about earlier where just jump here, we have algorithms, right? So that's what the AI trading floor teaches you how to build algorithms. We use AI agents to help us find algorithms. But this program, the agent accelerator is about how do we actually build agents? So we're using algorithms, but we use agents on top of them, right? We build discretionary agents that are able to do things like this. We build the agents, as I showed earlier, they're able to find our actual trades and are able to do research, right? Totally different, you know, totally different world as far as the capability of an algorithm versus an agent, right? So that's the difference here. I think any guys, what you're getting here is I'll just go through it one more time. The 30 day trading agent accelerator, we're going to learn how to do the backtest, how to do the forward test with your agents, how to deploy them on autopilot. Also, if you want to do the copilot system, we're going to talk about proffirms and future trading. If you're interested in that, it's going to be live trading, or I should say a live training every week. And you'll also have a full course curriculum so that you can go through at your own pace as well. And we're also going to talk about how to find multiple agents that are uncorrelated. The discord is during the course. If you want to continue to be part of the discord, you can afterwards. Okay, let's see. So during it, you have access to me for 30 days. And then if you want to continue to be it, you can continue to be in the program after for additional fee, but you'll get everything that we talked about here for, you know, this price 30 days, you'll learn how to build your agency won't need any more help after that. You can be in there. Of course, if you enjoy the community, but you're getting everything you need in this program. All right. Cool. I think I answered everything. If you have any other questions, let me know. Excited to see what you guys build site to have you in the trading agent accelerator. This is the time to learn this skill. This is this is changing trading, and this forever going to be different. You're just going to hear more and more about how to build agents with, you know, trading strategies. But the truth is, you're going to hear a lot of that stuff from people who don't know what they're talking about. It's going to be somebody who opens up an AI agent, goes into Chachi BT and says, you know, can you find your strategy for me? Can you can you is this a good trade, right? What we're doing here is more of like a professional process where we have a systematic approach to finding an edge, testing it, deploying it live, seeing the loop happen, journaling it, all that happens automatically with the agent system that we have. And then we can see the actual trade log. The agent will then be able to read its own trade log over several days and weeks of trading and optimize itself and improve as it goes. So it's like a real trader, and it comes with the software to do that. And we're going to teach you how to use Cloud Code to connect to all that. And you have access to everything there. So again, if you guys are interested, if you want to learn how to finally stop staring at the charts, if you want to learn how to finally stop dealing with your emotions, having those inconsistent trading, I know how that feels. But this has changed everything for me. And if you're, if you want to join, go ahead and go to alpha agents.ai forward slash go. And then you can, you'll see the code, it says, if you have a code, you say 0 9 1 0 for today's date, apply, and then you'll be able to get the discount for today. All right, guys, appreciate everybody's time. Appreciate the questions excited to see you in the agent trading accelerator. And yeah, hopefully see you in there. If you have any other questions, go ahead and email me and I'll talk to you soon. Take care guys.
