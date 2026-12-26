# Futures Day Trading Agent — Transcript

**Source:** `webinars/futures-day-trading-agent.mp4`
**Duration:** 5627.8s (93.8 min)
**Language:** en (prob 1.00)

---

[0.0s - 4.6s] Again, the liquidity agent, I'll explain what that means and kind of the research that I've

[4.6s - 8.1s] been doing recently, specifically for futures day trading.

[8.1s - 11.1s] And then after that, I'll talk about the agent accelerator and how we can, if you want to

[11.1s - 14.3s] dive into learning more about these agents and how to build them.

[14.3s - 15.3s] Okay.

[15.3s - 26.1s] So let me show my screen here.

[26.1s - 27.1s] Okay.

[27.1s - 32.5s] So to give you a little bit of a background, I don't know how much you guys know about

[32.5s - 37.1s] me or how much you've gotten into the videos, but my name is Mike and I'll dive into my background

[37.1s - 38.1s] a little bit more later.

[38.1s - 45.0s] But basically I have a, I used to be an engineer and I've been kind of like interested in algorithmic

[45.0s - 48.2s] trading for many, many years now.

[48.2s - 55.0s] And as soon as LLMs kind of came onto the scene, I got super interested in how can we use AI

[55.0s - 58.3s] agents to trade for us, right?

[58.3s - 63.3s] How can we, I knew that algorithmic trading was a very big thing, but how could we take

[63.3s - 65.3s] it to the next level with agents?

[65.3s - 69.9s] So every, pretty much feels like every day I'm studying a new strategy or figuring out

[69.9s - 71.7s] how we can automate these things.

[71.7s - 74.3s] But this is the one that I was focusing on recently.

[74.3s - 84.0s] So I don't know if you guys are familiar with like ICT and SMC concepts, smart money concepts.

[84.0s - 85.5s] Do you guys know what that means?

[85.5s - 90.4s] Are you guys familiar with that type of trading strategies looking at things like liquidity

[90.4s - 93.9s] sweeps and fair value gaps and things like that?

[93.9s - 95.1s] Looks like, okay, great.

[95.1s - 100.5s] So now me coming from like an engineering background, I always like to think about things

[100.5s - 102.1s] from first principles.

[102.1s - 108.0s] So when I was learning about trading from different people, different YouTubers, you know, they

[108.0s - 115.8s] always seem to give me ideas that weren't like backed by much principles.

[115.8s - 120.0s] I didn't really fully understand like maybe there was some, some statistical data that showed

[120.0s - 124.6s] like why this, you know, it was correlated, but there wasn't much cause and effect.

[124.6s - 126.7s] And I was always very frustrated with that.

[126.7s - 128.5s] So I'm always looking for new traders.

[128.5s - 131.0s] I'm always studying the top traders.

[131.0s - 135.2s] I really highly recommend watching interviews on like trade line and things like that.

[135.2s - 138.0s] People who are verified best in the world traders.

[138.0s - 141.7s] And then what I'll do is I'll try to see if I can take their strategies, back test them,

[141.7s - 145.3s] you know, prove that they actually work and then ideally turn them into an agent.

[145.3s - 147.8s] So that's what I've been doing for a little while now.

[147.8s - 153.4s] But the one that I've actually most recently looked into was this guy, I think his name is

[153.4s - 160.3s] Fabio for getting that wrong, but he is one of the best in the world at scalping.

[160.3s - 165.7s] I think he's been in several of like the world champion investing competitions or trading

[165.7s - 166.7s] competitions.

[166.7s - 169.5s] And he's I'm like second or third, like several years in a row.

[169.5s - 172.6s] So I was like, okay, this guy knows he's doing what is he doing?

[172.6s - 176.3s] And I started watching his videos, highly recommend checking out his channel.

[176.3s - 182.7s] But he was showing how he's breaking down the concepts of how liquidity actually works

[182.7s - 186.9s] and how the actual market and the auction works.

[186.9s - 189.9s] So he's going through this, I'm like, and it's starting to make sense to me.

[189.9s - 190.9s] And I'm getting it.

[190.9s - 193.3s] And I'm like, okay, there's actually principles here that's first talking about.

[193.3s - 196.9s] I can, I can, you know, really dig into this.

[196.9s - 203.8s] And he starts showing me the software that he has that helps visualize the actual liquidity

[203.8s - 204.8s] in the market.

[204.8s - 207.6s] And then he goes through several trades and explains the concepts.

[207.6s - 211.5s] So that's when I realized, man, this guy like knows what he's talking about.

[211.5s - 214.8s] I want to, I want to learn how this works, right?

[214.8s - 220.3s] So what I did is over the past couple of days, I've been digging into all of this and I try

[220.3s - 222.7s] to turn this into my own agent.

[222.7s - 227.3s] So the first thing I did, and I'll explain the process in a second, but I'll just show

[227.3s - 228.9s] you the end result to get started.

[228.9s - 232.8s] So the first thing I did is I studied a lot of the software that he has.

[232.8s - 237.1s] And then I use the processes that I developed and the agents that I developed helped me create

[237.1s - 238.1s] kind of a replica.

[238.1s - 239.9s] So I'll go through an example here.

[239.9s - 241.9s] Let me turn some of this off.

[241.9s - 242.9s] Okay.

[242.9s - 249.7s] So what this is, is this is just a single day session, five minute candles.

[249.7s - 255.7s] And what we're looking at here are this is a toggle for VWAP.

[255.7s - 262.8s] And then I have a bunch of toggles for standard smart money concept kind of indicators.

[262.8s - 263.8s] Okay.

[263.8s - 269.9s] So we can see sweeps, which is none here, fair value gaps, which is there's a few right here,

[269.9s - 275.7s] order blocks, structure, break of structure, you can see in here premium discount, kill zones,

[275.7s - 283.3s] this is really useful, like the opening range high, the opening range low, any swings and liquidity.

[283.3s - 286.3s] Actually get into that a second.

[286.3s - 289.1s] Here's the liquidity pools, okay.

[289.1s - 293.8s] These are, these are determined, these are indicators, right, that determine just from

[293.8s - 297.9s] like Python code based on price data, right, nothing, nothing special about this.

[297.9s - 302.1s] It's just looking at, you know, highs and lows and things like that, looking for sport

[302.1s - 303.1s] resistance.

[303.1s - 306.2s] It's like the standard way of finding liquidity, right?

[306.2s - 307.6s] Okay.

[307.6s - 310.4s] So nothing too, too fancy here.

[310.4s - 316.3s] But what I did is I figured out how to grab the order book data and actually overlay the

[316.3s - 318.2s] real liquidity.

[319.2s - 320.2s] Okay.

[320.2s - 324.7s] So now here we're looking at order book data, very similar to what he has here, just I'm using

[324.7s - 329.2s] actual candles and now we can see the real liquidity.

[329.2s - 330.7s] So you can kind of change the contrast here.

[330.7s - 333.3s] We want to look at the strongest orders.

[333.3s - 338.8s] Now this blew my mind when I started studying this because, and I made this like a replay

[338.8s - 339.8s] mode.

[339.8s - 345.8s] So we'll go through that in a second where you can actually, you know, play this.

[346.8s - 354.1s] What blew my, what blew my mind is because we can actually overlay and see the real liquidity,

[354.1s - 359.7s] the concepts of smart money, concepts, things that started to make way more sense to me.

[359.7s - 365.4s] Because I realized that all of these concepts that we learned, they're really just proxies.

[365.4s - 370.1s] They're just approximations for, we're trying to kind of guess at reality.

[370.1s - 375.6s] But now that we can actually see the liquidity, we don't have to guess at reality anymore.

[375.6s - 376.9s] So let me show you an example.

[376.9s - 381.4s] Here we have the liquidity pools, as I mentioned earlier, again, just purely algorithmic from

[381.4s - 383.0s] price data.

[383.0s - 385.0s] Now let me overlay the real liquidity.

[385.0s - 386.0s] Okay.

[386.0s - 390.7s] Here's just an example.

[390.7s - 400.3s] We can see here, this indicator is lagging, but the liquidity, the real liquidity is leading.

[400.3s - 407.8s] We can actually see before, before like we would have ever caught it with any indicators.

[407.8s - 414.4s] So we can do some examples here in a second, but you can almost see like how the price

[414.4s - 417.3s] is a magnet for this liquidity.

[417.3s - 418.3s] Okay.

[418.3s - 425.5s] So let me just play this day forward, let me slow it down a little bit.

[425.5s - 426.5s] Okay.

[426.5s - 431.5s] So you can see we have this white, I'll break this down in more detail, the white blocks

[431.5s - 434.8s] here are buy orders.

[434.8s - 438.6s] And the red blocks up here are sell orders.

[438.6s - 446.2s] Okay.

[446.2s - 452.2s] We can see that this is essentially, you know, if you guys learn about like liquidity sweeps,

[452.2s - 456.8s] like I never really understood what that meant, but now I can actually see what a real liquidity

[456.8s - 461.0s] sweep is, because we can see there's liquidity, we can see that the price kind of dipped into

[461.0s - 465.0s] it, then it's quickly got eaten up and we'll do several examples here.

[465.0s - 469.2s] But if you see this, right, and now we have confirmation, this might be a good entry.

[469.2s - 476.5s] So if you're into the straight, how would we trade this, let me just go back one candle.

[476.5s - 484.2s] So we might go long here, I would put a stop underneath the liquidity, okay, I'll put my

[484.2s - 492.5s] entry, let's say we're current prices, and I would probably target this block of sell orders

[492.5s - 493.5s] right here.

[493.5s - 498.0s] I put my target right underneath the sell orders, right.

[498.0s - 500.4s] And we can see there's new liquidity here.

[500.4s - 504.6s] So I could even potentially probably raise my stop there to in a second, it's kind of showing

[504.6s - 510.2s] you like where you can put your targets, where you can raise your stops.

[510.2s - 513.5s] Now we're seeing all these different buy orders coming in, you can see all these, that's a

[513.5s - 514.5s] good sign.

[514.5s - 516.2s] That means there's a lot of pressure here.

[516.2s - 519.0s] So the price is always going to follow the path of least resistance as I've been learning

[519.0s - 520.9s] from this person.

[520.9s - 525.2s] So once we see a lot more pressure, the price is likely to go in the opposite direction.

[525.2s - 530.6s] Okay, so we're targeting now, this is our main target, but we'll probably hit this block

[530.6s - 531.8s] of orders first.

[534.6s - 537.6s] So let me know if this is making sense to you guys.

[537.6s - 540.7s] Now we're seeing more pressure here, and we'll do several examples.

[540.7s - 545.2s] Now at this point, maybe I'd, maybe I'd raise my stop to red under here, this line.

[545.2s - 549.6s] But now I'm like, at least trying to get to break even, if I see a lot of pressure on the

[549.6s - 552.8s] sell side, I might change, okay, you can see a lot of sell orders coming in.

[552.8s - 554.1s] So that's making me a little bit more nervous.

[554.1s - 555.5s] I don't know if we're going to hit this higher target.

[555.5s - 560.1s] So now I'm going to probably raise to break even.

[560.1s - 563.7s] Let's see if we break through this red, which we just did, that's a really good sign, because

[563.7s - 566.2s] now they're showing a lot of buying pressure.

[566.2s - 569.3s] And now we have new buy orders coming in, which is kind of like acting as a port.

[569.3s - 571.5s] So I'll probably raise my stop right underneath these.

[571.5s - 578.5s] Let's see what's going to happen here.

[578.5s - 584.2s] If we hit that target, again, maybe I take a partial at this point, like maybe up here,

[584.2s - 591.5s] well, let's see if we hit our target.

[591.5s - 593.4s] I'm getting closer.

[593.4s - 596.4s] Maybe I'll raise my stop right underneath this block of, you can see, hopefully you guys

[596.4s - 597.4s] can see what I'm doing.

[597.4s - 606.7s] It's like this block of orders is kind of where I'm using as a proxy for where I can target.

[606.7s - 609.4s] And you can see how close, let's see, did I get stopped?

[609.4s - 616.8s] I don't think I got stopped, you got like right, very, very close to yourself.

[616.8s - 621.7s] But that's why we use the liquidity blocks as our kind of guide for where to put these.

[621.7s - 628.0s] I'm so close to hitting that target, but you can see we're trying to, let me just pause

[628.0s - 629.0s] this one.

[629.0s - 630.0s] We can go to the next one.

[630.0s - 631.0s] Okay, so I finally got stopped here.

[631.0s - 632.0s] You can see how close we got to the target.

[632.0s - 637.4s] Maybe I take a partial, but hopefully you guys saw that the idea here is that we can kind

[637.4s - 643.5s] of see how the price, the levels that would make the most sense that we can target, right?

[643.5s - 646.5s] So let me know if this is making sense, you guys, if you guys want to put anything in child,

[646.5s - 651.7s] if you have any questions, feel free, I'm going to do a couple examples and we'll go through

[651.7s - 652.7s] it.

[652.7s - 654.6s] And then I'll show you guys how we can turn this into an actual agent.

[654.6s - 660.2s] Okay, here's some more, I'm just now we're just going to use hindsight, hindsight, or you

[660.2s - 663.5s] can see liquidity sweep at the bottom here.

[663.5s - 669.7s] We have this liquidity, you know, go ahead and turn this, the pools off.

[669.7s - 675.0s] All right, so these might be good entry points right here, right here.

[675.0s - 679.8s] So let's say I'll go back in time a little bit, let's say we're here and we were thinking

[679.8s - 685.0s] about an entry and after we get some, some validation, we go back one more.

[685.0s - 689.8s] Okay, I'm just going to for the sake of the demonstration and I'll put my stop underneath

[689.8s - 699.2s] this block of liquidity, my target would probably be somewhere here or here, right?

[699.2s - 702.4s] You can see all these orders came in and hit that target right there.

[702.4s - 706.1s] So it's really helping us see where targets are.

[706.1s - 707.6s] So let me know if that's making sense.

[707.6s - 708.6s] Okay, awesome.

[708.6s - 713.1s] But yeah, this is what I'm so excited about because you can see the idea like we can go

[713.1s - 719.7s] and we can learn and I'm going to show you how I do this process where we have a professional

[719.7s - 725.1s] trader shows how, how his system works and how we convert it into a system that we can

[725.1s - 727.7s] start trading and we can start back testing and I'll go through that in a second.

[727.7s - 732.0s] So let me do some more examples, but this one was a really good example.

[732.0s - 737.1s] Okay, so let's go forward in time a little bit.

[737.1s - 739.0s] We see there's liquidity right here, right?

[739.0s - 746.6s] So again, we see this very early on that there's a big block of liquidity right there.

[746.6s - 751.0s] So if I, if I wanted to, I could maybe go along right here or I'd probably put my stop

[751.0s - 757.7s] running here and put maybe my entry in between these two orders or these, the liquidity blocks

[757.7s - 763.2s] here and then my target might be like at this, you see this red line right around there.

[763.2s - 764.2s] Okay.

[764.2s - 769.2s] Okay.

[769.2s - 773.2s] You can see this is like a perfect example of what a real liquidity sweep is.

[773.2s - 775.0s] We have all this liquidity right here.

[775.0s - 778.4s] You can see the price came down and touched it and I'll actually play this candle out.

[778.4s - 789.8s] So you can see what it looks like when we slow it down, you can see it touches that price

[789.8s - 792.5s] and bounces right back up, got eaten up by all those by orders.

[792.5s - 797.5s] So it's like the perfect entry point and we can put our stop so tight because we know

[797.5s - 802.8s] exactly the line where it's likely to get to touch and bounce right off of, right?

[802.8s - 806.9s] So hopefully this is making sense and then we could follow that trade again.

[806.9s - 813.7s] We could probably target here or, yeah, so let's see, I'll speed it up a little bit.

[813.7s - 814.7s] Okay.

[814.7s - 815.8s] And it went right to that, you know, that red line that we had.

[815.8s - 817.8s] So we would have hit our target there.

[817.8s - 822.2s] And that's almost a five hour trade.

[822.2s - 824.6s] So what's the indicator you're using is this book map?

[824.6s - 828.7s] This is a just a indicator that I made my own system.

[828.7s - 836.7s] So it took like inspiration from this software and book map is similar, but it's not quite

[836.7s - 838.0s] the same.

[838.0s - 840.9s] So I kind of took inspiration from what I was learning and I'm going to show you the idea

[840.9s - 844.5s] of like we can take inspiration from anywhere and turn it into our own system.

[844.5s - 846.0s] And this is just step number one.

[846.0s - 852.2s] Number one is let me build it out and just test it like with discretion.

[852.2s - 858.1s] Step number two is where we take a mechanical agent and we start testing it with a, you

[858.1s - 861.5s] know, a script and we try to turn it into an automated algorithmic process.

[861.5s - 864.5s] Step number three is we turn it into a fully agent process.

[864.5s - 865.8s] So there's like layers here.

[865.8s - 867.5s] This is just the first step.

[867.5s - 871.4s] We see if, hey, as a human, do I see if there's like, can I recognize any edge here?

[871.4s - 873.8s] So I'll, I'll speed through this a little bit.

[873.8s - 875.6s] We can see new targets popping up here and here.

[875.6s - 888.5s] Let me see if there's any other interesting times I want to show you guys.

[888.5s - 889.5s] Okay.

[889.5s - 899.8s] So we can see some very clear liquidity right here and we also see a very clear target.

[899.8s - 902.8s] So I could maybe go for an order I enter here.

[902.8s - 905.3s] I'm going to put my stop below the liquidity.

[905.3s - 914.2s] I'm going to put my entry in between these and my target would be right below this one, right?

[914.2s - 916.7s] So we can see a nice clear up trend.

[916.7s - 921.7s] If I can, I'll turn on the opening range high and this is the V well, by the way.

[921.7s - 924.0s] So we're clearly above opening range high.

[924.0s - 929.6s] Maybe this is looking like a positive so that we have a positive bias, a bullish bias.

[929.6s - 932.0s] So now I kind of have a really nice tight entry.

[932.0s - 933.6s] So let's see what happens here.

[933.6s - 940.3s] So we can see, we, we break through this first wall of liquidity.

[940.3s - 945.1s] Now this is our target, um, this is like our projection, basically our support zones.

[945.1s - 947.5s] We don't want it to go through that at all.

[947.5s - 951.7s] We see the nice, essentially like a sweep here does bounce right off that liquidity.

[951.7s - 955.1s] Our, our stop is nicely below that line, right?

[955.1s - 956.5s] So we're protecting ourselves.

[956.5s - 961.3s] This is like, this is how, like now that I'm doing this, understanding this type of trading,

[961.3s - 965.8s] I just move this, I didn't move this, um, I almost feel like it's, it's crazy to not

[965.8s - 966.8s] use this.

[966.8s - 972.2s] Like, oh, if I don't, if I can't see this now, I feel so much like I'm just guessing or like,

[972.2s - 977.4s] I don't know that there's support there, but with this, I know I clearly have this gigantic

[977.4s - 978.4s] block of support.

[978.4s - 979.9s] So I'm so much more confident in that.

[979.9s - 980.9s] And then it's same thing.

[980.9s - 983.5s] If I don't have this liquidity, I'm like, where am I guessing for my target?

[983.5s - 985.0s] What would I just be the, the high here?

[985.0s - 989.1s] Like you see the, the approximate liquidity pool here, but when we can turn on liquidity,

[989.1s - 991.2s] we see, there's actually target way up here.

[991.2s - 993.5s] So let's play this out a little bit.

[993.5s - 998.5s] Another thing I want you guys to notice is, let me turn off some of these, is that we have

[998.5s - 1005.1s] like this nice, these nice, um, like a rising, rising white bars, right?

[1005.1s - 1012.7s] The more white bars we have here rising, that means like the, the support is rising, right?

[1012.7s - 1015.2s] These order blocks keep coming in.

[1015.2s - 1017.2s] You can see that we have a resistance here.

[1017.2s - 1024.4s] So you might want to take a partial here, you can see it's like bouncing out, like really,

[1024.4s - 1026.9s] it's just like a magnet where it's like getting to touch this, it's going to bounce all this.

[1026.9s - 1029.8s] If we break through this, then there's a good chance we can get here.

[1029.8s - 1032.0s] So this might be a good place to take a partial.

[1032.0s - 1033.5s] Now you can see there's also this right here.

[1033.5s - 1036.1s] So I should be trailing myself.

[1036.1s - 1039.0s] So we have one here, I could probably trail all the way here.

[1039.0s - 1045.7s] I'll, I'll go a little bit, uh, lower, let's see.

[1045.7s - 1048.1s] Now you see a bunch of orders just came in right here.

[1048.1s - 1049.1s] This is good.

[1049.1s - 1053.8s] We also have, you know, sell orders coming in.

[1053.8s - 1056.3s] So I'm going to trail a little bit, even more underneath this one.

[1056.3s - 1062.8s] If I want to get a little bit more aggressive, maybe I come underneath the, these, okay.

[1062.8s - 1064.4s] Now I have this solid block right here.

[1064.4s - 1066.1s] So that's giving me more confidence.

[1066.1s - 1074.8s] I'm going to trail even higher right underneath that solid block.

[1074.8s - 1075.8s] And there we go.

[1075.8s - 1078.7s] We hit our target right at the, this liquidity.

[1078.7s - 1080.8s] Now honestly, you could probably even take a short here.

[1080.8s - 1082.6s] You could probably short back to VWAP.

[1082.6s - 1084.2s] So I guess I'll just go ahead and try that.

[1084.2s - 1085.2s] So I'm going to short.

[1085.2s - 1086.2s] Now I'm going to short.

[1086.2s - 1087.2s] I'm going to enter in here.

[1087.2s - 1090.7s] My stop is going to be right above it, right?

[1090.7s - 1096.2s] And then my target is going to be, let's just say, I mean, it's probably best to do this

[1096.2s - 1097.2s] block.

[1097.2s - 1099.6s] It's still a three R trade.

[1099.6s - 1103.3s] But if it breaks through that, maybe it's a V block, but let's just do that.

[1103.3s - 1104.5s] So let's see if this works.

[1104.5s - 1105.5s] Okay.

[1105.5s - 1109.6s] So I entered the trade and you can see it bounced right off of that liquidity block.

[1109.6s - 1114.9s] Again, if we didn't have this, how would we, what would we just be guessing, you know, okay.

[1114.9s - 1121.1s] So let's see if it holds, okay, I'm going to put my, take probably a little bit before

[1121.1s - 1122.1s] this block.

[1122.1s - 1128.3s] I'm not as confident in this trade because it's like a mean reversion on a trend update.

[1128.3s - 1137.7s] So we'll see this works close.

[1137.7s - 1142.5s] I would probably just go to break even now and just to be safe that might get stopped

[1142.5s - 1143.5s] out.

[1143.5s - 1144.5s] Yeah, I got to stop.

[1144.5s - 1145.5s] Okay.

[1145.5s - 1146.5s] Well, at least I broke even.

[1146.5s - 1148.5s] And if I stayed in it, I would have, I would have hit the target.

[1148.5s - 1149.5s] Yeah.

[1149.5s - 1150.5s] I wouldn't have got to stop that.

[1150.5s - 1153.3s] You can see right here it bounced right off that liquidity.

[1153.3s - 1155.6s] I think my stop was like a little bit above it, right, because we always want to go a little

[1155.6s - 1156.6s] bit above the block.

[1156.6s - 1158.2s] We don't want to be right at the block.

[1158.2s - 1161.1s] And then it did end up hit if I stayed in there, would it hit the target right where we had

[1161.1s - 1162.1s] it?

[1162.1s - 1163.3s] It will probably go and touch this one.

[1163.3s - 1164.3s] So let's see.

[1164.3s - 1166.9s] It goes boom, touches that perfect.

[1166.9s - 1167.9s] Yep.

[1167.9s - 1168.9s] That's a day.

[1168.9s - 1169.9s] Okay.

[1169.9s - 1170.9s] Cool.

[1170.9s - 1171.9s] So what do you guys think about this?

[1171.9s - 1172.9s] Is this making sense?

[1172.9s - 1177.9s] I know that like we're not talking about agents yet, but I built this with an agent and I'm

[1177.9s - 1179.1s] going to show you that.

[1179.1s - 1180.1s] But hopefully this is cool.

[1180.1s - 1184.5s] Are you guys understanding like the power of seeing liquidity and it's just kind of blowing

[1184.5s - 1188.3s] my mind why people don't talk about this or at least I don't hear people talking about

[1188.3s - 1189.3s] this.

[1189.3s - 1192.1s] I hear people talking about price action all the time and I hear people talking about,

[1192.1s - 1195.9s] you know, um, setting up the structure and looking at the order blocks and looking at

[1195.9s - 1196.9s] the fair value.

[1196.9s - 1197.9s] Yes.

[1197.9s - 1202.9s] All of that guys is just approximating what you just saw because a lot of these concepts

[1202.9s - 1203.9s] are true.

[1203.9s - 1209.0s] Like, okay, here's a query pool, but it's just guessing what the reality is, right?

[1209.0s - 1210.4s] So cool.

[1210.4s - 1214.0s] So now what I want to do, um, I guess I had one more.

[1214.0s - 1215.0s] I'll just skip.

[1215.0s - 1216.0s] I'll skim through it real quick.

[1216.0s - 1219.5s] We won't play the whole day out, but just some, uh, some interesting points here.

[1219.5s - 1225.6s] You can see again, a really nice bounce off this, this really solid liquidity line here.

[1225.6s - 1229.9s] So this trade, maybe you'd see it bounce, it's coming down.

[1229.9s - 1234.1s] You get the confirmation of a green candle right here, you'd enter here, you put yourself

[1234.1s - 1236.0s] right below this liquidity, right?

[1236.0s - 1240.7s] And then maybe you'd target either VWAP or one of these lines, maybe this, um, let me turn

[1240.7s - 1243.2s] off liquidity pool.

[1243.2s - 1247.0s] This, yeah, I'd probably target VWAP in this case since we're, uh, this is like a mean

[1247.0s - 1250.9s] reversion trade, since this is the opening range low, we're kind of going to be, by the

[1250.9s - 1255.9s] time we hit this, we're essentially assuming a trend down day, or at least I would be, um,

[1255.9s - 1256.9s] cool.

[1256.9s - 1259.3s] And then another interesting trade is right up here.

[1259.3s - 1265.5s] You can see we have this liquidity pocket.

[1265.5s - 1268.5s] We bounce right off that and then look at, look at this.

[1268.5s - 1273.5s] We have this giant liquidity, uh, for right here and it just sweeps it like, you know,

[1273.5s - 1275.2s] I'll just play this part.

[1275.2s - 1279.6s] Like if we're here, let me go to the next candle.

[1279.6s - 1283.3s] If you were to take this short, what, how would you trade this?

[1283.3s - 1284.3s] Right?

[1284.3s - 1288.5s] We go, we put our stop above this and we put our target right below right here, right?

[1288.5s - 1289.5s] And this is just insane.

[1289.5s - 1294.1s] Like, look at this candle, it bounces right off that and then, uh, yeah, cool.

[1294.1s - 1296.7s] So if you want, if you have any questions, just type them in, uh, in the chat.

[1296.7s - 1297.7s] Yeah, it's a five minute chart.

[1297.7s - 1298.7s] It's a five minute.

[1298.7s - 1302.6s] And, uh, you know, you could probably, you could do this with any timeframe really, like, um,

[1302.6s - 1303.6s] maybe not any timeframe.

[1303.6s - 1306.8s] I should, I should, like maybe every a 15 minute would work here, a 30 minute would probably

[1306.8s - 1307.8s] work here.

[1307.8s - 1308.8s] A one minute would work here.

[1308.8s - 1309.8s] Right.

[1309.8s - 1313.6s] Um, I wonder if you could do like daily, I, I don't know, I'm just curious about it.

[1313.6s - 1315.2s] I'm going to play with this a lot.

[1315.2s - 1319.0s] There's other concepts that I was going to talk about, which is the, the cumulative volume

[1319.0s - 1320.0s] delta.

[1320.0s - 1321.0s] So.

[1321.0s - 1327.7s] This guy, he talks a lot about volume and or, and the order book data and combining them specifically

[1327.7s - 1329.9s] with cumulative, cumulative volumes, delta and the following profile.

[1329.9s - 1333.1s] So I'm going to do more agents on that in a bit, but one of the things I was looking at

[1333.1s - 1335.7s] here was looking at the swings.

[1335.7s - 1341.2s] Uh, I don't want to get too complicated, but basically what I'm looking at is when we're

[1341.2s - 1345.4s] looking at the cumulative volume delta, we want to look for divergence.

[1345.4s - 1350.7s] So basically is, are we having like positive volume while the price is going down or we having

[1350.7s - 1352.0s] negative volume with prices going up?

[1352.0s - 1354.9s] So once we see those divergences, it's just more of an indicator of direction.

[1354.9s - 1358.7s] So I won't get into that now, but there's other pieces that you can layer in here that

[1358.7s - 1361.0s] give you more, you know, give you more understanding.

[1361.0s - 1365.2s] Um, in any case, hopefully you guys got a lot of this demonstration.

[1365.2s - 1369.6s] Let me show you a little bit more now about, let me just change my screen here.

[1369.6s - 1374.3s] Um, I want to show you how I built this in the first place.

[1374.3s - 1377.1s] Uh, I'll just quickly go through some of the main ideas.

[1377.1s - 1383.8s] There's a couple of other things I wanted to demo, um, but the way that I've built this,

[1383.8s - 1389.4s] and this is the process that you can use essentially for, um, any kind of trading agent.

[1389.4s - 1392.1s] There's a very structured way I like to do this.

[1392.1s - 1394.4s] Um, you know, I've been, I've tested a lot of these.

[1394.4s - 1397.9s] I'm trying to develop the best practices for like, how do we go about this?

[1397.9s - 1398.8s] This is just stage one guys.

[1398.8s - 1401.9s] I showed you this is like a human trading, right?

[1401.9s - 1403.9s] How do we take this into an agent?

[1403.9s - 1409.1s] Um, well, the first step is, as I talked about, we find inspiration.

[1409.1s - 1410.1s] Okay.

[1410.1s - 1414.2s] So in this case, we have inspiration from professional trader and his trading strategy.

[1414.2s - 1417.3s] I don't want to be the guy that has to go and do the research about what actually works

[1417.3s - 1418.3s] as a trading strategy.

[1418.3s - 1422.4s] I want to be the guy doing the research about turning a trading strategy that works into,

[1422.4s - 1425.1s] um, like an agent, right?

[1425.1s - 1427.6s] It's like being a scientist versus being an engineer.

[1427.6s - 1429.3s] An engineer is applied science.

[1429.3s - 1431.4s] Like I just want to apply this trading strategy already works.

[1431.4s - 1432.4s] Okay.

[1432.4s - 1433.4s] So I go and I find this inspiration.

[1433.4s - 1439.6s] Now what I do is I go and I show the transcript and I just copy the transcript.

[1439.6s - 1440.6s] Okay.

[1440.6s - 1445.5s] And I like to have the actual time stamps in here and then I will save the transcript.

[1445.5s - 1449.8s] Okay.

[1449.8s - 1451.7s] Let me save the transcript.

[1451.7s - 1461.4s] And then what I'll do is I have an agent and it's called study strategies.

[1461.4s - 1462.4s] Okay.

[1462.4s - 1465.4s] So when I put study strategies, I'll just run it real quick.

[1465.4s - 1466.4s] Let's see.

[1466.4s - 1467.4s] It kind of takes a few minutes.

[1467.4s - 1472.6s] I'm not actually going to, um, we won't, we won't wait for it to run, but essentially

[1472.6s - 1481.1s] what it does is it will go and it will take screenshots of the video, like hundreds of

[1481.1s - 1482.1s] screenshots.

[1482.1s - 1483.1s] Okay.

[1483.1s - 1488.4s] So then it's going to now start to understand the concepts and it takes time stamps of each

[1488.4s - 1489.8s] of these screenshots.

[1489.8s - 1494.0s] And then what it will do is it will take, it will take the screenshots and the transcripts

[1494.0s - 1499.4s] and create like the most, it will capture the most important images and save them and then

[1499.4s - 1505.6s] it will create a document for this different strategies and explains the entire way the

[1505.6s - 1506.6s] strategy works.

[1506.6s - 1510.8s] So here's a micro structure that it talks about.

[1510.8s - 1516.4s] Now we have the reading the heat map and you can see it's basically entire playbook that

[1516.4s - 1519.4s] I was able to get in, in one command, right?

[1519.4s - 1524.8s] We're able to take an entire trading strategy and all of the, you know, there's several mark

[1524.8s - 1525.8s] down files here.

[1525.8s - 1526.8s] Okay.

[1526.8s - 1527.8s] So now I'm just going to stop this.

[1527.8s - 1528.8s] So you get the idea.

[1528.8s - 1531.5s] So now we have the entire trading strategy.

[1531.5s - 1535.0s] Then I use that in this case to build a tool, help me build a tool.

[1535.0s - 1539.7s] Now once I have the tool, I'm going to go ahead and build an agent to start actually

[1539.7s - 1540.7s] trading it.

[1540.7s - 1543.0s] So I'll show you what this looks like.

[1543.0s - 1546.2s] Now I have, and this is going to make more sense later, I'm going to dive into some more

[1546.2s - 1551.1s] details in a bit, but what we want to do as we're building this out, we want to create

[1551.1s - 1558.1s] our agents, we want to refine them and, you know, iterate on them until they get into

[1558.1s - 1562.4s] the state where you can just run them as a skill like this.

[1562.4s - 1565.4s] And I'll explain this in more detail, I'll show more examples about this later.

[1565.4s - 1569.4s] But I package this up now into the liquidity trader.

[1569.4s - 1574.9s] And this is still early stages over the next several weeks, I'm going to be, you know, optimizing

[1574.9s - 1575.9s] this trader.

[1575.9s - 1584.4s] But essentially I run liquidity trader and now this skill or this agent now is going to fully

[1584.4s - 1588.2s] understand how this trading strategy works.

[1588.2s - 1596.2s] And then it's going to be able to basically, let me pull up a good example.

[1596.2s - 1598.6s] It's going to be able to advise us on these trades.

[1598.6s - 1613.3s] So let me go back find a potential good trade here.

[1613.3s - 1618.5s] So what this is doing is this agent can see this screen and this is a pattern that I've

[1618.5s - 1619.5s] been working on.

[1619.5s - 1625.9s] It's called bidirectional where basically the agent is a bidirectional surface where the

[1625.9s - 1630.2s] agent can control the screen, it can see this screen and I can interact with the screen.

[1630.2s - 1635.9s] So this is the way I've been favoring working with agents where it's called like, what surface

[1635.9s - 1638.2s] do you want the agent to be able to operate on?

[1638.2s - 1643.4s] I'm preferring now having the agent operate on the same surface that I am.

[1643.4s - 1645.4s] So now the agent can see this screen.

[1645.4s - 1647.2s] If it wanted to, it could turn things off.

[1647.7s - 1650.7s] It could zoom in on its own and I can do the same.

[1650.7s - 1654.3s] So now it makes it a lot easier to interact with the agent.

[1654.3s - 1660.1s] In the past, I've done agents where they just take a screenshot, they take a screenshot.

[1660.1s - 1663.8s] And they kind of make their own version of the chart, take a screenshot.

[1663.8s - 1664.8s] And that works great.

[1664.8s - 1668.7s] In many cases, that's fine, but I'm starting to favor this just because it's so much easier

[1668.7s - 1669.7s] to interact with the agent.

[1669.7s - 1671.6s] So here's what the agent says.

[1671.6s - 1678.7s] Right now, it's just giving us its assessment and what it would do essentially, right?

[1678.7s - 1684.5s] So now whenever we're considering, hey, should we, should we take a straight or not, we can

[1684.5s - 1687.0s] use this agent, essentially, this agent is a supervisor at this point.

[1687.0s - 1692.5s] And I'm going to explain the difference between an algorithm, a supervisor agent, and a fully

[1692.5s - 1693.5s] agent agent.

[1693.5s - 1694.5s] Okay.

[1694.5s - 1695.5s] There are like three levels.

[1695.5s - 1699.8s] Right now, this agent is kind of like a, what I'd call like a dumb supervisor.

[1699.8s - 1702.6s] It's like stage one supervisor.

[1702.6s - 1705.0s] We want to, supervisors work great.

[1705.0s - 1706.5s] I'm going to talk about them a bit.

[1706.5s - 1709.4s] You want to make them smart supervisors in the way that we do that.

[1709.4s - 1712.6s] And again, I know these are probably, you might be getting confused.

[1712.6s - 1713.6s] Feel free to put questions.

[1713.6s - 1715.7s] I'm going to explain this more detail later.

[1715.7s - 1722.0s] But a supervisor is what it's doing now, it's supervising my trait, it's taking a screenshot

[1722.0s - 1727.7s] and it's studying based on its data about everything it knows about how to trade the style.

[1727.7s - 1731.6s] It's giving me a result, it's giving me a recommendation, right?

[1731.6s - 1736.6s] That's like stage one supervisor, we can make them smarter where we can have a supervisor

[1736.6s - 1745.2s] only get triggered when a mechanical or a, a Python script, an algorithm, essentially, determines

[1745.2s - 1748.0s] hey, this is a potential good entry point.

[1748.0s - 1750.8s] Now we're going to trigger a supervisor rather than just me randomly picking a spot in

[1750.8s - 1752.9s] the chart and saying, Hey, what do you think about this?

[1752.9s - 1758.9s] Maybe we'd have a mechanical agent that's just constantly looking for like liquidity, a big

[1758.9s - 1760.0s] liquidity sweep or something.

[1760.0s - 1763.5s] It's specifically looking for a liquidity sweep, let's say, and we can do that with a simple

[1763.5s - 1764.8s] Python script.

[1764.8s - 1769.2s] So whenever there's liquidity sweep, only in that moment does the supervisor get triggered.

[1769.2s - 1774.9s] So now we've filtered down and now we're having a supervisor only like specialized in a specific

[1774.9s - 1777.5s] moment, okay?

[1777.5s - 1779.7s] So that's kind of like the more intelligent supervisor.

[1779.7s - 1783.8s] And I'll talk about this more in detail, but that's, that's kind of the, the process

[1783.8s - 1791.7s] where we go from YouTube video or whatever course from doesn't matter to now we have a,

[1791.7s - 1793.0s] an agent that we can work with.

[1793.0s - 1797.6s] And this is again, like early stage, not automated agent, but it's our kind of first

[1797.6s - 1798.6s] step.

[1798.6s - 1799.6s] So cool.

[1799.6s - 1800.6s] Let me just pause here.

[1800.6s - 1801.6s] I know there was a lot of information.

[1801.6s - 1805.2s] I'm going to go through kind of like a more structured presentation now where I'm going to

[1805.2s - 1807.0s] talk about these different things.

[1807.0s - 1815.7s] But any questions you guys have so far on what you're, what we're talking about, someone

[1815.7s - 1819.6s] said, what, yeah, what is your bottom, bottom indicator, the cumulative volume delta?

[1819.6s - 1820.6s] Yeah.

[1820.6s - 1823.2s] We'll talk about that probably another time.

[1823.2s - 1826.7s] But what I've been, I've been really liking the cumulative volume delta specifically, we're

[1826.7s - 1830.0s] looking for divergence between the price.

[1830.0s - 1834.5s] Like if we see the cumulative volume decreasing, decreasing, decreasing, and the price is, is

[1834.5s - 1837.4s] going up, like it's essentially leading indicator.

[1837.4s - 1841.3s] You know, at some point, the price is going to have to follow that volume.

[1841.3s - 1842.3s] Okay.

[1842.3s - 1845.8s] Can this work for a Ninja trader like connected to Ninja trader or something?

[1845.8s - 1849.2s] So as long as there's an API, you can connect it to anything, right?

[1849.2s - 1852.2s] As long as like, Hey, I'll show you, I'm going to show you more examples later.

[1852.2s - 1858.0s] But I mean, I'll just show, I'll give you guys a sneak peek on where we're going.

[1858.0s - 1868.0s] For example, if I do, I'm kind of jumping ahead, but basically, you know, I have a skill

[1868.0s - 1869.6s] right here, like place trader orders, right?

[1869.6s - 1874.8s] So I can place an order in two seconds and it's connected to the API, right?

[1874.8s - 1880.8s] So yeah, you can, you can absolutely connect it and just have a place or what you can do.

[1880.8s - 1885.0s] If you don't want to connect it to an API and I'm going to talk about this later, to kind

[1885.0s - 1888.2s] of have that layer of separation is you could just have it alert you.

[1888.2s - 1890.2s] You can have it watching for you can watch the screen.

[1890.2s - 1894.4s] You can have a mechanical agent that's watching triggers a supervisor, supervisor takes a

[1894.4s - 1899.8s] screenshot, supervisor analyzes, determines basically the grades, the trade and says, okay,

[1899.8s - 1901.4s] this is in fact a good trade.

[1901.4s - 1904.4s] Here's where I would recommend entering it and then it sends you an alert, right?

[1904.4s - 1906.1s] It doesn't actually enter a trade or anything.

[1906.1s - 1907.1s] You get the alert.

[1907.1s - 1908.1s] You see, okay, cool.

[1908.1s - 1909.1s] This looks good.

[1909.1s - 1910.1s] Let me go and enter the trade.

[1910.1s - 1911.1s] Right.

[1911.1s - 1912.1s] So that's how you can do it.

[1912.1s - 1913.1s] Okay.

[1913.1s - 1918.4s] Since I reviewed the process, I'm going to teach the vice president, okay, what's the

[1918.4s - 1919.8s] feed for liquidity?

[1919.8s - 1922.3s] Right now I'm grabbing data from data bento.

[1922.8s - 1925.2s] If you have a prop firm, they might give you the feed for free.

[1925.2s - 1932.3s] I think it's called a rhythmic, but yeah, you can, if you have, again, if you have a prop

[1932.3s - 1937.5s] firm, they will likely provide the data for you, but it's like, I think it's a, for real

[1937.5s - 1943.2s] time data, it's like $40 a month or something, so it's not really that expensive.

[1943.2s - 1944.2s] Okay.

[1944.2s - 1945.2s] Cool.

[1945.2s - 1946.2s] So let's dive in.

[1946.2s - 1949.8s] I'm going to talk now, just kind of break this down a little bit slower.

[1950.2s - 1951.2s] Oh, sorry.

[1951.2s - 1953.2s] Somebody else asked.

[1953.2s - 1957.6s] So this is like the, like a review of the process and you're going to teach somebody how to create.

[1957.6s - 1958.6s] Yeah.

[1958.6s - 1959.6s] Yeah.

[1959.6s - 1962.0s] I'm going to dive in now to like kind of the more step by step process of this.

[1962.0s - 1963.0s] Okay.

[1963.0s - 1964.0s] So let me show my screen.

[1964.0s - 1969.0s] Cool.

[1969.0s - 1974.5s] So I'm going to teach you guys how to build a team of AI trading agents in cloud code without

[1974.5s - 1975.9s] having to know how to code.

[1975.9s - 1978.9s] Okay.

[1978.9s - 1979.9s] Okay.

[1979.9s - 1980.9s] Yeah.

[1980.9s - 1981.9s] Another question.

[1981.9s - 1982.9s] Does this work for codecs to?

[1982.9s - 1983.9s] Yeah.

[1984.9s - 1987.4s] AI, you know, AI coding tool will work.

[1987.4s - 1988.4s] You can use cursor.

[1988.4s - 1989.4s] You can use all that.

[1989.4s - 1993.5s] I just like cloud code because it's so far the best, like highest intelligence.

[1993.5s - 1998.2s] Um, I can't, you know, so far, I can't, nothing beats, nothing beats cloud code.

[1998.2s - 2002.1s] So we'll see, especially with the new fable five, but all right, so let me dive into

[2002.1s - 2004.7s] this guys, how to build team of AI trading agents.

[2004.7s - 2008.9s] As I mentioned before, this is like a brand new way of trading.

[2008.9s - 2009.9s] Okay.

[2009.9s - 2012.6s] This is a, this is not algorithmic trading, right?

[2012.6s - 2014.3s] This is agent trading.

[2014.3s - 2019.0s] So it's, it's something that really hasn't existed for a while, or ever.

[2019.0s - 2022.9s] I think I would say probably like 18 months ago, we had agents that were probably good

[2022.9s - 2026.8s] enough to start, you know, taking screenshots and things, and things like that.

[2026.8s - 2030.5s] But now they're really getting to the point where they're really effective.

[2030.5s - 2031.5s] Okay.

[2031.5s - 2035.8s] So here's my promise to you, you can build a team of AI trading agents in cloud code that

[2035.8s - 2039.6s] trade for you without you knowing how to trade or sorry, without you knowing how to

[2039.6s - 2040.6s] code.

[2040.6s - 2041.6s] It's true.

[2041.7s - 2045.4s] Um, I don't seem, I don't consider myself, you know, very good trader.

[2045.4s - 2047.9s] I let my AI trading agents trade for me.

[2047.9s - 2049.9s] That's why I let them trade for me.

[2049.9s - 2050.9s] Okay.

[2050.9s - 2054.5s] So it's like hiring the best professional traders.

[2054.5s - 2059.0s] There are the, the top elite traders, they work 24 seven, they never get emotional.

[2059.0s - 2062.1s] They're always watching the data, except you don't have to pay them, right?

[2062.1s - 2063.1s] You don't have to manage them.

[2063.1s - 2064.1s] They do the work for you.

[2064.1s - 2067.4s] And you can clone as many of them as you want.

[2067.4s - 2072.6s] So as I just showed this example, like we took a proven trader strategy and we were able

[2072.6s - 2075.2s] to turn that into this agent.

[2075.2s - 2076.2s] And that's just the beginning process.

[2076.2s - 2081.3s] But we can do this with any trading strategy, any strategy that you like, um, I started off

[2081.3s - 2084.8s] with Stan Weinstein stage analysis and turning that into a very simple agent.

[2084.8s - 2085.8s] And that was great.

[2085.8s - 2090.2s] Um, I don't know if you guys know about who Martin Luke is then 2025.

[2090.2s - 2093.8s] He was a US investing champion with 969% return.

[2093.8s - 2097.7s] And he's super generous with his strategy and talks about it all the time.

[2097.7s - 2101.4s] And there's a four hour interview of him on trade line going through example, for example,

[2101.4s - 2105.6s] we can do the same exact process I just showed you, take a transcript, screenshot, everything,

[2105.6s - 2108.9s] turn it into an agent, have it back, test it, you know, forward test it.

[2108.9s - 2113.6s] And now we have another professional trader, like agent in our roster.

[2113.6s - 2115.2s] That's the whole idea.

[2115.2s - 2122.1s] So before there was just algorithms, right, where we had if then statements, right, we

[2122.1s - 2126.6s] had machine learning, but now we have intelligence.

[2126.6s - 2128.9s] We have, uh, L L M's.

[2128.9s - 2129.9s] Okay.

[2129.9s - 2133.6s] So I've been doing this for a while.

[2133.6s - 2137.9s] I actually did my thesis when I was in college on modeling financial markets using mass spring

[2137.9s - 2141.8s] systems, um, and mechanical vibrations.

[2141.8s - 2144.4s] So I've been doing this, I've been on for 12 years ago.

[2144.4s - 2146.1s] I was like super interested in this stuff.

[2146.1s - 2149.7s] Um, I was a robotics engineer or used to work for Boeing.

[2149.7s - 2151.3s] Now I have my, now I have my own business.

[2151.3s - 2157.8s] Um, but, but yeah, I've been so obsessed with trying to find, uh, you know, trading strategies

[2157.8s - 2161.3s] that work, algorithmic, algorithmic strategies that work for, for several years, when crypto

[2161.3s - 2166.6s] came out, I was like mining a hundred million crypto transactions and trying to find the best

[2166.6s - 2167.6s] traders in crypto.

[2167.6s - 2171.3s] Like I've done everything you could think of, um, but before there was AI, it used to take

[2171.3s - 2173.7s] months by hand to code things up.

[2173.7s - 2177.0s] Now it's, it's so much, so much faster.

[2177.0s - 2181.8s] The thing is algorithms, right, they work and you can find edge with them.

[2181.8s - 2187.8s] And with the AI trading floor, it's built to teach you how to, how to find an edge in algorithms.

[2187.8s - 2192.5s] The best way to do it is you have to find an algorithm that works sometimes.

[2192.5s - 2194.6s] No algorithm is going to work all the time.

[2194.6s - 2195.6s] And that's fine.

[2195.6s - 2199.9s] Then you find another algorithm that works ideally in an opposite in an opposite market

[2199.9s - 2201.5s] or an opposite scenario.

[2201.5s - 2204.7s] And then you start kind of stacking them and then you start creating an uncorrelated stack

[2204.7s - 2206.6s] of algorithmic strategies and that works.

[2206.6s - 2209.8s] It just takes, you know, it's, it requires a little bit more patience that it works over

[2209.8s - 2210.8s] a long time.

[2210.8s - 2216.3s] And this is the game that like hedge funds play and it's slow, it's expensive and but it

[2216.3s - 2217.3s] definitely works.

[2217.3s - 2218.3s] Okay.

[2218.3s - 2219.3s] It's just been around for a very long time.

[2219.3s - 2221.9s] So it's really hard to very competitive.

[2221.9s - 2228.0s] But recently, you know, a couple of years ago, LLMs arrived, right, chat GPT arrived.

[2228.0s - 2231.0s] And maybe you guys did this, this is where I started, I would take screenshots of like

[2231.0s - 2236.0s] my trading future and put it in a chat GPT and be like, Hey, is this, is this a good trade?

[2236.1s - 2238.4s] You know, it's like the, the very first type of supervisor, if you can think about it like

[2238.4s - 2240.0s] that.

[2240.0s - 2241.6s] And you know, that didn't really work.

[2241.6s - 2242.6s] I don't know if you guys tried that.

[2242.6s - 2243.6s] It doesn't really work.

[2243.6s - 2248.3s] It, it maybe gives you a little bit of insight, but you can't really rely on that system.

[2248.3s - 2254.5s] So I thought, okay, is there a way for me to like actually back test, you know, like

[2254.5s - 2260.3s] how do I, the same way we can back test algorithms, I want to be able to back test improve my,

[2260.3s - 2263.5s] my process that I'm using with chat GPT or whatever at the time was working.

[2263.5s - 2264.5s] So I would do the same thing.

[2264.5s - 2270.6s] I would take like a, a transcript from a interview, just like you just saw, and I would turn it

[2270.6s - 2274.6s] into like a system prompt and I'll make a very simple, simple code.

[2274.6s - 2275.6s] And I would test it.

[2275.6s - 2280.6s] But at the time, this was like two years ago, it was really expensive to run an even a simple

[2280.6s - 2281.7s] like screenshot.

[2281.7s - 2286.7s] It would cost like $25 just to run, you know, like, I don't know, a hundred back tests, which

[2286.7s - 2287.7s] isn't a lot.

[2287.7s - 2291.0s] Like when you want to really validate something, you can't just run a hundred like little samples

[2291.0s - 2292.3s] and then think you're good.

[2292.3s - 2294.8s] So if I wanted to really run like a thousand back tests, I mean, it was going to be like

[2294.8s - 2295.8s] hundreds of dollars.

[2295.8s - 2296.8s] It just didn't make sense.

[2296.8s - 2299.4s] Like, and then if it didn't work, right, oftentimes something doesn't work, you got to

[2299.4s - 2300.4s] test it again and test it again.

[2300.4s - 2306.2s] So you're going to really do like 10,000 back tests, tweak, test, tweak, test, right?

[2306.2s - 2307.2s] To really find stuff.

[2307.2s - 2309.4s] So it's just not, it wasn't viable.

[2309.4s - 2313.9s] So then I realized, okay, this isn't working.

[2313.9s - 2316.2s] What if I combine the two ideas?

[2316.2s - 2318.4s] What if I, this is where the supervisor comes in?

[2318.4s - 2324.1s] What if I take an algorithm, like the algorithmic training idea and combine it with the LM?

[2324.1s - 2327.9s] So not just like a raw, I'll go and not just raw LM, but I'm going to, let's say I'm doing

[2327.9s - 2330.2s] like a breakout trade strategy.

[2330.2s - 2335.5s] So I have an algorithm that's looking specifically for when we break through some resistance right

[2335.5s - 2340.2s] at that candle, I'm going to trigger that trade as a breakout.

[2340.2s - 2343.9s] And then I'm going to have an LM study that data set.

[2343.9s - 2348.0s] Now the question is what data set does it, does the algorithm study?

[2348.0s - 2353.3s] And that's part of the process of engineering, what we call the harness for a supervisor.

[2353.3s - 2357.3s] But to start, you could give it the screenshot, you can give it a screenshot of the trade.

[2357.3s - 2360.6s] But then you can say, okay, well, maybe I'll give it a screenshot of the five minute and

[2360.6s - 2361.6s] the day.

[2361.6s - 2364.9s] Maybe I'll also give it the candles as well, like the actual numerical values.

[2364.9s - 2366.6s] Maybe I'll also give it the market regime, right?

[2366.6s - 2370.9s] So you can start adding in the, you can build up what's called the harness.

[2370.9s - 2374.8s] So you give the more advanced data, but it's essentially still all the same.

[2374.8s - 2380.5s] As a supervisor, it's a call, it's a point in time, point in time analysis, where an algorithm

[2380.5s - 2386.3s] triggers a trade, like for example, a breakout, LLM steps in, grabs a data packet, and then

[2386.3s - 2388.5s] essentially grades that trade.

[2388.5s - 2389.9s] So it's a way of filtering out.

[2389.9s - 2393.8s] That was my first breakthrough where I started realizing, okay, there's an actual edge here

[2393.8s - 2396.1s] when we start using LLMs.

[2396.1s - 2398.8s] And now that the LLMs are just getting smarter and smarter, like they're, they're getting

[2398.8s - 2399.8s] better and better.

[2399.8s - 2403.1s] This was like two years ago, not as much edge now, it's getting better and better.

[2403.1s - 2406.0s] They're getting better and better at trading, getting better and better at understanding

[2406.0s - 2407.0s] concepts.

[2407.0s - 2409.2s] So that's hopefully the idea of the supervisor.

[2409.2s - 2410.2s] Hopefully you guys understand that.

[2410.2s - 2413.6s] If you have any questions, let me know, but I'll keep moving.

[2413.6s - 2421.8s] The next step, the next breakthrough was, okay, what if we didn't just do a point in time?

[2421.8s - 2429.9s] What if we let allowed an agent to, to actually move through time and like kind of manage

[2429.9s - 2430.9s] the trade?

[2430.9s - 2434.4s] If we didn't just decide for it, what the harness should be.

[2434.4s - 2438.8s] So as I just mentioned, the quote unquote data harness is like we're deciding, hey, this

[2438.8s - 2440.9s] is the data that you're going to have access to.

[2440.9s - 2443.0s] This is the point in time that you have access to.

[2443.0s - 2445.3s] Tell me what, what you think about this trade.

[2445.3s - 2450.9s] Once we had cloud code and we have an actual agent, now it can decide, hey, I want to grab

[2450.9s - 2451.9s] some chart data.

[2451.9s - 2454.2s] Hey, I'm going to do some research now, I'm going to check the economic data, I'm going

[2454.2s - 2455.2s] to grab the news.

[2455.2s - 2456.2s] Okay, this order looks good.

[2456.2s - 2457.2s] Let me place this order.

[2457.2s - 2458.2s] Okay.

[2458.2s - 2459.2s] Now let me move forward in time.

[2459.2s - 2460.8s] I'm no longer stuck to a point in time.

[2460.8s - 2464.3s] It can actually, again, if this is real time, then it's going to wait, hey, I'm going to

[2464.3s - 2465.3s] wait for five minutes.

[2465.3s - 2466.3s] I'm going to wait for 10 minutes.

[2466.3s - 2467.3s] Now let me check the chart again.

[2467.3s - 2468.8s] I'm going to set a price alert.

[2468.8s - 2469.8s] Now price alert was hit.

[2469.8s - 2470.8s] Okay.

[2470.8s - 2471.8s] Cool.

[2471.8s - 2472.8s] Let me check the chart again.

[2472.8s - 2473.8s] This looks good.

[2473.8s - 2474.8s] Let me raise my stop.

[2474.8s - 2475.8s] Right.

[2475.8s - 2476.8s] Now we've moved to agents that actually manage the whole trade.

[2476.8s - 2477.8s] Right.

[2477.8s - 2482.7s] So we started with an algorithm and then we, then we had LMS and we combined them into a supervisor

[2482.7s - 2488.0s] point in time, then we had fully agentic, this is kind of where we are now, like not just

[2488.0s - 2491.5s] point in time, but point, moving through time, right?

[2491.5s - 2498.2s] So this process can feel overwhelming when you're trying to start building these agents.

[2498.2s - 2504.6s] Because without structure, it can feel like just a bunch of Lego pieces all over the place.

[2504.6s - 2507.3s] And you know, you kind of need the manual, right?

[2507.3s - 2511.3s] And then you can see, oh, if I just put the, put the Legos in these certain order, I get

[2511.3s - 2515.2s] something that looks like has a, has been architected.

[2515.2s - 2516.2s] And that's what we want to get to.

[2516.2s - 2520.7s] We want to get to do this one beautiful piece of architecture where we know what we're driving

[2520.7s - 2522.2s] towards and it's no longer scary.

[2522.2s - 2524.4s] There's no longer like confusing about all these pieces.

[2524.4s - 2527.2s] And that's the whole point of like having a clear structure.

[2527.2s - 2530.4s] And that's, this is essentially the end goal is to get to this.

[2530.4s - 2536.7s] We want to consolidate everything into one little command that just works.

[2536.7s - 2540.4s] And this is like the most satisfying part of building these agents is after you refine

[2540.4s - 2543.6s] them, you iterate on them and you test them over and over.

[2543.6s - 2548.6s] And you get it to the point where you just do forward slash sector rotation forward slash

[2548.6s - 2551.7s] liquidity agent forward slash whatever your agent is.

[2551.7s - 2554.7s] And that's all you're, that's all your trading day at that point.

[2554.7s - 2557.4s] It just, it just runs for you, right?

[2557.4s - 2560.9s] You spend your time building the agent, but then once you have it, you build it once and

[2560.9s - 2561.9s] you have it forever.

[2561.9s - 2562.9s] Okay.

[2562.9s - 2565.9s] And this was once I started doing this, this was the first time I was consistently profitable

[2565.9s - 2570.7s] trading because before this, it was always me coming up with a, you know, different trading

[2570.7s - 2571.7s] ideas.

[2571.7s - 2575.6s] And I would, you know, kind of just mainly discretionary trade, right?

[2575.6s - 2579.1s] And it's not like I'm an expert in any one idea when I'm first getting started.

[2579.1s - 2582.3s] But these agents, first of all, you back test them, right?

[2582.3s - 2585.5s] So you let them test, you test them over years and years of data.

[2585.5s - 2590.2s] And then you, that you prove an algorithm, like we talked about, then you turn them into

[2590.2s - 2593.1s] an agent, you prove you back test the agent.

[2593.1s - 2596.2s] And then from there, you forward test it.

[2596.2s - 2598.5s] And then you can actually start running this slide, right?

[2598.5s - 2603.3s] So that's why it's, it's so much better than just you trying to learn a strategy.

[2603.3s - 2604.8s] And you also have multiple agents.

[2604.8s - 2605.8s] Okay.

[2605.8s - 2607.7s] So let me show you how this works live.

[2607.7s - 2612.6s] I'll just dive into an example, but real quick, I'll just explain the ones I'm going to show

[2612.6s - 2613.6s] you.

[2613.6s - 2618.6s] So sector rotation breakout, you guys can find this, I did a video on this.

[2618.6s - 2623.4s] It's in your, in the, in the trading floor.

[2623.4s - 2627.8s] Really cool video where I show the whole process of like me going through the research.

[2627.8s - 2630.0s] I didn't know what I was going to build before I built it.

[2630.0s - 2633.6s] I just, I just knew that I wanted to find something with sector rotation, but I didn't know exactly

[2633.6s - 2634.6s] how it was going to work.

[2634.6s - 2637.5s] So you can see the process of the discovery.

[2637.5s - 2641.6s] But the first thing I realized is that if I find the top three sectors, I'm much more

[2641.6s - 2645.2s] likely to find a fruitful breakout.

[2645.2s - 2647.1s] And so then I can do the whole back testing experiment.

[2647.1s - 2652.6s] But basically how it works is it ranks all the sectors at that point in time.

[2652.6s - 2656.7s] And then it's, it's time gated so there's no future leaking and keeps the top three scans

[2656.7s - 2659.8s] about 90 socks in those sectors for a fresh breakout.

[2659.8s - 2660.8s] Okay.

[2660.8s - 2662.8s] And then I agent reads them it.

[2662.8s - 2668.0s] There's a process of a, of kind of making sure that we, we validate that, that back tests

[2668.0s - 2670.9s] with a supervisor so that it doesn't know any future data.

[2670.9s - 2674.6s] And then it determines the entry point and the, the stop point and then it trails it

[2674.6s - 2675.6s] stopped.

[2675.6s - 2676.6s] Okay.

[2676.6s - 2678.8s] And I got a very, very positive result in the back test.

[2678.8s - 2681.1s] So I'm currently running this live so far so good.

[2681.1s - 2683.2s] And I'm going to show you that in a second.

[2683.2s - 2685.7s] Now this is a different type of trading strategy.

[2686.7s - 2693.0s] PopRi, he's a value investor, a friend of Warren Buffett, some really great interviews.

[2693.0s - 2695.1s] Highly recommend checking out.

[2695.1s - 2697.5s] This is one of my favorite agents.

[2697.5s - 2701.8s] I took his trading strategy or it's more of an investing strategy.

[2701.8s - 2709.0s] And basically what it does is it looks for like simple, simple cheap stocks.

[2709.0s - 2713.4s] So for example, like something that has a low P, so you pay little compared to what

[2713.4s - 2714.4s] is actually earning.

[2714.8s - 2715.9s] And a low price to book ratio.

[2715.9s - 2720.8s] So it costs less than the company's inventory is actually worked.

[2720.8s - 2725.3s] So sometimes, sometimes a company has more cash in the bank than the whole company is

[2725.3s - 2726.5s] worth on paper.

[2726.5s - 2729.2s] So like these are anomalies that don't make sense.

[2729.2s - 2731.5s] And that's like, these are the ones that I want to be buying, right?

[2731.5s - 2733.7s] So I'll find companies like that.

[2733.7s - 2737.6s] And that's what this was, this, excuse me, that's what this agent does.

[2737.6s - 2743.6s] And then it also reads the chart to validate that it's a good entry point.

[2743.6s - 2747.3s] So it has technical analysis combined with the fundamental analysis.

[2747.3s - 2748.9s] And I'll show you that in a second.

[2748.9s - 2750.4s] This was one of my favorites.

[2750.4s - 2752.9s] And then I also have, they're just showing you a bunch of different ones.

[2752.9s - 2756.7s] The insider scout, I don't know if you guys are familiar with open insider.

[2756.7s - 2762.4s] So it's where you can see like purchases from executives in a company.

[2762.4s - 2763.4s] There's a lot of data here.

[2763.4s - 2768.2s] So it would, it's, it's, you know, you can use it manually, but it's kind of hard to trade

[2768.2s - 2769.6s] with it manually.

[2769.6s - 2774.8s] So I made an agent that trades, that studies all this data and finds the best trades automatically.

[2774.8s - 2778.2s] It will, it will pull today's purchases from open insider.

[2778.2s - 2781.6s] So it scrapes our website and then it goes through a series of questions.

[2781.6s - 2782.6s] Is this a real buy?

[2782.6s - 2783.6s] Does this buy actually matter?

[2783.6s - 2785.4s] Is it, is this what prices are they buying?

[2785.4s - 2786.4s] Why are they buying right now?

[2786.4s - 2787.4s] It answers all these questions.

[2787.4s - 2791.2s] And then it looks at an actual chart, it grades it, determines if there's a real catalyst and

[2791.2s - 2792.5s] then it sets up that trade.

[2792.5s - 2797.4s] And of course, as we just talked about liquidity trader, this was the one that I'm working on

[2797.4s - 2798.4s] now.

[2798.5s - 2803.2s] So I'm excited about basically renders the order book, finds the thin trades, determines

[2803.2s - 2807.8s] the path of least resistance, then it's going to determine the trade entry and things like

[2807.8s - 2808.8s] that.

[2808.8s - 2810.2s] So really excited about that one.

[2810.2s - 2811.9s] Let me go ahead and show you some examples.

[2811.9s - 2815.2s] I know, obviously we went through a couple, let me just show you for example.

[2815.2s - 2822.3s] So the sector rotation, we want to get it into one beautiful little command and all I have

[2822.3s - 2825.3s] to do is click enter, okay.

[2825.3s - 2832.3s] And now at the same time, I'll run another one, oh, and then you can set it up so that

[2832.3s - 2833.3s] it asks you questions.

[2833.3s - 2834.3s] Hey, do you want to run a back test?

[2834.3s - 2835.3s] Do you want to do this in real time?

[2835.3s - 2838.1s] I'm going to say real time for now, okay.

[2838.1s - 2845.0s] And then I'm also going to do, let's do the value investor, one of my favorites, let's

[2845.0s - 2857.3s] go ahead and do insider scout, I'll zoom in a little bit so you guys can see this better.

[2857.3s - 2858.3s] Okay.

[2859.3s - 2868.4s] And then what I'd like to do is kind of set them up like this, normally I'm not zoomed

[2868.4s - 2871.0s] in my screen as much.

[2871.0s - 2875.3s] But I like to be able to see multiple agents working at the same time.

[2875.3s - 2879.8s] For the value investor, I have it set up to look for swing trades or positional trades.

[2879.8s - 2882.4s] So I'll just say both for now.

[2882.4s - 2883.4s] Okay.

[2883.4s - 2896.0s] And then you can also just label them, just say insider scouts and sector rotation records.

[2896.0s - 2897.9s] Nice to try to be organized with your agents.

[2897.9s - 2899.1s] Now they're all working for me.

[2899.1s - 2902.1s] Now I'm going to show you a quick demo of like what they're because we'll take a few

[2902.1s - 2903.6s] minutes just to speed things up.

[2903.6s - 2909.7s] I'll show you what this looks like when they're running because the main idea here is we want

[2909.7s - 2915.7s] them to as they find trades and things like that, you want to be able to visualize everything

[2915.7s - 2916.7s] that's happening.

[2916.7s - 2920.8s] So we don't want to just keep things in the terminal like this or not necessarily terminal

[2920.8s - 2922.6s] but the session like this.

[2922.6s - 2928.6s] We want to be able to teach Claude and it becomes part of our skill too.

[2928.6s - 2929.6s] So these are running down.

[2929.6s - 2932.5s] You can see like it's going to find the trade and put them here.

[2932.5s - 2934.3s] So here two trades are found.

[2934.3s - 2935.3s] You can actually see the trade.

[2935.3s - 2937.1s] So I'm just going to stay in this view for a second.

[2937.1s - 2940.6s] So now the value investor is finding trades.

[2940.6s - 2941.6s] Right.

[2941.6s - 2947.8s] You can see the trades pop up here.

[2947.8s - 2948.8s] Here.

[2948.8s - 2949.8s] Okay.

[2949.8s - 2950.8s] This is what we want to be able to do.

[2950.8s - 2951.8s] We want to have a nice little dashboard.

[2951.8s - 2953.8s] We can see all the trades coming in.

[2953.8s - 2957.9s] We can see exactly why this is a good trade.

[2957.9s - 2960.4s] We can see the chart and we can set the chart up however we want.

[2960.4s - 2961.4s] Right.

[2961.4s - 2962.4s] This is an example.

[2962.4s - 2965.5s] You can see here's the multi week base.

[2965.5s - 2966.5s] Here's the entry point.

[2966.5s - 2967.5s] Here's the breakout line.

[2967.5s - 2968.5s] Here's the emails.

[2968.5s - 2970.4s] Here's the rising support.

[2970.4s - 2971.4s] Right.

[2971.4s - 2978.3s] Here's the grade four out of five, three out of five, four out of five, get the idea.

[2978.3s - 2982.3s] Value investor, five out of five trade here.

[2982.3s - 2985.8s] This is why we can read through, complete, understand the context.

[2985.8s - 2986.8s] Okay.

[2986.8s - 2989.5s] And you can, again, this is just an example of how that you want it.

[2989.5s - 2993.4s] You can set up chart however you want, like complete freedom to show what you want on these

[2993.4s - 2994.4s] dashboards.

[2994.4s - 2997.1s] This is just, you know, how I set this one up.

[2997.1s - 2998.1s] Insider Scout.

[2998.1s - 2999.1s] You can see the trades.

[2999.1s - 3004.3s] We see the ones that it decided to pass on these are passes and then we have five out of five

[3004.3s - 3005.3s] out of five trade here.

[3005.3s - 3008.1s] And you can just take the best ones if you want, right?

[3008.1s - 3011.7s] The main thing that you want to do is as you get these trades, whatever ones you do take,

[3011.7s - 3015.0s] you want to make sure you document them and there's a, again, same idea.

[3015.0s - 3017.5s] You can have a little command, document trade.

[3017.5s - 3018.9s] Okay.

[3018.9s - 3021.9s] So this is the one that says for today.

[3021.9s - 3023.9s] Let's see.

[3023.9s - 3024.9s] City group.

[3024.9s - 3030.2s] I'm going to pull this up on trading view real quick.

[3030.2s - 3036.2s] This particular agent does not give me a target, it's designed in the back testing.

[3036.2s - 3041.6s] The target was, didn't work as well as just setting a three ACR chandelier stop trailing

[3041.6s - 3042.6s] stop.

[3042.6s - 3044.0s] So that's how that's agent works.

[3044.0s - 3046.3s] So this is city group today.

[3046.3s - 3056.6s] It's saying enter at, tell me exactly where to enter, 138.4, stop 133.7, right?

[3056.6s - 3059.5s] This is, I just put a target here, but in reality, we don't have a target on this trade.

[3059.5s - 3062.3s] Again, it's just going to manage the trade every day and do a shingular stop.

[3062.3s - 3067.7s] So I can do this place order and I'm just going to go ahead and place the order, right?

[3067.7s - 3075.5s] And I'll tell it, let's say, my max position size, I'll just say $2,000.

[3075.5s - 3079.6s] You can put whatever you want, right?

[3079.6s - 3083.4s] And sometimes I like to do this max position and then, or max risk, because it's setting

[3083.4s - 3088.2s] an R, I'll say max risk of $150, just as an example.

[3088.2s - 3089.2s] Okay.

[3089.2s - 3090.6s] So I'm just going to go ahead and place the trade, right?

[3090.6s - 3095.0s] So now if I have all these different agents, you know, and I have maybe 10 trades in total,

[3095.0s - 3098.0s] like I don't have to go into my account and like place all these trades, right?

[3098.0s - 3100.4s] I can just do this in minutes.

[3100.4s - 3101.4s] Okay.

[3101.4s - 3104.6s] So this order is good to canceled.

[3104.6s - 3108.8s] So tomorrow morning, if I get filled, I'll be good to go.

[3108.8s - 3109.8s] Now we have the value investor.

[3109.8s - 3120.1s] I'm going to pull these so you can see a little better value investors running.

[3120.1s - 3126.7s] So we have a couple good trades popping up here, best set up KDP.

[3126.7s - 3127.8s] Now it's doing a deep dive.

[3127.8s - 3133.8s] So part of the process is that it goes through, it looks for, well, there's quite a bit of

[3133.8s - 3137.1s] things that are happening here, but one of the things is it does a technical scan first.

[3137.1s - 3141.6s] So again, we talked about like combining, right, algorithms with LLM.

[3141.6s - 3144.6s] So we don't want just the, we don't want the LLM to do all the work.

[3144.6s - 3149.2s] We want to have an algorithm go and scan, look for certain things, then we pass those over

[3149.2s - 3150.2s] to the LLM.

[3150.2s - 3154.6s] And in this case, cloud code, and it renders this, it's rendering charts, looking at all this.

[3154.6s - 3157.7s] Then it goes and it actually does research into all these different trades.

[3157.7s - 3163.1s] So now it's doing the deep dives, doing the searching, studying these charts, et cetera.

[3163.1s - 3169.9s] Now we have a best positional trade, okay, here's our five sentence thesis.

[3169.9s - 3174.5s] I love this one, like, I love these types of trades, honestly.

[3174.5s - 3177.3s] And I'll explain more about this in a second.

[3177.3s - 3184.4s] So then we have the insider scout, same idea, studying the open insider coming up with these

[3184.4s - 3185.4s] trades.

[3185.4s - 3192.4s] And if I want to take these trades, I'll just say, same thing, place, order, max, risk,

[3192.4s - 3197.4s] $100, place, orders, and that's it.

[3197.4s - 3201.9s] Okay, now obviously you can do your diligence, you can look at these as much as you want.

[3201.9s - 3211.1s] I already trust these agents a lot, because I've been using them.

[3211.1s - 3214.5s] One more I'll show you that I didn't talk about.

[3214.5s - 3218.3s] One of the best agents that I have so far is, I call it deep value.

[3218.3s - 3223.2s] And what it does is it actually takes the value investor, the insider scout and another

[3223.2s - 3229.4s] agent that I developed recently called the first principles agent.

[3229.4s - 3233.1s] And it looks for confluence between all three of them.

[3233.1s - 3238.4s] So that one has been the best performer when you start sacking in all those confluences.

[3238.4s - 3246.7s] Okay, anyways, this is more, I know there's not, everybody has like, everybody is a positional

[3246.7s - 3247.8s] trader, not everybody's a swing trader.

[3247.8s - 3253.2s] So I'm going to, I'll stop here, yeah.

[3253.2s - 3256.2s] But as you can see, you can use this for any type of trading, right?

[3256.2s - 3259.5s] This is, these were kind of like swing trades, but we also talked about liquidity, right?

[3259.5s - 3260.7s] We can do this for day trades.

[3260.7s - 3266.9s] The difference is that I only have to run this agent really one time for the day trading,

[3266.9s - 3269.7s] or sorry, I should say for the swing trading, for day trading, I would just be running the

[3269.7s - 3271.8s] agent multiple times.

[3271.8s - 3272.9s] And you don't have to do that manually.

[3272.9s - 3278.0s] You can do like, you know, I talk about this, you can just set up a loop where it just runs

[3278.0s - 3279.0s] automatically.

[3279.0s - 3281.0s] And there's ways to automate them.

[3281.0s - 3284.6s] There's lots like that's a little bit more advanced, but yeah, you don't have to, you

[3284.6s - 3285.6s] know, sit there and run it.

[3285.6s - 3291.3s] You can have the agent, you know, scanning every five minutes, every second, even, not

[3291.3s - 3292.3s] the agent.

[3292.3s - 3293.3s] Let me be specific.

[3293.3s - 3299.3s] You can have a Python script, scanning every couple seconds for a certain trade setup.

[3299.3s - 3303.0s] And then once it happens, again, that's like the supervisor combo with the algo triggers

[3303.0s - 3305.5s] the agent comes, the agent comes online and goes from there.

[3305.5s - 3306.5s] Okay, cool.

[3306.5s - 3309.3s] Let me know if you have any questions about that.

[3309.3s - 3311.4s] And that's basically processed.

[3311.4s - 3317.7s] And you know, you can use these as what I call it, co-pilot or automated, okay.

[3317.7s - 3323.6s] The co-pilot is, is it is kind of like what you just saw here.

[3323.6s - 3326.7s] You don't have to, we didn't, this wasn't technically automated, right?

[3326.7s - 3331.0s] Like I placed the trade, I decided what trade to take granted.

[3331.0s - 3334.9s] I didn't like do a lot of due diligence because I trust these already.

[3334.9s - 3336.5s] But the point is I've already forward tested these.

[3336.5s - 3337.5s] That's why I trust these.

[3337.5s - 3339.5s] Just let me give you this disclaimer.

[3339.5s - 3342.8s] Don't just make an agent and automatically run it like I'm just showing you.

[3342.8s - 3345.4s] You want to, the process is very specific.

[3345.4s - 3348.4s] We back tested, then we forward tested, right?

[3348.4s - 3353.6s] Then we start and we paper trade it and then we, you know, slowly adds size to it, right?

[3353.6s - 3354.6s] I've already tested these.

[3354.6s - 3355.6s] So I trust them.

[3355.6s - 3356.6s] That's why.

[3356.6s - 3357.6s] Okay.

[3357.6s - 3361.2s] But the point is this is what you call like a co-pilot.

[3361.2s - 3364.1s] You let it run and you just, you make the decisions.

[3364.1s - 3367.0s] But you can also have like an automated trading system.

[3367.0s - 3368.4s] I'll go into that a second.

[3368.4s - 3372.4s] But the difference like between regular trading and having a co-pilot is that, you know, obviously

[3372.4s - 3373.9s] I didn't have to look at 100 charts.

[3373.9s - 3377.6s] I could just pick the top three that gave me and I could just spend 15 minutes looking

[3377.6s - 3380.4s] at the top three trades that day.

[3380.4s - 3384.8s] And now instead of spending three hours looking at 100 charts and trying to figure this out,

[3384.8s - 3391.3s] I can just look at the three that are highly likely to be the best, that I should say

[3392.3s - 3395.4s] are highly likely to have the most potential, at least for me to look into.

[3395.4s - 3399.6s] Like it's the best way I should spend my time because the most important thing as you

[3399.6s - 3404.3s] get more and more agents and as we move into this agent world is human attention.

[3404.3s - 3405.6s] So where are you going to spend your time?

[3405.6s - 3411.3s] If an agent can filter down from 100 to just three, now you can spend your valuable attention

[3411.3s - 3412.7s] on the ones that matter the most, right?

[3412.7s - 3415.0s] So that's what this is all about.

[3415.0s - 3417.9s] And then, you know, we can talk about managing the trade.

[3417.9s - 3424.0s] I have a function as well, or I should say skill that is just called managed trade, managed

[3424.0s - 3425.0s] trades.

[3425.0s - 3430.9s] And basically what that does is every single trade that gets placed here, it gets documented.

[3430.9s - 3431.9s] Okay.

[3431.9s - 3437.2s] And then when I run managed trade, it checks the documents and it sees, okay, this agent,

[3437.2s - 3442.6s] agent A placed these three orders, agent B placed these other orders.

[3442.6s - 3447.7s] And then what it does is it spawns those agents to manage those trades.

[3447.7s - 3453.8s] So at any point in time, I can manage all of my trades with a one command.

[3453.8s - 3459.9s] And it really what's happening is a main agent is spawning multiple subagents that are respective

[3459.9s - 3462.5s] to their, you know, trades that were taken.

[3462.5s - 3469.5s] So just to nail that home, basically, I would say managed trade and any of my sector rotation

[3469.5s - 3474.5s] breakout trades, the sector rotation agent would be managing them specifically, right?

[3474.5s - 3476.3s] So they're all matched appropriately.

[3476.3s - 3477.3s] Hopefully that's clear.

[3477.3s - 3478.3s] Okay.

[3478.3s - 3481.2s] So moving forward, again, we talked about this, the whole idea here is you want to protect

[3481.2s - 3482.2s] your time.

[3482.2s - 3484.1s] Your most valuable asset is your attention.

[3484.1s - 3487.5s] And now the agent can watch the chart for you.

[3487.5s - 3490.3s] It can study, you know, all these different setups.

[3490.3s - 3492.7s] And you can just spend your time on the very best ones.

[3492.7s - 3495.6s] You don't have to sit there and look at the chart all day anymore.

[3495.6s - 3498.9s] And I don't look at charts as you just saw, like that's how I trade now.

[3498.9s - 3503.1s] Now I spend most of my time doing research, I spend most of my time doing what I love, which

[3503.1s - 3507.6s] is finding algorithms, making agents, but I don't actually spend any time, like, looking

[3507.6s - 3509.2s] at chart, trying to set up a trade.

[3509.2s - 3510.2s] Okay.

[3510.2s - 3513.9s] Regarding back testing, I mentioned this is a very important part of the process.

[3513.9s - 3516.4s] Back testing and algorithm is easy.

[3516.4s - 3517.4s] Okay.

[3517.4s - 3523.6s] Back testing and algorithm is, is very mechanical, you know, and that's what the AI trading floor

[3523.6s - 3524.6s] helps to do.

[3524.6s - 3527.5s] Can back test any algorithm pretty much in a couple of minutes.

[3527.5s - 3532.1s] Back testing and agent is a bit more complicated because we have to make sure the agent doesn't

[3532.1s - 3534.3s] get access to future information.

[3534.3s - 3538.2s] And if it's going to be pulling data, we want to make sure it doesn't pull any future information.

[3538.2s - 3542.7s] So what we do is we put it inside a sandbox where we talked about the data harness where

[3542.7s - 3546.6s] we give it's very specific data and we give it a wall clock so it can never peak forward.

[3546.6s - 3551.5s] So there anyways, point is there's a way to back test agents properly.

[3551.5s - 3555.3s] And I have a skill same thing forward slash sandbox and we set that up pretty easily.

[3555.3s - 3556.3s] Okay.

[3556.3s - 3559.2s] Do you need to be technical to run these agents?

[3559.2s - 3560.2s] No.

[3560.2s - 3561.2s] Right.

[3562.2s - 3563.7s] I didn't do one line of code here.

[3563.7s - 3564.7s] Setting them up.

[3564.7s - 3567.3s] Yes, requires some.

[3567.3s - 3568.3s] We talked about like the Legos.

[3568.3s - 3572.9s] It's going to look messy at first, but it's really simple once you have like anybody can

[3572.9s - 3576.8s] put together the Legos if they have the Lego map where it's like, okay, step one, build

[3576.8s - 3578.0s] this little thing, right?

[3578.0s - 3579.0s] That's easy.

[3579.0s - 3583.8s] And especially when you have these forward slash commands that I'm going to give you, you

[3583.8s - 3586.2s] just run these and you already have the patterns.

[3586.2s - 3588.9s] So it's like having the Lego pieces, right?

[3588.9s - 3589.9s] Okay.

[3589.9s - 3593.9s] Run an agent as I just showed, it's really just as one line forward slash breakout forward

[3593.9s - 3596.0s] slash footer straighter.

[3596.0s - 3597.0s] Okay.

[3597.0s - 3601.6s] And that's all you have to do, you know, I'm going to help you set these up and then you'll

[3601.6s - 3604.2s] be good to go this how you run it.

[3604.2s - 3605.5s] Okay.

[3605.5s - 3610.5s] So as I just showed you, I showed you some of the tomorrow setups, very simple to do.

[3610.5s - 3612.4s] Will this work for me?

[3612.4s - 3616.2s] Some people are thinking, you know, can I use this on my account?

[3616.2s - 3617.2s] It doesn't matter.

[3617.2s - 3618.2s] What is it?

[3618.2s - 3621.7s] What if I have a certain broker or what if I'm, uh, have a certain prop for him?

[3621.7s - 3623.5s] The answer is yes.

[3623.5s - 3624.5s] Okay.

[3624.5s - 3628.9s] Because, and let me explain and put disclaimer, if a human can do this at this point, it's

[3628.9s - 3633.6s] getting closer to like if a human can do it, an agent can do it, you know, most of 90% of

[3633.6s - 3634.6s] the time.

[3634.6s - 3639.3s] Um, so the real question is then, well, does my broker allow it or anything like that?

[3639.3s - 3643.5s] And as I just showed you, this doesn't have to be an automation.

[3643.5s - 3644.8s] This can be considered a tool.

[3644.8s - 3647.9s] The same way you have an indicator that tells you, Hey, this is a good trade or you get an

[3647.9s - 3653.0s] alert, then you decide I'm going to enter the trade, you go and you place that trade manually.

[3653.0s - 3654.0s] You can do that.

[3654.0s - 3657.8s] So if you're, if you're, you know, working with a funded account or a prop from or whatever,

[3657.8s - 3660.5s] the agent doesn't have to be connected to that account at all.

[3660.5s - 3662.1s] The agent can just be in your cloud code.

[3662.1s - 3663.2s] It tells you, Hey, this is a good trade.

[3663.2s - 3664.2s] Let's take it.

[3664.2s - 3666.9s] And then you decide, you say, cool, I'm going to go ahead and take a straight.

[3666.9s - 3668.3s] I'll go and place that order manual, right?

[3668.3s - 3673.2s] So in that case, it works for anything because it's really just you place in the orders.

[3673.2s - 3676.8s] Now I talked about we can do that automated.

[3676.8s - 3678.3s] I'll explain that a little bit.

[3678.3s - 3682.9s] But yeah, so it's, you know, hopefully that's clear.

[3682.9s - 3687.3s] Now the next level is like we taught, we showed cloud code.

[3687.3s - 3690.6s] I'm sitting here in my computer, I'm deciding what to do.

[3690.6s - 3695.8s] What we can also do is have cloud code running and it's doing this process, watching the trades,

[3695.8s - 3697.9s] and then it just alerts you, right?

[3697.9s - 3698.9s] It can just alert you.

[3698.9s - 3699.9s] Hey, here's the trade.

[3699.9s - 3700.9s] Do you want to take this trade?

[3700.9s - 3703.8s] Place it manually or take it, whatever.

[3703.8s - 3708.0s] And you can set this up so that cloud code's running whenever it finds an opportunity.

[3708.0s - 3711.9s] Just like we talked about how that algorithm starts running, it's managing, it's looking

[3711.9s - 3714.5s] for a certain breakout, triggers the LLM.

[3714.5s - 3718.7s] The LLM is the supervisor or cloud and whatever agent you're using.

[3718.7s - 3721.0s] Then it says, Hey, this is, this is an A plus trade.

[3721.0s - 3722.9s] Let me go and send a message to Mike.

[3722.9s - 3725.1s] Hey, I've got an A plus set up for you.

[3725.1s - 3726.2s] Take a look at this, right?

[3726.2s - 3732.4s] And that alert, you can set it up so it sends to your WhatsApp, you can send it to your telegram,

[3732.4s - 3735.2s] you can send it to Slack, wherever you want to send it, doesn't matter.

[3735.2s - 3740.2s] The point is you can get an alert under certain conditions, and the LLM or the agent, I should

[3740.2s - 3745.2s] say, or cloud code, whatever you're using is going to be doing the heavy list of lifting.

[3745.2s - 3750.6s] Okay, so there's looking at being on cloud code, getting alerts on, and then you can

[3750.6s - 3752.1s] also automate automatically.

[3752.1s - 3753.1s] Okay.

[3753.1s - 3757.3s] So again, it doesn't really matter who you are, it can help you pass challenges, it can help

[3757.3s - 3760.9s] you, you know, you can use for problems, you can use for any kind of trading, because it's

[3760.9s - 3765.5s] really just you at the end of the day, making decisions and tools, it's an extension of what

[3765.5s - 3768.4s] you're using them, okay.

[3768.4s - 3772.4s] So as I talked about, we want to build these agents, we want to get them running, we want

[3772.4s - 3776.3s] to prove them back tested, we want to forward test them, and then we want to start using

[3776.3s - 3777.3s] them.

[3777.3s - 3781.6s] But the goal is not to have one agent, okay, the goal is to have many agents.

[3781.6s - 3789.5s] This is the opportunity, anybody can learn a trading strategy, and specialize in one discretionary

[3789.5s - 3790.8s] strategy.

[3790.8s - 3797.0s] Having an agent specialize in one discretionary strategy is a huge edge, but the real edge is

[3797.0s - 3801.4s] having multiple agents specialize in many different strategies for you, right?

[3801.4s - 3804.8s] Somebody just had an army of agents, exactly, like, that's what this is all about.

[3804.8s - 3809.7s] Look, and I'm just going to take a step back for a second, algorithms are powerful for why,

[3809.7s - 3813.8s] like, why do you think algorithms are so, so useful?

[3813.8s - 3815.9s] It's because they scale.

[3815.9s - 3820.1s] You can have an algorithm constantly looking at the market, you can have multiple algorithms,

[3820.1s - 3822.3s] you can scale the intelligence of algorithms.

[3822.3s - 3828.6s] For a very long time, you could not scale discretionary trading, but now you can finally,

[3828.6s - 3832.5s] we can finally scale discretionary trading for the first time, okay.

[3832.5s - 3836.6s] So now we have this, we kind of have like the best of both worlds, right?

[3836.6s - 3842.8s] So what we want to do, and this is what the best hedge funds do, is they have multiple strategies

[3842.8s - 3843.8s] that are uncorrelated.

[3843.8s - 3847.9s] I'm not sure if you know about Ray Dalio, but he was one of the best hedge fund managers,

[3847.9s - 3854.9s] and he says the Holy Grail investing is having seven uncorrelated strategies, because what

[3854.9s - 3856.8s] it does is it minimizes your drawdown.

[3856.8s - 3860.6s] So I'll show you a quick example, like, let's say you have these, these are different examples

[3860.6s - 3864.8s] of, let's say, an equity curve for different trading strategies, you can see as one goes up,

[3864.8s - 3867.9s] the other ones go down, the other ones go down, they want to go up, that's what you want,

[3867.9s - 3871.7s] you want them to kind of have different equity curves.

[3871.7s - 3879.5s] And what happens is when you, when you combine all of these, you get a much nicer actual composite

[3879.5s - 3884.6s] curve, like your actual equity curve looks way cleaner, because you're combining multiple

[3884.6s - 3885.6s] strategies.

[3885.6s - 3886.6s] And that's the whole idea.

[3886.6s - 3889.7s] So we want multiple agents, but we don't just want to random multiple agents.

[3889.7s - 3897.9s] We want uncorrelated agents, ideally we have at least seven, up to seven.

[3897.9s - 3901.8s] So that's the goal, okay, the goals that have uncorrelated, because that's how you minimize

[3901.8s - 3902.8s] your drawdown.

[3902.8s - 3905.8s] And if you guys do prop firms or anything like that, you know that the drawdown is essentially

[3905.8s - 3910.2s] like how they decide if you're even going to get funded and how they decide if you're even

[3910.2s - 3914.2s] going to get paid out, like you got to have a very consistent, that's what they're looking

[3914.2s - 3915.2s] for.

[3915.2s - 3918.8s] They want to see consistent gains, they want to see any big drops and they don't want to

[3918.8s - 3919.8s] see any giant wins.

[3919.8s - 3921.8s] They want to see like a very consistent strategy.

[3921.8s - 3926.6s] And that's what you get when you start combining uncorrelated strategies, cool.

[3926.6s - 3929.4s] So I hope, I hope you guys got a good understanding.

[3929.4s - 3931.2s] I try to go through everything.

[3931.2s - 3932.7s] Can I show you something I've been building?

[3932.7s - 3937.3s] I took everything, I just walked you through and put it into one guided program is a four

[3937.3s - 3941.1s] week program where you and me can build your first agent live.

[3941.1s - 3943.1s] So I want to show you what's inside.

[3943.1s - 3944.1s] That's okay.

[3944.1s - 3948.6s] It's called the trading agent accelerator, where you build your first trading agent in 30

[3948.6s - 3949.6s] days.

[3949.6s - 3953.1s] And here's exactly what we're going to build together.

[3953.1s - 3960.3s] So we're going to do the process that I described, week number one, we set up our trading strategy

[3960.3s - 3962.3s] and we try to find an edge.

[3962.3s - 3964.7s] The first step is to get comfortable in cloud code.

[3964.7s - 3967.0s] So I'm going to make you an expert in cloud code in a week.

[3967.0s - 3968.0s] That's my goal.

[3968.0s - 3973.6s] And then we're going to look for an edge via back testing.

[3973.6s - 3977.1s] Next step, we're going to build an agent out to prove it.

[3977.1s - 3979.2s] And we're going to again, back test that actual agent now.

[3979.2s - 3983.2s] So we're going from algorithm back testing to agent back testing, then we're going to forward

[3983.2s - 3984.2s] test your agent.

[3984.2s - 3987.9s] You're going to essentially paper trade with that agent and then we're going to automate

[3987.9s - 3988.9s] it.

[3988.9s - 3989.9s] Okay.

[3989.9s - 3990.9s] So I'll walk through that a little bit slower here.

[3990.9s - 3994.4s] Again, main ideas I want you to be very comfortable in cloud code.

[3994.4s - 3998.1s] I'm going to show you, I'm going to break it down if you guys aren't using cloud code already,

[3998.1s - 4000.5s] but I'm going to show you how to make Python scripts and cloud code.

[4000.5s - 4004.6s] I'm going to show you how to make skills in cloud code and just essentially get this so

[4004.6s - 4006.6s] that it's second nature to you.

[4006.7s - 4012.2s] It's really not that confusing once you get started using it.

[4012.2s - 4013.7s] So yeah, that's the idea.

[4013.7s - 4018.8s] And again, we want to find an algorithm that has a proven edge in that first week.

[4018.8s - 4022.6s] Then we're going to again, turn that algorithm into a real agent.

[4022.6s - 4024.1s] So we're going to create that structure.

[4024.1s - 4025.1s] We talked about the sandbox.

[4025.1s - 4027.2s] We talked about how to sanitize the data.

[4027.2s - 4029.2s] We're going to package it into a skill.

[4029.2s - 4033.2s] And we're going to prove that agent now has an edge that enhanced the edge of the algorithm

[4033.2s - 4034.2s] itself.

[4034.4s - 4036.5s] Then the next step was we're going to forward test it.

[4036.5s - 4039.4s] OK, so we're going to do this with zero risk, just going to be paper trading.

[4039.4s - 4043.1s] We're going to have the agent every day running, logging its trades.

[4043.1s - 4045.7s] And we're going to start building trust with our agent.

[4045.7s - 4049.5s] Then again, we're going to stack it and we're going to automate that agent.

[4049.5s - 4053.7s] We're going to be able to set it up so that you can get alerts on your phone.

[4053.7s - 4054.8s] You got to connect it to your broker.

[4054.8s - 4060.1s] If you want to do that, I'll show you how to safely connect it to your broker if you

[4060.1s - 4061.8s] want to go that route.

[4061.8s - 4065.4s] But again, you could just do it the automated or sorry, I should say, you can just do it

[4065.4s - 4066.7s] the alert system.

[4066.7s - 4072.6s] You don't have to automate anything if you don't want to, OK, just to keep that clear, OK?

[4072.6s - 4073.6s] And that's the main idea.

[4073.6s - 4077.8s] So it's 30 days, the trading seller, we're going to go through those four weeks together.

[4077.8s - 4078.8s] We're going to go through.

[4078.8s - 4083.8s] I'm going to teach you, again, how to back test forward test and set up your first agent

[4083.8s - 4084.8s] by the end of 30 days.

[4084.8s - 4089.1s] And you're going to get the back testing harness, the sandbox skill where you can just drop

[4089.1s - 4092.3s] it in and have your structure start back testing your agent.

[4092.3s - 4096.2s] You're going to have the forward test skill as well so that you can use your agent as

[4096.2s - 4097.4s] a co-pilot.

[4097.4s - 4102.5s] You're going to refine your agent in real time and get those trades set up so you can

[4102.5s - 4105.0s] actually see the results from your agent.

[4105.0s - 4107.9s] And then last step, again, we're going to deploy it.

[4107.9s - 4111.6s] There's several ways to deploy your agent if you want to automate it or even just set

[4111.6s - 4116.5s] up those alerts so that you have this agent running on your computer and you don't have

[4116.5s - 4120.8s] to sit there and run Cloud Code, it will send you alerts automatically.

[4120.8s - 4124.6s] And now if you are using a funded account or looking into prop firms, we're also going

[4124.6s - 4127.4s] to be specializing in prop firm agents.

[4127.4s - 4130.0s] You saw today, like the liquidity agent, we're going to be building out.

[4130.0s - 4133.4s] I'm going to be building out several agents specifically for prop firms.

[4133.4s - 4135.8s] So if that's something that you're interested in in futures day trading and things like

[4135.8s - 4138.4s] that, then this is going to be great for you.

[4138.4s - 4141.6s] We're going to dive in and I'm going to share all my research with you.

[4141.6s - 4144.1s] You've got access to all the agents that I'm building.

[4144.1s - 4147.0s] And I hope to see you building your own agents as well and we'll share all that research

[4147.0s - 4148.0s] together.

[4148.0s - 4149.0s] That's why I'm doing this.

[4149.0s - 4154.2s] I'm really excited about being able to share my passion with people and ideally I empower

[4154.2s - 4159.1s] you to be able to research and follow your own ideas.

[4159.1s - 4161.7s] And then we all share what we're learning so we can learn together.

[4161.7s - 4163.9s] That's what I'm hoping to get out of this.

[4163.9s - 4165.7s] So you get to build live with me every week.

[4165.7s - 4167.9s] I'm dropping a training for you.

[4167.9s - 4172.4s] I give you an assignment and then you jump on live calls where I'm going to help you

[4172.4s - 4176.1s] if you get stuck with anything and build it live with you.

[4176.1s - 4178.7s] We're also going to talk about the uncorrelated stacking roadmap.

[4178.7s - 4182.9s] So again, we're going to build that first agent, but we also want to think through, hey, what's

[4182.9s - 4186.4s] the next agent that works in conjunction with the one that you have that's uncorrelated?

[4186.4s - 4190.2s] It doesn't make sense to build two trend following agents or two mean-reversion agents.

[4190.2s - 4194.6s] You got to figure out how can we create two agents that if one doesn't has a bad day, the

[4194.6s - 4196.0s] other one has a good day.

[4196.0s - 4200.1s] We've got to make sure that they're, again, they're uncorrelated.

[4201.1s - 4202.1s] All right.

[4202.1s - 4203.7s] So that's everything that you're going to get.

[4203.7s - 4206.6s] Here's everything you're getting in the agent accelerator, again, the 30 day training with

[4206.6s - 4207.6s] me.

[4207.6s - 4212.3s] The back to this harness forward testing co-pilot system, how to deploy it on autopilot, the prop

[4212.3s - 4216.2s] firm agents building live with me and the uncorrelated stacking roadmap.

[4216.2s - 4217.2s] Okay.

[4217.2s - 4223.3s] So the nominal price for this $2,000, but I'm doing 50% off now, it's $997 and it's seven.

[4223.3s - 4224.3s] You can join.

[4224.3s - 4229.6s] All you got to do is go to alphaagents.ai forward slash go.

[4229.6s - 4235.9s] Put that in the chat real quick.

[4235.9s - 4242.4s] And one thing that I'm doing as a bonus for today is I'm going to give you the liquidity

[4242.4s - 4246.7s] agent that I've built so that everything you saw today, you're going to get access to.

[4246.7s - 4248.4s] So that's a bonus that I'm giving.

[4248.4s - 4254.2s] It's not going to be a part of the standard alpha agents, agent accelerator, but I'm giving

[4254.2s - 4256.5s] that out as a bonus today.

[4256.5s - 4261.2s] So if you want access to the liquidity agent that I'm building, what I've already built, what

[4261.2s - 4266.4s] you saw today, this agent is all liquidity and how to run this on your own computer and

[4266.4s - 4268.4s] how to run an agent to do this.

[4268.4s - 4272.0s] And everything that I build regarding liquidity agents, you're going to get access to you as

[4272.0s - 4273.8s] a bonus today.

[4273.8s - 4274.8s] Okay.

[4274.8s - 4279.9s] So if you have any questions, let me know, just put them in the chat.

[4279.9s - 4281.8s] But do you need to know how to code?

[4281.8s - 4287.5s] No, you just need cloud code and a willingness to follow the process, but you don't need to

[4287.5s - 4291.2s] know you don't have to have a background in software engineering or anything like that.

[4291.2s - 4292.2s] Let's run the agent.

[4292.2s - 4293.2s] As you saw, it's really simple.

[4293.2s - 4297.3s] Just forward slash whatever the name of that agent is, and the agent will do the heavy lifting.

[4297.3s - 4301.0s] I'm going to help you build the pieces, the Lego pieces together with you.

[4301.0s - 4302.2s] So don't be overwhelmed with it.

[4302.2s - 4303.6s] Again, I'm going to make this really simple.

[4303.6s - 4308.0s] I've had a lot of people that I've worked with who have no idea how to use cloud code.

[4308.0s - 4311.6s] And after like an hour of going through the process, they're like, wow, I feel like I have

[4311.6s - 4316.5s] superpowers now because learning how to do this is going to help you with your trading, but

[4316.5s - 4321.3s] it's going to also help you with everything that you want to automate in your life.

[4321.3s - 4326.8s] Right now, learning cloud code is probably the most important skill in 2026 and probably

[4326.8s - 4329.6s] 27, like you need to learn how to use cloud code.

[4329.6s - 4332.3s] It's like a requirement moving forward.

[4332.3s - 4336.2s] So learn how to use it for trading, but you'll also learn how to use it for everything in

[4336.2s - 4337.2s] your life.

[4337.2s - 4342.8s] You can, yeah, I can't, I can't explain how insane it is and how much of a productivity increase

[4342.8s - 4347.2s] you'll get out of mastering the skill, which you're going to get in the 30 days.

[4347.2s - 4350.1s] But obviously we're focusing on building our agents out.

[4350.1s - 4351.1s] Okay.

[4351.1s - 4353.6s] So how do I know the agents actually work?

[4353.6s - 4357.3s] Well, you don't have to just assume they're going to work.

[4357.3s - 4358.6s] You don't have to trust them or anything.

[4358.6s - 4359.6s] We're going to backtest them.

[4359.6s - 4361.1s] We're going to validate them.

[4361.1s - 4362.8s] That's the beauty of this process.

[4362.8s - 4367.2s] And it's one thing that always bothered me about like trading courses is that they just

[4367.2s - 4370.2s] kind of say, hey, here's my strategy and kind of believe it.

[4370.2s - 4371.6s] Like I'm the type of person as an engineer.

[4371.6s - 4373.4s] I got to see the numbers.

[4373.4s - 4374.6s] And this is what we're going to do.

[4374.6s - 4376.4s] We're going to back test your strategy.

[4376.4s - 4381.4s] We're going to say, okay, over the last 10 years, here's what the results would have been

[4381.4s - 4382.4s] using this strategy.

[4382.4s - 4383.4s] Here's what the drawdown would have been.

[4383.4s - 4384.4s] Here's the best year.

[4384.4s - 4385.4s] Here's the worst year.

[4385.4s - 4386.4s] Here's the best month.

[4386.4s - 4387.4s] Here's worth on it.

[4387.4s - 4388.4s] Okay.

[4388.4s - 4389.4s] How does that look?

[4389.4s - 4390.4s] Okay.

[4390.4s - 4391.4s] Now, can we improve that with the agent?

[4391.4s - 4392.4s] Now let's back test the agent and we're going to go through the whole process and we're going

[4392.4s - 4393.4s] to forward test it.

[4393.4s - 4396.6s] And you're going to learn how to validate pretty much any strategy that you find.

[4396.6s - 4400.3s] Just like you saw in one weekend, I saw this.

[4400.3s - 4404.8s] I learned about this trading strategy from this professional and I've been able to now

[4404.8s - 4408.7s] back test it and learn it and then study it, right?

[4408.7s - 4410.4s] And you'll be able to do that with any strategy.

[4410.4s - 4415.3s] Like my whole goal here is to empower you to now be able to do not take anybody's word

[4415.3s - 4416.3s] for it.

[4416.3s - 4417.3s] You learn it.

[4417.3s - 4420.5s] If somebody says, hey, here's my strategy, you'll be able to in an hour, once you get good

[4420.5s - 4421.5s] at this, test it.

[4421.5s - 4426.1s] Now you know for yourself, okay, okay, what happens after 30 days, you get to keep everything,

[4426.1s - 4428.6s] you get to keep all the agents you built, all the training materials, anything that

[4428.6s - 4432.9s] I've given you, just the 30 days that's for the four weeks of live training with me.

[4432.9s - 4433.9s] Is this a subscription?

[4433.9s - 4436.3s] No, it's just a one time payment.

[4436.3s - 4437.3s] That's it.

[4437.3s - 4438.3s] Yeah.

[4438.3s - 4439.3s] Okay.

[4439.3s - 4440.6s] So now you can finally stop staring at charts.

[4440.6s - 4442.7s] You can build a team that trades for you.

[4442.7s - 4446.7s] You spend years trading by hand glued to the screen, fighting your own emotions and I have

[4446.7s - 4447.7s] definitely done that.

[4447.7s - 4453.0s] On 30 days, you're going to build your first AI trading agent and then a team of agents and

[4453.0s - 4456.1s] that does the watching for you, the reasoning and works for you.

[4456.1s - 4457.1s] All right.

[4457.1s - 4459.4s] You can think of yourself now, or at least this is how I think of myself.

[4459.4s - 4461.0s] I'm no longer like a trader.

[4461.0s - 4467.2s] I see myself as like a fund manager and I'm adding AI trading agents to my roster and every

[4467.2s - 4471.7s] week I'm adding more intelligence and more agents to my roster so you can think of yourself

[4471.7s - 4473.2s] as a fund manager now.

[4473.2s - 4474.2s] Okay.

[4474.2s - 4479.1s] So build your first agent, trading agent next 30 days, go to alphaagents.ai forward slash

[4479.1s - 4480.1s] go.

[4480.1s - 4485.4s] I put it in the chat there and you can get access to everything I talked about and the bonus

[4485.4s - 4487.0s] is going to be the liquidity agents.

[4487.0s - 4488.0s] Okay.

[4488.0s - 4492.9s] So I'll likely sell that separately in the future as its own package because I think it's going

[4492.9s - 4493.9s] to be extremely valuable.

[4493.9s - 4497.9s] I'm going to put a lot of energy into making that as good as possible.

[4497.9s - 4500.6s] And as you guys saw, this is super interesting.

[4500.6s - 4506.6s] So I can imagine myself spending a lot of time specifically on futures day trading using

[4506.6s - 4508.0s] liquidity.

[4508.0s - 4511.0s] So if you want to get access to that bonus, definitely check it out and get it today.

[4511.0s - 4512.0s] Cool.

[4512.0s - 4513.6s] I'm excited for to see you guys in here.

[4513.6s - 4516.8s] This is, I mean, hopefully you guys can see like this is a big passion of mine.

[4516.8s - 4519.9s] This is not something that I need to do to be honest.

[4519.9s - 4525.0s] I have a day job, you know, well, I actually run my own business that has nothing to do

[4525.0s - 4527.1s] with this.

[4527.1s - 4529.7s] But this is just something that's been a passion project.

[4529.7s - 4535.0s] And I've been doing it by my own for like a couple of years with agents, but for over

[4535.0s - 4537.4s] a decade, you know, with algorithms and stuff.

[4537.4s - 4540.4s] And it's just so much more fun to be able to like be in a community.

[4540.4s - 4544.5s] And yesterday we had a call with some of the guys and it's just really cool to see them

[4544.5s - 4547.4s] learning and quickly starting to implement their own ideas.

[4547.4s - 4550.9s] And just to be able to share, you know, what we're learning back and forth is so valuable.

[4550.9s - 4555.0s] I mean, if you can come up with an idea of your own and then other people in the community

[4555.0s - 4558.1s] are coming up with their own ideas and then we come together and say, Hey, look what I learned

[4558.1s - 4559.1s] and we're all sharing.

[4559.1s - 4563.0s] I mean, we'll we'll massively increase our performance.

[4563.0s - 4567.6s] We'll massively grow together and we'll massively learn so much faster, you know, as a community.

[4567.6s - 4569.2s] So that's the whole point of this.

[4569.2s - 4573.2s] It's really I want to I want to have a group of people who are obsessed about this just

[4573.2s - 4574.4s] like I am.

[4574.4s - 4576.9s] So yeah, that's what this is.

[4576.9s - 4581.3s] Let me know if you guys have any questions I'll be on for a little bit longer just answering

[4581.3s - 4582.3s] questions.

[4582.3s - 4583.9s] But yeah, that's that's everything about the agent accelerator.

[4583.9s - 4589.5s] I'm excited to have you join and I'm excited to dive in again to start back testing the

[4589.5s - 4593.3s] liquidity agent building out the the actual agent piece of this.

[4593.3s - 4595.6s] So over the next month, this is going to be my project.

[4596.0s - 4599.6s] So you guys will be able to watch me build it live if you joined today.

[4599.6s - 4600.6s] Cool.

[4600.6s - 4607.4s] Any questions for you or you guys have, let me just check the chat real quick.

[4607.4s - 4613.7s] Oh, OK, so so Brian says I'm learning about Claude and what I can do with it is a gold

[4613.7s - 4614.9s] mind to this.

[4614.9s - 4616.6s] Yeah, absolutely, Brian.

[4616.6s - 4623.3s] I mean, Claude code and learning Claude, I mean, learning agent agencies, you can do

[4623.3s - 4624.3s] you can use it for anything.

[4624.3s - 4627.5s] It doesn't matter like what your job is, you can use it.

[4627.5s - 4633.2s] You can automate and once you get good learning how to use AI trading agents with with with

[4633.2s - 4636.8s] trading is is kind of like advanced, if you will.

[4636.8s - 4640.1s] So if you learn this, you'll be able like everything else is going to feel simple.

[4640.1s - 4641.8s] It's going to be easy.

[4641.8s - 4645.5s] This is difficult because we're dealing with like, you know, data and we're dealing with

[4645.5s - 4649.5s] some non deterministic processes and we're dealing with packaging data in a way so that

[4649.5s - 4653.7s] the algorithm so sorry so that the agent can't see into the future, you know, there's like

[4653.7s - 4656.5s] a lot of nuance, but I'm going to break that down.

[4656.5s - 4660.9s] We're going to build it into like we talked about the Lego pieces and making it very simple.

[4660.9s - 4664.6s] But once you get this, I mean, if you want to build an agent that I don't know if you guys

[4664.6s - 4669.6s] can maybe put in the chat, like what you guys do on a day to day basis, but maybe you want

[4669.6s - 4673.9s] to follow up with emails or something like you can have a forward slash email follow up, right

[4673.9s - 4681.0s] in emails, everybody need email, whatever you need to do, you'll be able to, you know, I do

[4681.0s - 4686.2s] a lot of this on my own, I'll build many agents for my life and it's been extremely helpful.

[4686.2s - 4690.8s] Not to get on too much of a side tangent, but I just purchased the house and I was able

[4690.8s - 4696.8s] to use agents help me so much I had many different agents I had like an agent that was for renovations,

[4696.8s - 4701.0s] I had an agent that was for negotiating and an agent for and it was so helpful, an agent

[4701.0s - 4706.0s] that was for doing comps anyways, I know it's a big tangent, but the point is you can use

[4706.0s - 4709.1s] this for anything, but back to trading.

[4709.1s - 4715.7s] So, yeah, some of the things that I want to do, the first step, again, when you join is,

[4715.7s - 4720.3s] another question, yeah, first step when you join is we're going to go through, I'm going

[4720.3s - 4721.9s] to show you how to use CloudCon to make it super simple.

[4721.9s - 4729.2s] All right, I'm going to show you how to learn how to use like what the terminal is, if

[4729.2s - 4732.7s] you guys are, if you guys are just getting started, I'm going to show you what Cloud

[4732.7s - 4736.3s] code is, what the terminal is, how to make a Python stroke and make it really easy.

[4736.3s - 4739.2s] And once you do that, you'll realize, oh, I get it.

[4739.2s - 4744.9s] And within 30 minutes, you'll be able to start pulling data in from let's say Yahoo Finance

[4744.9s - 4748.9s] and plotting it kind of like a chart like this.

[4748.9s - 4753.6s] And then within another 10 minutes, you'll be able to do your first back test, like it'll

[4753.6s - 4755.1s] be that fast.

[4755.1s - 4762.9s] And the first week's goal is for you to find an algorithm that has an edge.

[4762.9s - 4768.9s] So you can do something simple like an opening range breakout or maybe some kind of dip buying

[4768.9s - 4774.2s] or whatever is interesting for you, that's what we're going to do in the first week.

[4774.2s - 4775.6s] So we're going to prove that has edge.

[4775.6s - 4779.6s] Then again, next week, we're going to take that algorithm trigger.

[4779.6s - 4783.9s] So let's say we're doing, I'll just show you what I'm thinking about doing.

[4783.9s - 4787.7s] So let's look at a couple more examples here.

[4788.7s - 4799.7s] Okay, you can see, again, I'm really interested in this process of if we had a mechanical trigger

[4799.7s - 4810.4s] for these different trades, let's say we were looking for, let's say we're looking for a dip

[4810.4s - 4814.5s] buy or something, or maybe we're looking for this flush, right, like the and the NQ in the

[4814.5s - 4816.1s] morning, some kind of flush.

[4816.1s - 4820.0s] So we look for the flush, we look for the first green candle, let's say, in the morning,

[4820.0s - 4826.5s] something like this below VWAP, this is probably what I'm going to be trying, something like

[4826.5s - 4829.8s] a mean reversion type of trade on the morning flush.

[4829.8s - 4833.6s] Now first candle green, let's see.

[4833.6s - 4834.9s] So that'd be my confirmation.

[4834.9s - 4838.7s] I'm probably going to try just mechanically testing this, not with an agent or anything,

[4838.7s - 4845.1s] but I have the data now for, you know, with the order book data.

[4845.1s - 4851.1s] So let's see, forward, okay, first green candle, I'm probably going to test if we take, if we

[4851.1s - 4857.2s] were to take this trade, how would we do this, let's say go along, let's enter here, my stop

[4857.2s - 4861.1s] is below, I'm going to put below the low, and I'll probably have the mechanical agent

[4861.1s - 4866.2s] look for the heaviest cell, like wall of orders.

[4866.2s - 4871.1s] So in this case, I'm assuming it'd probably be like here.

[4871.1s - 4872.7s] So that would probably be the trade I'd be looking for.

[4872.7s - 4877.1s] I probably have the agent also trail the stop, not the agent, sorry, I shouldn't be saying

[4877.1s - 4885.7s] the algorithm, like it would trail the stop, right, based on wherever there's additional

[4885.7s - 4886.7s] liquidity.

[4886.7s - 4891.2s] So I'd probably trail it like that.

[4891.2s - 4894.6s] And that's probably the first type of trades I've been looking for, some kind of mean reversion,

[4894.6s - 4897.8s] and I'm going to just test that.

[4897.8s - 4899.4s] And then I don't know, let's see what else I would do.

[4899.4s - 4903.6s] I'm thinking about also a breakout strategy using this system.

[4903.6s - 4910.6s] So one of the things that I'm considering is can this data give us an indication of a

[4910.6s - 4915.0s] breakout?

[4915.0s - 4918.8s] So here's just an example, it's not the best example.

[4918.8s - 4926.7s] But if we see that there's a lot of resistance like this, now this particular day, we're above

[4926.7s - 4930.1s] Vwap, so that'd probably be my first condition that I'm going to give the agent or not keep

[4930.1s - 4935.4s] saying agent, but I mean the algorithm, right, because in this case, we're dealing with the

[4935.4s - 4939.0s] first step, it's just back testing an algorithm, so I'm just talking about that.

[4939.0s - 4946.0s] Okay, so we have this, I'm going to be looking for, let's see where this breakout, I'd like

[4946.0s - 4947.0s] to put this on.

[4947.0s - 4948.8s] So we have the opening range high right here.

[4948.8s - 4953.6s] So in the event that we have, look, the algorithm we're looking for lower lows and lower highs,

[4953.6s - 4958.7s] we're above Vwap, and we are above the opening range high, okay.

[4958.7s - 4964.1s] Now what I'm looking for is to break through a heavy block of cell orders.

[4964.1s - 4967.1s] If we break through that, that's a really good sign of a breakout, right?

[4967.1s - 4974.1s] So now what I'll do is I would probably, the algorithm would probably be entering right here

[4974.1s - 4975.1s] on this candle.

[4975.1s - 4976.1s] We just broke through.

[4976.1s - 4981.1s] So it has all the conditions I just mentioned above Vwap, lower lows, sorry, higher lows and

[4981.1s - 4986.6s] higher highs, and we have above opening range high, break through a solid block of orders.

[4986.6s - 4991.2s] We enter on that first candle that breaks through where we're going to put our stop probably would

[4991.2s - 4998.6s] have to be here, which is not the greatest R to R, and then might, so it's a 1.94.

[4998.6s - 5004.3s] But in any case, I have the agent look for properly solid block of orders like that, and

[5004.3s - 5010.2s] that would probably be our trade, and I'd probably also have it trail as well.

[5010.2s - 5017.3s] So in this case, we see a really nice opportunity to trail right there, so that would be the

[5017.3s - 5018.3s] trade.

[5018.3s - 5024.2s] And then we hit that block right up there, right, okay.

[5024.2s - 5027.6s] So those are some examples of what I'm thinking about building.

[5027.6s - 5030.2s] I'm going to test all this.

[5030.2s - 5036.1s] I am going to see if I can give you guys the data, by the way, for this, for the order

[5036.1s - 5037.6s] book stuff.

[5037.6s - 5038.8s] It's a little expensive.

[5038.8s - 5041.3s] It's like $1 or $2 per day.

[5041.3s - 5046.6s] Now obviously, you don't need as much data, like even if you have a month's worth of data,

[5046.6s - 5050.4s] you can get some pretty good signal because we're dealing with very small timeframes.

[5050.4s - 5054.2s] But I like to get about a year's worth of data, and then it would be really great if

[5054.2s - 5055.2s] I could hand that to you guys.

[5055.2s - 5057.3s] I got to just check if that's like allowed.

[5057.3s - 5061.9s] But this way, we can all back test on this giant block of data, which would be really

[5061.9s - 5062.9s] cool.

[5062.9s - 5066.9s] But yeah, so can you guys let me know if you have any other questions?

[5066.9s - 5073.5s] And if you guys are interested more in like future day trading or options, or yeah, just

[5073.5s - 5088.5s] let me know a little bit more about the styles of trading that you guys are looking into.

[5088.5s - 5090.0s] Okay, awesome.

[5090.0s - 5094.8s] Troy says that he was using the back testing system in Cloud Godverse, engineered some of

[5094.8s - 5095.8s] the indicators he was using.

[5095.8s - 5096.8s] That's really cool.

[5096.8s - 5097.8s] Yeah.

[5097.8s - 5104.7s] Another thing you can do, guys, is it's very simple to find in a trading view, like the

[5104.7s - 5109.4s] pine scripts, you know, like community where there's a bunch of indicators.

[5109.4s - 5112.8s] Any indicator, if you can, maybe I'll just show you guys real quick.

[5112.8s - 5124.6s] So scripts, trading view, any indicator that you can find as a pine script.

[5124.6s - 5133.1s] So here's an example, like let's say, smart money ratio, grab this one.

[5133.1s - 5140.4s] If you grab the script, if it's available, see, I think it should be available here, open

[5140.4s - 5141.4s] source script.

[5141.4s - 5142.4s] Yeah.

[5142.4s - 5143.4s] So you should be able to grab the script.

[5143.4s - 5144.4s] And here it is, source code.

[5144.4s - 5145.4s] Okay.

[5145.4s - 5146.4s] Copy this.

[5146.4s - 5150.5s] And I grabbed this and I pulled in the cloud code, just copy it right here.

[5150.5s - 5153.3s] You can, you can replicate this in like two seconds.

[5153.3s - 5156.8s] And now you can back test all of this in cloud code and then you can start saying, okay,

[5156.8s - 5159.4s] well, I want to try this one and this one, you can start, you know, there's like infinite

[5159.4s - 5161.1s] number of ideas.

[5161.1s - 5164.6s] That's why I do recommend though that we're, when you're building out these strategies,

[5164.6s - 5170.3s] you find somebody who has a proven system because you could go down a rabbit hole of like grabbing

[5170.3s - 5176.0s] every little indicator and testing everything, which is what I've done for so many thousands

[5176.0s - 5177.0s] of hours.

[5177.0s - 5183.2s] Part of this process is like me, like if you join the agent accelerator, one of my goals

[5183.2s - 5187.4s] is just to help you not waste as much time as I've wasted, I love this stuff.

[5187.4s - 5192.4s] So it's not like a waste, but I spend a lot of time like chasing the wrong ideas.

[5192.4s - 5193.4s] I could say that.

[5193.4s - 5198.1s] So hopefully I'm going to be able to point you in a direction where there's the edge.

[5198.1s - 5204.8s] But yeah, I would say grab any pine script, you know, assuming you, you know, that's the

[5204.8s - 5205.8s] right direction.

[5205.8s - 5209.8s] But the point is you can grab it and easily turn it into a cloud code script.

[5209.8s - 5214.8s] But again, jumping back to the main thesis here is like, we want to find somebody who's

[5214.8s - 5221.6s] already proven the strategy and then we convert that our job is to not find strategies.

[5221.6s - 5225.1s] Our job is to convert strategies.

[5225.1s - 5228.3s] So that's the way that I like to see it.

[5228.3s - 5229.3s] But okay.

[5229.3s - 5232.7s] So yeah, let me know guys, any other questions, if not, I'll just wrap up in the next minute

[5232.7s - 5233.7s] or two.

[5233.7s - 5236.1s] I'll show a couple more examples here.

[5236.1s - 5237.1s] Let's see.

[5237.1s - 5246.1s] I don't know if we did this one.

[5246.1s - 5247.3s] This one here, same idea.

[5247.3s - 5253.5s] We have the opening range high here, way above VW up opening range highs is clearly a positive

[5253.5s - 5254.5s] day.

[5254.5s - 5261.9s] I think there's a couple of opportunities to enter here.

[5261.9s - 5268.4s] These are like, like one of the things that you'll notice is we have rising, like these

[5268.4s - 5274.0s] rising orders, right, that's showing like the buyers are willing to pay more and more

[5274.0s - 5275.0s] and more.

[5275.0s - 5277.6s] That's a really good sign.

[5277.6s - 5289.0s] So here, let's see, two, I think what would make sense is probably entering right above

[5289.0s - 5296.8s] this liquidity and maybe putting the stop right here, target here or let's see.

[5297.8s - 5298.8s] We could go here.

[5298.8s - 5305.5s] Again, we have the indication that this is a, oops, let me do that, we have the indication

[5305.5s - 5309.6s] that this is a long, this stays long.

[5309.6s - 5315.5s] We have a or above opening range high or above VWOP, you know, I have other other things I

[5315.5s - 5321.7s] didn't really talk about here, like the cumulative volume delta, but I'll go ahead and play this

[5321.7s - 5322.7s] forward.

[5322.7s - 5323.7s] See, we get filled.

[5323.7s - 5324.7s] I don't know if we will.

[5324.7s - 5325.7s] Oh, okay.

[5325.7s - 5326.7s] This is pretty cool.

[5326.7s - 5327.7s] Check this out.

[5327.7s - 5332.6s] So you can see, I'm just going to turn off the liquidity pool.

[5332.6s - 5338.4s] We got filled, right, we put our entry right above this and we put our stop purposely below

[5338.4s - 5339.4s] this, right?

[5339.4s - 5343.6s] And you can see it dipped right in here and it's like, I almost feel like I would ever

[5343.6s - 5348.4s] trade without knowing that there's liquidity block there because it's such a useful thing

[5348.4s - 5350.0s] to know that you're supported.

[5350.0s - 5354.4s] At least you have an indication that you're, that you most likely won't get stopped out

[5354.4s - 5355.4s] right away.

[5355.4s - 5359.2s] So nothing is guaranteed, but I mean, like to trade now without this, I feel like I'm trading

[5359.2s - 5360.2s] blind.

[5360.2s - 5361.2s] Okay.

[5361.2s - 5368.4s] In any case, so let's see how this goes.

[5368.4s - 5371.9s] Now this, like, we have a bunch of orders coming in here, so that would make me a little

[5371.9s - 5373.1s] bit more nervous.

[5373.1s - 5375.6s] I'd probably want to raise my stop.

[5375.6s - 5378.1s] It looks like I actually might get stopped out, let's see.

[5378.1s - 5379.1s] Okay.

[5379.1s - 5380.1s] That's good.

[5380.1s - 5383.1s] Okay.

[5383.1s - 5386.5s] Oh, we already almost hit the, uh, take profit.

[5386.5s - 5387.5s] Oops.

[5387.5s - 5388.5s] And move that.

[5388.5s - 5389.5s] Okay.

[5389.5s - 5394.0s] So at this point, I would want to raise, you see these little order blocks here, I probably

[5394.0s - 5396.6s] want to raise like right underneath them.

[5396.6s - 5401.5s] And then my target, probably not this bad target there.

[5401.5s - 5402.5s] See what happens.

[5402.5s - 5403.5s] Here we go.

[5403.5s - 5404.5s] Okay.

[5404.5s - 5405.5s] Cool.

[5405.5s - 5406.5s] And you can see this kind of like wall right here.

[5406.5s - 5410.8s] Again, if we weren't trading with this, I mean, I don't know, it just, it seems crazy to me

[5410.8s - 5411.8s] now.

[5411.8s - 5413.7s] Like God, I wouldn't use this.

[5413.7s - 5419.6s] So what I'm really interested in doing is combining my traditional back testing strategies.

[5419.6s - 5421.0s] Okay.

[5421.0s - 5426.4s] So like the strategies where I, um, for example, if I didn't have this, what would I be doing?

[5426.4s - 5431.4s] I'd be looking for, okay, opening range high and I'm looking for maybe a regression back

[5431.4s - 5435.3s] to, or some, some were close back to VWAP trying to look for an entry here.

[5435.3s - 5437.6s] I'd probably be looking for a breakout trade.

[5437.6s - 5438.6s] Right.

[5438.6s - 5443.3s] So we have these, you know, lower, um, higher highs and higher lows.

[5443.3s - 5446.2s] So I'd probably be looking to enter somewhere here, right?

[5446.2s - 5450.0s] But with the liquidity on, which makes the biggest difference in the world.

[5450.0s - 5453.3s] So now what I'd want to do is maybe I would, what I think what I'm going to do this month

[5453.3s - 5459.0s] is combine the strategies of, let me take an algorithm that, that's used as traditional

[5459.0s - 5464.0s] method of like finding a breakout, like we talked about, but then stacking the liquidity at that

[5464.0s - 5466.0s] point in time, like as, as the additional filter.

[5466.0s - 5469.6s] So, okay, let's say we say, here's my breakout bar.

[5469.6s - 5470.6s] Okay.

[5470.6s - 5477.2s] Now, now let's have an algorithm say, I'm going to enter this trade here based on, again,

[5477.2s - 5484.1s] the fact that it's a breakout bar, it has certain conditions, but how am I going to actually

[5484.1s - 5485.1s] set the trade up?

[5485.1s - 5489.8s] So then it will use the liquidity to determine the actual trade setup.

[5489.8s - 5491.7s] So that could all happen mechanically.

[5491.7s - 5495.2s] So those are like some ideas I'm playing with, like combining traditional algorithm back

[5495.2s - 5502.7s] testing and then using the liquidity layer as a method to, to basically determine like

[5502.7s - 5507.0s] the stop loss and the take profit targets.

[5507.0s - 5508.3s] So that's what I'm really interested in.

[5508.3s - 5514.1s] And I think, and I think one of the biggest things is like, if we have a really good trade

[5514.1s - 5519.7s] management, it almost in some sense, like supersedes the strategy, like even with a

[5519.7s - 5525.0s] strategy that's 50%, if you have a really good management where 50% of the time you lose

[5525.0s - 5530.4s] one R, but the other 50% of the time you, you have a two R trade or three R trade, that's

[5530.4s - 5531.4s] great.

[5531.4s - 5533.1s] You're gonna, that has a positive expectancy.

[5533.1s - 5537.7s] So it's like, there's so much edge in being able to set up the trade, just the stop loss

[5537.7s - 5544.1s] and take profit properly, where even if the, if the actual algorithm itself is a coin flip,

[5544.1s - 5547.7s] just the fact that you're able to have your, your edge in the way that you said the trade.

[5547.7s - 5552.6s] So anyways, hopefully you guys got a lot out of this, I'm going to wrap up now.

[5552.6s - 5556.3s] I really appreciate your guys asking questions and things like that, obviously, I'm really

[5556.3s - 5557.3s] excited about this.

[5557.3s - 5558.3s] I hope you guys are too.

[5558.3s - 5560.4s] I'm really excited to see you guys in the agent accelerator.

[5560.4s - 5566.8s] Go to agent accelerator.ai, sorry, alpha agents.ai, let me put it back in the chat or I'll put

[5566.8s - 5573.6s] it on the screen, alpha agents.ai forward slash go, check it out.

[5573.6s - 5579.1s] I will see you in there and then next week, we'll start, we'll go through the process, you

[5579.1s - 5583.3s] guys will get an email, there's also a discord group, so you get access to discord, where

[5583.3s - 5587.7s] we'll be chatting in there, I drop, you know, all the trainings in there.

[5587.7s - 5591.6s] And then we have a weekly call and then we do office hours as well.

[5591.6s - 5594.3s] So we're, you know, I'm just available and you can ask any questions.

[5594.3s - 5595.3s] Cool.

[5595.3s - 5597.6s] All right, guys, I really appreciate your time.

[5597.6s - 5603.6s] If you have any questions, go ahead and you can email me as well, Mike at alpha agents.ai.

[5603.6s - 5606.7s] I also have WhatsApp.

[5606.7s - 5611.5s] So you guys, next time I'll get like the QR code or something, but maybe you guys are in

[5611.5s - 5612.5s] some of the WhatsApp.

[5612.5s - 5616.3s] When you joined, there was an opportunity to message me on WhatsApp, but you can always,

[5616.3s - 5618.5s] if you guys are interested, just email me.

[5618.5s - 5620.9s] And then if you want to just transition to WhatsApp, you have questions, we can go from

[5620.9s - 5621.9s] there as well.

[5621.9s - 5622.9s] So cool.

[5622.9s - 5623.9s] Appreciate your guys time.

[5623.9s - 5624.9s] Have a good rest of your day.

[5624.9s - 5625.9s] Talk to you soon.

[5625.9s - 5625.9s] Hope to see you inside the agent accelerator.


---

## Clean Transcript

Again, the liquidity agent, I'll explain what that means and kind of the research that I've been doing recently, specifically for futures day trading. And then after that, I'll talk about the agent accelerator and how we can, if you want to dive into learning more about these agents and how to build them. Okay. So let me show my screen here. Okay. So to give you a little bit of a background, I don't know how much you guys know about me or how much you've gotten into the videos, but my name is Mike and I'll dive into my background a little bit more later. But basically I have a, I used to be an engineer and I've been kind of like interested in algorithmic trading for many, many years now. And as soon as LLMs kind of came onto the scene, I got super interested in how can we use AI agents to trade for us, right? How can we, I knew that algorithmic trading was a very big thing, but how could we take it to the next level with agents? So every, pretty much feels like every day I'm studying a new strategy or figuring out how we can automate these things. But this is the one that I was focusing on recently. So I don't know if you guys are familiar with like ICT and SMC concepts, smart money concepts. Do you guys know what that means? Are you guys familiar with that type of trading strategies looking at things like liquidity sweeps and fair value gaps and things like that? Looks like, okay, great. So now me coming from like an engineering background, I always like to think about things from first principles. So when I was learning about trading from different people, different YouTubers, you know, they always seem to give me ideas that weren't like backed by much principles. I didn't really fully understand like maybe there was some, some statistical data that showed like why this, you know, it was correlated, but there wasn't much cause and effect. And I was always very frustrated with that. So I'm always looking for new traders. I'm always studying the top traders. I really highly recommend watching interviews on like trade line and things like that. People who are verified best in the world traders. And then what I'll do is I'll try to see if I can take their strategies, back test them, you know, prove that they actually work and then ideally turn them into an agent. So that's what I've been doing for a little while now. But the one that I've actually most recently looked into was this guy, I think his name is Fabio for getting that wrong, but he is one of the best in the world at scalping. I think he's been in several of like the world champion investing competitions or trading competitions. And he's I'm like second or third, like several years in a row. So I was like, okay, this guy knows he's doing what is he doing? And I started watching his videos, highly recommend checking out his channel. But he was showing how he's breaking down the concepts of how liquidity actually works and how the actual market and the auction works. So he's going through this, I'm like, and it's starting to make sense to me. And I'm getting it. And I'm like, okay, there's actually principles here that's first talking about. I can, I can, you know, really dig into this. And he starts showing me the software that he has that helps visualize the actual liquidity in the market. And then he goes through several trades and explains the concepts. So that's when I realized, man, this guy like knows what he's talking about. I want to, I want to learn how this works, right? So what I did is over the past couple of days, I've been digging into all of this and I try to turn this into my own agent. So the first thing I did, and I'll explain the process in a second, but I'll just show you the end result to get started. So the first thing I did is I studied a lot of the software that he has. And then I use the processes that I developed and the agents that I developed helped me create kind of a replica. So I'll go through an example here. Let me turn some of this off. Okay. So what this is, is this is just a single day session, five minute candles. And what we're looking at here are this is a toggle for VWAP. And then I have a bunch of toggles for standard smart money concept kind of indicators. Okay. So we can see sweeps, which is none here, fair value gaps, which is there's a few right here, order blocks, structure, break of structure, you can see in here premium discount, kill zones, this is really useful, like the opening range high, the opening range low, any swings and liquidity. Actually get into that a second. Here's the liquidity pools, okay. These are, these are determined, these are indicators, right, that determine just from like Python code based on price data, right, nothing, nothing special about this. It's just looking at, you know, highs and lows and things like that, looking for sport resistance. It's like the standard way of finding liquidity, right? Okay. So nothing too, too fancy here. But what I did is I figured out how to grab the order book data and actually overlay the real liquidity. Okay. So now here we're looking at order book data, very similar to what he has here, just I'm using actual candles and now we can see the real liquidity. So you can kind of change the contrast here. We want to look at the strongest orders. Now this blew my mind when I started studying this because, and I made this like a replay mode. So we'll go through that in a second where you can actually, you know, play this. What blew my, what blew my mind is because we can actually overlay and see the real liquidity, the concepts of smart money, concepts, things that started to make way more sense to me. Because I realized that all of these concepts that we learned, they're really just proxies. They're just approximations for, we're trying to kind of guess at reality. But now that we can actually see the liquidity, we don't have to guess at reality anymore. So let me show you an example. Here we have the liquidity pools, as I mentioned earlier, again, just purely algorithmic from price data. Now let me overlay the real liquidity. Okay. Here's just an example. We can see here, this indicator is lagging, but the liquidity, the real liquidity is leading. We can actually see before, before like we would have ever caught it with any indicators. So we can do some examples here in a second, but you can almost see like how the price is a magnet for this liquidity. Okay. So let me just play this day forward, let me slow it down a little bit. Okay. So you can see we have this white, I'll break this down in more detail, the white blocks here are buy orders. And the red blocks up here are sell orders. Okay. We can see that this is essentially, you know, if you guys learn about like liquidity sweeps, like I never really understood what that meant, but now I can actually see what a real liquidity sweep is, because we can see there's liquidity, we can see that the price kind of dipped into it, then it's quickly got eaten up and we'll do several examples here. But if you see this, right, and now we have confirmation, this might be a good entry. So if you're into the straight, how would we trade this, let me just go back one candle. So we might go long here, I would put a stop underneath the liquidity, okay, I'll put my entry, let's say we're current prices, and I would probably target this block of sell orders right here. I put my target right underneath the sell orders, right. And we can see there's new liquidity here. So I could even potentially probably raise my stop there to in a second, it's kind of showing you like where you can put your targets, where you can raise your stops. Now we're seeing all these different buy orders coming in, you can see all these, that's a good sign. That means there's a lot of pressure here. So the price is always going to follow the path of least resistance as I've been learning from this person. So once we see a lot more pressure, the price is likely to go in the opposite direction. Okay, so we're targeting now, this is our main target, but we'll probably hit this block of orders first. So let me know if this is making sense to you guys. Now we're seeing more pressure here, and we'll do several examples. Now at this point, maybe I'd, maybe I'd raise my stop to red under here, this line. But now I'm like, at least trying to get to break even, if I see a lot of pressure on the sell side, I might change, okay, you can see a lot of sell orders coming in. So that's making me a little bit more nervous. I don't know if we're going to hit this higher target. So now I'm going to probably raise to break even. Let's see if we break through this red, which we just did, that's a really good sign, because now they're showing a lot of buying pressure. And now we have new buy orders coming in, which is kind of like acting as a port. So I'll probably raise my stop right underneath these. Let's see what's going to happen here. If we hit that target, again, maybe I take a partial at this point, like maybe up here, well, let's see if we hit our target. I'm getting closer. Maybe I'll raise my stop right underneath this block of, you can see, hopefully you guys can see what I'm doing. It's like this block of orders is kind of where I'm using as a proxy for where I can target. And you can see how close, let's see, did I get stopped? I don't think I got stopped, you got like right, very, very close to yourself. But that's why we use the liquidity blocks as our kind of guide for where to put these. I'm so close to hitting that target, but you can see we're trying to, let me just pause this one. We can go to the next one. Okay, so I finally got stopped here. You can see how close we got to the target. Maybe I take a partial, but hopefully you guys saw that the idea here is that we can kind of see how the price, the levels that would make the most sense that we can target, right? So let me know if this is making sense, you guys, if you guys want to put anything in child, if you have any questions, feel free, I'm going to do a couple examples and we'll go through it. And then I'll show you guys how we can turn this into an actual agent. Okay, here's some more, I'm just now we're just going to use hindsight, hindsight, or you can see liquidity sweep at the bottom here. We have this liquidity, you know, go ahead and turn this, the pools off. All right, so these might be good entry points right here, right here. So let's say I'll go back in time a little bit, let's say we're here and we were thinking about an entry and after we get some, some validation, we go back one more. Okay, I'm just going to for the sake of the demonstration and I'll put my stop underneath this block of liquidity, my target would probably be somewhere here or here, right? You can see all these orders came in and hit that target right there. So it's really helping us see where targets are. So let me know if that's making sense. Okay, awesome. But yeah, this is what I'm so excited about because you can see the idea like we can go and we can learn and I'm going to show you how I do this process where we have a professional trader shows how, how his system works and how we convert it into a system that we can start trading and we can start back testing and I'll go through that in a second. So let me do some more examples, but this one was a really good example. Okay, so let's go forward in time a little bit. We see there's liquidity right here, right? So again, we see this very early on that there's a big block of liquidity right there. So if I, if I wanted to, I could maybe go along right here or I'd probably put my stop running here and put maybe my entry in between these two orders or these, the liquidity blocks here and then my target might be like at this, you see this red line right around there. Okay. Okay. You can see this is like a perfect example of what a real liquidity sweep is. We have all this liquidity right here. You can see the price came down and touched it and I'll actually play this candle out. So you can see what it looks like when we slow it down, you can see it touches that price and bounces right back up, got eaten up by all those by orders. So it's like the perfect entry point and we can put our stop so tight because we know exactly the line where it's likely to get to touch and bounce right off of, right? So hopefully this is making sense and then we could follow that trade again. We could probably target here or, yeah, so let's see, I'll speed it up a little bit. Okay. And it went right to that, you know, that red line that we had. So we would have hit our target there. And that's almost a five hour trade. So what's the indicator you're using is this book map? This is a just a indicator that I made my own system. So it took like inspiration from this software and book map is similar, but it's not quite the same. So I kind of took inspiration from what I was learning and I'm going to show you the idea of like we can take inspiration from anywhere and turn it into our own system. And this is just step number one. Number one is let me build it out and just test it like with discretion. Step number two is where we take a mechanical agent and we start testing it with a, you know, a script and we try to turn it into an automated algorithmic process. Step number three is we turn it into a fully agent process. So there's like layers here. This is just the first step. We see if, hey, as a human, do I see if there's like, can I recognize any edge here? So I'll, I'll speed through this a little bit. We can see new targets popping up here and here. Let me see if there's any other interesting times I want to show you guys. Okay. So we can see some very clear liquidity right here and we also see a very clear target. So I could maybe go for an order I enter here. I'm going to put my stop below the liquidity. I'm going to put my entry in between these and my target would be right below this one, right? So we can see a nice clear up trend. If I can, I'll turn on the opening range high and this is the V well, by the way. So we're clearly above opening range high. Maybe this is looking like a positive so that we have a positive bias, a bullish bias. So now I kind of have a really nice tight entry. So let's see what happens here. So we can see, we, we break through this first wall of liquidity. Now this is our target, um, this is like our projection, basically our support zones. We don't want it to go through that at all. We see the nice, essentially like a sweep here does bounce right off that liquidity. Our, our stop is nicely below that line, right? So we're protecting ourselves. This is like, this is how, like now that I'm doing this, understanding this type of trading, I just move this, I didn't move this, um, I almost feel like it's, it's crazy to not use this. Like, oh, if I don't, if I can't see this now, I feel so much like I'm just guessing or like, I don't know that there's support there, but with this, I know I clearly have this gigantic block of support. So I'm so much more confident in that. And then it's same thing. If I don't have this liquidity, I'm like, where am I guessing for my target? What would I just be the, the high here? Like you see the, the approximate liquidity pool here, but when we can turn on liquidity, we see, there's actually target way up here. So let's play this out a little bit. Another thing I want you guys to notice is, let me turn off some of these, is that we have like this nice, these nice, um, like a rising, rising white bars, right? The more white bars we have here rising, that means like the, the support is rising, right? These order blocks keep coming in. You can see that we have a resistance here. So you might want to take a partial here, you can see it's like bouncing out, like really, it's just like a magnet where it's like getting to touch this, it's going to bounce all this. If we break through this, then there's a good chance we can get here. So this might be a good place to take a partial. Now you can see there's also this right here. So I should be trailing myself. So we have one here, I could probably trail all the way here. I'll, I'll go a little bit, uh, lower, let's see. Now you see a bunch of orders just came in right here. This is good. We also have, you know, sell orders coming in. So I'm going to trail a little bit, even more underneath this one. If I want to get a little bit more aggressive, maybe I come underneath the, these, okay. Now I have this solid block right here. So that's giving me more confidence. I'm going to trail even higher right underneath that solid block. And there we go. We hit our target right at the, this liquidity. Now honestly, you could probably even take a short here. You could probably short back to VWAP. So I guess I'll just go ahead and try that. So I'm going to short. Now I'm going to short. I'm going to enter in here. My stop is going to be right above it, right? And then my target is going to be, let's just say, I mean, it's probably best to do this block. It's still a three R trade. But if it breaks through that, maybe it's a V block, but let's just do that. So let's see if this works. Okay. So I entered the trade and you can see it bounced right off of that liquidity block. Again, if we didn't have this, how would we, what would we just be guessing, you know, okay. So let's see if it holds, okay, I'm going to put my, take probably a little bit before this block. I'm not as confident in this trade because it's like a mean reversion on a trend update. So we'll see this works close. I would probably just go to break even now and just to be safe that might get stopped out. Yeah, I got to stop. Okay. Well, at least I broke even. And if I stayed in it, I would have, I would have hit the target. Yeah. I wouldn't have got to stop that. You can see right here it bounced right off that liquidity. I think my stop was like a little bit above it, right, because we always want to go a little bit above the block. We don't want to be right at the block. And then it did end up hit if I stayed in there, would it hit the target right where we had it? It will probably go and touch this one. So let's see. It goes boom, touches that perfect. Yep. That's a day. Okay. Cool. So what do you guys think about this? Is this making sense? I know that like we're not talking about agents yet, but I built this with an agent and I'm going to show you that. But hopefully this is cool. Are you guys understanding like the power of seeing liquidity and it's just kind of blowing my mind why people don't talk about this or at least I don't hear people talking about this. I hear people talking about price action all the time and I hear people talking about, you know, um, setting up the structure and looking at the order blocks and looking at the fair value. Yes. All of that guys is just approximating what you just saw because a lot of these concepts are true. Like, okay, here's a query pool, but it's just guessing what the reality is, right? So cool. So now what I want to do, um, I guess I had one more. I'll just skip. I'll skim through it real quick. We won't play the whole day out, but just some, uh, some interesting points here. You can see again, a really nice bounce off this, this really solid liquidity line here. So this trade, maybe you'd see it bounce, it's coming down. You get the confirmation of a green candle right here, you'd enter here, you put yourself right below this liquidity, right? And then maybe you'd target either VWAP or one of these lines, maybe this, um, let me turn off liquidity pool. This, yeah, I'd probably target VWAP in this case since we're, uh, this is like a mean reversion trade, since this is the opening range low, we're kind of going to be, by the time we hit this, we're essentially assuming a trend down day, or at least I would be, um, cool. And then another interesting trade is right up here. You can see we have this liquidity pocket. We bounce right off that and then look at, look at this. We have this giant liquidity, uh, for right here and it just sweeps it like, you know, I'll just play this part. Like if we're here, let me go to the next candle. If you were to take this short, what, how would you trade this? Right? We go, we put our stop above this and we put our target right below right here, right? And this is just insane. Like, look at this candle, it bounces right off that and then, uh, yeah, cool. So if you want, if you have any questions, just type them in, uh, in the chat. Yeah, it's a five minute chart. It's a five minute. And, uh, you know, you could probably, you could do this with any timeframe really, like, um, maybe not any timeframe. I should, I should, like maybe every a 15 minute would work here, a 30 minute would probably work here. A one minute would work here. Right. Um, I wonder if you could do like daily, I, I don't know, I'm just curious about it. I'm going to play with this a lot. There's other concepts that I was going to talk about, which is the, the cumulative volume delta. So. This guy, he talks a lot about volume and or, and the order book data and combining them specifically with cumulative, cumulative volumes, delta and the following profile. So I'm going to do more agents on that in a bit, but one of the things I was looking at here was looking at the swings. Uh, I don't want to get too complicated, but basically what I'm looking at is when we're looking at the cumulative volume delta, we want to look for divergence. So basically is, are we having like positive volume while the price is going down or we having negative volume with prices going up? So once we see those divergences, it's just more of an indicator of direction. So I won't get into that now, but there's other pieces that you can layer in here that give you more, you know, give you more understanding. Um, in any case, hopefully you guys got a lot of this demonstration. Let me show you a little bit more now about, let me just change my screen here. Um, I want to show you how I built this in the first place. Uh, I'll just quickly go through some of the main ideas. There's a couple of other things I wanted to demo, um, but the way that I've built this, and this is the process that you can use essentially for, um, any kind of trading agent. There's a very structured way I like to do this. Um, you know, I've been, I've tested a lot of these. I'm trying to develop the best practices for like, how do we go about this? This is just stage one guys. I showed you this is like a human trading, right? How do we take this into an agent? Um, well, the first step is, as I talked about, we find inspiration. Okay. So in this case, we have inspiration from professional trader and his trading strategy. I don't want to be the guy that has to go and do the research about what actually works as a trading strategy. I want to be the guy doing the research about turning a trading strategy that works into, um, like an agent, right? It's like being a scientist versus being an engineer. An engineer is applied science. Like I just want to apply this trading strategy already works. Okay. So I go and I find this inspiration. Now what I do is I go and I show the transcript and I just copy the transcript. Okay. And I like to have the actual time stamps in here and then I will save the transcript. Okay. Let me save the transcript. And then what I'll do is I have an agent and it's called study strategies. Okay. So when I put study strategies, I'll just run it real quick. Let's see. It kind of takes a few minutes. I'm not actually going to, um, we won't, we won't wait for it to run, but essentially what it does is it will go and it will take screenshots of the video, like hundreds of screenshots. Okay. So then it's going to now start to understand the concepts and it takes time stamps of each of these screenshots. And then what it will do is it will take, it will take the screenshots and the transcripts and create like the most, it will capture the most important images and save them and then it will create a document for this different strategies and explains the entire way the strategy works. So here's a micro structure that it talks about. Now we have the reading the heat map and you can see it's basically entire playbook that I was able to get in, in one command, right? We're able to take an entire trading strategy and all of the, you know, there's several mark down files here. Okay. So now I'm just going to stop this. So you get the idea. So now we have the entire trading strategy. Then I use that in this case to build a tool, help me build a tool. Now once I have the tool, I'm going to go ahead and build an agent to start actually trading it. So I'll show you what this looks like. Now I have, and this is going to make more sense later, I'm going to dive into some more details in a bit, but what we want to do as we're building this out, we want to create our agents, we want to refine them and, you know, iterate on them until they get into the state where you can just run them as a skill like this. And I'll explain this in more detail, I'll show more examples about this later. But I package this up now into the liquidity trader. And this is still early stages over the next several weeks, I'm going to be, you know, optimizing this trader. But essentially I run liquidity trader and now this skill or this agent now is going to fully understand how this trading strategy works. And then it's going to be able to basically, let me pull up a good example. It's going to be able to advise us on these trades. So let me go back find a potential good trade here. So what this is doing is this agent can see this screen and this is a pattern that I've been working on. It's called bidirectional where basically the agent is a bidirectional surface where the agent can control the screen, it can see this screen and I can interact with the screen. So this is the way I've been favoring working with agents where it's called like, what surface do you want the agent to be able to operate on? I'm preferring now having the agent operate on the same surface that I am. So now the agent can see this screen. If it wanted to, it could turn things off. It could zoom in on its own and I can do the same. So now it makes it a lot easier to interact with the agent. In the past, I've done agents where they just take a screenshot, they take a screenshot. And they kind of make their own version of the chart, take a screenshot. And that works great. In many cases, that's fine, but I'm starting to favor this just because it's so much easier to interact with the agent. So here's what the agent says. Right now, it's just giving us its assessment and what it would do essentially, right? So now whenever we're considering, hey, should we, should we take a straight or not, we can use this agent, essentially, this agent is a supervisor at this point. And I'm going to explain the difference between an algorithm, a supervisor agent, and a fully agent agent. Okay. There are like three levels. Right now, this agent is kind of like a, what I'd call like a dumb supervisor. It's like stage one supervisor. We want to, supervisors work great. I'm going to talk about them a bit. You want to make them smart supervisors in the way that we do that. And again, I know these are probably, you might be getting confused. Feel free to put questions. I'm going to explain this more detail later. But a supervisor is what it's doing now, it's supervising my trait, it's taking a screenshot and it's studying based on its data about everything it knows about how to trade the style. It's giving me a result, it's giving me a recommendation, right? That's like stage one supervisor, we can make them smarter where we can have a supervisor only get triggered when a mechanical or a, a Python script, an algorithm, essentially, determines hey, this is a potential good entry point. Now we're going to trigger a supervisor rather than just me randomly picking a spot in the chart and saying, Hey, what do you think about this? Maybe we'd have a mechanical agent that's just constantly looking for like liquidity, a big liquidity sweep or something. It's specifically looking for a liquidity sweep, let's say, and we can do that with a simple Python script. So whenever there's liquidity sweep, only in that moment does the supervisor get triggered. So now we've filtered down and now we're having a supervisor only like specialized in a specific moment, okay? So that's kind of like the more intelligent supervisor. And I'll talk about this more in detail, but that's, that's kind of the, the process where we go from YouTube video or whatever course from doesn't matter to now we have a, an agent that we can work with. And this is again, like early stage, not automated agent, but it's our kind of first step. So cool. Let me just pause here. I know there was a lot of information. I'm going to go through kind of like a more structured presentation now where I'm going to talk about these different things. But any questions you guys have so far on what you're, what we're talking about, someone said, what, yeah, what is your bottom, bottom indicator, the cumulative volume delta? Yeah. We'll talk about that probably another time. But what I've been, I've been really liking the cumulative volume delta specifically, we're looking for divergence between the price. Like if we see the cumulative volume decreasing, decreasing, decreasing, and the price is, is going up, like it's essentially leading indicator. You know, at some point, the price is going to have to follow that volume. Okay. Can this work for a Ninja trader like connected to Ninja trader or something? So as long as there's an API, you can connect it to anything, right? As long as like, Hey, I'll show you, I'm going to show you more examples later. But I mean, I'll just show, I'll give you guys a sneak peek on where we're going. For example, if I do, I'm kind of jumping ahead, but basically, you know, I have a skill right here, like place trader orders, right? So I can place an order in two seconds and it's connected to the API, right? So yeah, you can, you can absolutely connect it and just have a place or what you can do. If you don't want to connect it to an API and I'm going to talk about this later, to kind of have that layer of separation is you could just have it alert you. You can have it watching for you can watch the screen. You can have a mechanical agent that's watching triggers a supervisor, supervisor takes a screenshot, supervisor analyzes, determines basically the grades, the trade and says, okay, this is in fact a good trade. Here's where I would recommend entering it and then it sends you an alert, right? It doesn't actually enter a trade or anything. You get the alert. You see, okay, cool. This looks good. Let me go and enter the trade. Right. So that's how you can do it. Okay. Since I reviewed the process, I'm going to teach the vice president, okay, what's the feed for liquidity? Right now I'm grabbing data from data bento. If you have a prop firm, they might give you the feed for free. I think it's called a rhythmic, but yeah, you can, if you have, again, if you have a prop firm, they will likely provide the data for you, but it's like, I think it's a, for real time data, it's like $40 a month or something, so it's not really that expensive. Okay. Cool. So let's dive in. I'm going to talk now, just kind of break this down a little bit slower. Oh, sorry. Somebody else asked. So this is like the, like a review of the process and you're going to teach somebody how to create. Yeah. Yeah. I'm going to dive in now to like kind of the more step by step process of this. Okay. So let me show my screen. Cool. So I'm going to teach you guys how to build a team of AI trading agents in cloud code without having to know how to code. Okay. Okay. Yeah. Another question. Does this work for codecs to? Yeah. AI, you know, AI coding tool will work. You can use cursor. You can use all that. I just like cloud code because it's so far the best, like highest intelligence. Um, I can't, you know, so far, I can't, nothing beats, nothing beats cloud code. So we'll see, especially with the new fable five, but all right, so let me dive into this guys, how to build team of AI trading agents. As I mentioned before, this is like a brand new way of trading. Okay. This is a, this is not algorithmic trading, right? This is agent trading. So it's, it's something that really hasn't existed for a while, or ever. I think I would say probably like 18 months ago, we had agents that were probably good enough to start, you know, taking screenshots and things, and things like that. But now they're really getting to the point where they're really effective. Okay. So here's my promise to you, you can build a team of AI trading agents in cloud code that trade for you without you knowing how to trade or sorry, without you knowing how to code. It's true. Um, I don't seem, I don't consider myself, you know, very good trader. I let my AI trading agents trade for me. That's why I let them trade for me. Okay. So it's like hiring the best professional traders. There are the, the top elite traders, they work 24 seven, they never get emotional. They're always watching the data, except you don't have to pay them, right? You don't have to manage them. They do the work for you. And you can clone as many of them as you want. So as I just showed this example, like we took a proven trader strategy and we were able to turn that into this agent. And that's just the beginning process. But we can do this with any trading strategy, any strategy that you like, um, I started off with Stan Weinstein stage analysis and turning that into a very simple agent. And that was great. Um, I don't know if you guys know about who Martin Luke is then 2025. He was a US investing champion with 969% return. And he's super generous with his strategy and talks about it all the time. And there's a four hour interview of him on trade line going through example, for example, we can do the same exact process I just showed you, take a transcript, screenshot, everything, turn it into an agent, have it back, test it, you know, forward test it. And now we have another professional trader, like agent in our roster. That's the whole idea. So before there was just algorithms, right, where we had if then statements, right, we had machine learning, but now we have intelligence. We have, uh, L L M's. Okay. So I've been doing this for a while. I actually did my thesis when I was in college on modeling financial markets using mass spring systems, um, and mechanical vibrations. So I've been doing this, I've been on for 12 years ago. I was like super interested in this stuff. Um, I was a robotics engineer or used to work for Boeing. Now I have my, now I have my own business. Um, but, but yeah, I've been so obsessed with trying to find, uh, you know, trading strategies that work, algorithmic, algorithmic strategies that work for, for several years, when crypto came out, I was like mining a hundred million crypto transactions and trying to find the best traders in crypto. Like I've done everything you could think of, um, but before there was AI, it used to take months by hand to code things up. Now it's, it's so much, so much faster. The thing is algorithms, right, they work and you can find edge with them. And with the AI trading floor, it's built to teach you how to, how to find an edge in algorithms. The best way to do it is you have to find an algorithm that works sometimes. No algorithm is going to work all the time. And that's fine. Then you find another algorithm that works ideally in an opposite in an opposite market or an opposite scenario. And then you start kind of stacking them and then you start creating an uncorrelated stack of algorithmic strategies and that works. It just takes, you know, it's, it requires a little bit more patience that it works over a long time. And this is the game that like hedge funds play and it's slow, it's expensive and but it definitely works. Okay. It's just been around for a very long time. So it's really hard to very competitive. But recently, you know, a couple of years ago, LLMs arrived, right, chat GPT arrived. And maybe you guys did this, this is where I started, I would take screenshots of like my trading future and put it in a chat GPT and be like, Hey, is this, is this a good trade? You know, it's like the, the very first type of supervisor, if you can think about it like that. And you know, that didn't really work. I don't know if you guys tried that. It doesn't really work. It, it maybe gives you a little bit of insight, but you can't really rely on that system. So I thought, okay, is there a way for me to like actually back test, you know, like how do I, the same way we can back test algorithms, I want to be able to back test improve my, my process that I'm using with chat GPT or whatever at the time was working. So I would do the same thing. I would take like a, a transcript from a interview, just like you just saw, and I would turn it into like a system prompt and I'll make a very simple, simple code. And I would test it. But at the time, this was like two years ago, it was really expensive to run an even a simple like screenshot. It would cost like $25 just to run, you know, like, I don't know, a hundred back tests, which isn't a lot. Like when you want to really validate something, you can't just run a hundred like little samples and then think you're good. So if I wanted to really run like a thousand back tests, I mean, it was going to be like hundreds of dollars. It just didn't make sense. Like, and then if it didn't work, right, oftentimes something doesn't work, you got to test it again and test it again. So you're going to really do like 10,000 back tests, tweak, test, tweak, test, right? To really find stuff. So it's just not, it wasn't viable. So then I realized, okay, this isn't working. What if I combine the two ideas? What if I, this is where the supervisor comes in? What if I take an algorithm, like the algorithmic training idea and combine it with the LM? So not just like a raw, I'll go and not just raw LM, but I'm going to, let's say I'm doing like a breakout trade strategy. So I have an algorithm that's looking specifically for when we break through some resistance right at that candle, I'm going to trigger that trade as a breakout. And then I'm going to have an LM study that data set. Now the question is what data set does it, does the algorithm study? And that's part of the process of engineering, what we call the harness for a supervisor. But to start, you could give it the screenshot, you can give it a screenshot of the trade. But then you can say, okay, well, maybe I'll give it a screenshot of the five minute and the day. Maybe I'll also give it the candles as well, like the actual numerical values. Maybe I'll also give it the market regime, right? So you can start adding in the, you can build up what's called the harness. So you give the more advanced data, but it's essentially still all the same. As a supervisor, it's a call, it's a point in time, point in time analysis, where an algorithm triggers a trade, like for example, a breakout, LLM steps in, grabs a data packet, and then essentially grades that trade. So it's a way of filtering out. That was my first breakthrough where I started realizing, okay, there's an actual edge here when we start using LLMs. And now that the LLMs are just getting smarter and smarter, like they're, they're getting better and better. This was like two years ago, not as much edge now, it's getting better and better. They're getting better and better at trading, getting better and better at understanding concepts. So that's hopefully the idea of the supervisor. Hopefully you guys understand that. If you have any questions, let me know, but I'll keep moving. The next step, the next breakthrough was, okay, what if we didn't just do a point in time? What if we let allowed an agent to, to actually move through time and like kind of manage the trade? If we didn't just decide for it, what the harness should be. So as I just mentioned, the quote unquote data harness is like we're deciding, hey, this is the data that you're going to have access to. This is the point in time that you have access to. Tell me what, what you think about this trade. Once we had cloud code and we have an actual agent, now it can decide, hey, I want to grab some chart data. Hey, I'm going to do some research now, I'm going to check the economic data, I'm going to grab the news. Okay, this order looks good. Let me place this order. Okay. Now let me move forward in time. I'm no longer stuck to a point in time. It can actually, again, if this is real time, then it's going to wait, hey, I'm going to wait for five minutes. I'm going to wait for 10 minutes. Now let me check the chart again. I'm going to set a price alert. Now price alert was hit. Okay. Cool. Let me check the chart again. This looks good. Let me raise my stop. Right. Now we've moved to agents that actually manage the whole trade. Right. So we started with an algorithm and then we, then we had LMS and we combined them into a supervisor point in time, then we had fully agentic, this is kind of where we are now, like not just point in time, but point, moving through time, right? So this process can feel overwhelming when you're trying to start building these agents. Because without structure, it can feel like just a bunch of Lego pieces all over the place. And you know, you kind of need the manual, right? And then you can see, oh, if I just put the, put the Legos in these certain order, I get something that looks like has a, has been architected. And that's what we want to get to. We want to get to do this one beautiful piece of architecture where we know what we're driving towards and it's no longer scary. There's no longer like confusing about all these pieces. And that's the whole point of like having a clear structure. And that's, this is essentially the end goal is to get to this. We want to consolidate everything into one little command that just works. And this is like the most satisfying part of building these agents is after you refine them, you iterate on them and you test them over and over. And you get it to the point where you just do forward slash sector rotation forward slash liquidity agent forward slash whatever your agent is. And that's all you're, that's all your trading day at that point. It just, it just runs for you, right? You spend your time building the agent, but then once you have it, you build it once and you have it forever. Okay. And this was once I started doing this, this was the first time I was consistently profitable trading because before this, it was always me coming up with a, you know, different trading ideas. And I would, you know, kind of just mainly discretionary trade, right? And it's not like I'm an expert in any one idea when I'm first getting started. But these agents, first of all, you back test them, right? So you let them test, you test them over years and years of data. And then you, that you prove an algorithm, like we talked about, then you turn them into an agent, you prove you back test the agent. And then from there, you forward test it. And then you can actually start running this slide, right? So that's why it's, it's so much better than just you trying to learn a strategy. And you also have multiple agents. Okay. So let me show you how this works live. I'll just dive into an example, but real quick, I'll just explain the ones I'm going to show you. So sector rotation breakout, you guys can find this, I did a video on this. It's in your, in the, in the trading floor. Really cool video where I show the whole process of like me going through the research. I didn't know what I was going to build before I built it. I just, I just knew that I wanted to find something with sector rotation, but I didn't know exactly how it was going to work. So you can see the process of the discovery. But the first thing I realized is that if I find the top three sectors, I'm much more likely to find a fruitful breakout. And so then I can do the whole back testing experiment. But basically how it works is it ranks all the sectors at that point in time. And then it's, it's time gated so there's no future leaking and keeps the top three scans about 90 socks in those sectors for a fresh breakout. Okay. And then I agent reads them it. There's a process of a, of kind of making sure that we, we validate that, that back tests with a supervisor so that it doesn't know any future data. And then it determines the entry point and the, the stop point and then it trails it stopped. Okay. And I got a very, very positive result in the back test. So I'm currently running this live so far so good. And I'm going to show you that in a second. Now this is a different type of trading strategy. PopRi, he's a value investor, a friend of Warren Buffett, some really great interviews. Highly recommend checking out. This is one of my favorite agents. I took his trading strategy or it's more of an investing strategy. And basically what it does is it looks for like simple, simple cheap stocks. So for example, like something that has a low P, so you pay little compared to what is actually earning. And a low price to book ratio. So it costs less than the company's inventory is actually worked. So sometimes, sometimes a company has more cash in the bank than the whole company is worth on paper. So like these are anomalies that don't make sense. And that's like, these are the ones that I want to be buying, right? So I'll find companies like that. And that's what this was, this, excuse me, that's what this agent does. And then it also reads the chart to validate that it's a good entry point. So it has technical analysis combined with the fundamental analysis. And I'll show you that in a second. This was one of my favorites. And then I also have, they're just showing you a bunch of different ones. The insider scout, I don't know if you guys are familiar with open insider. So it's where you can see like purchases from executives in a company. There's a lot of data here. So it would, it's, it's, you know, you can use it manually, but it's kind of hard to trade with it manually. So I made an agent that trades, that studies all this data and finds the best trades automatically. It will, it will pull today's purchases from open insider. So it scrapes our website and then it goes through a series of questions. Is this a real buy? Does this buy actually matter? Is it, is this what prices are they buying? Why are they buying right now? It answers all these questions. And then it looks at an actual chart, it grades it, determines if there's a real catalyst and then it sets up that trade. And of course, as we just talked about liquidity trader, this was the one that I'm working on now. So I'm excited about basically renders the order book, finds the thin trades, determines the path of least resistance, then it's going to determine the trade entry and things like that. So really excited about that one. Let me go ahead and show you some examples. I know, obviously we went through a couple, let me just show you for example. So the sector rotation, we want to get it into one beautiful little command and all I have to do is click enter, okay. And now at the same time, I'll run another one, oh, and then you can set it up so that it asks you questions. Hey, do you want to run a back test? Do you want to do this in real time? I'm going to say real time for now, okay. And then I'm also going to do, let's do the value investor, one of my favorites, let's go ahead and do insider scout, I'll zoom in a little bit so you guys can see this better. Okay. And then what I'd like to do is kind of set them up like this, normally I'm not zoomed in my screen as much. But I like to be able to see multiple agents working at the same time. For the value investor, I have it set up to look for swing trades or positional trades. So I'll just say both for now. Okay. And then you can also just label them, just say insider scouts and sector rotation records. Nice to try to be organized with your agents. Now they're all working for me. Now I'm going to show you a quick demo of like what they're because we'll take a few minutes just to speed things up. I'll show you what this looks like when they're running because the main idea here is we want them to as they find trades and things like that, you want to be able to visualize everything that's happening. So we don't want to just keep things in the terminal like this or not necessarily terminal but the session like this. We want to be able to teach Claude and it becomes part of our skill too. So these are running down. You can see like it's going to find the trade and put them here. So here two trades are found. You can actually see the trade. So I'm just going to stay in this view for a second. So now the value investor is finding trades. Right. You can see the trades pop up here. Here. Okay. This is what we want to be able to do. We want to have a nice little dashboard. We can see all the trades coming in. We can see exactly why this is a good trade. We can see the chart and we can set the chart up however we want. Right. This is an example. You can see here's the multi week base. Here's the entry point. Here's the breakout line. Here's the emails. Here's the rising support. Right. Here's the grade four out of five, three out of five, four out of five, get the idea. Value investor, five out of five trade here. This is why we can read through, complete, understand the context. Okay. And you can, again, this is just an example of how that you want it. You can set up chart however you want, like complete freedom to show what you want on these dashboards. This is just, you know, how I set this one up. Insider Scout. You can see the trades. We see the ones that it decided to pass on these are passes and then we have five out of five out of five trade here. And you can just take the best ones if you want, right? The main thing that you want to do is as you get these trades, whatever ones you do take, you want to make sure you document them and there's a, again, same idea. You can have a little command, document trade. Okay. So this is the one that says for today. Let's see. City group. I'm going to pull this up on trading view real quick. This particular agent does not give me a target, it's designed in the back testing. The target was, didn't work as well as just setting a three ACR chandelier stop trailing stop. So that's how that's agent works. So this is city group today. It's saying enter at, tell me exactly where to enter, 138.4, stop 133.7, right? This is, I just put a target here, but in reality, we don't have a target on this trade. Again, it's just going to manage the trade every day and do a shingular stop. So I can do this place order and I'm just going to go ahead and place the order, right? And I'll tell it, let's say, my max position size, I'll just say $2,000. You can put whatever you want, right? And sometimes I like to do this max position and then, or max risk, because it's setting an R, I'll say max risk of $150, just as an example. Okay. So I'm just going to go ahead and place the trade, right? So now if I have all these different agents, you know, and I have maybe 10 trades in total, like I don't have to go into my account and like place all these trades, right? I can just do this in minutes. Okay. So this order is good to canceled. So tomorrow morning, if I get filled, I'll be good to go. Now we have the value investor. I'm going to pull these so you can see a little better value investors running. So we have a couple good trades popping up here, best set up KDP. Now it's doing a deep dive. So part of the process is that it goes through, it looks for, well, there's quite a bit of things that are happening here, but one of the things is it does a technical scan first. So again, we talked about like combining, right, algorithms with LLM. So we don't want just the, we don't want the LLM to do all the work. We want to have an algorithm go and scan, look for certain things, then we pass those over to the LLM. And in this case, cloud code, and it renders this, it's rendering charts, looking at all this. Then it goes and it actually does research into all these different trades. So now it's doing the deep dives, doing the searching, studying these charts, et cetera. Now we have a best positional trade, okay, here's our five sentence thesis. I love this one, like, I love these types of trades, honestly. And I'll explain more about this in a second. So then we have the insider scout, same idea, studying the open insider coming up with these trades. And if I want to take these trades, I'll just say, same thing, place, order, max, risk, $100, place, orders, and that's it. Okay, now obviously you can do your diligence, you can look at these as much as you want. I already trust these agents a lot, because I've been using them. One more I'll show you that I didn't talk about. One of the best agents that I have so far is, I call it deep value. And what it does is it actually takes the value investor, the insider scout and another agent that I developed recently called the first principles agent. And it looks for confluence between all three of them. So that one has been the best performer when you start sacking in all those confluences. Okay, anyways, this is more, I know there's not, everybody has like, everybody is a positional trader, not everybody's a swing trader. So I'm going to, I'll stop here, yeah. But as you can see, you can use this for any type of trading, right? This is, these were kind of like swing trades, but we also talked about liquidity, right? We can do this for day trades. The difference is that I only have to run this agent really one time for the day trading, or sorry, I should say for the swing trading, for day trading, I would just be running the agent multiple times. And you don't have to do that manually. You can do like, you know, I talk about this, you can just set up a loop where it just runs automatically. And there's ways to automate them. There's lots like that's a little bit more advanced, but yeah, you don't have to, you know, sit there and run it. You can have the agent, you know, scanning every five minutes, every second, even, not the agent. Let me be specific. You can have a Python script, scanning every couple seconds for a certain trade setup. And then once it happens, again, that's like the supervisor combo with the algo triggers the agent comes, the agent comes online and goes from there. Okay, cool. Let me know if you have any questions about that. And that's basically processed. And you know, you can use these as what I call it, co-pilot or automated, okay. The co-pilot is, is it is kind of like what you just saw here. You don't have to, we didn't, this wasn't technically automated, right? Like I placed the trade, I decided what trade to take granted. I didn't like do a lot of due diligence because I trust these already. But the point is I've already forward tested these. That's why I trust these. Just let me give you this disclaimer. Don't just make an agent and automatically run it like I'm just showing you. You want to, the process is very specific. We back tested, then we forward tested, right? Then we start and we paper trade it and then we, you know, slowly adds size to it, right? I've already tested these. So I trust them. That's why. Okay. But the point is this is what you call like a co-pilot. You let it run and you just, you make the decisions. But you can also have like an automated trading system. I'll go into that a second. But the difference like between regular trading and having a co-pilot is that, you know, obviously I didn't have to look at 100 charts. I could just pick the top three that gave me and I could just spend 15 minutes looking at the top three trades that day. And now instead of spending three hours looking at 100 charts and trying to figure this out, I can just look at the three that are highly likely to be the best, that I should say are highly likely to have the most potential, at least for me to look into. Like it's the best way I should spend my time because the most important thing as you get more and more agents and as we move into this agent world is human attention. So where are you going to spend your time? If an agent can filter down from 100 to just three, now you can spend your valuable attention on the ones that matter the most, right? So that's what this is all about. And then, you know, we can talk about managing the trade. I have a function as well, or I should say skill that is just called managed trade, managed trades. And basically what that does is every single trade that gets placed here, it gets documented. Okay. And then when I run managed trade, it checks the documents and it sees, okay, this agent, agent A placed these three orders, agent B placed these other orders. And then what it does is it spawns those agents to manage those trades. So at any point in time, I can manage all of my trades with a one command. And it really what's happening is a main agent is spawning multiple subagents that are respective to their, you know, trades that were taken. So just to nail that home, basically, I would say managed trade and any of my sector rotation breakout trades, the sector rotation agent would be managing them specifically, right? So they're all matched appropriately. Hopefully that's clear. Okay. So moving forward, again, we talked about this, the whole idea here is you want to protect your time. Your most valuable asset is your attention. And now the agent can watch the chart for you. It can study, you know, all these different setups. And you can just spend your time on the very best ones. You don't have to sit there and look at the chart all day anymore. And I don't look at charts as you just saw, like that's how I trade now. Now I spend most of my time doing research, I spend most of my time doing what I love, which is finding algorithms, making agents, but I don't actually spend any time, like, looking at chart, trying to set up a trade. Okay. Regarding back testing, I mentioned this is a very important part of the process. Back testing and algorithm is easy. Okay. Back testing and algorithm is, is very mechanical, you know, and that's what the AI trading floor helps to do. Can back test any algorithm pretty much in a couple of minutes. Back testing and agent is a bit more complicated because we have to make sure the agent doesn't get access to future information. And if it's going to be pulling data, we want to make sure it doesn't pull any future information. So what we do is we put it inside a sandbox where we talked about the data harness where we give it's very specific data and we give it a wall clock so it can never peak forward. So there anyways, point is there's a way to back test agents properly. And I have a skill same thing forward slash sandbox and we set that up pretty easily. Okay. Do you need to be technical to run these agents? No. Right. I didn't do one line of code here. Setting them up. Yes, requires some. We talked about like the Legos. It's going to look messy at first, but it's really simple once you have like anybody can put together the Legos if they have the Lego map where it's like, okay, step one, build this little thing, right? That's easy. And especially when you have these forward slash commands that I'm going to give you, you just run these and you already have the patterns. So it's like having the Lego pieces, right? Okay. Run an agent as I just showed, it's really just as one line forward slash breakout forward slash footer straighter. Okay. And that's all you have to do, you know, I'm going to help you set these up and then you'll be good to go this how you run it. Okay. So as I just showed you, I showed you some of the tomorrow setups, very simple to do. Will this work for me? Some people are thinking, you know, can I use this on my account? It doesn't matter. What is it? What if I have a certain broker or what if I'm, uh, have a certain prop for him? The answer is yes. Okay. Because, and let me explain and put disclaimer, if a human can do this at this point, it's getting closer to like if a human can do it, an agent can do it, you know, most of 90% of the time. Um, so the real question is then, well, does my broker allow it or anything like that? And as I just showed you, this doesn't have to be an automation. This can be considered a tool. The same way you have an indicator that tells you, Hey, this is a good trade or you get an alert, then you decide I'm going to enter the trade, you go and you place that trade manually. You can do that. So if you're, if you're, you know, working with a funded account or a prop from or whatever, the agent doesn't have to be connected to that account at all. The agent can just be in your cloud code. It tells you, Hey, this is a good trade. Let's take it. And then you decide, you say, cool, I'm going to go ahead and take a straight. I'll go and place that order manual, right? So in that case, it works for anything because it's really just you place in the orders. Now I talked about we can do that automated. I'll explain that a little bit. But yeah, so it's, you know, hopefully that's clear. Now the next level is like we taught, we showed cloud code. I'm sitting here in my computer, I'm deciding what to do. What we can also do is have cloud code running and it's doing this process, watching the trades, and then it just alerts you, right? It can just alert you. Hey, here's the trade. Do you want to take this trade? Place it manually or take it, whatever. And you can set this up so that cloud code's running whenever it finds an opportunity. Just like we talked about how that algorithm starts running, it's managing, it's looking for a certain breakout, triggers the LLM. The LLM is the supervisor or cloud and whatever agent you're using. Then it says, Hey, this is, this is an A plus trade. Let me go and send a message to Mike. Hey, I've got an A plus set up for you. Take a look at this, right? And that alert, you can set it up so it sends to your WhatsApp, you can send it to your telegram, you can send it to Slack, wherever you want to send it, doesn't matter. The point is you can get an alert under certain conditions, and the LLM or the agent, I should say, or cloud code, whatever you're using is going to be doing the heavy list of lifting. Okay, so there's looking at being on cloud code, getting alerts on, and then you can also automate automatically. Okay. So again, it doesn't really matter who you are, it can help you pass challenges, it can help you, you know, you can use for problems, you can use for any kind of trading, because it's really just you at the end of the day, making decisions and tools, it's an extension of what you're using them, okay. So as I talked about, we want to build these agents, we want to get them running, we want to prove them back tested, we want to forward test them, and then we want to start using them. But the goal is not to have one agent, okay, the goal is to have many agents. This is the opportunity, anybody can learn a trading strategy, and specialize in one discretionary strategy. Having an agent specialize in one discretionary strategy is a huge edge, but the real edge is having multiple agents specialize in many different strategies for you, right? Somebody just had an army of agents, exactly, like, that's what this is all about. Look, and I'm just going to take a step back for a second, algorithms are powerful for why, like, why do you think algorithms are so, so useful? It's because they scale. You can have an algorithm constantly looking at the market, you can have multiple algorithms, you can scale the intelligence of algorithms. For a very long time, you could not scale discretionary trading, but now you can finally, we can finally scale discretionary trading for the first time, okay. So now we have this, we kind of have like the best of both worlds, right? So what we want to do, and this is what the best hedge funds do, is they have multiple strategies that are uncorrelated. I'm not sure if you know about Ray Dalio, but he was one of the best hedge fund managers, and he says the Holy Grail investing is having seven uncorrelated strategies, because what it does is it minimizes your drawdown. So I'll show you a quick example, like, let's say you have these, these are different examples of, let's say, an equity curve for different trading strategies, you can see as one goes up, the other ones go down, the other ones go down, they want to go up, that's what you want, you want them to kind of have different equity curves. And what happens is when you, when you combine all of these, you get a much nicer actual composite curve, like your actual equity curve looks way cleaner, because you're combining multiple strategies. And that's the whole idea. So we want multiple agents, but we don't just want to random multiple agents. We want uncorrelated agents, ideally we have at least seven, up to seven. So that's the goal, okay, the goals that have uncorrelated, because that's how you minimize your drawdown. And if you guys do prop firms or anything like that, you know that the drawdown is essentially like how they decide if you're even going to get funded and how they decide if you're even going to get paid out, like you got to have a very consistent, that's what they're looking for. They want to see consistent gains, they want to see any big drops and they don't want to see any giant wins. They want to see like a very consistent strategy. And that's what you get when you start combining uncorrelated strategies, cool. So I hope, I hope you guys got a good understanding. I try to go through everything. Can I show you something I've been building? I took everything, I just walked you through and put it into one guided program is a four week program where you and me can build your first agent live. So I want to show you what's inside. That's okay. It's called the trading agent accelerator, where you build your first trading agent in 30 days. And here's exactly what we're going to build together. So we're going to do the process that I described, week number one, we set up our trading strategy and we try to find an edge. The first step is to get comfortable in cloud code. So I'm going to make you an expert in cloud code in a week. That's my goal. And then we're going to look for an edge via back testing. Next step, we're going to build an agent out to prove it. And we're going to again, back test that actual agent now. So we're going from algorithm back testing to agent back testing, then we're going to forward test your agent. You're going to essentially paper trade with that agent and then we're going to automate it. Okay. So I'll walk through that a little bit slower here. Again, main ideas I want you to be very comfortable in cloud code. I'm going to show you, I'm going to break it down if you guys aren't using cloud code already, but I'm going to show you how to make Python scripts and cloud code. I'm going to show you how to make skills in cloud code and just essentially get this so that it's second nature to you. It's really not that confusing once you get started using it. So yeah, that's the idea. And again, we want to find an algorithm that has a proven edge in that first week. Then we're going to again, turn that algorithm into a real agent. So we're going to create that structure. We talked about the sandbox. We talked about how to sanitize the data. We're going to package it into a skill. And we're going to prove that agent now has an edge that enhanced the edge of the algorithm itself. Then the next step was we're going to forward test it. OK, so we're going to do this with zero risk, just going to be paper trading. We're going to have the agent every day running, logging its trades. And we're going to start building trust with our agent. Then again, we're going to stack it and we're going to automate that agent. We're going to be able to set it up so that you can get alerts on your phone. You got to connect it to your broker. If you want to do that, I'll show you how to safely connect it to your broker if you want to go that route. But again, you could just do it the automated or sorry, I should say, you can just do it the alert system. You don't have to automate anything if you don't want to, OK, just to keep that clear, OK? And that's the main idea. So it's 30 days, the trading seller, we're going to go through those four weeks together. We're going to go through. I'm going to teach you, again, how to back test forward test and set up your first agent by the end of 30 days. And you're going to get the back testing harness, the sandbox skill where you can just drop it in and have your structure start back testing your agent. You're going to have the forward test skill as well so that you can use your agent as a co-pilot. You're going to refine your agent in real time and get those trades set up so you can actually see the results from your agent. And then last step, again, we're going to deploy it. There's several ways to deploy your agent if you want to automate it or even just set up those alerts so that you have this agent running on your computer and you don't have to sit there and run Cloud Code, it will send you alerts automatically. And now if you are using a funded account or looking into prop firms, we're also going to be specializing in prop firm agents. You saw today, like the liquidity agent, we're going to be building out. I'm going to be building out several agents specifically for prop firms. So if that's something that you're interested in in futures day trading and things like that, then this is going to be great for you. We're going to dive in and I'm going to share all my research with you. You've got access to all the agents that I'm building. And I hope to see you building your own agents as well and we'll share all that research together. That's why I'm doing this. I'm really excited about being able to share my passion with people and ideally I empower you to be able to research and follow your own ideas. And then we all share what we're learning so we can learn together. That's what I'm hoping to get out of this. So you get to build live with me every week. I'm dropping a training for you. I give you an assignment and then you jump on live calls where I'm going to help you if you get stuck with anything and build it live with you. We're also going to talk about the uncorrelated stacking roadmap. So again, we're going to build that first agent, but we also want to think through, hey, what's the next agent that works in conjunction with the one that you have that's uncorrelated? It doesn't make sense to build two trend following agents or two mean-reversion agents. You got to figure out how can we create two agents that if one doesn't has a bad day, the other one has a good day. We've got to make sure that they're, again, they're uncorrelated. All right. So that's everything that you're going to get. Here's everything you're getting in the agent accelerator, again, the 30 day training with me. The back to this harness forward testing co-pilot system, how to deploy it on autopilot, the prop firm agents building live with me and the uncorrelated stacking roadmap. Okay. So the nominal price for this $2,000, but I'm doing 50% off now, it's $997 and it's seven. You can join. All you got to do is go to alphaagents.ai forward slash go. Put that in the chat real quick. And one thing that I'm doing as a bonus for today is I'm going to give you the liquidity agent that I've built so that everything you saw today, you're going to get access to. So that's a bonus that I'm giving. It's not going to be a part of the standard alpha agents, agent accelerator, but I'm giving that out as a bonus today. So if you want access to the liquidity agent that I'm building, what I've already built, what you saw today, this agent is all liquidity and how to run this on your own computer and how to run an agent to do this. And everything that I build regarding liquidity agents, you're going to get access to you as a bonus today. Okay. So if you have any questions, let me know, just put them in the chat. But do you need to know how to code? No, you just need cloud code and a willingness to follow the process, but you don't need to know you don't have to have a background in software engineering or anything like that. Let's run the agent. As you saw, it's really simple. Just forward slash whatever the name of that agent is, and the agent will do the heavy lifting. I'm going to help you build the pieces, the Lego pieces together with you. So don't be overwhelmed with it. Again, I'm going to make this really simple. I've had a lot of people that I've worked with who have no idea how to use cloud code. And after like an hour of going through the process, they're like, wow, I feel like I have superpowers now because learning how to do this is going to help you with your trading, but it's going to also help you with everything that you want to automate in your life. Right now, learning cloud code is probably the most important skill in 2026 and probably 27, like you need to learn how to use cloud code. It's like a requirement moving forward. So learn how to use it for trading, but you'll also learn how to use it for everything in your life. You can, yeah, I can't, I can't explain how insane it is and how much of a productivity increase you'll get out of mastering the skill, which you're going to get in the 30 days. But obviously we're focusing on building our agents out. Okay. So how do I know the agents actually work? Well, you don't have to just assume they're going to work. You don't have to trust them or anything. We're going to backtest them. We're going to validate them. That's the beauty of this process. And it's one thing that always bothered me about like trading courses is that they just kind of say, hey, here's my strategy and kind of believe it. Like I'm the type of person as an engineer. I got to see the numbers. And this is what we're going to do. We're going to back test your strategy. We're going to say, okay, over the last 10 years, here's what the results would have been using this strategy. Here's what the drawdown would have been. Here's the best year. Here's the worst year. Here's the best month. Here's worth on it. Okay. How does that look? Okay. Now, can we improve that with the agent? Now let's back test the agent and we're going to go through the whole process and we're going to forward test it. And you're going to learn how to validate pretty much any strategy that you find. Just like you saw in one weekend, I saw this. I learned about this trading strategy from this professional and I've been able to now back test it and learn it and then study it, right? And you'll be able to do that with any strategy. Like my whole goal here is to empower you to now be able to do not take anybody's word for it. You learn it. If somebody says, hey, here's my strategy, you'll be able to in an hour, once you get good at this, test it. Now you know for yourself, okay, okay, what happens after 30 days, you get to keep everything, you get to keep all the agents you built, all the training materials, anything that I've given you, just the 30 days that's for the four weeks of live training with me. Is this a subscription? No, it's just a one time payment. That's it. Yeah. Okay. So now you can finally stop staring at charts. You can build a team that trades for you. You spend years trading by hand glued to the screen, fighting your own emotions and I have definitely done that. On 30 days, you're going to build your first AI trading agent and then a team of agents and that does the watching for you, the reasoning and works for you. All right. You can think of yourself now, or at least this is how I think of myself. I'm no longer like a trader. I see myself as like a fund manager and I'm adding AI trading agents to my roster and every week I'm adding more intelligence and more agents to my roster so you can think of yourself as a fund manager now. Okay. So build your first agent, trading agent next 30 days, go to alphaagents.ai forward slash go. I put it in the chat there and you can get access to everything I talked about and the bonus is going to be the liquidity agents. Okay. So I'll likely sell that separately in the future as its own package because I think it's going to be extremely valuable. I'm going to put a lot of energy into making that as good as possible. And as you guys saw, this is super interesting. So I can imagine myself spending a lot of time specifically on futures day trading using liquidity. So if you want to get access to that bonus, definitely check it out and get it today. Cool. I'm excited for to see you guys in here. This is, I mean, hopefully you guys can see like this is a big passion of mine. This is not something that I need to do to be honest. I have a day job, you know, well, I actually run my own business that has nothing to do with this. But this is just something that's been a passion project. And I've been doing it by my own for like a couple of years with agents, but for over a decade, you know, with algorithms and stuff. And it's just so much more fun to be able to like be in a community. And yesterday we had a call with some of the guys and it's just really cool to see them learning and quickly starting to implement their own ideas. And just to be able to share, you know, what we're learning back and forth is so valuable. I mean, if you can come up with an idea of your own and then other people in the community are coming up with their own ideas and then we come together and say, Hey, look what I learned and we're all sharing. I mean, we'll we'll massively increase our performance. We'll massively grow together and we'll massively learn so much faster, you know, as a community. So that's the whole point of this. It's really I want to I want to have a group of people who are obsessed about this just like I am. So yeah, that's what this is. Let me know if you guys have any questions I'll be on for a little bit longer just answering questions. But yeah, that's that's everything about the agent accelerator. I'm excited to have you join and I'm excited to dive in again to start back testing the liquidity agent building out the the actual agent piece of this. So over the next month, this is going to be my project. So you guys will be able to watch me build it live if you joined today. Cool. Any questions for you or you guys have, let me just check the chat real quick. Oh, OK, so so Brian says I'm learning about Claude and what I can do with it is a gold mind to this. Yeah, absolutely, Brian. I mean, Claude code and learning Claude, I mean, learning agent agencies, you can do you can use it for anything. It doesn't matter like what your job is, you can use it. You can automate and once you get good learning how to use AI trading agents with with with trading is is kind of like advanced, if you will. So if you learn this, you'll be able like everything else is going to feel simple. It's going to be easy. This is difficult because we're dealing with like, you know, data and we're dealing with some non deterministic processes and we're dealing with packaging data in a way so that the algorithm so sorry so that the agent can't see into the future, you know, there's like a lot of nuance, but I'm going to break that down. We're going to build it into like we talked about the Lego pieces and making it very simple. But once you get this, I mean, if you want to build an agent that I don't know if you guys can maybe put in the chat, like what you guys do on a day to day basis, but maybe you want to follow up with emails or something like you can have a forward slash email follow up, right in emails, everybody need email, whatever you need to do, you'll be able to, you know, I do a lot of this on my own, I'll build many agents for my life and it's been extremely helpful. Not to get on too much of a side tangent, but I just purchased the house and I was able to use agents help me so much I had many different agents I had like an agent that was for renovations, I had an agent that was for negotiating and an agent for and it was so helpful, an agent that was for doing comps anyways, I know it's a big tangent, but the point is you can use this for anything, but back to trading. So, yeah, some of the things that I want to do, the first step, again, when you join is, another question, yeah, first step when you join is we're going to go through, I'm going to show you how to use CloudCon to make it super simple. All right, I'm going to show you how to learn how to use like what the terminal is, if you guys are, if you guys are just getting started, I'm going to show you what Cloud code is, what the terminal is, how to make a Python stroke and make it really easy. And once you do that, you'll realize, oh, I get it. And within 30 minutes, you'll be able to start pulling data in from let's say Yahoo Finance and plotting it kind of like a chart like this. And then within another 10 minutes, you'll be able to do your first back test, like it'll be that fast. And the first week's goal is for you to find an algorithm that has an edge. So you can do something simple like an opening range breakout or maybe some kind of dip buying or whatever is interesting for you, that's what we're going to do in the first week. So we're going to prove that has edge. Then again, next week, we're going to take that algorithm trigger. So let's say we're doing, I'll just show you what I'm thinking about doing. So let's look at a couple more examples here. Okay, you can see, again, I'm really interested in this process of if we had a mechanical trigger for these different trades, let's say we were looking for, let's say we're looking for a dip buy or something, or maybe we're looking for this flush, right, like the and the NQ in the morning, some kind of flush. So we look for the flush, we look for the first green candle, let's say, in the morning, something like this below VWAP, this is probably what I'm going to be trying, something like a mean reversion type of trade on the morning flush. Now first candle green, let's see. So that'd be my confirmation. I'm probably going to try just mechanically testing this, not with an agent or anything, but I have the data now for, you know, with the order book data. So let's see, forward, okay, first green candle, I'm probably going to test if we take, if we were to take this trade, how would we do this, let's say go along, let's enter here, my stop is below, I'm going to put below the low, and I'll probably have the mechanical agent look for the heaviest cell, like wall of orders. So in this case, I'm assuming it'd probably be like here. So that would probably be the trade I'd be looking for. I probably have the agent also trail the stop, not the agent, sorry, I shouldn't be saying the algorithm, like it would trail the stop, right, based on wherever there's additional liquidity. So I'd probably trail it like that. And that's probably the first type of trades I've been looking for, some kind of mean reversion, and I'm going to just test that. And then I don't know, let's see what else I would do. I'm thinking about also a breakout strategy using this system. So one of the things that I'm considering is can this data give us an indication of a breakout? So here's just an example, it's not the best example. But if we see that there's a lot of resistance like this, now this particular day, we're above Vwap, so that'd probably be my first condition that I'm going to give the agent or not keep saying agent, but I mean the algorithm, right, because in this case, we're dealing with the first step, it's just back testing an algorithm, so I'm just talking about that. Okay, so we have this, I'm going to be looking for, let's see where this breakout, I'd like to put this on. So we have the opening range high right here. So in the event that we have, look, the algorithm we're looking for lower lows and lower highs, we're above Vwap, and we are above the opening range high, okay. Now what I'm looking for is to break through a heavy block of cell orders. If we break through that, that's a really good sign of a breakout, right? So now what I'll do is I would probably, the algorithm would probably be entering right here on this candle. We just broke through. So it has all the conditions I just mentioned above Vwap, lower lows, sorry, higher lows and higher highs, and we have above opening range high, break through a solid block of orders. We enter on that first candle that breaks through where we're going to put our stop probably would have to be here, which is not the greatest R to R, and then might, so it's a 1.94. But in any case, I have the agent look for properly solid block of orders like that, and that would probably be our trade, and I'd probably also have it trail as well. So in this case, we see a really nice opportunity to trail right there, so that would be the trade. And then we hit that block right up there, right, okay. So those are some examples of what I'm thinking about building. I'm going to test all this. I am going to see if I can give you guys the data, by the way, for this, for the order book stuff. It's a little expensive. It's like $1 or $2 per day. Now obviously, you don't need as much data, like even if you have a month's worth of data, you can get some pretty good signal because we're dealing with very small timeframes. But I like to get about a year's worth of data, and then it would be really great if I could hand that to you guys. I got to just check if that's like allowed. But this way, we can all back test on this giant block of data, which would be really cool. But yeah, so can you guys let me know if you have any other questions? And if you guys are interested more in like future day trading or options, or yeah, just let me know a little bit more about the styles of trading that you guys are looking into. Okay, awesome. Troy says that he was using the back testing system in Cloud Godverse, engineered some of the indicators he was using. That's really cool. Yeah. Another thing you can do, guys, is it's very simple to find in a trading view, like the pine scripts, you know, like community where there's a bunch of indicators. Any indicator, if you can, maybe I'll just show you guys real quick. So scripts, trading view, any indicator that you can find as a pine script. So here's an example, like let's say, smart money ratio, grab this one. If you grab the script, if it's available, see, I think it should be available here, open source script. Yeah. So you should be able to grab the script. And here it is, source code. Okay. Copy this. And I grabbed this and I pulled in the cloud code, just copy it right here. You can, you can replicate this in like two seconds. And now you can back test all of this in cloud code and then you can start saying, okay, well, I want to try this one and this one, you can start, you know, there's like infinite number of ideas. That's why I do recommend though that we're, when you're building out these strategies, you find somebody who has a proven system because you could go down a rabbit hole of like grabbing every little indicator and testing everything, which is what I've done for so many thousands of hours. Part of this process is like me, like if you join the agent accelerator, one of my goals is just to help you not waste as much time as I've wasted, I love this stuff. So it's not like a waste, but I spend a lot of time like chasing the wrong ideas. I could say that. So hopefully I'm going to be able to point you in a direction where there's the edge. But yeah, I would say grab any pine script, you know, assuming you, you know, that's the right direction. But the point is you can grab it and easily turn it into a cloud code script. But again, jumping back to the main thesis here is like, we want to find somebody who's already proven the strategy and then we convert that our job is to not find strategies. Our job is to convert strategies. So that's the way that I like to see it. But okay. So yeah, let me know guys, any other questions, if not, I'll just wrap up in the next minute or two. I'll show a couple more examples here. Let's see. I don't know if we did this one. This one here, same idea. We have the opening range high here, way above VW up opening range highs is clearly a positive day. I think there's a couple of opportunities to enter here. These are like, like one of the things that you'll notice is we have rising, like these rising orders, right, that's showing like the buyers are willing to pay more and more and more. That's a really good sign. So here, let's see, two, I think what would make sense is probably entering right above this liquidity and maybe putting the stop right here, target here or let's see. We could go here. Again, we have the indication that this is a, oops, let me do that, we have the indication that this is a long, this stays long. We have a or above opening range high or above VWOP, you know, I have other other things I didn't really talk about here, like the cumulative volume delta, but I'll go ahead and play this forward. See, we get filled. I don't know if we will. Oh, okay. This is pretty cool. Check this out. So you can see, I'm just going to turn off the liquidity pool. We got filled, right, we put our entry right above this and we put our stop purposely below this, right? And you can see it dipped right in here and it's like, I almost feel like I would ever trade without knowing that there's liquidity block there because it's such a useful thing to know that you're supported. At least you have an indication that you're, that you most likely won't get stopped out right away. So nothing is guaranteed, but I mean, like to trade now without this, I feel like I'm trading blind. Okay. In any case, so let's see how this goes. Now this, like, we have a bunch of orders coming in here, so that would make me a little bit more nervous. I'd probably want to raise my stop. It looks like I actually might get stopped out, let's see. Okay. That's good. Okay. Oh, we already almost hit the, uh, take profit. Oops. And move that. Okay. So at this point, I would want to raise, you see these little order blocks here, I probably want to raise like right underneath them. And then my target, probably not this bad target there. See what happens. Here we go. Okay. Cool. And you can see this kind of like wall right here. Again, if we weren't trading with this, I mean, I don't know, it just, it seems crazy to me now. Like God, I wouldn't use this. So what I'm really interested in doing is combining my traditional back testing strategies. Okay. So like the strategies where I, um, for example, if I didn't have this, what would I be doing? I'd be looking for, okay, opening range high and I'm looking for maybe a regression back to, or some, some were close back to VWAP trying to look for an entry here. I'd probably be looking for a breakout trade. Right. So we have these, you know, lower, um, higher highs and higher lows. So I'd probably be looking to enter somewhere here, right? But with the liquidity on, which makes the biggest difference in the world. So now what I'd want to do is maybe I would, what I think what I'm going to do this month is combine the strategies of, let me take an algorithm that, that's used as traditional method of like finding a breakout, like we talked about, but then stacking the liquidity at that point in time, like as, as the additional filter. So, okay, let's say we say, here's my breakout bar. Okay. Now, now let's have an algorithm say, I'm going to enter this trade here based on, again, the fact that it's a breakout bar, it has certain conditions, but how am I going to actually set the trade up? So then it will use the liquidity to determine the actual trade setup. So that could all happen mechanically. So those are like some ideas I'm playing with, like combining traditional algorithm back testing and then using the liquidity layer as a method to, to basically determine like the stop loss and the take profit targets. So that's what I'm really interested in. And I think, and I think one of the biggest things is like, if we have a really good trade management, it almost in some sense, like supersedes the strategy, like even with a strategy that's 50%, if you have a really good management where 50% of the time you lose one R, but the other 50% of the time you, you have a two R trade or three R trade, that's great. You're gonna, that has a positive expectancy. So it's like, there's so much edge in being able to set up the trade, just the stop loss and take profit properly, where even if the, if the actual algorithm itself is a coin flip, just the fact that you're able to have your, your edge in the way that you said the trade. So anyways, hopefully you guys got a lot out of this, I'm going to wrap up now. I really appreciate your guys asking questions and things like that, obviously, I'm really excited about this. I hope you guys are too. I'm really excited to see you guys in the agent accelerator. Go to agent accelerator.ai, sorry, alpha agents.ai, let me put it back in the chat or I'll put it on the screen, alpha agents.ai forward slash go, check it out. I will see you in there and then next week, we'll start, we'll go through the process, you guys will get an email, there's also a discord group, so you get access to discord, where we'll be chatting in there, I drop, you know, all the trainings in there. And then we have a weekly call and then we do office hours as well. So we're, you know, I'm just available and you can ask any questions. Cool. All right, guys, I really appreciate your time. If you have any questions, go ahead and you can email me as well, Mike at alpha agents.ai. I also have WhatsApp. So you guys, next time I'll get like the QR code or something, but maybe you guys are in some of the WhatsApp. When you joined, there was an opportunity to message me on WhatsApp, but you can always, if you guys are interested, just email me. And then if you want to just transition to WhatsApp, you have questions, we can go from there as well. So cool. Appreciate your guys time. Have a good rest of your day. Talk to you soon. Hope to see you inside the agent accelerator.
