# Ai Trading Agent Judgment — Transcript

**Source:** `webinars/ai-trading-agent-judgment.mp4`
**Duration:** 2682.8s (44.7 min)
**Language:** en (prob 1.00)

---

[0.1s - 3.3s] So, today I have a guest who's a quantitative trader.

[3.3s - 8.1s] He's been modelling markets for over a decade, and he's actually published academic papers

[8.1s - 12.9s] on modelling financial markets using principles from engineering and physics.

[12.9s - 18.3s] He was coding up quantitative trading bots way before chat GPT even existed, and over

[18.3s - 23.5s] the past three years he's been diving into how to use large language models and AI agents

[23.5s - 27.7s] for trading, and what he's built is honestly incredible.

[27.7s - 29.9s] He's gone beyond using algorithms.

[29.9s - 33.4s] He trades an entirely new way with AI agents.

[33.4s - 35.8s] He calls it a Gentic trading.

[35.8s - 41.3s] He now has a team of AI trading agents working for him 24-7, watching the market.

[41.3s - 46.2s] He doesn't stare at charts anymore, he doesn't do the analysis, he doesn't do the research.

[46.2s - 48.1s] His agents do all of it.

[48.1s - 52.3s] His main job now is finding new agents and building new agents.

[52.3s - 58.4s] That's where he spends his time, not staring at charts, building agents.

[58.4s - 63.8s] But we're live, welcome everyone, and if you're catching the recording of this later, welcome

[63.8s - 65.1s] to you too.

[65.1s - 69.2s] And today he's going to show us how he built his AI trading team and how this new way of

[69.2s - 70.3s] trading works.

[70.3s - 73.2s] So without further ado, Mike, welcome.

[73.2s - 74.6s] Thanks for having me.

[74.6s - 76.1s] I'm excited to show this.

[76.1s - 82.5s] I'm going to show you how to build an AI trading agent that trades on judgment, not algorithms.

[82.5s - 87.2s] So a trader can finally trade an edge hedge funds can't take without sitting at the screen

[87.2s - 90.2s] all day, and without knowing how to code.

[90.2s - 92.8s] Without knowing how to code, I'm holding you to that.

[92.8s - 96.6s] Okay, so you have your laptop here today, would you mind sharing your screen and walking

[96.6s - 97.6s] us through this?

[97.6s - 98.6s] Yeah, of course.

[98.6s - 100.8s] Let me share my screen.

[100.8s - 102.0s] So take me back.

[102.0s - 103.4s] Where does this start for you?

[103.4s - 108.4s] I've always had this dream of building an algorithm that would basically trade for me and

[108.4s - 109.7s] be profitable.

[109.7s - 113.6s] And for over a decade, literally, I was doing this in my spare time.

[113.6s - 117.6s] I was an engineer by trade, and then I started my own business.

[117.6s - 121.2s] But in my spare time, I was always testing ideas.

[121.2s - 125.2s] And as you mentioned, I published a paper on modeling financial markets.

[125.2s - 127.1s] It's always been a passion of mine.

[127.1s - 132.6s] So I've always done quantitative trading, but I was always dissatisfied with the results.

[132.6s - 134.7s] I build something and it was overfit.

[134.7s - 139.8s] I'd spend weeks, if not months, building up some algorithm and I'd get so excited because

[139.8s - 143.8s] I was making it better and better and it was looking like it was going to be this amazing

[143.8s - 144.8s] algorithm.

[144.8s - 150.3s] And you can't help but think, man, this is going to change my life once this goes live.

[150.3s - 154.6s] But time and time again, I'd find out that somewhere in my code, there was some kind

[154.6s - 157.4s] of bias, some kind of look ahead.

[157.4s - 162.6s] Inevitably, there was one tiny line of code out of thousands and thousands that peaked into

[162.6s - 165.3s] the future, even by a split second.

[165.3s - 168.1s] And that one line made the results look amazing.

[168.1s - 169.1s] Hang on.

[169.1s - 170.5s] I was just peeking into the future.

[170.5s - 171.5s] Right.

[171.5s - 177.0s] And I got so frustrated because this happened to me what feels like countless times.

[177.0s - 181.0s] Probably a hundred times I'd found something I thought was going to be this life-changing

[181.0s - 184.1s] breakthrough and then it just didn't work.

[184.1s - 185.1s] It was a lie.

[185.1s - 186.5s] It was a mistake.

[186.5s - 191.2s] And time and time again, I went through this roller coaster of emotion because I thought,

[191.2s - 194.1s] man, I've really found something here.

[194.1s - 197.5s] So eventually I became disillusioned with quantitative trading.

[197.5s - 200.5s] And I thought, maybe there's really no edge here.

[200.5s - 205.5s] Maybe the hedge funds have taken all the edge and there's really no way to make this work.

[205.5s - 206.5s] But you didn't stop.

[206.5s - 207.5s] No.

[207.5s - 211.6s] I kept learning new strategies and every once in a while I'd test one.

[211.6s - 218.3s] Crypto, Bitcoin grid trading bots, 0DTSPX options, swing trading, futures trading, whatever

[218.3s - 219.3s] it was.

[219.3s - 221.3s] I'd always try these things.

[221.3s - 226.9s] But I realized there seemed to be something fundamentally wrong with the way we were creating algorithms.

[226.9s - 231.2s] On one side, there were these discretionary traders, these professional traders who were

[231.2s - 232.2s] successful.

[232.2s - 233.8s] They were doing something right.

[233.8s - 237.9s] And on the other side, we had quantitative trading, which you can be really successful

[237.9s - 241.9s] with as a hedge fund if you have all the capital and all the compute.

[241.9s - 244.8s] But as a one-man team, how do you compete with that?

[244.8s - 250.1s] I'd spent a decade looking at charts, a decade just analyzing the numbers, not looking at

[250.1s - 255.2s] anything from the fundamental side, because my whole goal was how do I automate this?

[255.2s - 259.4s] If I had to go and do research on the actual stocks and start reading papers and all of

[259.4s - 261.6s] that, that's not automated at all.

[261.6s - 263.1s] That defeats the purpose.

[263.1s - 267.9s] So I was always wondering, man, if there was just a way to combine these two worlds.

[267.9s - 271.2s] If you could take the fundamentals and the technicals and combine them.

[271.2s - 275.4s] And little did I know, that was going to become possible once large language models

[275.4s - 277.0s] came on the scene.

[277.0s - 281.6s] Once Chat GPT showed up, there was this new tool that wasn't just a computer that could

[281.6s - 283.2s] calculate numbers.

[283.2s - 285.6s] It was almost like a word calculator.

[285.6s - 289.5s] You could give it text, you could give it a research paper, you could give it qualitative

[289.5s - 292.8s] information, and it could make a decision from that.

[292.8s - 295.7s] That's when I had my first aha moment.

[295.7s - 300.3s] This could actually be the merging of the two worlds, where technical analysis and fundamental

[300.3s - 304.5s] analysis come together in one system that can be automated.

[304.5s - 307.4s] So I got enthralled by this opportunity.

[307.4s - 313.0s] And about three years ago, I started spending basically all my spare time testing these ideas.

[313.0s - 317.0s] This was back when there wasn't cloud code, there wasn't grok, there wasn't codecs or

[317.0s - 318.3s] anything like that.

[318.3s - 323.1s] I was still coding by hand, sending the data into the AI's API, maybe some screenshots

[323.1s - 327.7s] of a chart, maybe some news data, and seeing if I could pull any edge out of it.

[327.7s - 333.8s] And I spent thousands of dollars testing this, because back then, the API was really expensive.

[333.8s - 338.6s] And I found out that just giving Chat GPT pictures of a chart and wishing and hoping it's going

[338.6s - 341.8s] to magically have an edge just doesn't work.

[341.9s - 345.6s] So I thought, okay, there's got to be a better way.

[345.6s - 349.5s] And I went down this rabbit hole, I tested every way I could think of.

[349.5s - 354.6s] I tested algorithms and AI combined, and that started to show some promise.

[354.6s - 358.0s] Then I built what's called a data harness, where I could send in all different types

[358.0s - 359.8s] of data, like news data.

[359.8s - 363.8s] I even built machine learning models where the AI would create the labels.

[363.8s - 367.4s] I basically did everything you could possibly think of.

[367.4s - 370.1s] And I was still dissatisfied.

[370.1s - 372.0s] Everything was still missing.

[372.0s - 377.5s] So I put it on the shelf for a couple of months thinking, okay, maybe this isn't going to work.

[377.5s - 380.9s] And then, about two years ago, Cloud Code came out.

[380.9s - 382.9s] I was a super early adopter.

[382.9s - 386.4s] I was playing around with it before anybody really knew what it was.

[386.4s - 391.4s] And I quickly realized, wait a minute, this could be the thing that actually works.

[391.4s - 396.6s] Because a normal algorithm triggers an entry, sets up the trade, and lets it play out.

[396.6s - 400.9s] But what if the agent not only triggered the entry, but was constantly watching the

[400.9s - 403.2s] stock and deciding, should I enter?

[403.2s - 405.5s] The way a professional watches the trade.

[405.5s - 408.3s] And then, what if it was managing that trade?

[408.3s - 410.8s] Every moment looking for updates on that stock.

[410.8s - 415.7s] If any news came out, looking at the patterns in the chart, the technicals, the fundamentals,

[415.7s - 418.4s] and managing the trade in real time.

[418.4s - 422.0s] That's when I started seeing how this whole picture could come together.

[422.1s - 426.8s] So I spent about a year testing that with this new, agentic harness.

[426.8s - 431.5s] Building tools that would decide how to enter a trade and manage it in real time using all

[431.5s - 433.4s] these different layers of data.

[433.4s - 435.0s] And I was getting much closer.

[435.0s - 437.3s] I started seeing much better results.

[437.3s - 440.2s] But I still felt like something was missing.

[440.2s - 444.6s] Because I was doing all of this in back testing, I'd build a harness with all the data

[444.6s - 448.8s] and have the agent use past data, sanitized so there were no future data leaks.

[448.8s - 451.6s] It was a very complicated process.

[451.6s - 456.6s] So I was back testing, but now with agents using cloud code and codecs, not algorithms

[456.6s - 457.6s] anymore.

[457.6s - 461.5s] So we were officially agentic trading, but still back testing.

[461.5s - 465.1s] And I kept getting better results, but it still wasn't a breakthrough.

[465.1s - 466.8s] So what was the breakthrough?

[466.8s - 468.7s] I had this epiphany one day.

[468.7s - 473.2s] I found an interview with Monish Pabrai where he talked about value investing, and I thought

[473.2s - 475.7s] he had such an interesting strategy.

[475.7s - 479.1s] And I thought, what if I could have an agent do that analysis?

[479.1s - 483.3s] He broke the whole analysis down in the interview, so the agent could do all of it.

[483.3s - 486.0s] And a lot of his method was purely fundamental.

[486.0s - 488.5s] There were very few technical data points.

[488.5s - 493.4s] So I thought, I'm going to build an agent, but for the first time ever, I'm not going

[493.4s - 494.4s] to back test it.

[494.4s - 496.5s] I'm just going to forward test it.

[496.5s - 499.3s] I'll paper trade it forward and see what happens.

[499.3s - 504.8s] And because I wasn't back testing it, I realized I had so much freedom to get extra data.

[504.8s - 507.0s] Data you can't mine in a back test.

[507.0s - 511.8s] Some data you have history for, so you can back test it, but some data you can only get

[511.8s - 513.2s] in real time.

[513.2s - 516.8s] So I built the agent to pull all its data in real time.

[516.8s - 518.7s] Forget about all these historical feeds.

[518.7s - 523.4s] It just goes and gets as much data as it needs to make a decision right now.

[523.4s - 529.4s] So I built the agent to follow his system, and the first time it ran, it made its decision

[529.4s - 530.8s] in real time.

[530.8s - 533.2s] I thought, okay, that's interesting.

[533.2s - 535.1s] So I put in a paper trade.

[535.1s - 543.1s] One day goes by two days, three days, positive green, green, green, a week goes by two weeks.

[543.1s - 547.4s] And now I'm looking at the chart and I'm like, wow, this entry was what I'd been trying to

[547.4s - 550.6s] get my algorithms to find for over a decade.

[550.6s - 554.4s] Maybe it was a coincidence, but the way it entered was spot on.

[554.4s - 558.1s] I let it play out over a month or two and it blew me away.

[558.1s - 560.6s] So I did this over and over again.

[560.6s - 563.0s] And here are some of the entries it took.

[563.0s - 564.0s] Over and over.

[564.0s - 566.2s] It was spot on with the entry.

[566.2s - 571.0s] And I thought, this is either a crazy coincidence or there's something to this.

[571.0s - 574.4s] And that's when I realized I'd been doing it wrong this entire time.

[574.4s - 579.4s] I'd spent so much time back testing and I realized I'd been playing the hedge funds game this

[579.4s - 581.0s] entire time.

[581.0s - 583.7s] If I can back test it, then so can they.

[583.7s - 586.2s] And if they can back test it, they have.

[586.2s - 589.9s] They have so much compute, there's no way I can compete with that.

[589.9s - 591.7s] But you know what they can't do?

[591.7s - 594.3s] They can't forward test every strategy.

[594.3s - 600.1s] Look, a hedge fund or even a smart person with cloud code these days can back test a thousand

[600.1s - 604.5s] strategies over 20 years of data and do it in an afternoon.

[604.5s - 609.4s] Imagine how much computing that is, but you can only forward test one day at a time.

[609.4s - 611.8s] So there's infinitely less compute in it.

[611.8s - 617.1s] And if your agents use real time data and use discretion, not just rules, it's even harder

[617.1s - 618.3s] to copy.

[618.3s - 621.6s] This is still such a brand new opportunity.

[621.6s - 624.6s] So if I want to find an edge, I have to forward test.

[624.6s - 627.7s] I have to do it the way a real professional trader does it.

[627.7s - 631.1s] So I started studying how professional traders actually work.

[631.1s - 635.6s] I'd been studying them for years, but I wasn't doing what they do.

[635.6s - 639.5s] A professional trader has a thesis, an idea about an edge.

[639.5s - 644.5s] They trade that strategy in real time every single day and they journal their trades.

[644.5s - 650.0s] And every week they go through their journal and ask, what could I do to improve this strategy?

[650.0s - 653.3s] Maybe they see their afternoon trades were better than their morning trades.

[653.3s - 655.9s] So they start taking more afternoon trades.

[655.9s - 660.2s] Or maybe they see that the trades were more call buying was coming in did much better.

[660.2s - 666.0s] So they lean into those and they optimize their strategy, but see how they do it forward in

[666.0s - 667.0s] real time.

[667.0s - 672.8s] And I realized, wait a minute, I could do the exact same thing with my agents.

[672.8s - 677.5s] Every single time the pobry agent entered a trade, it documented the exact decision, the

[677.5s - 682.4s] exact criteria, the exact moment in time, everything behind the decision.

[682.4s - 685.9s] It was already journaling the same way a professional trader would.

[685.9s - 691.6s] So I went through the trades with it and I said, okay, I want you to optimize this strategy.

[691.6s - 694.6s] And it found one thing that improved it significantly.

[694.6s - 698.6s] It made that one tweak and after that, the performance got even better.

[698.6s - 701.3s] And I realized, hold on.

[701.3s - 706.2s] This entire feedback loop is exactly what professional traders do and my agent just did

[706.2s - 708.2s] a hundred percent of it.

[708.2s - 709.6s] That's when it clicked for me.

[709.6s - 711.4s] This is the new way to trade.

[711.4s - 714.4s] In a couple of years, this is what everybody will be doing.

[714.4s - 718.0s] And for someone watching this right now, if you're watching this right now, you're seeing

[718.0s - 719.8s] how to do this early.

[719.8s - 722.1s] This is what agentic trading is.

[722.1s - 725.4s] You have a thesis, a reason to believe in an edge.

[725.4s - 729.9s] And then you have an agent trade that edge in real time, taking advantage of information

[729.9s - 734.1s] that hedge funds can't use, can't back test and can't compute.

[734.1s - 738.0s] It reads qualitative information and comes up with its own judgments.

[738.0s - 741.8s] It's discretionary trading, the way a professional trader trades.

[741.8s - 744.3s] That used to be completely unscalable.

[744.3s - 750.8s] But now we can have 10 agents, 100 agents trading with discretion on our behalf at scale.

[750.8s - 753.5s] That's never been possible in history before.

[753.5s - 758.4s] And every single day, those agents document every trade and every decision.

[758.4s - 763.2s] And every week, they optimize their decisions and get better and better over time.

[763.2s - 765.2s] And here's the biggest part.

[765.2s - 770.6s] Now we can have strategies that adapt, get better over time, and adapt with the market.

[770.6s - 773.4s] The problem with algorithms is that they're static.

[773.4s - 775.7s] As the market changes, they don't.

[775.7s - 780.1s] But our agents can adapt, improve, and evolve as the market changes.

[780.1s - 783.7s] That's the feedback loop that trades the way a professional would.

[783.7s - 787.9s] And that's what agentic trading is all about.

[787.9s - 791.7s] So let me show you what that judgment actually looks like.

[791.7s - 794.0s] An algorithm is like a fire alarm.

[794.0s - 796.0s] It beeps when there's a real fire.

[796.0s - 798.3s] It also beeps when you're just cooking a steak.

[798.3s - 799.8s] It can't tell the difference.

[799.8s - 802.5s] A professional trader is the firefighter.

[802.5s - 804.6s] He walks in and looks around.

[804.6s - 807.4s] There's smoke, but it's just dinner.

[807.4s - 811.9s] That's what saves a trader from the bad trades, knowing which beeps to ignore.

[811.9s - 813.2s] Give me a real one.

[813.2s - 815.2s] What does that look like on a chart?

[815.2s - 817.8s] Take M&Q, the NASDAQ futures.

[817.8s - 822.0s] It's one trade on the hundred biggest tech companies at once.

[822.0s - 823.9s] An algorithm sees a breakout.

[823.9s - 826.4s] The price just broke above its high of the morning.

[826.4s - 827.9s] So it buys.

[827.9s - 830.5s] A professional sees the breakout, too.

[830.5s - 832.6s] But then he looks around.

[832.6s - 837.4s] The Fed speaks at two o'clock and the whole market could swing either way.

[837.4s - 840.4s] The S&P 500 isn't breaking out with it.

[840.4s - 842.4s] Only the NASDAQ is moving.

[842.4s - 843.4s] It's lunchtime.

[843.5s - 848.0s] Hardly anyone is trading, so the move has nobody behind it.

[848.0s - 852.8s] And Nvidia, the biggest company in the NASDAQ, reports earnings tonight.

[852.8s - 854.5s] So he passes.

[854.5s - 856.6s] Same chart, different answer.

[856.6s - 860.2s] That one pass saves him a loss and a bad night's sleep.

[860.2s - 861.5s] And the other way round.

[861.5s - 863.0s] When does he say yes?

[863.0s - 864.0s] Here's another one.

[864.0s - 865.2s] On a stock.

[865.2s - 869.2s] An algorithm sees the price dip back to its average and bounce.

[869.2s - 870.8s] That's its signal to buy.

[870.8s - 872.8s] The professional looks around.

[872.8s - 877.1s] The CEO just bought a million dollars of the stock with his own money.

[877.1s - 879.7s] The company's sales are really growing.

[879.7s - 882.7s] They didn't just buy another company to look bigger.

[882.7s - 885.8s] And the economy is helping this kind of business right now.

[885.8s - 886.8s] Not hurting it.

[886.8s - 888.6s] So he doesn't just buy.

[888.6s - 892.3s] He buys more than usual because everything lines up.

[892.3s - 894.1s] That's where the big wins come from.

[894.1s - 897.2s] Bedding bigger only when everything lines up.

[897.2s - 899.3s] Now think about all of that.

[899.3s - 906.2s] The Fed, the S&P, the time of day, Nvidia's earnings, the CEO's trades, the company's

[906.2s - 908.4s] sales, the economy.

[908.4s - 912.2s] No one could ever test all of that together on old prices.

[912.2s - 916.2s] Every day it's a different mix and it takes judgment to weigh it.

[916.2s - 917.5s] That's the edge.

[917.5s - 921.4s] And that's exactly why a hedge fund's computer can't find it.

[921.4s - 923.7s] But a professional sits there all day doing that.

[923.7s - 925.4s] That's the whole problem, isn't it?

[925.4s - 929.7s] A professional trades it in real time, sitting at the screen all day.

[929.7s - 933.6s] And now an AI agent can trade it in real time, every day.

[933.6s - 937.1s] It sees the alarm and then it looks around, like the professional.

[937.1s - 943.1s] So a trader gets the professional's judgment without the professional's 12-hour day.

[943.1s - 944.5s] Let's define it then.

[944.5s - 946.7s] When you say agent, what do you actually mean?

[946.7s - 948.5s] Because everyone's saying AI now.

[948.5s - 951.0s] Before, there were only algorithms.

[951.0s - 953.2s] Now there is intelligence.

[953.2s - 957.1s] Real automation could only follow rules, number crunching.

[957.1s - 962.2s] An agent reads the chart, reads the news, weighs the setup, and reasons out loud before

[962.2s - 963.4s] it acts.

[963.4s - 965.6s] Here's what an algorithm actually is.

[965.6s - 966.6s] A rule.

[966.6s - 967.6s] That's it.

[967.6s - 970.2s] If price closes above the moving average, buy.

[970.2s - 972.2s] If it closes below, sell.

[972.2s - 973.2s] Two lines.

[973.2s - 977.3s] It never gets tired, never gets scared, never skips a signal.

[977.3s - 978.3s] Bought the breakout.

[978.3s - 979.3s] Rode it.

[979.3s - 980.3s] Plus 12.1%.

[980.3s - 982.8s] And it works.

[982.8s - 983.8s] Same rule.

[983.8s - 985.0s] Different chart.

[985.0s - 986.3s] Until it doesn't.

[986.3s - 987.6s] Same two lines.

[987.6s - 990.6s] It cannot tell this breakout from the last one.

[990.6s - 993.6s] Bought the breakout, whipsawd straight back out.

[993.6s - 997.5s] Minus 3.4% disciplined, but blind.

[997.5s - 999.5s] So the rule is the fire alarm.

[999.5s - 1000.5s] Exactly.

[1000.5s - 1003.0s] And an agent is not a calculator.

[1003.0s - 1004.7s] It is an analyst.

[1004.7s - 1009.8s] What makes a good discretionary trader is that they weigh things that are not all just numbers.

[1009.8s - 1013.5s] What is the one job an algorithm has never been able to do?

[1013.5s - 1016.9s] It can read this morning's news and weigh it against the setup.

[1016.9s - 1020.5s] Read the filing and say what actually changed this quarter.

[1020.5s - 1023.4s] weigh the macro climate before it takes the risk.

[1023.4s - 1025.2s] Know why a stock is moving.

[1025.2s - 1026.7s] Not just that it is.

[1026.7s - 1029.2s] And change its mind when the reason breaks.

[1029.2s - 1030.9s] So whose judgment is it using?

[1030.9s - 1032.1s] Where does that come from?

[1032.1s - 1034.4s] From traders who've already proven it.

[1034.4s - 1036.2s] We hand you reference traders.

[1036.2s - 1037.9s] Some of the best in the world.

[1037.9s - 1044.3s] Mark Minervini, William O'Neill, Stan Weinstein, Dan Zanger, Martin Look, Monish Pabrai.

[1044.3s - 1047.2s] We turn each one into your own agent.

[1047.2s - 1049.2s] Walk me through how it decides.

[1049.2s - 1051.6s] The first breakthrough was a supervisor.

[1051.6s - 1053.1s] The rule fires.

[1053.1s - 1056.8s] And before anything happens, the agent reads the setup.

[1056.8s - 1061.3s] Price closed above the moving average and the base under it held for weeks.

[1061.3s - 1066.3s] Volume came in 40% heavier than average on the break, so there's real demand behind it.

[1066.3s - 1070.1s] The broader market is soft today, so I don't want full exposure.

[1070.1s - 1072.9s] Risk back to the moving average is 2.1%.

[1072.9s - 1074.4s] That's a stop I can live with.

[1074.4s - 1075.4s] Take it.

[1075.4s - 1076.4s] Half size.

[1076.4s - 1077.4s] Same rule.

[1077.4s - 1078.4s] Different chart.

[1078.4s - 1080.0s] The rule wants to buy here too.

[1080.0s - 1082.3s] But the trend behind it is still down.

[1082.3s - 1085.3s] Every rally for the last two months has been sold.

[1085.3s - 1087.6s] Volume on the break is lighter than an average day.

[1087.6s - 1089.3s] Nobody's chasing this.

[1089.3s - 1092.6s] And it's running straight into the level that capped it last month.

[1092.6s - 1093.6s] Skip it.

[1093.6s - 1095.8s] The rule took it anyway and lost.

[1095.8s - 1097.8s] The algorithm can't say no.

[1097.8s - 1099.4s] The agent can.

[1099.4s - 1101.0s] Just a firefighter again.

[1101.0s - 1103.2s] Then the agents got real tools.

[1103.2s - 1106.4s] You give it tools and it goes out and does the work for you.

[1106.4s - 1107.4s] Get charts.

[1107.4s - 1108.4s] Do research.

[1108.4s - 1109.6s] Economic data.

[1109.6s - 1110.9s] Read the news.

[1110.9s - 1113.7s] And then agents that manage the whole trade.

[1113.7s - 1116.6s] The entry, the stop, where it trails it.

[1116.6s - 1117.6s] Start to finish.

[1117.6s - 1119.4s] That's what changed everything.

[1119.4s - 1122.6s] What is it actually reading day to day?

[1122.6s - 1124.0s] Take the insider scout.

[1124.0s - 1128.0s] It pulls today's filings where executives bought their own company's stock with their

[1128.0s - 1129.2s] own money.

[1129.2s - 1134.9s] It checks every buy, studies the CEO and the board, ways whether the size is meaningful,

[1134.9s - 1139.6s] hunts for this week's catalyst, reads the chart for confirmation, and grades it A, B,

[1139.6s - 1140.6s] or C.

[1140.6s - 1142.4s] None of that is a number.

[1142.4s - 1144.5s] And all of it runs before I wake up.

[1144.5s - 1146.4s] A human could do all of this.

[1146.4s - 1148.0s] It would just take all week.

[1148.0s - 1150.0s] Honestly, it sounds complicated.

[1150.0s - 1151.6s] It looks complicated.

[1151.6s - 1153.0s] It's actually Lego.

[1153.0s - 1158.4s] Using these agents looks like a mess of moving parts, but it all consolidates into one clean

[1158.4s - 1160.8s] build than one simple command.

[1160.8s - 1163.8s] I sit down with my coffee and send my agents out.

[1163.8s - 1165.4s] They do the analysis.

[1165.4s - 1167.3s] One command every morning.

[1167.3s - 1173.8s] And you can run this in whichever one you already use, Claude code, chat GPT, or grok.

[1173.8s - 1174.8s] Can you show us?

[1174.8s - 1175.9s] Not slides.

[1175.9s - 1176.9s] The real.

[1176.9s - 1177.9s] Let me show you.

[1177.9s - 1180.0s] Real agents I've built running right now.

[1180.0s - 1184.7s] Alright, now I'm going to walk you through how my agents work, and what this dashboard

[1184.7s - 1185.9s] looks like.

[1185.9s - 1187.4s] This is my dashboard.

[1187.4s - 1189.8s] This is what I call my alpha agents.

[1189.8s - 1193.8s] And basically how this works is I have all these agents.

[1193.8s - 1197.3s] They're all working all the time for me, no matter what time of day.

[1197.3s - 1201.1s] You can see they have a certain time they're going to restart their runs, and then they'll

[1201.1s - 1203.5s] manage their trades throughout the day.

[1203.5s - 1204.9s] Let's look into this one.

[1204.9s - 1210.0s] This one's new, and it looks for an NQ sweep of an obvious liquidity pool.

[1210.0s - 1211.1s] It's still new.

[1211.1s - 1217.2s] So far it's up 4R, and you can see it runs at 1.55 AM, so I'm asleep when this is working

[1217.2s - 1218.6s] for me, right?

[1218.6s - 1219.8s] Now here's another one.

[1219.8s - 1222.1s] The 8 EMA pullback.

[1222.1s - 1226.3s] This one's also new, and it's starting to get some really good traction.

[1226.3s - 1227.5s] And this is what I do.

[1227.5s - 1230.4s] I look at how the agents are working over the course of a month.

[1230.4s - 1234.2s] I forward test them and see if I'd want to start trading them live.

[1234.2s - 1237.1s] This one, I'm actually now connected to my broker.

[1237.1s - 1238.4s] It's trading live.

[1238.4s - 1240.9s] And here are some of the trades that it took recently.

[1240.9s - 1245.2s] You can actually dive in and see exactly how the trade played out.

[1245.2s - 1247.4s] And we can see what it's watching right now.

[1247.4s - 1251.7s] So right now it's in these two trades, and it's watching these, as well as looking for

[1251.7s - 1252.7s] an entry.

[1252.7s - 1255.0s] So they're working for me all the time.

[1255.0s - 1257.7s] We can also see the entire trade log here.

[1257.7s - 1261.1s] Let's also look at another one of my darkpool agents.

[1261.1s - 1265.3s] I watched this one for about two weeks, and it was doing really well.

[1265.3s - 1269.3s] So I started trading it live recently, and it's doing fantastic.

[1269.3s - 1271.9s] We can just take a look at some of these trades.

[1271.9s - 1273.8s] We can also replay these trades.

[1273.8s - 1278.1s] So we can actually see what the agent was thinking when it entered the trade.

[1278.1s - 1282.7s] So here you can see everything it was thinking about as it went through and made its decision

[1282.7s - 1284.2s] to enter this trade.

[1284.2s - 1287.4s] And again, the agent's looking for all its criteria.

[1287.4s - 1290.5s] In this case, it's looking for a darkpool transaction.

[1290.5s - 1291.8s] We can see the put wall.

[1291.8s - 1293.5s] It's right around our stop.

[1293.5s - 1296.9s] And then our target is right below the call wall.

[1296.9s - 1298.4s] Let's see what happens here.

[1298.4s - 1300.2s] It's actively managing the trade.

[1300.2s - 1302.4s] It's constantly looking at what's happening.

[1302.4s - 1304.5s] We hit our target, and it's out.

[1304.5s - 1307.9s] So this is how my agents work for me, 24-7.

[1307.9s - 1311.6s] They're always watching the market, and I have diversified agents.

[1311.6s - 1313.5s] I have agents that do equities.

[1313.5s - 1315.7s] I have agents that do futures trading.

[1315.7s - 1318.5s] I have agents that are looking at option strategies.

[1318.5s - 1323.4s] And you can have all these different agents constantly working for you, 24-7.

[1323.4s - 1326.8s] Having a diversified, uncorrelated portfolio.

[1326.8s - 1329.0s] And that's the number one thing that we want.

[1329.0s - 1333.6s] We want a portfolio that is uncorrelated, because Ray Dalio always talks about what the

[1333.6s - 1339.0s] holy grail of investing is, and it's having uncorrelated strategies, uncorrelated streams

[1339.0s - 1340.2s] of investment.

[1340.2s - 1342.3s] So that's what we're trying to do here.

[1342.3s - 1346.9s] We want to create agents that are working for us and that are uncorrelated.

[1346.9s - 1350.3s] So that's a little sneak peek of how that works and what it looks like.

[1350.3s - 1353.5s] I want you to have agents that are fully working for you.

[1353.5s - 1356.8s] And by the way, I have these all connected to my telegram.

[1356.8s - 1358.8s] And this is something I could show you how to do.

[1358.8s - 1361.8s] You create an agent and connect it to your telegram.

[1361.8s - 1365.4s] And basically how it works, just as an example here.

[1365.4s - 1368.2s] These are the trades coming in from my darkpool agent.

[1368.2s - 1370.8s] You can see a lot of trades came in here.

[1370.8s - 1375.6s] It depends on the agent, but this darkpool agent does a scan in the morning, so I'll get

[1375.6s - 1377.7s] a lot of trades that come in.

[1377.7s - 1382.0s] And you can see how I just have to click yes to enter the trade, and the trade will enter

[1382.0s - 1383.0s] like this.

[1383.0s - 1384.8s] And then you can see it gets filled.

[1384.8s - 1387.0s] And yeah, it's really that simple.

[1387.0s - 1391.2s] Now you can see all these trades here that I entered, all happening automatically.

[1391.2s - 1396.9s] All this research, all of this analysis, technical, fundamentals, everything in between.

[1396.9s - 1401.9s] The agent can work for 10, 20, 30 minutes, analyzing all of this for me.

[1401.9s - 1407.0s] And I have dozens of agents doing all this, and I don't have to look at a chart at all.

[1407.0s - 1410.0s] And here we have an agent that's moving its stop.

[1410.0s - 1412.0s] So it's managing the trade.

[1412.0s - 1420.5s] This one just exited the eight EMA pullback for 2.65 R. And R is a measure of risk and reward.

[1420.5s - 1423.9s] So it got 2.65 times what it risked.

[1423.9s - 1436.3s] So here's another one, 0.82 R. Here's a 0.38 R win, a 0.47 R win, a 1.05 R win, 0.28 R,

[1436.3s - 1440.2s] 1.35 R. So it's a great day here.

[1440.2s - 1446.4s] Here's the first loss of that day, negative 0.59 R. So you can see it didn't wait to hit

[1446.4s - 1447.6s] its stop loss.

[1447.6s - 1452.7s] It actually exited early to say, hey, this trade isn't something I want to continue to hold.

[1452.7s - 1455.3s] It's managing the trade the entire time.

[1455.3s - 1458.7s] Another one, negative 0.24 R.

[1458.7s - 1461.9s] The agent saw, hey, this is a trade I want to get out of.

[1461.9s - 1464.0s] It didn't wait to get stopped out.

[1464.0s - 1470.6s] Another one, negative 0.05 R. It basically broke even, managing the trade the entire time

[1470.6s - 1471.7s] and got out.

[1471.7s - 1481.8s] Here we got 0.2 R, 0.19 R, 0.49 R, 0.73 R. And then on to the next day, where it's buying

[1481.8s - 1484.6s] again, many, many trades.

[1484.6s - 1490.6s] And of course, it has losers, like this one, negative 1 R. But you just saw the performance.

[1490.6s - 1491.6s] And that's the whole idea.

[1492.1s - 1496.3s] We want to have these agents working for us 24.7, and they're just going to send these

[1496.3s - 1497.4s] orders for us.

[1497.4s - 1499.8s] We can take them or not take them.

[1499.8s - 1502.4s] And then we can track the performance over time.

[1502.4s - 1506.7s] And the main goal is, because these agents are documenting every single decision they're

[1506.7s - 1509.2s] making, we're able to optimize.

[1509.2s - 1511.3s] It's able to journal its trades.

[1511.3s - 1513.6s] So I'll show you the journal real quick.

[1513.6s - 1518.8s] It can journal its trades, and then it can tell us how it's going to optimize its decisions,

[1518.8s - 1523.5s] what worked, what didn't work, and then it can get better and better over time.

[1523.5s - 1525.9s] So I found a trade and sent it to your phone.

[1525.9s - 1526.9s] Brilliant.

[1526.9s - 1529.6s] But here's my question, and I think it's everyone's question.

[1529.6s - 1533.4s] If you can't test this on old prices, how do you know it actually works?

[1533.4s - 1535.3s] The same way a professional does.

[1535.3s - 1538.4s] The agent writes down every trade and why it made it.

[1538.4s - 1541.8s] Then it looks back, sees what's working, and gets better.

[1541.8s - 1546.3s] Every day that agent's running, it's learning from its mistakes, it's getting better, and

[1546.3s - 1547.9s] you're gathering that data.

[1547.9s - 1550.6s] It journals the same way a human trader does.

[1550.6s - 1551.6s] Gimme one.

[1551.6s - 1552.6s] A real one.

[1552.6s - 1555.6s] Here's a trade one of my AI agents took recently.

[1555.6s - 1557.6s] Data Dog, a software company.

[1557.6s - 1561.2s] A big investor was buying millions of dollars of the stock.

[1561.2s - 1562.2s] That's the alarm.

[1562.2s - 1564.6s] So the algorithm buys right here.

[1564.6s - 1568.8s] The same day, the price dropped, and the algorithm lost.

[1568.8s - 1573.2s] The agents saw the same big buyer, but it looked around first.

[1573.2s - 1576.5s] By the afternoon, most traders were betting the price would fall.

[1576.5s - 1578.2s] So it didn't buy.

[1578.2s - 1581.7s] Two days later, Data Dog was down 14%.

[1581.7s - 1584.0s] A week later, the agent checked again.

[1584.0s - 1587.6s] The price dipped at the open, then climbed right back up.

[1587.6s - 1589.5s] And a big buyer stepped in.

[1589.5s - 1591.0s] This time it bought.

[1591.0s - 1593.7s] It sold the next day for a profit.

[1593.7s - 1597.4s] Same stock, same alarm, two different answers.

[1597.4s - 1599.6s] Both right, that's judgment.

[1599.6s - 1601.6s] And it learns from those?

[1601.6s - 1606.5s] When this agent looked back, it found that its best trades had one thing in common.

[1606.5s - 1609.4s] Lots of other traders were betting the price would go up.

[1609.4s - 1612.4s] So now, when it sees that, it buys more.

[1612.4s - 1616.1s] Shenier Energy, October 22nd, was one of those.

[1616.1s - 1619.2s] It made more than three times what it risked.

[1619.2s - 1627.2s] Here's that agent right now, 125 trades closed, 66% winners, plus 47R.

[1627.2s - 1629.2s] Every week, it learns a little more.

[1629.2s - 1633.0s] So a trader's edge grows, instead of fading away.

[1633.0s - 1635.7s] And this is what it did on its last working day.

[1635.7s - 1642.6s] 13 trade ideas, 21 positions managed, 48 notes written, every single day.

[1642.6s - 1646.5s] Do I have to trust it with my money from day one?

[1646.5s - 1649.5s] You don't have to blindly trust it, and you shouldn't.

[1649.5s - 1651.9s] The main goal is really a co-pilot.

[1651.9s - 1653.8s] It filters trades for you.

[1653.8s - 1657.1s] Instead of looking at 100 trades, you just look at three.

[1657.1s - 1661.8s] You run it on paper first, every call, and every reason on the record.

[1661.8s - 1664.7s] You watch it work before a dollar is at risk.

[1664.7s - 1668.0s] And once you see it, then you start adding size.

[1668.0s - 1670.0s] It also protects your attention.

[1670.0s - 1673.0s] Your attention is your most valuable asset.

[1673.0s - 1678.4s] The agent watches every few seconds and pushes you only what matters.

[1678.4s - 1680.0s] Does it actually place the trade?

[1680.0s - 1681.0s] Or do I?

[1681.0s - 1683.2s] These agents are always working for you.

[1683.2s - 1686.4s] But they don't have to place a single trade.

[1686.4s - 1689.2s] The moment one finds a setup, it alerts you.

[1689.2s - 1690.2s] Here's the trade.

[1690.2s - 1691.2s] Here's the idea.

[1691.2s - 1692.2s] Want it?

[1692.2s - 1693.2s] Click Yes.

[1693.2s - 1695.4s] If you're connected to your broker, it places it.

[1695.4s - 1696.4s] Not connected.

[1696.4s - 1697.6s] You place it yourself.

[1697.6s - 1698.6s] It's a tool.

[1698.6s - 1699.8s] You stay in control.

[1699.8s - 1704.2s] And if someone's trading a funded account, a prop firm, then it's even better.

[1704.2s - 1707.5s] You build an agent that fully understands your firm's rules.

[1707.5s - 1711.8s] The daily loss limit, the drawdown, and you back test it to see if it would pass the

[1711.8s - 1714.2s] challenge and actually get paid out.

[1714.2s - 1717.6s] If your firm doesn't allow automation, you don't automate.

[1717.6s - 1722.7s] The agent does the analysis and says this is a good trade, and you go and place the order.

[1722.7s - 1724.2s] Every prop firm allows that.

[1724.2s - 1725.2s] You're just using a tool.

[1725.2s - 1727.6s] And it doesn't matter what you trade.

[1727.6s - 1731.4s] Futures, options, stocks, crypto, forex.

[1731.4s - 1733.9s] If a human can do it, an agent can do it.

[1733.9s - 1734.9s] So one agent.

[1734.9s - 1735.9s] That's the go.

[1735.9s - 1737.6s] One agent is the start.

[1737.6s - 1738.7s] Not the goal.

[1738.7s - 1742.7s] Once you trust one, you build the next, then the next.

[1742.7s - 1748.0s] Ray Dalio says the holy grail of investing is uncorrelated diversification.

[1748.0s - 1750.2s] It's not about having a lot of agents.

[1750.2s - 1753.9s] It's about having the right agents that don't lose at the same time.

[1753.9s - 1755.3s] A breakout agent.

[1755.3s - 1757.0s] A mean reversion agent.

[1757.0s - 1760.8s] A Bitcoin trend agent that barely moves with the rest.

[1760.8s - 1764.6s] Stack them, and the return holds while the drawdown shrinks.

[1764.6s - 1768.6s] Stack agents whose edges don't move together, and you don't have a strategy.

[1768.6s - 1770.1s] You have a fund.

[1770.1s - 1772.0s] That's how Dalio built Bridgewater.

[1772.0s - 1774.7s] For the first time, one person can run it.

[1774.7s - 1777.2s] You can think of yourself as a fund manager now.

[1777.2s - 1779.0s] You're not sitting there trading.

[1779.0s - 1781.2s] You're picking which agents are on your team.

[1782.6s - 1783.9s] Okay, I'll be honest.

[1783.9s - 1785.0s] I want this.

[1785.0s - 1786.5s] How does someone actually get started?

[1786.5s - 1789.3s] Look, this took me years to figure out.

[1789.3s - 1794.0s] I've had over a decade of experience as a software engineer, developing software.

[1794.0s - 1798.6s] So at first I thought, man, I wish there was a way to get somebody up and running in one

[1798.6s - 1800.5s] or two days with agent trading.

[1800.5s - 1804.3s] But the reality is, there's just too much of a learning curve.

[1804.3s - 1808.4s] Learning how to program these agents, how they're connected to code, and then how to use the

[1808.4s - 1813.0s] agent to harness, and there's a lot of data engineering that goes into that.

[1813.0s - 1816.9s] So I thought, man, there's got to be an easier way to do this.

[1816.9s - 1821.5s] And I realized the hardest part of this whole process is gathering all of the data for the

[1821.5s - 1823.6s] agent to make its decision.

[1823.6s - 1825.5s] Let's say there are three steps.

[1825.5s - 1830.3s] Step number one, you decide what strategy you want to use and what the criteria of that

[1830.3s - 1831.7s] strategy are.

[1831.7s - 1833.4s] That part is actually pretty easy.

[1833.4s - 1837.5s] I'm going to teach you how to do that inside any of your favorite AI tools, whether that's

[1837.5s - 1842.4s] cloud code, codecs, chat GPT, grok, whatever it is.

[1842.4s - 1845.7s] Maybe you have a course you've been going through and you're thinking, if I just had

[1845.7s - 1849.4s] an AI agent do this for me, that'd be so much easier.

[1849.4s - 1853.7s] I'm going to show you how to take the videos in that course and turn them into a strategy

[1853.7s - 1854.7s] document.

[1854.7s - 1859.0s] Or maybe you found a YouTube video from your favorite trading YouTuber, or an academic

[1859.0s - 1864.3s] research paper, or a book with a great strategy, one that has an edge, and you want to turn

[1864.3s - 1867.2s] it into a process an AI agent can run.

[1867.2s - 1869.4s] I'm going to show you how to do that too.

[1869.4s - 1872.6s] Now, step two is the hard part.

[1872.6s - 1878.4s] That's where agents go and build out the actual AI trading agent that pulls in all of this data.

[1878.4s - 1882.4s] It's the hard part, and to be honest, it's the expensive part.

[1882.4s - 1884.0s] Why is it expensive?

[1884.0s - 1887.2s] Because building these agents is very heavy token usage.

[1887.2s - 1889.6s] They run for hours and hours.

[1889.6s - 1893.6s] So you're going to need at least the $200 cloud code subscription.

[1893.6s - 1897.5s] Then you need real-time data feeds, like Polygon or Databento.

[1897.5s - 1899.2s] That's another $200 a month.

[1899.2s - 1902.7s] So now we're at $400 a month just to run an agent.

[1902.7s - 1907.7s] And the best agents, like my Darkpool agent, tend to use some kind of unique, sophisticated

[1907.7s - 1913.1s] data, unusual whales, spot gamma, level two data, order flow.

[1913.1s - 1915.7s] That could cost you another $200 or $300.

[1915.7s - 1921.4s] So an agent that performs really well costs $400 to $700 a month just to run.

[1921.4s - 1925.8s] And that's before the learning curve, which takes months and really needs a software engineering

[1925.8s - 1926.8s] background.

[1926.8s - 1930.2s] So that's $400 to $700 a month before you've even placed a trade.

[1930.2s - 1931.2s] Exactly.

[1931.2s - 1936.1s] So I thought, what if there was a way to take that and make it easy for people?

[1936.1s - 1943.1s] So I took the hardest part and the most expensive part, and I decided I'm going to take that

[1943.1s - 1944.1s] on.

[1944.1s - 1945.3s] Here's how it works.

[1945.3s - 1947.9s] Step one, you create your own strategy.

[1947.9s - 1948.9s] I'll show you how.

[1948.9s - 1949.9s] That's easy.

[1949.9s - 1953.6s] Step two, the entire agent data harness, that's on me.

[1953.6s - 1955.5s] I'm going to handle that for you.

[1955.5s - 1960.2s] And get this, you're not going to need the $200 cloud code subscription.

[1960.2s - 1964.9s] You're not going to need a $200 real time data feed or the advanced data feeds or order

[1964.9s - 1965.8s] flow.

[1965.8s - 1970.0s] My agents handle all the heavy lifting and all the token usage.

[1970.0s - 1972.8s] Whenever you want to run your strategy, you call my agents.

[1972.8s - 1973.8s] I'll show you how.

[1973.8s - 1975.0s] It's very simple.

[1975.0s - 1979.2s] They automatically generate the report and the data, everything you need and pass it to

[1979.2s - 1980.2s] your agent.

[1980.2s - 1984.7s] And your agent does the last step, the easy part, interpreting that data and turning it

[1984.7s - 1985.7s] into a trade.

[1985.7s - 1987.6s] However, you decide to take it.

[1987.6s - 1989.8s] All the decision making is on your end.

[1989.8s - 1991.7s] You have full control.

[1991.7s - 1996.5s] So it's like you're getting a shortcut, access to all the infrastructure, all my R&D from the

[1996.5s - 1998.3s] past three years.

[1998.3s - 2001.2s] You skip all of that and go straight to the easy part.

[2001.2s - 2004.1s] You can have agents working for you in 24 hours.

[2004.1s - 2005.7s] And what's actually in the box.

[2005.7s - 2010.5s] It's called the agent accelerator and you get access to everything I just told you.

[2010.5s - 2016.8s] Step one, I'll show you how to turn any source material, a book, a YouTube video into a strategy.

[2016.8s - 2018.2s] You submit it to my agents.

[2018.2s - 2022.0s] They build out your entire strategy and you're ready to go.

[2022.0s - 2026.4s] Then if you want to, I'll show you how to connect it to Telegram like I showed you earlier.

[2026.4s - 2031.2s] The trades come in automatically and you just say, yes, I want this trade or no.

[2031.2s - 2032.5s] It's as simple as that.

[2032.5s - 2037.4s] So all the years of research, all the time you would have spent staring at charts or trying

[2037.4s - 2040.9s] to learn a strategy, you can just have agents do it for you.

[2040.9s - 2045.3s] I've had students going through this and they've given me the most incredible feedback.

[2045.3s - 2049.0s] People have told me they would have paid far more than what they paid for this.

[2049.0s - 2053.7s] I have people in my group with their agents running on prop firms and on futures, finally

[2053.7s - 2056.1s] having their agents work for them.

[2056.1s - 2058.7s] Here, I'll show you a couple of examples.

[2058.7s - 2060.2s] This is one of my students.

[2060.2s - 2064.2s] They set up their agent and you can see the telegram alerts coming in, connected to their

[2064.2s - 2065.6s] Lucid account.

[2065.6s - 2068.2s] And here's their trading calendar for September.

[2068.2s - 2072.0s] Another student came in with two strategies they'd used for years.

[2072.0s - 2076.7s] They couldn't get them to pass the back test, but with the discretionary agent method, both

[2076.7s - 2078.1s] returned edge.

[2078.1s - 2081.5s] And they do this in the evening, after work, after the kids go to bed.

[2081.5s - 2083.0s] So what does all that cost?

[2083.0s - 2088.5s] Look, being able to take any source and turn it into a good strategy, that alone is worth

[2088.5s - 2091.1s] about $997.

[2091.1s - 2093.1s] And the entire data harness?

[2093.1s - 2097.4s] Never having to look at a chart again, never having your emotions mess up a trade, a whole

[2097.4s - 2100.8s] team of agents, and all those years of research.

[2100.8s - 2106.7s] I spent hundreds of thousands of dollars on this, on research and on hiring developers.

[2106.7s - 2111.4s] And the automation, the whole telegram system connected to the agents, that alone could be

[2111.4s - 2113.9s] worth another $497.

[2113.9s - 2118.7s] This is worth tens of thousands of dollars, I'm not going to charge that.

[2118.7s - 2121.8s] The whole idea is to get people using AI agents.

[2121.8s - 2126.6s] My agents run every single day, and every report they generate costs me tokens and data

[2126.6s - 2127.6s] fees.

[2127.6s - 2129.9s] It's an ongoing expense.

[2129.9s - 2138.9s] So it's normally $497 a month, or you can get the full year for one payment of $1,997.

[2138.9s - 2141.1s] That gives you up to three agents.

[2141.1s - 2145.3s] If you want more, it's $197 per agent per month.

[2145.3s - 2148.3s] If you're just getting started, keep it simple.

[2148.3s - 2155.2s] Start right now at $497 a month, or do the entire year for $1,997.

[2155.2s - 2159.4s] Click the button below this video, you'll go to a secure checkout, and you'll get instant

[2159.4s - 2160.4s] access.

[2160.4s - 2162.7s] And if this sounds too good, you should be skeptical.

[2162.7s - 2165.0s] I'd be worried if you weren't.

[2165.0s - 2169.3s] That's exactly why every agent shows its work, and why you forward test it before you trust

[2169.3s - 2170.6s] it with a dollar.

[2170.6s - 2173.2s] And here's what a few of my students have said.

[2173.2s - 2178.2s] Daniel said, the agent is watching this for me, and it can manage it so much better than

[2178.2s - 2179.2s] I can.

[2179.2s - 2182.1s] Sarah said, I'm not a code guy.

[2182.1s - 2184.6s] The trading is the easier side for me.

[2184.6s - 2189.9s] And James said, I'm finally starting to get positive returns over a period of time.

[2189.9s - 2193.4s] That's really cool to hear.

[2193.4s - 2195.7s] So stop staring at the charts.

[2195.7s - 2196.7s] That was me.

[2196.7s - 2201.7s] I used to stare at charts all the time, and waste so much time trying to trade manually,

[2201.7s - 2206.7s] jumping from strategy to strategy, always finding something new, and getting it wrong.

[2206.7s - 2210.8s] And it was really difficult to have a job and also try to learn trading.

[2210.8s - 2212.7s] It was just too much.

[2212.7s - 2214.7s] Now I get to do the fun part.

[2214.7s - 2217.7s] Build the agents, find a really successful strategy.

[2217.7s - 2219.5s] I don't have to invent the strategies.

[2219.5s - 2223.5s] I find somebody who's already successful, and I have an agent learn how to trade like

[2223.5s - 2224.5s] them.

[2224.5s - 2230.4s] Ray Dalio says, the holy grail of investing is having diversified streams of investments.

[2230.4s - 2232.2s] The same is true with trading.

[2232.2s - 2237.7s] You want trend following, mean reversion, different assets, working at different times.

[2237.7s - 2242.7s] As a single trader, you could never do that, because you had to specialize in one thing.

[2242.7s - 2244.3s] That's no longer a bottleneck.

[2244.3s - 2246.0s] The agents do the work.

[2246.0s - 2249.9s] It's like having a whole desk of traders, and you choose who's on the team.

[2249.9s - 2252.9s] Uncorrelated strategies that work well together.

[2252.9s - 2255.2s] So you're not the one doing the research.

[2255.2s - 2257.5s] You're not the one staring at the charts.

[2257.5s - 2262.5s] Your job is to create these agents, stack them one after the other, and be a portfolio

[2262.5s - 2263.6s] manager.

[2263.6s - 2265.9s] You no longer have to be a trader.

[2265.9s - 2268.5s] Now you can be a fund manager.

[2268.5s - 2273.4s] That's why I like to say we're running our own AI trading fund.

[2273.4s - 2274.4s] Let's do some questions.

[2274.4s - 2275.8s] I've got loads coming in.

[2275.8s - 2277.6s] First one, and it's the big one.

[2277.6s - 2279.7s] Isn't this just another trading bot?

[2279.7s - 2282.3s] Before all of this, there were algorithms.

[2282.3s - 2284.3s] Now there's intelligence.

[2284.3s - 2288.4s] The old way is automation that follows rules, number crunching.

[2288.4s - 2293.0s] An agent reads the chart, reads the news, weighs the setup, and shows you it's reasoning

[2293.0s - 2294.2s] out loud.

[2294.2s - 2296.2s] We couldn't automate reasoning before.

[2296.2s - 2298.6s] We couldn't automate discretionary trading.

[2298.6s - 2299.7s] Now we can.

[2299.7s - 2300.7s] Why now?

[2300.7s - 2301.7s] What changed?

[2301.7s - 2303.7s] This didn't exist 18 months ago.

[2303.7s - 2306.8s] A year ago, agents weren't really good at trading.

[2306.8s - 2309.6s] In the past six months, they crossed a threshold.

[2309.6s - 2313.7s] They're getting exceptionally good at this, and they're only going to get better.

[2313.7s - 2316.9s] I've pasted my chart into chat GPT and asked if it's a good trade.

[2316.9s - 2317.9s] Nothing.

[2317.9s - 2318.9s] Why is this different?

[2318.9s - 2320.4s] I'm sure we've all done that.

[2320.4s - 2325.2s] But all you're doing is giving the AI the same data an algorithm already has.

[2325.2s - 2328.2s] It's like sitting a great analyst down to do arithmetic.

[2328.2s - 2331.1s] Same data, same answers out, no edge.

[2331.1s - 2332.8s] Don't think of it as a calculator.

[2332.8s - 2334.4s] Think of it as an analyst.

[2334.4s - 2335.6s] Is it a black box?

[2335.6s - 2339.1s] Look, you ask it, and it answers in plain English.

[2339.1s - 2343.4s] It's not some black box where you have no idea why the agents entering the trade.

[2343.4s - 2348.0s] You see exactly what's happening and why, and it's a great learning tool because you actually

[2348.0s - 2350.1s] get to see what makes a great setup.

[2350.1s - 2352.5s] Do I need to know how to code?

[2352.5s - 2355.1s] You don't have to type a single line of code.

[2355.1s - 2356.4s] Claude does the work.

[2356.4s - 2359.2s] As long as you can type a command in, you'll be good to go.

[2359.2s - 2364.1s] I've taken people with zero coding experience, and within an hour they're like, this is actually

[2364.1s - 2365.6s] not that hard.

[2365.6s - 2369.0s] Why not just ask Claude to build me a trading bot myself?

[2369.0s - 2374.1s] It's really easy to jump into Claude and say, build it, and you end up with a mess.

[2374.1s - 2375.3s] There's structure.

[2375.3s - 2378.3s] My background is robotics engineering and software.

[2378.3s - 2382.3s] There are simple patterns that keep it clean, and that's how you get something reliable

[2382.3s - 2383.3s] and consistent.

[2383.3s - 2385.7s] Won't you just overfit it until it looks good?

[2385.7s - 2390.1s] You don't want to optimize every little parameter so it works in your back test and then fails

[2390.1s - 2391.4s] moving forward.

[2391.4s - 2392.8s] You want it robust.

[2392.8s - 2395.2s] Move the settings a little, and it still works.

[2395.2s - 2397.3s] And we don't overfit the prompt either.

[2397.3s - 2402.1s] We want the agent to understand the principle of a good trade and think from first principles.

[2402.1s - 2403.9s] So are you selling me signals?

[2403.9s - 2405.0s] Your strategy?

[2405.0s - 2407.4s] It's not a signal you blindly follow.

[2407.4s - 2411.8s] You see the reasoning and the conviction, so you're learning at the same time.

[2411.8s - 2414.0s] And I don't have to invent the strategies.

[2414.0s - 2418.8s] I find someone who's already successful and generously shares how they trade, and an agent

[2418.8s - 2420.1s] learns to trade like them.

[2420.1s - 2421.7s] What markets does it work on?

[2421.7s - 2422.7s] Can it scalp?

[2422.7s - 2425.0s] Any market a human analyst can study.

[2425.0s - 2428.8s] Futures, options, equities, crypto, forex?

[2428.8s - 2434.4s] It's not for high frequency because an agent needs a few seconds, sometimes a minute to think.

[2434.4s - 2436.6s] Anything over five minutes is pretty doable.

[2436.6s - 2439.2s] How much of my day does this take?

[2439.2s - 2443.5s] Rather than looking through a hundred charts, I'm looking at three, and I can read why they're

[2443.5s - 2445.2s] good opportunities.

[2445.2s - 2448.4s] Five minutes on the things that matter, rather than my whole day.

[2448.4s - 2449.4s] I've got a job.

[2449.4s - 2450.4s] Can I fit this in?

[2450.4s - 2452.7s] It was really hard to have a job and learn trading.

[2452.7s - 2454.2s] It was just too much.

[2454.2s - 2456.0s] Now I get to do the fun part.

[2456.0s - 2460.3s] Build the agents, find a really successful strategy, and let them do the watching.

[2460.3s - 2462.7s] Does my computer have to be on all day?

[2462.7s - 2467.7s] You can run it locally or remotely, so even if your computer is off or you're traveling,

[2467.7s - 2471.1s] the agent still runs and messages you when it finds a trade.

[2471.1s - 2472.5s] What does it cost to run?

[2472.5s - 2478.8s] You just need access to any AI agent, whether that's GRAC or CLOD code or codecs or whatever.

[2478.8s - 2481.4s] Normally, just a $20 plan is sufficient.

[2481.4s - 2483.4s] I'm handling all the heavy lifting.

[2483.4s - 2486.3s] My agents are doing all the analysis and thinking.

[2486.3s - 2490.0s] That's why I have many, many subscriptions of the $200 plan.

[2490.0s - 2491.7s] But you don't worry about any of that.

[2491.7s - 2493.5s] You can just stick with a $20 plan.

[2493.5s - 2494.5s] You'll be fine.

[2494.5s - 2495.5s] Which broker?

[2495.5s - 2496.5s] Does it work with mine?

[2496.5s - 2499.1s] If your broker has an API, you can connect it.

[2499.1s - 2501.1s] And if it doesn't, use the co-pilot.

[2501.1s - 2504.3s] It alerts you and you place the trade however you do it now.

[2504.3s - 2506.5s] It doesn't have to touch your current setup.

[2506.5s - 2509.6s] Is CLOD code actually connecting to my account?

[2509.6s - 2512.7s] Your AI agent is connected to an execution script.

[2512.7s - 2515.3s] And those scripts all have safety guardrails.

[2515.3s - 2517.4s] And of course, you can paper trade.

[2517.4s - 2521.6s] Connect it to a paper account and watch it working before you use any real money.

[2521.6s - 2522.6s] That's highly encouraged.

[2522.6s - 2524.3s] That happens when it loses.

[2524.3s - 2528.8s] You'll never find one strategy that's perfect and always up and to the right.

[2528.8s - 2531.9s] But combine them and you get a much smoother line.

[2531.9s - 2534.6s] You keep your return and cut your drawdown.

[2534.6s - 2535.6s] That's the whole game.

[2535.6s - 2538.5s] If this worked, wouldn't the hedge funds already own it?

[2538.5s - 2539.5s] Am I too late?

[2539.5s - 2542.2s] If you're learning this now, you're early.

[2542.2s - 2543.9s] That's why there's so much of an edge.

[2543.9s - 2546.4s] It hasn't been eroded or saturated yet.

[2546.4s - 2548.9s] Algorithms have been around for decades.

[2548.9s - 2550.7s] Trading agents are brand new.

[2550.7s - 2553.6s] In five or ten years, this will be the standard way.

[2553.6s - 2555.4s] What happens once I've built it?

[2555.4s - 2557.0s] Am I locked into anything?

[2557.0s - 2559.6s] Your strategy and your agent are yours.

[2559.6s - 2562.2s] And all the decision making stays on your end.

[2562.2s - 2563.8s] You have full control.

[2563.8s - 2568.8s] The heavy lifting, the data harness, the feeds and the token usage runs on my agents.

[2568.8s - 2570.6s] And that's what the monthly plan covers.

[2570.6s - 2572.1s] Is it only useful for trading?

[2572.1s - 2574.0s] You'll become a cloud code expert.

[2574.0s - 2577.4s] If you learn it for trading, you can learn it for pretty much everything else.

[2577.4s - 2578.8s] You'll have this superpower.

[2578.8s - 2582.8s] What can I trade with it?

[2582.8s - 2585.2s] It works for any kind of trading.

[2585.2s - 2588.1s] Whatever you were planning to trade before, you can trade now.

[2588.1s - 2590.3s] It works for anything you want to trade.

[2590.3s - 2591.3s] Last one.

[2591.3s - 2592.3s] Who's this not for?

[2592.3s - 2598.1s] It's not for people who don't want to learn anything about AI agents.

[2598.1s - 2601.4s] You'll still need to learn how to use cloud, or grok, or codecs.

[2601.4s - 2607.3s] I'll make it super simple, but you need to put on your learner's hat.

[2607.3s - 2609.5s] So let's go through it one more time.

[2609.5s - 2612.9s] This is everything you're going to get.

[2612.9s - 2613.9s] Step one.

[2613.9s - 2620.3s] I'll show you how to turn any source, a course, a YouTube video, a book, into a strategy.

[2620.3s - 2624.1s] That alone is worth about $997.

[2624.1s - 2625.1s] Step two.

[2625.1s - 2628.8s] The entire Agentic Data Harness done for you.

[2628.8s - 2633.8s] My agents do the heavy lifting, the data feeds, and the token usage, so you don't pay for any

[2633.8s - 2634.8s] of that.

[2634.8s - 2638.6s] That's worth tens of thousands of dollars.

[2638.6s - 2639.6s] Step three.

[2639.6s - 2640.8s] The automation.

[2640.8s - 2644.0s] The whole telegram system connected to your agents.

[2644.0s - 2646.6s] That's worth another $497.

[2646.6s - 2649.7s] And you can have agents working for you in 24 hours.

[2649.7s - 2655.5s] It's $497 a month, or the whole year for $1,997.

[2655.5s - 2660.5s] So remember, if you can test it on old prices, somebody already has.

[2660.5s - 2663.2s] The money is in what you can't test.

[2663.2s - 2665.0s] That's what professionals trade.

[2665.0s - 2667.2s] And now you can too.

[2667.2s - 2669.1s] One agent becomes a team.

[2669.1s - 2671.3s] A team becomes your fund.

[2671.3s - 2674.2s] Your first agent is closer than you think.

[2674.2s - 2675.9s] And look, you've got to do it now.

[2675.9s - 2678.0s] Click the button below, and I'll see you inside.

[2678.0s - 2679.3s] Mike, thank you.

[2679.3s - 2681.5s] And if you're watching the recording, the link's right below.


---

## Clean Transcript

So, today I have a guest who's a quantitative trader. He's been modelling markets for over a decade, and he's actually published academic papers on modelling financial markets using principles from engineering and physics. He was coding up quantitative trading bots way before chat GPT even existed, and over the past three years he's been diving into how to use large language models and AI agents for trading, and what he's built is honestly incredible. He's gone beyond using algorithms. He trades an entirely new way with AI agents. He calls it a Gentic trading. He now has a team of AI trading agents working for him 24-7, watching the market. He doesn't stare at charts anymore, he doesn't do the analysis, he doesn't do the research. His agents do all of it. His main job now is finding new agents and building new agents. That's where he spends his time, not staring at charts, building agents. But we're live, welcome everyone, and if you're catching the recording of this later, welcome to you too. And today he's going to show us how he built his AI trading team and how this new way of trading works. So without further ado, Mike, welcome. Thanks for having me. I'm excited to show this. I'm going to show you how to build an AI trading agent that trades on judgment, not algorithms. So a trader can finally trade an edge hedge funds can't take without sitting at the screen all day, and without knowing how to code. Without knowing how to code, I'm holding you to that. Okay, so you have your laptop here today, would you mind sharing your screen and walking us through this? Yeah, of course. Let me share my screen. So take me back. Where does this start for you? I've always had this dream of building an algorithm that would basically trade for me and be profitable. And for over a decade, literally, I was doing this in my spare time. I was an engineer by trade, and then I started my own business. But in my spare time, I was always testing ideas. And as you mentioned, I published a paper on modeling financial markets. It's always been a passion of mine. So I've always done quantitative trading, but I was always dissatisfied with the results. I build something and it was overfit. I'd spend weeks, if not months, building up some algorithm and I'd get so excited because I was making it better and better and it was looking like it was going to be this amazing algorithm. And you can't help but think, man, this is going to change my life once this goes live. But time and time again, I'd find out that somewhere in my code, there was some kind of bias, some kind of look ahead. Inevitably, there was one tiny line of code out of thousands and thousands that peaked into the future, even by a split second. And that one line made the results look amazing. Hang on. I was just peeking into the future. Right. And I got so frustrated because this happened to me what feels like countless times. Probably a hundred times I'd found something I thought was going to be this life-changing breakthrough and then it just didn't work. It was a lie. It was a mistake. And time and time again, I went through this roller coaster of emotion because I thought, man, I've really found something here. So eventually I became disillusioned with quantitative trading. And I thought, maybe there's really no edge here. Maybe the hedge funds have taken all the edge and there's really no way to make this work. But you didn't stop. No. I kept learning new strategies and every once in a while I'd test one. Crypto, Bitcoin grid trading bots, 0DTSPX options, swing trading, futures trading, whatever it was. I'd always try these things. But I realized there seemed to be something fundamentally wrong with the way we were creating algorithms. On one side, there were these discretionary traders, these professional traders who were successful. They were doing something right. And on the other side, we had quantitative trading, which you can be really successful with as a hedge fund if you have all the capital and all the compute. But as a one-man team, how do you compete with that? I'd spent a decade looking at charts, a decade just analyzing the numbers, not looking at anything from the fundamental side, because my whole goal was how do I automate this? If I had to go and do research on the actual stocks and start reading papers and all of that, that's not automated at all. That defeats the purpose. So I was always wondering, man, if there was just a way to combine these two worlds. If you could take the fundamentals and the technicals and combine them. And little did I know, that was going to become possible once large language models came on the scene. Once Chat GPT showed up, there was this new tool that wasn't just a computer that could calculate numbers. It was almost like a word calculator. You could give it text, you could give it a research paper, you could give it qualitative information, and it could make a decision from that. That's when I had my first aha moment. This could actually be the merging of the two worlds, where technical analysis and fundamental analysis come together in one system that can be automated. So I got enthralled by this opportunity. And about three years ago, I started spending basically all my spare time testing these ideas. This was back when there wasn't cloud code, there wasn't grok, there wasn't codecs or anything like that. I was still coding by hand, sending the data into the AI's API, maybe some screenshots of a chart, maybe some news data, and seeing if I could pull any edge out of it. And I spent thousands of dollars testing this, because back then, the API was really expensive. And I found out that just giving Chat GPT pictures of a chart and wishing and hoping it's going to magically have an edge just doesn't work. So I thought, okay, there's got to be a better way. And I went down this rabbit hole, I tested every way I could think of. I tested algorithms and AI combined, and that started to show some promise. Then I built what's called a data harness, where I could send in all different types of data, like news data. I even built machine learning models where the AI would create the labels. I basically did everything you could possibly think of. And I was still dissatisfied. Everything was still missing. So I put it on the shelf for a couple of months thinking, okay, maybe this isn't going to work. And then, about two years ago, Cloud Code came out. I was a super early adopter. I was playing around with it before anybody really knew what it was. And I quickly realized, wait a minute, this could be the thing that actually works. Because a normal algorithm triggers an entry, sets up the trade, and lets it play out. But what if the agent not only triggered the entry, but was constantly watching the stock and deciding, should I enter? The way a professional watches the trade. And then, what if it was managing that trade? Every moment looking for updates on that stock. If any news came out, looking at the patterns in the chart, the technicals, the fundamentals, and managing the trade in real time. That's when I started seeing how this whole picture could come together. So I spent about a year testing that with this new, agentic harness. Building tools that would decide how to enter a trade and manage it in real time using all these different layers of data. And I was getting much closer. I started seeing much better results. But I still felt like something was missing. Because I was doing all of this in back testing, I'd build a harness with all the data and have the agent use past data, sanitized so there were no future data leaks. It was a very complicated process. So I was back testing, but now with agents using cloud code and codecs, not algorithms anymore. So we were officially agentic trading, but still back testing. And I kept getting better results, but it still wasn't a breakthrough. So what was the breakthrough? I had this epiphany one day. I found an interview with Monish Pabrai where he talked about value investing, and I thought he had such an interesting strategy. And I thought, what if I could have an agent do that analysis? He broke the whole analysis down in the interview, so the agent could do all of it. And a lot of his method was purely fundamental. There were very few technical data points. So I thought, I'm going to build an agent, but for the first time ever, I'm not going to back test it. I'm just going to forward test it. I'll paper trade it forward and see what happens. And because I wasn't back testing it, I realized I had so much freedom to get extra data. Data you can't mine in a back test. Some data you have history for, so you can back test it, but some data you can only get in real time. So I built the agent to pull all its data in real time. Forget about all these historical feeds. It just goes and gets as much data as it needs to make a decision right now. So I built the agent to follow his system, and the first time it ran, it made its decision in real time. I thought, okay, that's interesting. So I put in a paper trade. One day goes by two days, three days, positive green, green, green, a week goes by two weeks. And now I'm looking at the chart and I'm like, wow, this entry was what I'd been trying to get my algorithms to find for over a decade. Maybe it was a coincidence, but the way it entered was spot on. I let it play out over a month or two and it blew me away. So I did this over and over again. And here are some of the entries it took. Over and over. It was spot on with the entry. And I thought, this is either a crazy coincidence or there's something to this. And that's when I realized I'd been doing it wrong this entire time. I'd spent so much time back testing and I realized I'd been playing the hedge funds game this entire time. If I can back test it, then so can they. And if they can back test it, they have. They have so much compute, there's no way I can compete with that. But you know what they can't do? They can't forward test every strategy. Look, a hedge fund or even a smart person with cloud code these days can back test a thousand strategies over 20 years of data and do it in an afternoon. Imagine how much computing that is, but you can only forward test one day at a time. So there's infinitely less compute in it. And if your agents use real time data and use discretion, not just rules, it's even harder to copy. This is still such a brand new opportunity. So if I want to find an edge, I have to forward test. I have to do it the way a real professional trader does it. So I started studying how professional traders actually work. I'd been studying them for years, but I wasn't doing what they do. A professional trader has a thesis, an idea about an edge. They trade that strategy in real time every single day and they journal their trades. And every week they go through their journal and ask, what could I do to improve this strategy? Maybe they see their afternoon trades were better than their morning trades. So they start taking more afternoon trades. Or maybe they see that the trades were more call buying was coming in did much better. So they lean into those and they optimize their strategy, but see how they do it forward in real time. And I realized, wait a minute, I could do the exact same thing with my agents. Every single time the pobry agent entered a trade, it documented the exact decision, the exact criteria, the exact moment in time, everything behind the decision. It was already journaling the same way a professional trader would. So I went through the trades with it and I said, okay, I want you to optimize this strategy. And it found one thing that improved it significantly. It made that one tweak and after that, the performance got even better. And I realized, hold on. This entire feedback loop is exactly what professional traders do and my agent just did a hundred percent of it. That's when it clicked for me. This is the new way to trade. In a couple of years, this is what everybody will be doing. And for someone watching this right now, if you're watching this right now, you're seeing how to do this early. This is what agentic trading is. You have a thesis, a reason to believe in an edge. And then you have an agent trade that edge in real time, taking advantage of information that hedge funds can't use, can't back test and can't compute. It reads qualitative information and comes up with its own judgments. It's discretionary trading, the way a professional trader trades. That used to be completely unscalable. But now we can have 10 agents, 100 agents trading with discretion on our behalf at scale. That's never been possible in history before. And every single day, those agents document every trade and every decision. And every week, they optimize their decisions and get better and better over time. And here's the biggest part. Now we can have strategies that adapt, get better over time, and adapt with the market. The problem with algorithms is that they're static. As the market changes, they don't. But our agents can adapt, improve, and evolve as the market changes. That's the feedback loop that trades the way a professional would. And that's what agentic trading is all about. So let me show you what that judgment actually looks like. An algorithm is like a fire alarm. It beeps when there's a real fire. It also beeps when you're just cooking a steak. It can't tell the difference. A professional trader is the firefighter. He walks in and looks around. There's smoke, but it's just dinner. That's what saves a trader from the bad trades, knowing which beeps to ignore. Give me a real one. What does that look like on a chart? Take M&Q, the NASDAQ futures. It's one trade on the hundred biggest tech companies at once. An algorithm sees a breakout. The price just broke above its high of the morning. So it buys. A professional sees the breakout, too. But then he looks around. The Fed speaks at two o'clock and the whole market could swing either way. The S&P 500 isn't breaking out with it. Only the NASDAQ is moving. It's lunchtime. Hardly anyone is trading, so the move has nobody behind it. And Nvidia, the biggest company in the NASDAQ, reports earnings tonight. So he passes. Same chart, different answer. That one pass saves him a loss and a bad night's sleep. And the other way round. When does he say yes? Here's another one. On a stock. An algorithm sees the price dip back to its average and bounce. That's its signal to buy. The professional looks around. The CEO just bought a million dollars of the stock with his own money. The company's sales are really growing. They didn't just buy another company to look bigger. And the economy is helping this kind of business right now. Not hurting it. So he doesn't just buy. He buys more than usual because everything lines up. That's where the big wins come from. Bedding bigger only when everything lines up. Now think about all of that. The Fed, the S&P, the time of day, Nvidia's earnings, the CEO's trades, the company's sales, the economy. No one could ever test all of that together on old prices. Every day it's a different mix and it takes judgment to weigh it. That's the edge. And that's exactly why a hedge fund's computer can't find it. But a professional sits there all day doing that. That's the whole problem, isn't it? A professional trades it in real time, sitting at the screen all day. And now an AI agent can trade it in real time, every day. It sees the alarm and then it looks around, like the professional. So a trader gets the professional's judgment without the professional's 12-hour day. Let's define it then. When you say agent, what do you actually mean? Because everyone's saying AI now. Before, there were only algorithms. Now there is intelligence. Real automation could only follow rules, number crunching. An agent reads the chart, reads the news, weighs the setup, and reasons out loud before it acts. Here's what an algorithm actually is. A rule. That's it. If price closes above the moving average, buy. If it closes below, sell. Two lines. It never gets tired, never gets scared, never skips a signal. Bought the breakout. Rode it. Plus 12.1%. And it works. Same rule. Different chart. Until it doesn't. Same two lines. It cannot tell this breakout from the last one. Bought the breakout, whipsawd straight back out. Minus 3.4% disciplined, but blind. So the rule is the fire alarm. Exactly. And an agent is not a calculator. It is an analyst. What makes a good discretionary trader is that they weigh things that are not all just numbers. What is the one job an algorithm has never been able to do? It can read this morning's news and weigh it against the setup. Read the filing and say what actually changed this quarter. weigh the macro climate before it takes the risk. Know why a stock is moving. Not just that it is. And change its mind when the reason breaks. So whose judgment is it using? Where does that come from? From traders who've already proven it. We hand you reference traders. Some of the best in the world. Mark Minervini, William O'Neill, Stan Weinstein, Dan Zanger, Martin Look, Monish Pabrai. We turn each one into your own agent. Walk me through how it decides. The first breakthrough was a supervisor. The rule fires. And before anything happens, the agent reads the setup. Price closed above the moving average and the base under it held for weeks. Volume came in 40% heavier than average on the break, so there's real demand behind it. The broader market is soft today, so I don't want full exposure. Risk back to the moving average is 2.1%. That's a stop I can live with. Take it. Half size. Same rule. Different chart. The rule wants to buy here too. But the trend behind it is still down. Every rally for the last two months has been sold. Volume on the break is lighter than an average day. Nobody's chasing this. And it's running straight into the level that capped it last month. Skip it. The rule took it anyway and lost. The algorithm can't say no. The agent can. Just a firefighter again. Then the agents got real tools. You give it tools and it goes out and does the work for you. Get charts. Do research. Economic data. Read the news. And then agents that manage the whole trade. The entry, the stop, where it trails it. Start to finish. That's what changed everything. What is it actually reading day to day? Take the insider scout. It pulls today's filings where executives bought their own company's stock with their own money. It checks every buy, studies the CEO and the board, ways whether the size is meaningful, hunts for this week's catalyst, reads the chart for confirmation, and grades it A, B, or C. None of that is a number. And all of it runs before I wake up. A human could do all of this. It would just take all week. Honestly, it sounds complicated. It looks complicated. It's actually Lego. Using these agents looks like a mess of moving parts, but it all consolidates into one clean build than one simple command. I sit down with my coffee and send my agents out. They do the analysis. One command every morning. And you can run this in whichever one you already use, Claude code, chat GPT, or grok. Can you show us? Not slides. The real. Let me show you. Real agents I've built running right now. Alright, now I'm going to walk you through how my agents work, and what this dashboard looks like. This is my dashboard. This is what I call my alpha agents. And basically how this works is I have all these agents. They're all working all the time for me, no matter what time of day. You can see they have a certain time they're going to restart their runs, and then they'll manage their trades throughout the day. Let's look into this one. This one's new, and it looks for an NQ sweep of an obvious liquidity pool. It's still new. So far it's up 4R, and you can see it runs at 1.55 AM, so I'm asleep when this is working for me, right? Now here's another one. The 8 EMA pullback. This one's also new, and it's starting to get some really good traction. And this is what I do. I look at how the agents are working over the course of a month. I forward test them and see if I'd want to start trading them live. This one, I'm actually now connected to my broker. It's trading live. And here are some of the trades that it took recently. You can actually dive in and see exactly how the trade played out. And we can see what it's watching right now. So right now it's in these two trades, and it's watching these, as well as looking for an entry. So they're working for me all the time. We can also see the entire trade log here. Let's also look at another one of my darkpool agents. I watched this one for about two weeks, and it was doing really well. So I started trading it live recently, and it's doing fantastic. We can just take a look at some of these trades. We can also replay these trades. So we can actually see what the agent was thinking when it entered the trade. So here you can see everything it was thinking about as it went through and made its decision to enter this trade. And again, the agent's looking for all its criteria. In this case, it's looking for a darkpool transaction. We can see the put wall. It's right around our stop. And then our target is right below the call wall. Let's see what happens here. It's actively managing the trade. It's constantly looking at what's happening. We hit our target, and it's out. So this is how my agents work for me, 24-7. They're always watching the market, and I have diversified agents. I have agents that do equities. I have agents that do futures trading. I have agents that are looking at option strategies. And you can have all these different agents constantly working for you, 24-7. Having a diversified, uncorrelated portfolio. And that's the number one thing that we want. We want a portfolio that is uncorrelated, because Ray Dalio always talks about what the holy grail of investing is, and it's having uncorrelated strategies, uncorrelated streams of investment. So that's what we're trying to do here. We want to create agents that are working for us and that are uncorrelated. So that's a little sneak peek of how that works and what it looks like. I want you to have agents that are fully working for you. And by the way, I have these all connected to my telegram. And this is something I could show you how to do. You create an agent and connect it to your telegram. And basically how it works, just as an example here. These are the trades coming in from my darkpool agent. You can see a lot of trades came in here. It depends on the agent, but this darkpool agent does a scan in the morning, so I'll get a lot of trades that come in. And you can see how I just have to click yes to enter the trade, and the trade will enter like this. And then you can see it gets filled. And yeah, it's really that simple. Now you can see all these trades here that I entered, all happening automatically. All this research, all of this analysis, technical, fundamentals, everything in between. The agent can work for 10, 20, 30 minutes, analyzing all of this for me. And I have dozens of agents doing all this, and I don't have to look at a chart at all. And here we have an agent that's moving its stop. So it's managing the trade. This one just exited the eight EMA pullback for 2.65 R. And R is a measure of risk and reward. So it got 2.65 times what it risked. So here's another one, 0.82 R. Here's a 0.38 R win, a 0.47 R win, a 1.05 R win, 0.28 R, 1.35 R. So it's a great day here. Here's the first loss of that day, negative 0.59 R. So you can see it didn't wait to hit its stop loss. It actually exited early to say, hey, this trade isn't something I want to continue to hold. It's managing the trade the entire time. Another one, negative 0.24 R. The agent saw, hey, this is a trade I want to get out of. It didn't wait to get stopped out. Another one, negative 0.05 R. It basically broke even, managing the trade the entire time and got out. Here we got 0.2 R, 0.19 R, 0.49 R, 0.73 R. And then on to the next day, where it's buying again, many, many trades. And of course, it has losers, like this one, negative 1 R. But you just saw the performance. And that's the whole idea. We want to have these agents working for us 24.7, and they're just going to send these orders for us. We can take them or not take them. And then we can track the performance over time. And the main goal is, because these agents are documenting every single decision they're making, we're able to optimize. It's able to journal its trades. So I'll show you the journal real quick. It can journal its trades, and then it can tell us how it's going to optimize its decisions, what worked, what didn't work, and then it can get better and better over time. So I found a trade and sent it to your phone. Brilliant. But here's my question, and I think it's everyone's question. If you can't test this on old prices, how do you know it actually works? The same way a professional does. The agent writes down every trade and why it made it. Then it looks back, sees what's working, and gets better. Every day that agent's running, it's learning from its mistakes, it's getting better, and you're gathering that data. It journals the same way a human trader does. Gimme one. A real one. Here's a trade one of my AI agents took recently. Data Dog, a software company. A big investor was buying millions of dollars of the stock. That's the alarm. So the algorithm buys right here. The same day, the price dropped, and the algorithm lost. The agents saw the same big buyer, but it looked around first. By the afternoon, most traders were betting the price would fall. So it didn't buy. Two days later, Data Dog was down 14%. A week later, the agent checked again. The price dipped at the open, then climbed right back up. And a big buyer stepped in. This time it bought. It sold the next day for a profit. Same stock, same alarm, two different answers. Both right, that's judgment. And it learns from those? When this agent looked back, it found that its best trades had one thing in common. Lots of other traders were betting the price would go up. So now, when it sees that, it buys more. Shenier Energy, October 22nd, was one of those. It made more than three times what it risked. Here's that agent right now, 125 trades closed, 66% winners, plus 47R. Every week, it learns a little more. So a trader's edge grows, instead of fading away. And this is what it did on its last working day. 13 trade ideas, 21 positions managed, 48 notes written, every single day. Do I have to trust it with my money from day one? You don't have to blindly trust it, and you shouldn't. The main goal is really a co-pilot. It filters trades for you. Instead of looking at 100 trades, you just look at three. You run it on paper first, every call, and every reason on the record. You watch it work before a dollar is at risk. And once you see it, then you start adding size. It also protects your attention. Your attention is your most valuable asset. The agent watches every few seconds and pushes you only what matters. Does it actually place the trade? Or do I? These agents are always working for you. But they don't have to place a single trade. The moment one finds a setup, it alerts you. Here's the trade. Here's the idea. Want it? Click Yes. If you're connected to your broker, it places it. Not connected. You place it yourself. It's a tool. You stay in control. And if someone's trading a funded account, a prop firm, then it's even better. You build an agent that fully understands your firm's rules. The daily loss limit, the drawdown, and you back test it to see if it would pass the challenge and actually get paid out. If your firm doesn't allow automation, you don't automate. The agent does the analysis and says this is a good trade, and you go and place the order. Every prop firm allows that. You're just using a tool. And it doesn't matter what you trade. Futures, options, stocks, crypto, forex. If a human can do it, an agent can do it. So one agent. That's the go. One agent is the start. Not the goal. Once you trust one, you build the next, then the next. Ray Dalio says the holy grail of investing is uncorrelated diversification. It's not about having a lot of agents. It's about having the right agents that don't lose at the same time. A breakout agent. A mean reversion agent. A Bitcoin trend agent that barely moves with the rest. Stack them, and the return holds while the drawdown shrinks. Stack agents whose edges don't move together, and you don't have a strategy. You have a fund. That's how Dalio built Bridgewater. For the first time, one person can run it. You can think of yourself as a fund manager now. You're not sitting there trading. You're picking which agents are on your team. Okay, I'll be honest. I want this. How does someone actually get started? Look, this took me years to figure out. I've had over a decade of experience as a software engineer, developing software. So at first I thought, man, I wish there was a way to get somebody up and running in one or two days with agent trading. But the reality is, there's just too much of a learning curve. Learning how to program these agents, how they're connected to code, and then how to use the agent to harness, and there's a lot of data engineering that goes into that. So I thought, man, there's got to be an easier way to do this. And I realized the hardest part of this whole process is gathering all of the data for the agent to make its decision. Let's say there are three steps. Step number one, you decide what strategy you want to use and what the criteria of that strategy are. That part is actually pretty easy. I'm going to teach you how to do that inside any of your favorite AI tools, whether that's cloud code, codecs, chat GPT, grok, whatever it is. Maybe you have a course you've been going through and you're thinking, if I just had an AI agent do this for me, that'd be so much easier. I'm going to show you how to take the videos in that course and turn them into a strategy document. Or maybe you found a YouTube video from your favorite trading YouTuber, or an academic research paper, or a book with a great strategy, one that has an edge, and you want to turn it into a process an AI agent can run. I'm going to show you how to do that too. Now, step two is the hard part. That's where agents go and build out the actual AI trading agent that pulls in all of this data. It's the hard part, and to be honest, it's the expensive part. Why is it expensive? Because building these agents is very heavy token usage. They run for hours and hours. So you're going to need at least the $200 cloud code subscription. Then you need real-time data feeds, like Polygon or Databento. That's another $200 a month. So now we're at $400 a month just to run an agent. And the best agents, like my Darkpool agent, tend to use some kind of unique, sophisticated data, unusual whales, spot gamma, level two data, order flow. That could cost you another $200 or $300. So an agent that performs really well costs $400 to $700 a month just to run. And that's before the learning curve, which takes months and really needs a software engineering background. So that's $400 to $700 a month before you've even placed a trade. Exactly. So I thought, what if there was a way to take that and make it easy for people? So I took the hardest part and the most expensive part, and I decided I'm going to take that on. Here's how it works. Step one, you create your own strategy. I'll show you how. That's easy. Step two, the entire agent data harness, that's on me. I'm going to handle that for you. And get this, you're not going to need the $200 cloud code subscription. You're not going to need a $200 real time data feed or the advanced data feeds or order flow. My agents handle all the heavy lifting and all the token usage. Whenever you want to run your strategy, you call my agents. I'll show you how. It's very simple. They automatically generate the report and the data, everything you need and pass it to your agent. And your agent does the last step, the easy part, interpreting that data and turning it into a trade. However, you decide to take it. All the decision making is on your end. You have full control. So it's like you're getting a shortcut, access to all the infrastructure, all my R&D from the past three years. You skip all of that and go straight to the easy part. You can have agents working for you in 24 hours. And what's actually in the box. It's called the agent accelerator and you get access to everything I just told you. Step one, I'll show you how to turn any source material, a book, a YouTube video into a strategy. You submit it to my agents. They build out your entire strategy and you're ready to go. Then if you want to, I'll show you how to connect it to Telegram like I showed you earlier. The trades come in automatically and you just say, yes, I want this trade or no. It's as simple as that. So all the years of research, all the time you would have spent staring at charts or trying to learn a strategy, you can just have agents do it for you. I've had students going through this and they've given me the most incredible feedback. People have told me they would have paid far more than what they paid for this. I have people in my group with their agents running on prop firms and on futures, finally having their agents work for them. Here, I'll show you a couple of examples. This is one of my students. They set up their agent and you can see the telegram alerts coming in, connected to their Lucid account. And here's their trading calendar for September. Another student came in with two strategies they'd used for years. They couldn't get them to pass the back test, but with the discretionary agent method, both returned edge. And they do this in the evening, after work, after the kids go to bed. So what does all that cost? Look, being able to take any source and turn it into a good strategy, that alone is worth about $997. And the entire data harness? Never having to look at a chart again, never having your emotions mess up a trade, a whole team of agents, and all those years of research. I spent hundreds of thousands of dollars on this, on research and on hiring developers. And the automation, the whole telegram system connected to the agents, that alone could be worth another $497. This is worth tens of thousands of dollars, I'm not going to charge that. The whole idea is to get people using AI agents. My agents run every single day, and every report they generate costs me tokens and data fees. It's an ongoing expense. So it's normally $497 a month, or you can get the full year for one payment of $1,997. That gives you up to three agents. If you want more, it's $197 per agent per month. If you're just getting started, keep it simple. Start right now at $497 a month, or do the entire year for $1,997. Click the button below this video, you'll go to a secure checkout, and you'll get instant access. And if this sounds too good, you should be skeptical. I'd be worried if you weren't. That's exactly why every agent shows its work, and why you forward test it before you trust it with a dollar. And here's what a few of my students have said. Daniel said, the agent is watching this for me, and it can manage it so much better than I can. Sarah said, I'm not a code guy. The trading is the easier side for me. And James said, I'm finally starting to get positive returns over a period of time. That's really cool to hear. So stop staring at the charts. That was me. I used to stare at charts all the time, and waste so much time trying to trade manually, jumping from strategy to strategy, always finding something new, and getting it wrong. And it was really difficult to have a job and also try to learn trading. It was just too much. Now I get to do the fun part. Build the agents, find a really successful strategy. I don't have to invent the strategies. I find somebody who's already successful, and I have an agent learn how to trade like them. Ray Dalio says, the holy grail of investing is having diversified streams of investments. The same is true with trading. You want trend following, mean reversion, different assets, working at different times. As a single trader, you could never do that, because you had to specialize in one thing. That's no longer a bottleneck. The agents do the work. It's like having a whole desk of traders, and you choose who's on the team. Uncorrelated strategies that work well together. So you're not the one doing the research. You're not the one staring at the charts. Your job is to create these agents, stack them one after the other, and be a portfolio manager. You no longer have to be a trader. Now you can be a fund manager. That's why I like to say we're running our own AI trading fund. Let's do some questions. I've got loads coming in. First one, and it's the big one. Isn't this just another trading bot? Before all of this, there were algorithms. Now there's intelligence. The old way is automation that follows rules, number crunching. An agent reads the chart, reads the news, weighs the setup, and shows you it's reasoning out loud. We couldn't automate reasoning before. We couldn't automate discretionary trading. Now we can. Why now? What changed? This didn't exist 18 months ago. A year ago, agents weren't really good at trading. In the past six months, they crossed a threshold. They're getting exceptionally good at this, and they're only going to get better. I've pasted my chart into chat GPT and asked if it's a good trade. Nothing. Why is this different? I'm sure we've all done that. But all you're doing is giving the AI the same data an algorithm already has. It's like sitting a great analyst down to do arithmetic. Same data, same answers out, no edge. Don't think of it as a calculator. Think of it as an analyst. Is it a black box? Look, you ask it, and it answers in plain English. It's not some black box where you have no idea why the agents entering the trade. You see exactly what's happening and why, and it's a great learning tool because you actually get to see what makes a great setup. Do I need to know how to code? You don't have to type a single line of code. Claude does the work. As long as you can type a command in, you'll be good to go. I've taken people with zero coding experience, and within an hour they're like, this is actually not that hard. Why not just ask Claude to build me a trading bot myself? It's really easy to jump into Claude and say, build it, and you end up with a mess. There's structure. My background is robotics engineering and software. There are simple patterns that keep it clean, and that's how you get something reliable and consistent. Won't you just overfit it until it looks good? You don't want to optimize every little parameter so it works in your back test and then fails moving forward. You want it robust. Move the settings a little, and it still works. And we don't overfit the prompt either. We want the agent to understand the principle of a good trade and think from first principles. So are you selling me signals? Your strategy? It's not a signal you blindly follow. You see the reasoning and the conviction, so you're learning at the same time. And I don't have to invent the strategies. I find someone who's already successful and generously shares how they trade, and an agent learns to trade like them. What markets does it work on? Can it scalp? Any market a human analyst can study. Futures, options, equities, crypto, forex? It's not for high frequency because an agent needs a few seconds, sometimes a minute to think. Anything over five minutes is pretty doable. How much of my day does this take? Rather than looking through a hundred charts, I'm looking at three, and I can read why they're good opportunities. Five minutes on the things that matter, rather than my whole day. I've got a job. Can I fit this in? It was really hard to have a job and learn trading. It was just too much. Now I get to do the fun part. Build the agents, find a really successful strategy, and let them do the watching. Does my computer have to be on all day? You can run it locally or remotely, so even if your computer is off or you're traveling, the agent still runs and messages you when it finds a trade. What does it cost to run? You just need access to any AI agent, whether that's GRAC or CLOD code or codecs or whatever. Normally, just a $20 plan is sufficient. I'm handling all the heavy lifting. My agents are doing all the analysis and thinking. That's why I have many, many subscriptions of the $200 plan. But you don't worry about any of that. You can just stick with a $20 plan. You'll be fine. Which broker? Does it work with mine? If your broker has an API, you can connect it. And if it doesn't, use the co-pilot. It alerts you and you place the trade however you do it now. It doesn't have to touch your current setup. Is CLOD code actually connecting to my account? Your AI agent is connected to an execution script. And those scripts all have safety guardrails. And of course, you can paper trade. Connect it to a paper account and watch it working before you use any real money. That's highly encouraged. That happens when it loses. You'll never find one strategy that's perfect and always up and to the right. But combine them and you get a much smoother line. You keep your return and cut your drawdown. That's the whole game. If this worked, wouldn't the hedge funds already own it? Am I too late? If you're learning this now, you're early. That's why there's so much of an edge. It hasn't been eroded or saturated yet. Algorithms have been around for decades. Trading agents are brand new. In five or ten years, this will be the standard way. What happens once I've built it? Am I locked into anything? Your strategy and your agent are yours. And all the decision making stays on your end. You have full control. The heavy lifting, the data harness, the feeds and the token usage runs on my agents. And that's what the monthly plan covers. Is it only useful for trading? You'll become a cloud code expert. If you learn it for trading, you can learn it for pretty much everything else. You'll have this superpower. What can I trade with it? It works for any kind of trading. Whatever you were planning to trade before, you can trade now. It works for anything you want to trade. Last one. Who's this not for? It's not for people who don't want to learn anything about AI agents. You'll still need to learn how to use cloud, or grok, or codecs. I'll make it super simple, but you need to put on your learner's hat. So let's go through it one more time. This is everything you're going to get. Step one. I'll show you how to turn any source, a course, a YouTube video, a book, into a strategy. That alone is worth about $997. Step two. The entire Agentic Data Harness done for you. My agents do the heavy lifting, the data feeds, and the token usage, so you don't pay for any of that. That's worth tens of thousands of dollars. Step three. The automation. The whole telegram system connected to your agents. That's worth another $497. And you can have agents working for you in 24 hours. It's $497 a month, or the whole year for $1,997. So remember, if you can test it on old prices, somebody already has. The money is in what you can't test. That's what professionals trade. And now you can too. One agent becomes a team. A team becomes your fund. Your first agent is closer than you think. And look, you've got to do it now. Click the button below, and I'll see you inside. Mike, thank you. And if you're watching the recording, the link's right below.
