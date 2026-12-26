# Strategy Into Discretionary Agent — Transcript

**Source:** `webinars/strategy-into-discretionary-agent.mp4`
**Duration:** 3874.3s (64.6 min)
**Language:** en (prob 1.00)

---

[1.8s - 10.2s] So today we're going to be talking about how to build a team of AI trading agents in cloud code and it doesn't matter

[10.2s - 13.6s] You don't have to worry about how to you don't have to know how to clip code or anything like that

[14.3s - 20.5s] But first I want to show you just some practical examples. I want to dive into some, you know

[20.7s - 23.4s] not just the theory, but how this actually works and

[24.6s - 29.6s] What I wanted to show you guys today was how to build discretionary trading agents

[29.7s - 31.7s] so you might be familiar with

[32.5s - 35.2s] let's say algorithms and things like that and

[36.2s - 41.6s] Algorithms as we'll talk about in a second are really just you know kind of if then statements

[42.4s - 44.6s] Excuse me. I'm my my mic real quick

[45.8s - 50.4s] But it's a set of conditions that you can program and if you can program something

[51.1s - 52.5s] well, then

[52.5s - 54.5s] somebody has

[54.9s - 61.1s] Probably used compute to already figure out what that edges, right? So what we're looking for is edge that

[61.7s - 65.2s] You can't just have a lot of computers to figure out for you, right?

[65.5s - 71.1s] So that's kind of what we're going to focus on. How do we add discretion into our trading?

[72.3s - 78.5s] So let's dive in. I'm going to give a real example now and I like looking at these different

[79.1s - 82.7s] YouTube videos with with like chart fanatics where you have these

[83.1s - 89.4s] Experience traders who have a proven strategy that they share everything that they talk about this share their entire method, right?

[89.4s - 92.8s] So this is a great place to start. So let me just show a quick example

[93.5s - 96.4s] What we can do is grab let me just pause this

[97.0s - 103.7s] Okay, we can grab this video where he explains his entire strategy and again this this could work for

[104.3s - 110.1s] Any type of trader any type of strategy you can simply go find a YouTube video of course a book doesn't matter

[110.1s - 114.9s] I'm just gonna grab the YouTube link right here. Okay now. I'm gonna open up a new session blog code

[115.4s - 119.2s] And I'll close this

[119.2s - 121.2s] Get a little bit cleaner

[121.4s - 128.6s] I'll zoom in a little bit. All right. So I'm gonna do I'm gonna do the skill that I call study strategy and

[129.0s - 131.0s] a skill a cloud code skill is

[131.6s - 136.4s] Basically where we take an entire process a process where maybe there's lots of

[136.8s - 143.0s] Steps in that process. There might be Python scripts or code in that process that again cloud code is gonna help us write that

[143.0s - 146.7s] We don't have to write it. But the point is there's a set of

[147.3s - 148.6s] instructions

[148.6s - 153.9s] That we package into a skill and that skill is

[154.5s - 160.9s] Really a set of files as I mentioned and we can run that skill whenever we want with this simple command forward slash

[161.2s - 166.3s] The name of the skill in this case the name of the skill is study strategy and the input

[166.3s - 173.6s] I'm just gonna drop this YouTube video now what this skill is designed to do is it's gonna go and pull that YouTube video

[173.6s - 175.6s] It's gonna download the video

[175.6s - 180.1s] Download the transcript then it's gonna take hundreds of screenshots of the video

[180.2s - 187.6s] It's gonna study all those screenshots and study the strategy and then it's gonna turn that into a set of files

[187.6s - 191.8s] That will be the strategy files. Okay, so this is gonna run for a little bit

[191.8s - 198.8s] But I ran this before the call just so we have it ready to go and here's the result. So I'll pause this one

[199.8s - 201.8s] This is

[201.8s - 204.3s] Basically what happened it goes through it does a lot of work

[204.3s - 212.4s] It studies all the different files it it studies through again all these different images and it writes the final set of instructions

[212.5s - 218.6s] So here's the final set we can see the frames see all the images that it looked at

[219.1s - 222.0s] Hundreds of images studying this video

[222.6s - 224.2s] We can see

[224.2s - 229.1s] The overview of the strategy. So let's look at this real quick. Just pull this over to make it a little bit easier to read

[231.4s - 233.7s] Okay, so here's what he trades

[234.6s - 237.5s] Why the method looks the way it does the big picture model?

[237.7s - 240.2s] So now we have the entire strategy broken down now

[240.4s - 245.6s] We aren't gonna go and read all this and study the strategy the point is to create a set of instructions

[246.2s - 249.7s] That now cloud code can go and use this strategy for us

[249.9s - 254.2s] So now we have this strategy made as far as all the details

[254.6s - 260.1s] Right, and you can see there's many many files there's 17 files explaining the entire strategy in detail

[260.7s - 261.8s] now

[261.8s - 268.8s] What we can do is we're gonna do the same process. We're gonna open up a new cloud code and

[269.7s - 271.7s] We're going to

[272.1s - 276.0s] Run an agent that I call forward slash create

[277.7s - 284.2s] Create discretionary agent and then I'm gonna simply point at the strategy that we chose

[284.6s - 293.2s] Gave it. Okay. Okay, and now it's gonna get to work

[294.6s - 301.5s] Making a discretionary agent that trades that strategy now this process took me a very long time to build

[301.9s - 304.6s] To make it very simple and easy

[305.0s - 311.2s] But the cool thing is once it's packaged like this you can simply just download the package and use it yourself

[311.2s - 313.2s] So that's a really cool thing about cloud code

[313.8s - 318.9s] Once all of the process is boiled down into a clean set of instructions

[319.4s - 321.4s] Anyone can then use it easily

[321.5s - 322.5s] so

[322.5s - 329.7s] It's now gonna go and create a trading agent that will model that strategy now the steps of that process

[329.7s - 333.9s] I won't get into too much detail here because it does take a bit of explaining

[333.9s - 338.6s] But essentially what it does it's gonna read all these files and turn that strategy

[339.5s - 345.5s] Into a set of criteria if you think about any trading strategy to really a set of criteria

[345.8s - 349.4s] Now there's hard criteria and soft criteria

[349.8s - 355.6s] Hard criteria is simply criteria that we can program with computer like

[356.0s - 362.0s] Enter this trade if the RSI is below third hard criteria. There's no judgment required

[362.6s - 368.2s] The soft criteria is really where most of the edges because it requires discretion and judgment

[368.6s - 375.0s] So it will determine what's hard criteria and what's soft criteria and then we'll focus a lot of its intention

[375.5s - 381.2s] on trying to solve the problem of how do you determine the soft criteria and that requires

[381.7s - 383.7s] The AI agent doing lots of research

[384.6s - 389.6s] Studying more than just the numbers, but the words right it will go and do research on the actual

[390.3s - 396.9s] Asset itself if it's at stock or equities it will go and study the company study the management team study

[396.9s - 400.7s] Whatever it needs to do to make the judgment for the criteria that was set

[401.1s - 404.7s] So we'll go through that process and eventually we'll come up with a decision for us

[405.5s - 411.4s] And here's just going through it's building it out. I'm gonna skip this process for now and just show you one that's already built out

[412.0s - 414.6s] So here is one of my favorites

[415.4s - 419.3s] this is Monish Pabrai and he's a

[420.2s - 425.8s] Great investor he follows kind of like a strategy similar to a Warren Buffett if you will value investor

[426.0s - 429.1s] so this is gonna be an example that's more of a

[430.1s - 432.1s] swing trading example

[432.2s - 436.3s] The other one that I was just showing here. This is more of a prop firm

[437.3s - 442.6s] Style, you know futures example, so it really can work for whatever type of trading strategy you have

[442.9s - 449.7s] But let me jump here to this one now same process. I grab it grab the YouTube link

[449.7s - 456.1s] I go in here. I do the study strategy. We get a strategy folder. I go in and create discretionary agent and

[457.0s - 460.6s] Then I can run that agent every day and I'll dive into more details later

[460.6s - 463.0s] So I'll explain this but for now. I just want to show

[464.2s - 465.9s] this agent

[465.9s - 478.0s] Actually running see if I have it open somewhere. Yeah, here it is. Okay, the value investor

[479.1s - 485.5s] Okay, so the value investor is running right now. We have and I'll show this in more detail later. We have a couple

[486.5s - 490.9s] options that it's given us or potential trades for tomorrow and again

[490.9s - 495.6s] I'll do this in more detail later, but it comes up with a full report for us. We can see exactly

[496.3s - 498.5s] Why it's suggesting entering these trades?

[499.0s - 505.5s] It's following the full criteria. We can see any yellow flags red flags why you know again

[505.5s - 508.9s] this is the best trade for based on the strategy for today and

[509.8s - 513.0s] It will give us whatever we ask it for we can say hey

[513.0s - 516.0s] I want the entry the stop loss to take profit, etc

[516.0s - 518.3s] And I can even place the trades here

[518.3s - 518.9s] So I'll show this later

[518.9s - 524.4s] But I have a skill same thing where I say place my orders and I can place the orders in

[524.6s - 529.2s] One second as many orders as I want straight from cloud code, right?

[529.5s - 536.5s] So now I want to take it from theory that this is really cool. I get it. We can turn any strategy into an agent

[536.9s - 541.9s] But does it actually work? So here is the last 30 days using these agents

[542.2s - 547.4s] This is the value investor and you can actually see their returns. These are real trades that I took in my account and

[548.0s - 552.0s] These are the returns from the value investor from the bunch of different agents that I have

[552.1s - 555.0s] I have an inciting trade insider trader agent. I'll talk about that later

[555.2s - 566.0s] But you can see 25% return 9% 4% 13% 8% a loss here 3% a loss here 15% then 14% gain 15% gain 10% gain

[566.3s - 569.5s] total percent cumulative gain 89% this is over the last

[571.5s - 573.2s] month or two

[573.2s - 579.7s] Now this obviously is just the total cumulative if you were to add all these up, okay, but as you can see

[580.6s - 581.7s] it's

[581.7s - 583.7s] an effective process and

[583.7s - 587.7s] The beauty of this as I'll show later is the simplicity

[588.4s - 592.8s] The amount of time that I spend trading now is pretty much zero

[593.3s - 596.9s] Like I I only spend maybe all I have to do is go forward slash

[600.1s - 602.1s] You just show you real quick

[603.0s - 604.9s] Forward slash vic

[604.9s - 608.1s] That's all I do then this agent runs it does lots and lots and lots of work

[608.6s - 611.4s] Behind the scenes, but I don't have to do it. I don't have to look at a chart

[611.5s - 613.1s] I don't even look at these charts anymore

[613.1s - 614.5s] I'll go ahead and say this later

[614.5s - 618.4s] But I just take the ones that it tells me to take at this point because I built trust with this agents

[619.1s - 621.7s] I didn't just do this from the beginning when we build an agent

[622.1s - 625.5s] We always paper trade it and we we build trust with it over time

[625.8s - 630.0s] We see that it's working then we can start putting some capital behind it and as we get more comfortable

[630.0s - 632.0s] We can put more and more size on right

[632.2s - 635.5s] So that's the process now when you have these agents you can see

[636.1s - 640.6s] You how little time you can spend doing this because they're gonna do all the work for me

[640.9s - 644.4s] They're gonna place the trades for me and my job is just to

[645.1s - 651.5s] Find new strategies do the fun part go and study these different videos go and study these different ideas anything

[651.5s - 658.9s] I can think of and I can turn it into a strategy. So I'll dive into you know more details here in a second

[660.7s - 663.3s] But uh here's just one more quick example

[664.5s - 666.5s] We can take a strategy

[666.7s - 668.1s] that

[668.1s - 670.3s] You know is from somebody else's ideas

[670.7s - 674.1s] Or we can make up our own strategy and just see what happens

[674.4s - 679.9s] So here's a random one that I made recently just to show how simple this is

[681.2s - 688.8s] And I intentionally tried to be vague here because I I wanted the AI agent to have to figure out and use judgment

[689.6s - 691.2s] for the soft criteria

[691.2s - 694.3s] So I said find stocks with an RSI less than 30

[695.1s - 699.2s] And I also want them to be in an uptrend meaning both the 50 and the 200 SMA are positive

[699.5s - 703.0s] And I also want it to be surfing the 50 and the 200 SMA

[703.0s - 704.7s] So I didn't explain what surfing meant

[704.7s - 709.7s] It had to kind of figure out what that was going to be the criteria behind up and I want the 15 200 or close together

[710.1s - 713.9s] Okay, so let's take a look at the strategy and end up calling that strategy

[714.5s - 716.5s] Find the agent here oversold uptrend

[717.3s - 720.9s] We can take a look at some of the criteria that it decided

[721.6s - 725.9s] For the strategy which I thought was pretty amazing actually the criteria came up with

[726.7s - 728.4s] So we have the hard criteria right here

[728.4s - 732.0s] I know this looks maybe complicated for those of you who don't use cloud code or anything

[732.0s - 736.4s] Don't worry. I didn't write this code. Okay, it did it, but we're just going to take a look at

[737.1s - 739.3s] some of the just the criteria so we can see

[740.5s - 742.5s] We're looking for a rising

[742.7s - 749.0s] 50 SMA rising 50 or rising 200 SMA cool, but here's where it gets really interesting the soft criteria

[749.4s - 751.3s] Right. So what is it looking for?

[751.3s - 753.7s] Question does the price surf the 50 and 200?

[754.3s - 756.3s] Well, now it's going to look at

[756.3s - 757.7s] Look at the price

[757.7s - 760.3s] And it's going to look at for choppy. It's going to look for extended

[760.6s - 764.8s] It's going to actually start taking screenshots of this charts and see what's working

[765.1s - 768.9s] Here we have a very complicated question here. It's going to look at the news filings

[768.9s - 771.2s] It's going to look at the price action of the last four weeks

[771.7s - 774.6s] Here, it's looking at the spread over the last two years

[775.9s - 779.3s] In terms of the 15 200 so it's doing all these things that I didn't ask it to do

[779.7s - 782.7s] Right. I just simply said hey, this is what I'm looking for

[783.0s - 787.2s] And it is it went through and created a simple scanner as far as the

[787.6s - 792.4s] Softcrate the hard criteria, but then it's also doing this massive amount of research behind the scenes

[792.8s - 794.8s] Right. So that's a little

[794.8s - 798.5s] preview of how this process works. Now. Let's dive in and I'll uh

[799.3s - 801.3s] I'll kind of break this down a little bit slower

[801.7s - 804.9s] So we can hopefully everybody can understand as we go, but I'll try to keep it

[805.4s - 810.7s] Um, you know, just on pace so that if you guys have any questions, let me know and I'll answer them at the end

[812.8s - 815.3s] All right, so let's dive into just going to check the chat real quick

[816.4s - 818.8s] Okay

[818.8s - 821.1s] Um, yeah, there's some questions that have to be youtube video

[821.1s - 826.1s] You can do this with any kind of video like as long as the cloud code can pretty much download any video

[826.4s - 828.4s] And then it can do it. So yeah, all right cool

[828.4s - 833.2s] So how to build a team of AI trading agents in cloud code without knowing how to code

[833.8s - 838.1s] And we're also going to as I showed, you know watch finding some of tomorrow's trades live

[839.0s - 842.1s] All right, so this is a brand new way to trade AI trading agents

[842.5s - 849.9s] Would that you build in cloud code? This didn't exist 18 months ago, you know, this wasn't a thing like and and a AI agents or llms

[850.2s - 852.2s] They just weren't smart enough

[852.5s - 856.9s] Up until recently there they've hit like this inflation point where now they're so powerful

[857.3s - 859.7s] And this is a skill that you have to learn. This is going to be

[860.1s - 863.7s] 100% the way that people trade in like three to five years

[864.7s - 867.9s] Everybody will be doing this, but you're early that if you're learning this now

[868.9s - 871.0s] Okay, so here's my promise to you

[871.0s - 877.5s] You can build a team of AI trading agents in cloud code that trade for you without you knowing how to code, okay

[878.3s - 879.3s] so

[879.3s - 883.3s] What this feels like when you have this setup, it's like hiring the best

[883.9s - 888.4s] Traders in the world the top professionals that but they're working for you

[888.8s - 890.8s] 24 seven they never get emotional

[891.0s - 894.9s] They're always watching the chart, but you don't have to pay them. You don't have to manage them

[895.4s - 900.1s] Uh, you don't have to do the work. You just you just clone as many of them as you want

[900.6s - 904.7s] As as I just showed, you know, we can find all these amazing traders. They're so generous

[904.7s - 908.3s] They give their strategies out for free. They explain what they do

[909.0s - 912.8s] Like martin luke who was a us investing champion

[913.7s - 915.9s] 1969 return last year

[915.9s - 921.5s] There's a four-hour interview where he explains exactly like how he thinks in his process and we can do the same thing

[921.5s - 924.3s] We can take that turn it into an agent, right?

[924.3s - 927.5s] And now the whole game is how do I get these professional traders

[928.1s - 933.7s] Turned into agents so I can have a roster a team of agents that work for me, okay?

[934.1s - 937.1s] So before there were really only algorithms

[937.7s - 939.7s] But now there's intelligence

[939.7s - 943.8s] Right, the old way is just number crunching following rules

[944.4s - 947.3s] But now we have agents that can read the chart. They can read the news

[947.7s - 951.6s] They can weigh the setups. They can reason out loud and we can actually see what they're saying

[951.7s - 953.7s] It's not it's not a black box

[953.7s - 955.7s] We don't have to you know

[955.7s - 960.9s] Back in the day there was AI trading but it was machine learning. We didn't really know what was happening now

[960.9s - 966.0s] We have large language models. They actually explain with language. What's happening what they're thinking

[967.2s - 968.4s] so

[968.4s - 969.6s] I've uh

[969.6s - 972.1s] I've been doing this for a while. I've as a passion

[972.1s - 977.6s] This has always been a passion of mine actually wrote a thesis in college about modeling financial market choosing mass spring systems

[977.8s - 979.8s] as a robotics engineer by trade

[979.8s - 982.8s] um and just over the past 10 years or longer actually

[983.3s - 984.3s] uh

[984.3s - 986.9s] All the time I would just be coding up different strategies

[986.9s - 990.0s] I've been so fascinated by the idea of coming up with

[990.6s - 992.6s] an algorithm that could

[993.4s - 994.3s] you know

[994.3s - 996.5s] find an edge in the market

[996.5s - 998.5s] And I remember over many years

[998.9s - 1000.9s] oftentimes I'd be on vacation

[1000.9s - 1006.1s] And you know my wife would find me like in the room the hotel room like coding up working on something like this

[1006.5s - 1010.7s] Even though i'm supposed to be all having fun. I'm like, I just can't get away from it. I love this stuff. So

[1012.1s - 1017.5s] You know, this is the game algorithms were around for a very long time and i've been playing with algorithms for so long

[1017.9s - 1023.1s] But the truth about algorithms is that they do work but they're slow and expensive and this is where

[1023.9s - 1031.9s] Billions of dollars and decades of compute have been focused right on maximizing the utility of algorithms

[1032.4s - 1034.4s] So if we come into the game trying to play the algorithm

[1035.7s - 1039.0s] Uh, you know trying to make our own algorithms. It can work

[1039.7s - 1045.0s] It's possible and we can use AI agents to help us make algorithms, but there's a bigger edge now

[1046.0s - 1050.1s] And i'll explain what an algorithm is right now. Just just for those of you who don't know

[1050.5s - 1051.7s] It's basically a rule, right?

[1051.7s - 1056.2s] It's just an if then statement if the price blows is above the moving average

[1056.9s - 1059.8s] Buy it if it goes below it sell it right it's a very simple algorithm

[1060.4s - 1062.4s] So you can see here price goes

[1062.6s - 1064.6s] You know we buy it etc now

[1065.1s - 1068.1s] That's great, but obviously it can only be so smart

[1068.8s - 1072.5s] Sometimes for like this an algorithm like this will get chopped out, right?

[1073.1s - 1076.2s] It's disciplined, but it's blind it only can see so much

[1078.0s - 1079.7s] So a couple of years ago

[1079.7s - 1085.6s] LLMs arrived large language models came onto the scene, right? We have chat gbt clawed etc

[1086.5s - 1089.1s] And i'm sure many of you have done this

[1089.3s - 1092.6s] The first thing I did when chat gbt could take images

[1093.1s - 1096.6s] Is I started throwing images of stocks at it and saying which one should I buy right?

[1097.2s - 1099.2s] I'm sure we've all done that

[1099.3s - 1103.3s] And that was like the first step now obviously that doesn't just really work that well

[1104.1s - 1105.7s] you can't just

[1105.7s - 1107.0s] throw an image

[1107.0s - 1109.7s] of a of a stock chart and hope it hope it's gonna

[1110.1s - 1112.5s] Give you a good return took me a while to figure that out. I tried

[1112.9s - 1114.1s] but then

[1114.1s - 1116.1s] I was like, okay, what if I

[1116.3s - 1122.9s] If I use the api the api came out a little bit a little while after and I was like, let me try to give it many images

[1122.9s - 1126.6s] Let me throw a bunch of data at it. Let me throw a bunch of you know

[1127.4s - 1131.2s] A numerical data and images and see what happens and I spent hundreds of dollars

[1131.7s - 1134.7s] And I couldn't really find an edge and I was like, well, does this not work then?

[1135.3s - 1138.5s] And I just realized I was doing it wrong. This isn't the right way to use

[1139.2s - 1142.9s] AI agents for trading or even chat gbt or anything like that for trading

[1143.7s - 1148.5s] So I was doing it. I was just feeding the agent or the AI

[1149.1s - 1152.6s] I was feeding it numbers price volume indicators

[1153.2s - 1155.2s] I was giving it the same data

[1155.7s - 1157.7s] That an algorithm was seeing

[1157.7s - 1162.4s] So how was I going to expect to get anything new out of it if again, I just mentioned

[1163.0s - 1169.3s] Algorithms have been around for a long time and algorithms already know how to look at price and volume and indicators and things like that

[1169.9s - 1173.1s] So if we just give the same data to chat gbt or took blood

[1173.9s - 1176.6s] Why should we expect there to be a massive edge like that?

[1177.6s - 1178.5s] So

[1178.5s - 1184.0s] I was even you know pacing charts in but at the end of the day even pacing a chart is just it's just a form of the numerical data

[1184.5s - 1186.5s] So I thought is there a better way to do this

[1187.7s - 1189.7s] and then I realized that

[1190.6s - 1195.7s] If we if we treat chat gbt as a calculator, we're not getting much out of it

[1195.7s - 1197.7s] But we need to treat it as an analyst

[1197.7s - 1201.7s] And an analyst is something that makes good discretionary trading decisions

[1202.1s - 1204.4s] It's able to weigh things not just the numbers

[1204.6s - 1206.5s] But it's able to make judgment calls

[1206.5s - 1209.4s] So it reads the morning news and it weighs it against the setup

[1209.8s - 1214.8s] It reads the filing and say what actually changes quarter. It weighs the macro climate before it takes a risk

[1215.1s - 1218.7s] It knows why a stock is moving not just that it's that it is moving

[1219.3s - 1224.5s] It can change it change its mind when the reasons break when it trade becomes invalidated

[1224.9s - 1229.7s] It can say wait it hold on this. Uh, there's no longer fits. Let's let's change it change the strategy, right?

[1230.5s - 1235.7s] So then I realized hey, we need to give it a different level of data to get the most out of this

[1236.5s - 1239.4s] So we have these two worlds, right? We have the technical analysis

[1240.0s - 1242.0s] And we have fundamental analysis

[1242.0s - 1242.8s] You got the quants

[1242.8s - 1247.4s] They're looking at all the numbers and then you got the fundamentals the people that are looking at you know

[1247.6s - 1252.1s] the management team the earnings and the filings things like that and for a long time

[1252.7s - 1254.7s] These were two separate worlds

[1254.7s - 1262.1s] And there was no way to automate the fundamentals and that judgment side so we focused all of our energy on technicals

[1262.9s - 1266.7s] But things have fundamentally changed. We can now automate

[1267.4s - 1270.6s] Both of these worlds and bring them together with AI agents

[1271.9s - 1277.3s] So the first breakthrough I had was when I realized I could take an algorithm

[1278.1s - 1282.6s] The same system that I just showed earlier, but we can add something onto it called a supervisor

[1283.2s - 1287.7s] This is where we add an AI agents at the point the algorithm is triggered

[1288.4s - 1290.4s] We can have a supervisor

[1290.5s - 1291.7s] Study

[1291.7s - 1294.9s] That snapshot and decide hey, is this a good trade or not?

[1295.6s - 1299.6s] Let me look at the movement of the price. Let me go ahead and look at the broader market today

[1299.8s - 1301.7s] Let me go and do some research

[1301.7s - 1307.7s] And then we can grade that setup and say okay, this is actually b plus setup. Maybe I'm going to take it with half size

[1308.9s - 1311.7s] And also on the flip side same algorithms running

[1311.9s - 1317.1s] Normally, it's going to take this trade. We take a snapshot with our supervisor. Now the AI says wait, hold on

[1317.7s - 1320.9s] There's some red flags here that don't like this is a seep setup

[1321.5s - 1323.9s] And now we're just going to skip that trade the algorithm

[1324.4s - 1332.6s] Automatically would have entered it but with a supervisor we can now filter those bad trades and ultimately reduce our risk

[1333.5s - 1337.0s] And increase our performance. Okay, so that was the first breakthrough

[1337.4s - 1341.0s] The next breakthrough was when cloud code made real agents

[1341.4s - 1345.4s] So we go from like a snapshot system, which was just kind of like

[1345.8s - 1350.4s] Can they be you know putting some data into the chat gbt to now we have an agent

[1350.9s - 1352.8s] An agent is able to

[1352.8s - 1354.5s] Not just follow

[1354.5s - 1360.9s] An automated process but make its own decisions. It can think for itself. It can say okay. Let me let me get the chart data

[1360.9s - 1365.1s] Let me now take a screenshot. Let me go and do some research. Let me look at the economic data

[1365.3s - 1368.1s] Let me read the news. Okay. This looks good. Let's place an order now

[1368.7s - 1371.4s] It can do all these different things. It has all these different tools

[1371.9s - 1374.9s] And now we get closer to what a real trader is acting like

[1376.1s - 1378.0s] Okay, and then

[1378.0s - 1383.7s] The breakthrough number three was when we started having these agents not just look at one point in time

[1384.4s - 1387.9s] But start to manage the entire trade the lifetime of that trade

[1388.1s - 1394.8s] So now the agent is constantly monitoring the trade and whenever something happens. It's getting triggered

[1395.2s - 1400.5s] It's reading again doing research again. It's trailing. It stops. It's changing its targets

[1400.8s - 1403.3s] Maybe it's getting out early because it realizes hey

[1403.3s - 1406.7s] There's some red flags here or maybe it extends the profit target because it realized hey

[1406.9s - 1411.3s] This is looking like a great trade. Let's maximize it. So now we have fully managed

[1412.1s - 1417.0s] A trading right so we go from algorithms all the way to here and this is where we are today

[1418.9s - 1421.0s] So this is what they're able to actually read here

[1421.0s - 1423.0s] Just some quick examples and I'll show you some of these later

[1423.4s - 1429.3s] We have as I mentioned like the insider scout one of my favorite agents. It looks up the SEC filings

[1430.1s - 1433.7s] It checks if they're open market buys it studies the CEOs and the board

[1434.1s - 1439.1s] It weighs where they're the size of the buys are meaningful and it does some technical analysis and gives us a grade

[1439.4s - 1442.7s] Value investors I showed earlier holds the 13f filings

[1443.2s - 1447.4s] Tracks what some of the best investors are doing it looks into the company's balance sheet

[1447.8s - 1451.7s] It looks into some of their contracts and it does some first principles analysis

[1452.1s - 1455.3s] And it does some technical analysis and it makes a decision and grades it

[1456.0s - 1457.1s] Then

[1457.1s - 1462.9s] There are other ones that are more technical like martin luke that we have as whole criteria that we can do similar process

[1463.7s - 1465.1s] Okay, so

[1465.1s - 1467.1s] This in the beginning can look

[1467.7s - 1472.0s] Complicated I understand maybe if you're not used to cloud code and you saw the demo that did earlier

[1472.3s - 1474.8s] You're like, well, hold on. This is a lot of a lot of things going on here

[1475.3s - 1477.6s] uh, I don't know if I can do this well

[1478.7s - 1481.6s] If you were to build a lego set and I put all the lego pieces on table

[1482.1s - 1486.7s] You you probably think the same thing like well, how am I supposed to turn that all those pieces into

[1487.4s - 1489.6s] Into something useful, right?

[1489.6s - 1491.5s] And it's really

[1491.5s - 1494.1s] Actually simple the same way you build a lego set

[1494.8s - 1498.9s] You have an end goal. You know what you're trying to build and then you have a manual that says hey

[1498.9s - 1503.3s] Here step one just build this little piece together and then we should keep we keep sticking things together

[1503.9s - 1506.5s] It's the same exact process and in the end

[1507.1s - 1510.2s] We end up with this beautiful skill similar to what I just showed you earlier

[1510.5s - 1513.3s] I like to think of it as a beautiful piece of architecture

[1513.8s - 1518.5s] Something that was complex in pieces. We put it together and it becomes very simple

[1519.2s - 1524.3s] Okay, and useful. So that's all we're doing here. So don't get overwhelmed. It looks like it's a lot of pieces on table

[1525.2s - 1529.0s] There is a manual. Okay. I'm gonna give you the manual and it's really simple

[1529.4s - 1534.1s] And i'll show you what we're trying to build and then you just put the pieces together and it compounds

[1534.1s - 1539.1s] Okay, once you build one thing then it's useful for the next step and you keep adding them together

[1540.0s - 1540.9s] So

[1540.9s - 1544.7s] It really ends up becoming just one command that I run every morning

[1545.1s - 1551.9s] So I sit down and I send my agents out and I say forward slash insider scout forward slash xyz

[1551.9s - 1553.9s] Whatever that agent is that I want to run

[1554.5s - 1556.6s] And that's it. They do the analysis

[1556.9s - 1561.3s] They manage the portfolio and this has been the most consistently profitable

[1561.7s - 1566.7s] That I've ever been as a trader and I spend the least amount of time that I ever have and the best part

[1566.7s - 1571.6s] Is it's so much fun because I get to build these agents and it's like building a lego piece like a lego set

[1572.0s - 1576.1s] It's fun. You have you enjoy building it and once it's done. You have it. You have it forever

[1576.3s - 1578.3s] You don't have to rebuild it every time

[1579.0s - 1582.5s] Okay, so i'll show you some more live. I know that we we did some examples

[1583.8s - 1589.3s] Here's just some other examples sector rotation breakout. This one will study and rank the sectors

[1589.8s - 1592.3s] The top 11 sectors it picks it picks the top three

[1592.9s - 1595.8s] It will study the money flow as of the current date

[1596.3s - 1601.3s] And then it will scan several of the stocks in there does some technical analysis and looks for breakouts

[1601.9s - 1606.4s] And we have this one the valing investor already mentioned love this one and I already talked about a little bit

[1606.4s - 1608.4s] But we look for again

[1608.5s - 1611.5s] things like the pe ratio we look at the

[1612.5s - 1616.5s] Price to book ratio. It looks at these technical analysis and fundamental analysis

[1616.9s - 1623.7s] And then there's a series of questions that soft judgment that the AI uses to actually look through is this company?

[1624.4s - 1626.4s] a

[1626.4s - 1631.3s] Valuable company to purchase and it's just underpriced. Okay, then we have other traders that

[1632.5s - 1634.5s] do things like look up

[1635.1s - 1640.8s] on open insider if you're familiar with open insider, but it's a website where all of the

[1641.6s - 1646.4s] You know, quote unquote insider trades. It's basically the trades where executives are buying their own style

[1647.0s - 1650.8s] They have to post that and we can see exactly what's happening and there's hundreds of them every day

[1651.3s - 1657.0s] And it's it's difficult as a human to go through but we can have an agent go through and actually scrape that data

[1657.5s - 1658.9s] from the website

[1658.9s - 1663.4s] And then it will go and study which ones are the best ones for today. It will study

[1664.2s - 1670.1s] Things like again, it goes through a series of questions. It studies the management team it studies. Okay, if this purchase was made

[1670.7s - 1675.8s] Is this a meaningful purchase? Is it a large person purchase? Was there cluster buys for example?

[1676.2s - 1678.7s] And it does all that analysis for us and gives us

[1679.4s - 1684.7s] A grade and a target and a stop loss and all the criteria to execute that trade

[1685.7s - 1692.2s] I have other agents like the opening range break that looks you can even have agents that look at liquidity as well if you're into

[1692.6s - 1694.6s] You know future trading and things like that

[1695.5s - 1701.1s] So i'll skip this one a little bit, but we're looking for breakout. We can pull the liquidity data agent can study that as well

[1701.1s - 1703.1s] so any kind of indicator any kind of

[1703.9s - 1707.6s] You know data that you want to use there's a way to get it to the agent

[1708.8s - 1710.8s] Okay, so let's dive into the demo

[1711.5s - 1715.7s] Again, I know I spent some time on this but for those of you who missed it. I'll just do a quick example

[1716.0s - 1718.9s] This one's already done, but basically as I showed earlier

[1719.6s - 1722.7s] I'll just run it open up a new cloud code terminal

[1726.8s - 1731.5s] And I'll run the insider scout. Okay

[1732.2s - 1734.4s] And that's all I have to do now. It's going to go through the process

[1734.9s - 1738.5s] Um, I ran this earlier so we can take a look at the end result

[1739.3s - 1741.7s] Takes about it depends on the complexity of the skill

[1742.1s - 1746.4s] Sometimes it could just be let's say it takes five minutes. Sometimes it could take 30 minutes depends on

[1747.3s - 1752.4s] How in depth you want that agent to go into studying and how many you know, um

[1753.3s - 1756.1s] For example in this case it's equities, right? So how many stocks you want to study

[1757.0s - 1760.5s] So if i'm having it scan 2,000 stocks and then we get that down

[1760.5s - 1765.0s] We narrow it down a couple times eventually gets down to 30 stocks. Maybe then I have multiple agents

[1765.7s - 1768.8s] Spawn and do deep dives into all 30 of those stocks

[1769.0s - 1770.5s] Obviously that can take a little bit longer

[1770.5s - 1774.1s] But then once I get it down to let's say two stocks and i'm actually monitoring

[1774.6s - 1779.0s] Those could take you know less than less than a minute to make come to a decision

[1779.0s - 1785.2s] So it's you know, we're narrowing down in the case of equities and then we're you know monitoring closely for two stocks

[1785.6s - 1787.6s] Um or just a few right now if you're

[1787.9s - 1790.8s] Future trading or if you're doing something differently, there's a lot less

[1791.3s - 1794.2s] There's not that whole narrowing process, right? So it could be a bit faster

[1795.7s - 1799.6s] So i'll stop this and we'll just jump over to the end result and we can actually see

[1801.0s - 1803.0s] Some of the trades here that it picked for

[1803.4s - 1804.4s] tomorrow

[1804.4s - 1809.1s] And I like to rank them you can rank them however you want just the beauty of this process you can

[1809.8s - 1814.0s] Customize this as much as you want. You can just like the lego pieces

[1815.2s - 1817.2s] I'll show you how to build a

[1817.2s - 1818.2s] a

[1818.2s - 1821.4s] You know the architecture, but then once you do it a couple of times you're like wait a minute

[1821.7s - 1824.0s] What if I put you know, what if I put the door over here?

[1824.0s - 1827.9s] Or what if I you know change the ceiling or whatever you can do it however you want eventually

[1828.3s - 1832.4s] So I like to look at the expected value of a trade

[1833.0s - 1838.1s] And then I like to also think about what is my potential return and my potential risk and also

[1838.5s - 1841.1s] What is the time horizon? All right? Those are the three factors

[1842.0s - 1846.9s] So some people don't factor in the time horizon, but we have to consider that when we're making a decision

[1847.2s - 1851.0s] So I'd like to look at the expected value per day. This one has the highest expected value

[1851.3s - 1856.8s] So I'll say it's a B tier trade. So I'll just put a smaller size on now. Just do a quick example

[1857.0s - 1860.2s] I'll say place trade your orders and I'm just gonna say

[1861.7s - 1863.1s] Let's do

[1863.1s - 1866.9s] SU and GA and I'll say max risk in this case

[1867.7s - 1870.1s] Since it's a B tier. I'll just say 150 dollars

[1871.3s - 1873.3s] Okay, so that means that my

[1873.3s - 1878.0s] My stop loss would be a risk. We'll be risking 150. That's just a small example. Obviously. I'm just

[1878.7s - 1881.9s] You know doing this as a demo, but okay, so

[1882.5s - 1883.9s] let me

[1883.9s - 1887.0s] Jump to the value investor and then we can actually see

[1888.0s - 1893.2s] The trades as well. So let's go ahead. Here are the insider scout trades

[1894.6s - 1898.6s] Okay, so we can see this one was closed. We can actually see where this one entered

[1898.7s - 1902.0s] This is a this was a live trade. We entered here on this day

[1902.9s - 1905.3s] I really like how it shows. This is the risk ban

[1906.0s - 1910.1s] And again, you can customize this for however you want. We can see exactly why

[1911.7s - 1913.7s] In plain english

[1913.7s - 1915.7s] Why we're taking this trade, right?

[1917.0s - 1920.0s] This is really important like oftentimes here's another example

[1920.6s - 1924.8s] Why the agent entered? This is not some black box, right? This isn't

[1925.7s - 1927.7s] Um, you're not guessing

[1927.8s - 1931.2s] Why it's doing this you can actually read and it helps you to learn also to become a better trader

[1931.2s - 1934.5s] You can actually read all the different reasons why it's entering this trade

[1936.0s - 1938.0s] Five five named insiders bought

[1938.6s - 1942.3s] Every one of them underwater eight consecutive days down. Okay

[1943.5s - 1945.5s] We can see what it graded it as

[1946.7s - 1948.4s] Some more examples here

[1948.4s - 1951.4s] We can see that you can put little annotations on here like this, which is awesome

[1952.0s - 1953.3s] CFO bought

[1953.3s - 1956.0s] underwater

[1956.0s - 1957.3s] private placement

[1957.3s - 1958.9s] price

[1958.9s - 1963.4s] So that's really cool. We can see all this CEO bought at 105 pretty cool 105k here

[1964.3s - 1966.3s] So you get the idea. This was a pass

[1966.3s - 1970.9s] You can see which one's takes okay, so that's how this works. We can actually see

[1972.0s - 1975.0s] All these trades and on the chart and we can see why

[1976.8s - 1980.8s] Why these trades are good trades and so on so forth. We can do that for any kind of agent

[1981.4s - 1986.7s] Okay

[1986.7s - 1991.6s] All right, so i'll keep moving here. I know we did some demos earlier. So i'll keep it moving

[1991.7s - 1998.2s] But hopefully you guys get the point how simple this is you guys if you can do forward slash xyz you can run these agents

[1999.0s - 2000.3s] It's that simple

[2000.3s - 2006.1s] And then the place to order is you saw forward slash place order and you can set that up for any kind of broker as long as there's api

[2007.1s - 2009.1s] So we have the value investor

[2009.8s - 2011.8s] We just have one trade for tomorrow

[2012.3s - 2016.3s] And we can see it gives us the entry the stop the target and things like that

[2016.7s - 2018.7s] So we can we can even place the orders right now

[2019.4s - 2021.4s] And then we have those orders ready to go

[2021.8s - 2025.3s] All right, let's keep moving

[2025.3s - 2028.6s] And for those of you who missed it, this is just a quick example of some of the trades of their past

[2029.2s - 2030.7s] uh month or two

[2030.7s - 2034.1s] Of these different agents. So this is like a live performance log of the agents

[2035.2s - 2037.0s] There's a couple different agents that are working here

[2038.0s - 2042.5s] And total cumulative return if you were to you know, just take the the sum of all the

[2043.2s - 2047.7s] uh, the returns for these agents all right

[2048.9s - 2049.9s] So

[2049.9s - 2054.8s] Here's some quick caveats. You can do this fully automated

[2055.2s - 2059.2s] Or you can totally not do it fully automated. Okay, it's it's up to you how you want to do it

[2059.9s - 2066.9s] You can call it your co-pilot. So for example, we got this narrowed down to one trade here

[2067.5s - 2070.3s] And like a couple B tier trades here

[2071.0s - 2072.0s] Right

[2072.0s - 2074.3s] So as a co-pilot

[2074.3s - 2079.5s] I can use it like that and then I I can make the decision I can go and I can just study those four or five charts now

[2079.6s - 2082.9s] I don't have to spend my day studying a hundred different charts

[2083.3s - 2088.9s] And looking through all these different research research. I can just narrow it down to four or five. So now

[2089.9s - 2092.7s] I can really take get the most out of my attention

[2093.4s - 2095.9s] Right, so it can manage all of the details

[2095.9s - 2099.6s] It can even set up alerts and it can set and ping me when I want to make a decision

[2099.7s - 2103.4s] Maybe we can have that set up so that I can ultimately make the final call

[2103.6s - 2107.2s] So that's what we call a co-pilot agent and I highly recommend that

[2107.7s - 2110.8s] When you're first getting started and obviously we're doing paper trading

[2111.1s - 2118.6s] Co-pilot, we're in the process of making decisions later on as you build more trust with the agent you can increase the autonomy

[2119.6s - 2122.8s] And then again, eventually you can have your agent managing the full trade

[2123.9s - 2125.9s] Or it's making decisions continuously

[2126.8s - 2131.5s] Okay, now this protects your attention your attention is most valuable asset the agent watches

[2132.0s - 2135.9s] The chart for you every second and then when something that matters happens

[2136.3s - 2140.8s] It can message you right so now you can spend your time on the best setups nothing else

[2142.0s - 2144.0s] So we can back test the agent as well

[2145.2s - 2147.2s] There's a couple of ways to do this

[2147.2s - 2149.2s] Some agents like fully fully

[2150.2s - 2155.2s] Agentic agents we just forward test them we paper trade them if they're doing lots and lots of research

[2155.4s - 2157.9s] And we need to forward test it other agents like the supervisor

[2158.2s - 2161.1s] We can completely back test but we have to do it again

[2161.1s - 2167.6s] I have a skill for this the forward slash supervisor skill where we set up the agent in its own little back test sandbox

[2168.2s - 2170.2s] where we can

[2170.3s - 2177.6s] With a reliable system back test even with an agent in a supervisor fashion. Okay, so we can back test them

[2178.3s - 2182.7s] But then we can run them forward on real data. So do you need to be technical?

[2183.6s - 2188.2s] No, as we already showed it's this simple forward slash xyz and that's how you get it running

[2188.6s - 2194.3s] Now you do need to be willing to learn vlog code, right? You do need to be willing to understand

[2195.3s - 2197.1s] you know how

[2197.1s - 2204.3s] How agents works you need to have a learner's mindset, but that's really it. I've taught people who

[2205.0s - 2207.0s] uh one of my friends he

[2207.2s - 2211.4s] He's a police officer and he doesn't really like get on the computer too often

[2212.1s - 2213.2s] So

[2213.2s - 2215.6s] Not only did he have zero vlog code experience

[2216.3s - 2218.2s] He has like very little computer experience

[2218.8s - 2223.6s] But we sat down and for an hour and by the end of that hour he was using cloud code

[2223.6s - 2227.6s] He was making things and now he's building websites doing all kinds of really cool stuff

[2227.8s - 2235.3s] Okay, and anybody can learn this i've people in my in my training programs who are much younger much older

[2235.9s - 2241.2s] Who never touched a line of code before you don't have to know how to code you just got to be willing to jump in

[2241.3s - 2242.4s] Okay

[2242.5s - 2245.4s] All right, so we talked about tomorrow setups. Will this work for me

[2246.1s - 2248.5s] For your broker your pro firm for your rules

[2249.2s - 2251.2s] Yes, so this is how it works

[2251.5s - 2255.9s] Again, you can have these agents completely automated, but you don't have to right?

[2256.4s - 2261.6s] They don't have to place a single trade. They could just find the setups for you and alert you and then you

[2262.3s - 2264.3s] Can go in place to trade yourself

[2264.4s - 2267.9s] But like let's say you're using pro firms right now and you're manually placing the trades

[2268.4s - 2271.3s] You can do the exact same thing except the agent now is going to message you

[2271.9s - 2273.6s] Hey, here's a potentially good trade

[2273.6s - 2275.9s] Do you what do you want to do and you can go place it yourself?

[2275.9s - 2276.0s] Right?

[2276.0s - 2279.2s] So it doesn't have to connect to your broker. It doesn't have to

[2280.1s - 2284.8s] Do this automatically you can just do exactly what you're doing now and use it like a tool the same way

[2284.8s - 2286.8s] You would use some kind of indicator, right?

[2286.8s - 2288.8s] And you can place it yourself now on the flip side

[2289.3s - 2293.0s] You can also have it, you know alert you and some bro

[2293.2s - 2297.6s] I'll talk about this later what some pro firms do allow you to connect with an API through automation

[2297.6s - 2301.3s] So you can do that. But like I said, you can just have an alert if you want

[2302.0s - 2304.4s] That send you something like this. Here's a potential trade

[2305.1s - 2307.1s] And you can get that connected we use

[2307.5s - 2313.5s] Telegram is a really simple to connect and then you can simply get any kind of agent giving you this alert

[2313.8s - 2314.8s] Okay

[2314.8s - 2318.9s] So it doesn't matter who you are if you have a funded account if you're trying to pass challenges

[2319.6s - 2321.6s] It doesn't matter. You can use an agent

[2322.5s - 2327.5s] It may not be some some pro firms allow you to connect through an API and automate it

[2327.9s - 2330.8s] Some of them don't if it doesn't allow you to automate it

[2330.8s - 2334.0s] No problem your agent just messages you and you just place a trade like you're doing now

[2334.1s - 2339.2s] So no big deal. Okay. Now if you manage your own capital if you if you trade your own funds

[2339.9s - 2342.2s] Then you can connect this up to

[2343.0s - 2347.6s] You know, there's no rules basically, right? You can connect it directly to an API have it run automatically

[2348.2s - 2350.2s] All that good stuff. So it just depends

[2350.7s - 2356.2s] What you're using and obviously this can work for anything for futures for options equities crypto forex doesn't matter

[2356.7s - 2363.5s] The idea is we can take any discretionary training method and turn it into an agent whether it's for crypto or for equities whatever

[2366.4s - 2368.2s] all right, so

[2368.2s - 2370.2s] we talked about how to build these agents

[2371.4s - 2372.4s] but

[2372.4s - 2377.6s] The main thing to keep in mind is that it's not just about building one agent one agent is just the start

[2378.5s - 2381.6s] Not sure if you guys are familiar with ray daleo from bridge water

[2381.9s - 2387.7s] It's one of the best hedge fund managers in history and he says the holy grail of investing is

[2388.7s - 2391.8s] Having uncorrelated streams of investments

[2392.4s - 2397.7s] Right so that have a positive return. So the whole idea here is that we need to

[2398.4s - 2403.6s] Find agents that are uncorrelated if we have two trend following agents

[2404.3s - 2405.6s] It's really just like

[2405.6s - 2410.7s] Having one agent that does does trend following right like at the end of the day those are going to move together

[2410.7s - 2412.5s] What we want to do is have

[2412.5s - 2417.8s] These incredible agents, but also have them uncorrelated. So we need to understand

[2418.7s - 2424.3s] Which ones we call then we have a correlation matrix and we can see which agents work best together and we want to pair

[2424.3s - 2428.9s] The ones that work best together and that's how you have diversification in your portfolio

[2429.6s - 2432.3s] And now you can think more for like a portfolio manager

[2433.2s - 2436.4s] When we're trading we're so focused on just one strategy

[2436.5s - 2440.7s] Which makes sense because as a human we can only like become an expert in one strategy

[2441.4s - 2443.3s] but now

[2443.3s - 2447.5s] Because we have this incredible tool and we have these tools these AI agents

[2448.3s - 2454.4s] These agents do all of that nad gritty research and they can dive into the specifics for us

[2455.1s - 2458.9s] So we can focus more on being a coach and not so much the players on the field

[2459.1s - 2466.3s] We can add the best players into our roster and pick the ones that work the best together and build a portfolio as uncorrelated

[2466.7s - 2469.7s] So this is what what it looks like when you build a uncorrelated

[2470.3s - 2472.7s] Portfolio you'll have these different

[2473.5s - 2477.5s] This is an example like one equity curve a second equity curve

[2477.5s - 2482.7s] You have all these different equity curves and you can see how some of them dip the other ones go up

[2483.1s - 2487.1s] And that's what you want you want them to move in opposite directions at different times

[2487.8s - 2490.5s] And on the bottom here you can see what the equity curve looks like

[2491.3s - 2495.2s] When you combine all of them right what the true your true equity curve would look like

[2495.6s - 2498.9s] If you're trading all those at the same time, it would be much much smoother

[2499.3s - 2503.4s] And that's the whole goal of investing. We want to reduce our risk

[2503.5s - 2507.7s] We want to reduce our max drawdown and maintain or improve our returns

[2508.4s - 2512.7s] And you get a very smooth curve. This works great for you know, if you're trading futures

[2513.5s - 2517.9s] You want to have the least amount of drawdown possible obviously with problems things like that

[2518.6s - 2524.3s] But that's true about any investor. We always want to minimize our drawdowns and get a smooth equity curve

[2524.8s - 2530.3s] Okay, and that's how you do it uncorrelated agents. So it doesn't make sense for you to build again

[2531.4s - 2534.7s] A bunch of agents that all do the same thing. We got to make sure they're uncorrelated. All right

[2535.3s - 2538.3s] So with that said, can I show you something? I've been building I took

[2538.8s - 2541.4s] Everything that I just walked you through and put it in one program

[2541.8s - 2546.5s] It's a 30-day four-week program for me and you are going to build your first real agent

[2547.1s - 2550.3s] Live so put it be okay if I showed you what's inside this

[2551.6s - 2554.8s] So it's called the trading agent accelerator

[2555.7s - 2562.2s] Where you build your first trading agent in 30 days. Okay, so here is exactly what we're going to build together

[2563.2s - 2564.7s] We're going to build

[2564.7s - 2566.7s] In week one, we're going to go through

[2566.8s - 2570.0s] The setup process for cloud code for those of you who are new to cloud code

[2570.3s - 2573.9s] I'm going to help you get set up and we're going to find your first edge

[2573.9s - 2576.9s] So we're going to find a simple strategy that has an edge in it

[2577.4s - 2583.3s] Then we're going to in week two. We're going to build the actual agent itself. I'll dive into more details here in a second

[2583.6s - 2588.3s] Week three. We're going to forward test it week four. We're going to automate it and then stack more agents

[2588.3s - 2590.7s] So you have the uncorrelated agent system

[2591.6s - 2593.1s] So as I mentioned

[2593.1s - 2598.2s] The first thing we're going to do is just get you confident in cloud code fluent in cloud code

[2598.7s - 2603.8s] As I told you earlier, I've worked with a lot of people who in one hour they go from knowing nothing to being

[2604.3s - 2607.4s] Confident but in one week, we're going to get you fully up to speed

[2607.9s - 2611.9s] And we're going to start finding your first strategy. Maybe you already have one great

[2611.9s - 2614.4s] We can use that if you want to go and find a strategy

[2614.6s - 2617.1s] You just saw what I did earlier we can find a strategy

[2617.1s - 2621.5s] We can even do some quick back test to determine if that strategy has edge

[2621.9s - 2625.9s] From a purely algorithmic perspective, then we're going to enhance it with agents

[2626.6s - 2629.5s] Okay, so we're going to build and improve the agent

[2629.6s - 2631.6s] So we're going to use the infrastructure

[2631.6s - 2633.9s] Then I'm going to give you just like giving you that lego manual

[2634.5s - 2639.0s] And I'm going to give you the skills that I showed you earlier like forward slash create discretionary agent

[2639.0s - 2640.7s] So you won't have to build all that

[2640.7s - 2644.5s] I'm going to give you the infrastructure so that you can focus on actually making

[2644.9s - 2650.6s] The the actual agents themselves and not so much on all of the behind the scenes and the the engine

[2650.7s - 2655.3s] Right, you're already get a Ferrari that has the engine in it and now you just get to drive it

[2655.3s - 2657.7s] Okay

[2657.7s - 2661.0s] Then we're going to forward test it. Just like I showed you we want to take an agent

[2661.0s - 2663.3s] We want to run it every day. We want to get the results

[2663.3s - 2669.7s] I'm going to show you how to forward test it run it document have the agent journal its own trades and get better automatically

[2670.3s - 2674.7s] So instead of a human having to log our trades and having to see what worked and what didn't work

[2675.1s - 2678.6s] We have an agent that will log its own trades and it will get better and then we'll have

[2679.0s - 2684.0s] An agent that can study all of its trades and co you know what the things that you're doing really well

[2684.4s - 2690.0s] These 10 trades worked really well. This is what you had in common with those trades. These trades didn't work so well

[2690.0s - 2693.2s] Let's get rid of that type of trading and it will self optimize

[2693.9s - 2695.3s] Okay, then we automate it

[2695.3s - 2701.9s] We we can connect it to either an alert system and then you can place a trade or we can connect it directly to a broker

[2702.8s - 2707.1s] Obviously, we're going to start with just like a paper trading to make sure everything is super safe

[2707.9s - 2708.8s] and

[2708.8s - 2712.7s] Then you can have it as automated as you want and that's the main idea. So

[2713.5s - 2716.7s] Then obviously after that we want to stack uncorrelated agents

[2717.2s - 2719.9s] Okay, so it's the 30-day trading accelerator again

[2719.9s - 2722.1s] You're going to get the four-week guided build with me

[2722.4s - 2724.4s] Once you just saw all those all the processes

[2724.7s - 2728.3s] You're going to get the back test harness and all of like I mentioned all of the

[2728.5s - 2731.4s] Infrastructure that I've built you just get to use it right out the gates

[2731.7s - 2736.2s] You're going to get the forward test co-pilot system where you're going to be able to run it every single day

[2736.7s - 2739.8s] Get the data get the journaling get the self improvement process

[2740.2s - 2741.9s] And then the autopilot deployment kit

[2741.9s - 2744.4s] I'm going to show you how to run these on autopilot

[2744.4s - 2749.5s] I'm going to show you how to deploy them how to have them automated whether you want to run them locally or remotely

[2749.6s - 2751.6s] It's up to you. I'm going to show you how to do all of that

[2753.6s - 2756.9s] And also we have some other things that we talk about like prop firm agents

[2757.1s - 2762.7s] This is where we focus we do have like some modules where we focus specifically on prop firms building out strategies

[2762.9s - 2765.1s] Backtesting for prop firms and futures day trading

[2765.4s - 2770.3s] But a lot of people are interested in that so we spent a lot of time building out strategies and agents for that specifically

[2770.7s - 2773.5s] And of course, this is all going to be live. So there's gonna be live calls

[2773.6s - 2779.6s] You're gonna there's also a discord where with a community so you'll be able to chat with all the other people in the community. They're very

[2780.7s - 2785.1s] Helpful it's a great community very positive community. We're all learning together

[2785.5s - 2787.1s] Sharing what we're learning

[2787.1s - 2789.6s] And whenever you have a question you can pop in there ask a question

[2789.7s - 2793.3s] You also ask a question to me and I shoot out videos to people

[2793.7s - 2798.0s] Asynchronously, then we have synchronous calls as well where we can come in like a zoom call like this

[2798.5s - 2801.0s] And we we do a teaching and I get answer questions

[2801.8s - 2803.9s] And then also we're going to cover the uncorrelated stack and roadmap

[2804.3s - 2808.5s] We're we're going to cover to make sure that you have the agents that you're building are uncorrelated

[2808.5s - 2811.3s] Right because we want to pair the best ones that play together

[2812.2s - 2814.2s] Alright, so that's everything you're going to get

[2814.2s - 2819.8s] 30-day trading accelerator the backtest harness forward test copilot system autopilot deployment system

[2820.2s - 2824.1s] Propped from agents building live with me and the uncorrelated stacking roadmap

[2824.9s - 2827.4s] The normal price for this is two thousand dollars

[2828.2s - 2830.8s] You get to build your first AI trading agent in 30 days

[2831.7s - 2833.7s] right now the price is

[2834.8s - 2837.5s] $997 and i'll put the

[2839.3s - 2842.7s] The link here the link for this it's a special offer

[2842.7s - 2845.3s] So you got to go to the correct link i'll put it in the chat

[2845.9s - 2848.6s] The link is not forward slash go actually

[2849.3s - 2853.9s] it's forward slash go

[2853.9s - 2855.9s] question mark v equals

[2855.9s - 2860.2s] 0 9 0 3 because today's September 3rd v goes here i put it in the chat so

[2860.9s - 2863.8s] It's there you can see the link forward slash go

[2867.3s - 2869.1s] question mark

[2869.1s - 2872.5s] v equals 0 9 0 3 it's in the chat alpha agents.ai for such go, okay

[2873.4s - 2874.7s] Some quick

[2874.7s - 2876.5s] Questions that I want to answer

[2876.5s - 2879.6s] I know that there's some questions in the chat so i'll go through that in a second

[2880.4s - 2883.5s] But let me just um cover any questions right now

[2884.2s - 2886.2s] Do I need to know how to code? No

[2886.9s - 2889.9s] You just need to be willing to follow the process

[2890.7s - 2892.7s] You need to be willing to learn

[2893.3s - 2894.8s] Put on your learner's hat

[2894.8s - 2900.4s] But that's about it again as i mentioned i've taken people who know nothing about cloud code and learned this pretty quickly

[2901.1s - 2903.1s] What if my pro firm doesn't allow automation?

[2903.3s - 2907.4s] Well, you don't have to automate it again. You could just get the alerts use it like a tool like an indicator

[2907.8s - 2909.8s] And you can place your trays like that

[2910.4s - 2912.9s] How do I know the agent actually work well for one

[2913.7s - 2916.2s] Don't don't trust the agent right away. That's not the idea

[2916.6s - 2922.3s] We're gonna back test the agent. We're gonna get real data and then we're gonna forward test the agent and you're gonna have the copilot system

[2922.5s - 2924.5s] So that before you risk a dollar

[2924.8s - 2928.4s] You're gonna be proving the agent to yourself, right? You're gonna actually see it running

[2928.4s - 2931.0s] You're gonna actually see it placing trades or you know paper trades

[2931.4s - 2934.9s] And you're gonna build trust with it over time what happens after 30 days

[2935.1s - 2936.5s] You get to keep everything okay?

[2936.5s - 2940.3s] You get to keep all the all the training you get to keep all the code that you made all the all this up

[2940.5s - 2942.6s] It's all saying on your computer, which is the cool part

[2943.4s - 2945.4s] throughout this process

[2945.4s - 2949.9s] Most people will come on here and they will learn so much about how to build

[2950.7s - 2955.0s] All these different things that if like right now you might be paying for different services

[2955.3s - 2959.8s] Many people end up turning off so many services where they they pretty much make back

[2960.2s - 2963.5s] They make back the price of the program just in all the things that they turn off

[2963.8s - 2968.7s] Because you're gonna learn how to build so much if there's indicators that you're paying for you learn how to build in two seconds

[2969.0s - 2971.3s] If there's certain you know data streams or whatever

[2971.7s - 2976.7s] It becomes once you unlock this ability with cloud code you can make whatever you want

[2976.7s - 2983.6s] So that's a really fun added bonus of this is that you're gonna really learn so much and get really proficient

[2983.9s - 2988.1s] At using cloud code and this is the future. This is the skill that everybody needs to learn

[2988.9s - 2992.0s] No matter what hands down for trading for for for anything in life

[2992.5s - 2997.5s] You learning this is gonna 10x your productivity. Okay. Is this a subscription? No, it's a one-time payment

[2998.4s - 3000.1s] all right, so

[3000.1s - 3002.2s] Here's the main idea stop staring at charts

[3003.0s - 3008.1s] Okay, build a team that trades for you. You spent years trading by hand glued to the screen

[3008.7s - 3010.7s] Fighting your own emotions. Okay. I know I have

[3011.5s - 3015.4s] This removes all that no more emotional trading no more looking at the screens

[3016.3s - 3022.7s] Basically, you don't even have to worry about the trading anymore. You're focused on building the AI trading team the fun part

[3023.0s - 3025.8s] Okay, they're gonna do the watching and the reasoning and the work for you

[3026.2s - 3030.5s] But you get to do the fun part you get to do the exploring the research and development and building the agents

[3031.5s - 3033.0s] Okay

[3033.0s - 3035.0s] So that's what you're gonna do in 30 days now

[3035.3s - 3037.5s] The whole idea here is we want to stack

[3038.1s - 3041.2s] The next one and the next one we want to build an agent team

[3041.7s - 3046.5s] And now you can think of yourself as a fund manager not just a trader, but you're building a portfolio, right?

[3046.8s - 3051.6s] So go ahead. You can get access right now. Again the link here. I put in the chat

[3052.5s - 3054.5s] I'll just zoom in on it real quick

[3054.6s - 3058.5s] Alpha agents calm. Sorry alpha agents.ai forward slash go

[3059.5s - 3062.7s] Question mark v equals 0 9 0 3. It's in the chat

[3063.3s - 3067.0s] So you can jump in there 0 9 0 3 is for September 3rd

[3068.1s - 3069.9s] All right

[3070.0s - 3072.0s] Let me go ahead and read through the questions

[3075.5s - 3079.4s] And feel free to add more questions in there. Okay, so we had a question earlier

[3080.2s - 3083.6s] Do you have to use a youtube video as I was showing earlier with youtube now you can use

[3085.2s - 3094.2s] You can use you know any kind of video as long as you can download it. You're good. Okay. Okay, so it said

[3095.5s - 3101.5s] We have so much say we'll be helpful if we have a working session with you building agents to place trades from youtube video

[3101.6s - 3105.1s] Hands-on session. Well, that's exactly what the agent accelerator is

[3105.5s - 3110.0s] You get hands-on sessions with me where i'm going to walk you through literally building this step-by-step

[3110.3s - 3115.3s] I'm going to show you how it was built to so i'm going to show you like i'm going to give you the Ferrari to use

[3115.9s - 3119.6s] And if it's like hey if you just want to use Ferrari great, but then i'm also going to show you like here

[3119.6s - 3121.9s] Here's what's underneath the hood. Here's how this actually works

[3121.9s - 3124.3s] Here's how I built the engine if you're interested in that

[3124.8s - 3128.0s] And the good thing about knowing how the engine was built was then you can be like well, you know

[3128.0s - 3130.0s] I kind of want to customize my car

[3130.1s - 3134.5s] Well, now that you know how it was built, you can do that so you're going to become an expert in cloud code essentially

[3134.5s - 3137.5s] You'll be you'll know so much more than anybody

[3138.2s - 3141.1s] Guaranteed you'll be like top 1% of AI agent

[3141.9s - 3143.7s] Automation expert

[3143.7s - 3147.6s] Because and you're going to learn it through the process of automating your agents for trading

[3148.0s - 3152.5s] Okay, and it's going to be easy. I'm going to give you the lego manual. I'm going to give you the steps

[3153.3s - 3157.5s] So it's it's going to be simple. I'm going to keep it and you're going to learn one step at a time

[3157.9s - 3162.3s] So we go through like lesson number one we keep it really simple and we slowly add a little bit more

[3162.3s - 3165.5s] But it's all building on top of each other so it never feels overwhelming

[3165.9s - 3168.9s] So how do you manage the cost of the agents are running through cloud?

[3169.9s - 3171.9s] And trading view API full-time

[3172.7s - 3174.7s] Well, so

[3174.7s - 3176.7s] We use for example like what I showed here

[3177.6s - 3179.6s] This is a free

[3180.5s - 3182.5s] trading view

[3182.5s - 3185.7s] Trade view chart setup. So this is completely free trading view itself here

[3186.6s - 3188.5s] the lightweight charts is free

[3188.5s - 3194.6s] And then I have a cloud code subscription. So I recommend you just get a subscription. There's a $20 version when which might be enough for you

[3194.6s - 3196.6s] There's higher tiers, whatever

[3196.6s - 3201.3s] And then you just you bay monthly subscription. So I never have to pay extra or anything like that

[3201.7s - 3203.7s] It's more than enough

[3203.7s - 3204.6s] um

[3204.6s - 3209.0s] And I just run my subscription you guys would be great with even just starting with a $20 subscription

[3209.3s - 3213.0s] And later on if you have lots of agents maybe you bump it up to a higher tier

[3213.5s - 3215.5s] But that's all you really need just a subscription

[3215.6s - 3220.4s] You don't have to worry about like the agents going and spending a budget or anything because it's again

[3220.4s - 3222.4s] It can't go more than your subscription amount

[3223.4s - 3225.0s] Okay

[3225.0s - 3229.6s] Can the system use futures data real-time and making decisions? Yes, absolutely

[3230.3s - 3234.7s] So we can absolutely use futures data. We have agents that use future data. We have agents

[3234.7s - 3238.1s] I'm going to show you how to build the automated trading system that does real-time trading

[3238.6s - 3243.7s] Um, you can do intraday trading you can trade, you know, as small of a time period as you want

[3244.9s - 3248.7s] Uh, the tighter you go in time frame the more algorithms you would rely on but then you can have

[3248.7s - 3254.7s] Supervisors on top of that process. So I'm going to dive into all of that. It's really what you want to make out of it

[3255.8s - 3260.4s] In the program we go through an entire series on a what we call the backtest lab

[3261.0s - 3264.7s] Where I show we have an agent system that can backtest any strategy

[3265.2s - 3268.2s] Same way we did here. We pulled a strategy and we backtest it

[3268.2s - 3271.3s] So purely algorithmic which is great for futures and things like that

[3271.6s - 3273.5s] So you're going to get that whole process

[3273.5s - 3277.1s] But then we also show how to build the discretionary agents, which isn't just algorithms

[3277.1s - 3282.8s] But also has the agent to glare on top of it. Okay, how do you connect it to a broker?

[3283.7s - 3285.3s] I'm going to show you all of this

[3285.3s - 3290.7s] But it's the answer to that question is really like how do you get clog code to use an api?

[3291.1s - 3295.4s] So it's like the very first thing I teach you is here's how we get clog code to build

[3295.9s - 3300.1s] Tools for us and I do a whole lesson on just building any kind of tool

[3300.7s - 3304.9s] And you could think of anything you can say, okay, well, I want to connect clog code to

[3306.6s - 3312.3s] Gemini's nano banana image generator and I want to tell clog code. I want a picture of a bicycle and then

[3313.4s - 3316.2s] All of a sudden it gives me a picture of my school very simple project

[3316.2s - 3320.9s] But we do you know we can make these really simple projects where you learn how to connect to any kind of API

[3321.7s - 3325.1s] And then from there we're like, okay, same concept applies. How do I connect to a broker?

[3325.4s - 3330.5s] We get the API then we just run some tests and we can see we can place different orders

[3330.6s - 3333.0s] It's very simple. You just build it up slowly

[3333.0s - 3336.1s] And I have an agent that will help you build any kind of tool

[3336.6s - 3338.8s] Okay, where all you got to do is just tell clog code what you want

[3339.2s - 3343.5s] The agent will ask you a bunch of questions and it's designed to pull out exactly what you want out of it

[3343.9s - 3346.4s] And it asks you questions where you're kind of just like multiple multiple choice

[3346.4s - 3349.0s] You can answer them and then it builds it for you

[3350.1s - 3352.8s] Okay, are the agents you're speaking of in the AI floor?

[3353.2s - 3356.8s] No, the AI trading floor was designed for back testing

[3357.5s - 3361.2s] So the AI trading floor is a back testing system for algorithms

[3362.3s - 3366.1s] Right, this is for agent trading. This is the next level

[3366.6s - 3369.3s] If algorithmic trading then we have agent trading

[3369.9s - 3371.5s] so this is like

[3371.5s - 3374.8s] More advanced right the AI trading floor was built mostly for

[3376.1s - 3378.3s] Again, just basic back testing

[3379.0s - 3382.3s] This system is we have advanced back testing

[3383.0s - 3387.6s] And we have agent trading which is where we take algorithms and we put agents on top of it

[3390.4s - 3395.9s] Okay, so somebody said scott said an mcp is used to connect clog to stock for extra future data

[3396.3s - 3401.0s] We actually don't use any mcp's we say no no to mcp's mcp's are

[3403.1s - 3405.1s] Extremely

[3405.1s - 3407.1s] context inefficient

[3407.8s - 3409.9s] So we built our own set of

[3409.9s - 3414.6s] Systems that pull data in extremely efficient ways so that we don't waste our tokens

[3414.6s - 3417.8s] We don't spend our tokens on just blasting

[3418.9s - 3422.3s] You know things that we don't need so we I teach you how to build

[3423.6s - 3427.9s] In the right way a lot of this is about here's the right way to

[3428.9s - 3432.7s] efficiently run clog code here's the most effective patterns and through my

[3433.3s - 3439.5s] 10 15 years of software development I'm able to bring that to the table so you get the best practices right about the gate

[3440.4s - 3445.1s] Okay, do you have any back test or walk forward results from your strategies if you do share those

[3445.1s - 3448.6s] How do you take on risk? Yeah, so I shared those earlier to some quick examples, right?

[3450.0s - 3452.4s] These are these are these are live trades that over the past

[3453.8s - 3459.6s] One or two months. This is just from different agents the VIC agent the value investment thing like that

[3460.6s - 3462.4s] Um, yeah, so

[3462.4s - 3465.9s] How do I how do I take on risk? I slowly increase the size

[3466.3s - 3469.1s] So you start with like when I first started using these agents

[3469.5s - 3472.6s] I would put on let's say, I don't know half a percent of the account

[3472.7s - 3476.0s] Not even I would start with just pure paper trading just see if they work

[3476.5s - 3481.7s] Then once I started seeing good results is occasionally put a little bit more size on let me put more size on so dip each agent

[3481.8s - 3484.1s] You can give different size too, right?

[3485.2s - 3487.2s] Once you get really comfortable with an agent

[3487.5s - 3490.9s] You know, you can you can put more size on and you can do less due diligence

[3490.9s - 3494.2s] So now like with the value investor, I pretty much do zero due diligence

[3494.6s - 3499.0s] Like the truth is I just run it and I say place the orders on the best ones and I don't even look at it

[3499.5s - 3500.3s] Um

[3500.3s - 3506.2s] Sometimes I'll place a trade and I won't look at it for like a week or two and I'll be like wow that thing's working really great

[3506.3s - 3510.7s] You know, I mean should I take some profit? Um, and yeah, it's a pretty cool feeling to be honest

[3511.6s - 3516.0s] All right. Um, how do you figure out the strategy are not correlated? So what we do with this

[3516.7s - 3519.9s] To figure out if it's strategies correlated what we need is the is a trade log

[3520.0s - 3523.0s] So again, I'm going to show you guys how to build the trade log

[3523.5s - 3527.5s] In the uncorrelated stacking roadmap and in the you know forward testing and autopilot department

[3527.7s - 3528.7s] We're gonna

[3528.7s - 3534.2s] One of the steps is we actually have the agent tracking its own traits. So every single day

[3534.4s - 3538.7s] It's taking it's taking stock of its trades. It's documenting and then it's journaling

[3539.1s - 3540.2s] Right

[3540.2s - 3544.0s] And then we're going to basically be able to get a p&l curve or an equity curve for that agent

[3544.4s - 3547.2s] And then we have multiple agents that have their own equity curves

[3547.5s - 3552.5s] And then we can put all those equity curves together and we can create our correlation matrix and we can see which ones go together

[3555.3s - 3560.3s] All right, uh, these classes are Wednesday nights for the next four weeks. How long is each class?

[3560.5s - 3562.5s] Yes, we do Wednesday night at 5 p.m. Eastern

[3562.5s - 3564.5s] Um, it's all recorded obviously

[3564.5s - 3568.3s] Uh, the classes are like normally an hour, but you have all of the recorded classes

[3568.7s - 3569.9s] um, and

[3569.9s - 3574.8s] You have more than just classes. You also have the lessons so I take time to build out the lessons in a way where they're like

[3575.3s - 3576.1s] um

[3579.3s - 3582.9s] To go through this tutorial and you can ask me in the discord. Hey, I need help with xyz

[3583.4s - 3588.4s] And I can shoot uh loom videos like recorded videos that I can send so we have asynchronous communication

[3588.9s - 3591.3s] To make it effective and useful for everybody

[3591.9s - 3594.7s] Because other people can see oh you asked this question about I had the same question

[3594.8s - 3597.6s] So we kind of do it like that and then we have the one call a week

[3598.0s - 3600.0s] Where you can kind of ask questions in real time

[3600.2s - 3603.1s] So I normally go through a lesson and then ask questions in real time

[3603.5s - 3604.7s] But again

[3604.7s - 3608.6s] There's recorded calls and we have the discord so you can always ask questions really whenever you want

[3609.0s - 3614.1s] In the discord other people will answer you I just you know again everybody supports each other so like as soon as you ask a question

[3614.4s - 3616.7s] There's probably going to be somebody that answers it anyways

[3616.7s - 3621.3s] Um, but then there's specific places where you can ask me questions and I'll send loom videos

[3622.4s - 3629.4s] Okay, but do we have access to the skill and agents you built so far the 30-day class will teach us how to use those and build new ones

[3630.5s - 3632.5s] So i'm going to give you

[3633.0s - 3636.8s] Some of the skills the main skills that you're going to need for to do this

[3637.3s - 3640.2s] So there's a lot of skills that I have, but I don't want to overwhelm you

[3640.4s - 3642.0s] I'm going to give you the ones that I talked about here

[3642.0s - 3643.9s] Like I'm going to give you the Ferrari

[3643.9s - 3651.0s] Right, I'm going to give you the infrastructure for you to do the back testing for you to build a discretionary agents for you to deploy it

[3651.7s - 3653.7s] Live for it to do the auto

[3654.2s - 3658.6s] Auto journal loop and improving itself. Okay, so when does it begin?

[3659.7s - 3661.7s] Uh, you can join now so do you

[3663.0s - 3665.0s] All right

[3665.0s - 3667.0s] Will I have access to future class videos?

[3667.7s - 3669.7s] No, so it's a 30-day program

[3669.7s - 3676.1s] And then that's it like you have access for the 30 days you get access to all everything that you build if you want to continue

[3676.7s - 3685.1s] Staying in the program then there's ways to continue, but what this is for getting you building your first AI trading agent in 30 days

[3685.7s - 3688.6s] So this is focused more on like we want to get you moving right away

[3689.0s - 3691.1s] Okay, this we want to see you building that agent

[3691.5s - 3695.3s] We don't want it to take you know six months. We wanted to see you do it in four weeks

[3695.5s - 3699.6s] So you can get up and running you know how to do this in the shortest amount of time possible

[3701.4s - 3703.4s] All right

[3703.6s - 3706.4s] Cool. So again, I'll drop that link one more time

[3707.6s - 3709.6s] in the chat

[3710.2s - 3712.2s] Appreciate all the great questions

[3712.2s - 3714.2s] If you have any other questions for me, let me know

[3714.7s - 3720.0s] And again, so it's 30-day program. We're going to go through every week. You'll be able to get access to

[3721.0s - 3726.0s] Me and you'll be able to ask me any questions the discord you will get all the trainings for this

[3726.7s - 3728.6s] And yeah, again, we're going to go through

[3729.1s - 3731.4s] Just one more time. I'll go through all the things that you're going to learn

[3739.1s - 3744.5s] So 30 days where you go through each of the steps where we build out the back test harness

[3744.9s - 3747.0s] You're going to learn how to build the supervisor

[3747.0s - 3749.2s] So I kind of talked I touched on the supervisor earlier

[3749.3s - 3756.3s] But you do get a full lesson on and the skill on how to build a supervisor where you have an an algorithm plus the supervisor

[3756.8s - 3759.5s] Right here to learn how to get the you'll get the back test lab

[3759.6s - 3762.6s] We will learn how to fully back test any strategy

[3762.9s - 3769.2s] Simply grab a youtube video drop it in and the back test system will start cranking finding algorithms at work

[3769.5s - 3772.4s] Then we're going to upgrade those algorithms with

[3774.2s - 3776.0s] Uh with agents

[3776.0s - 3780.4s] So we're going to turn these into discretionary trading agents. We're going to forward test them

[3780.9s - 3784.2s] We call this a copilot system. You'll use those agents every day. They're going to

[3785.2s - 3789.6s] Track themselves and they're going to journal their trades. You'll get a dashboard for that

[3789.6s - 3792.5s] You'll get to see all the agents and their trading systems

[3793.2s - 3797.2s] And the performance then from there will deploy those live

[3797.7s - 3801.7s] So you'll be able to automate that either remotely

[3803.0s - 3805.7s] Or locally so you'll be able to wherever you want to keep them

[3805.7s - 3808.9s] You can do that and I'll walk through the pros and cons of doing it remotely or locally

[3809.6s - 3812.1s] And yeah, so then you'll have your entire system and then we want to stack them

[3812.1s - 3816.9s] Okay, we also have the prop firm agents. We're going to focus specifically for the section where we talk about prop firms

[3817.0s - 3821.0s] We can learn all of that and you get the back test engines really great for that

[3821.7s - 3827.1s] Okay, again building live with me uncorrelated stacking roadmap once we have the journals of all of our agents

[3827.3s - 3830.9s] you'll be able to see them and uh see their

[3831.6s - 3834.1s] Equity curves and we'll figure out the best pairings for those

[3834.9s - 3839.3s] So all right guys, that's pretty much it. That's everything you're getting get it now again normal price 2000

[3839.3s - 3842.4s] You can get it now for 997 $7 just go to

[3843.3s - 3850.9s] Again, I put in the chat alpha agents.ai for just go question mark v equals 0 9 0 3 and this is the special code for

[3851.5s - 3856.5s] Today, okay, so um again if you go to this length later, you'll see the 2k price

[3856.9s - 3858.9s] Um, so grab it while you can

[3859.6s - 3863.6s] Would be excited to see you guys in there. I love this topic very exciting

[3864.1s - 3867.3s] The community and the discord's amazing a lot of wonderful people in there

[3867.3s - 3872.0s] So excited to see you guys in there grab it now and i'll talk to you soon


---

## Clean Transcript

So today we're going to be talking about how to build a team of AI trading agents in cloud code and it doesn't matter You don't have to worry about how to you don't have to know how to clip code or anything like that But first I want to show you just some practical examples. I want to dive into some, you know not just the theory, but how this actually works and What I wanted to show you guys today was how to build discretionary trading agents so you might be familiar with let's say algorithms and things like that and Algorithms as we'll talk about in a second are really just you know kind of if then statements Excuse me. I'm my my mic real quick But it's a set of conditions that you can program and if you can program something well, then somebody has Probably used compute to already figure out what that edges, right? So what we're looking for is edge that You can't just have a lot of computers to figure out for you, right? So that's kind of what we're going to focus on. How do we add discretion into our trading? So let's dive in. I'm going to give a real example now and I like looking at these different YouTube videos with with like chart fanatics where you have these Experience traders who have a proven strategy that they share everything that they talk about this share their entire method, right? So this is a great place to start. So let me just show a quick example What we can do is grab let me just pause this Okay, we can grab this video where he explains his entire strategy and again this this could work for Any type of trader any type of strategy you can simply go find a YouTube video of course a book doesn't matter I'm just gonna grab the YouTube link right here. Okay now. I'm gonna open up a new session blog code And I'll close this Get a little bit cleaner I'll zoom in a little bit. All right. So I'm gonna do I'm gonna do the skill that I call study strategy and a skill a cloud code skill is Basically where we take an entire process a process where maybe there's lots of Steps in that process. There might be Python scripts or code in that process that again cloud code is gonna help us write that We don't have to write it. But the point is there's a set of instructions That we package into a skill and that skill is Really a set of files as I mentioned and we can run that skill whenever we want with this simple command forward slash The name of the skill in this case the name of the skill is study strategy and the input I'm just gonna drop this YouTube video now what this skill is designed to do is it's gonna go and pull that YouTube video It's gonna download the video Download the transcript then it's gonna take hundreds of screenshots of the video It's gonna study all those screenshots and study the strategy and then it's gonna turn that into a set of files That will be the strategy files. Okay, so this is gonna run for a little bit But I ran this before the call just so we have it ready to go and here's the result. So I'll pause this one This is Basically what happened it goes through it does a lot of work It studies all the different files it it studies through again all these different images and it writes the final set of instructions So here's the final set we can see the frames see all the images that it looked at Hundreds of images studying this video We can see The overview of the strategy. So let's look at this real quick. Just pull this over to make it a little bit easier to read Okay, so here's what he trades Why the method looks the way it does the big picture model? So now we have the entire strategy broken down now We aren't gonna go and read all this and study the strategy the point is to create a set of instructions That now cloud code can go and use this strategy for us So now we have this strategy made as far as all the details Right, and you can see there's many many files there's 17 files explaining the entire strategy in detail now What we can do is we're gonna do the same process. We're gonna open up a new cloud code and We're going to Run an agent that I call forward slash create Create discretionary agent and then I'm gonna simply point at the strategy that we chose Gave it. Okay. Okay, and now it's gonna get to work Making a discretionary agent that trades that strategy now this process took me a very long time to build To make it very simple and easy But the cool thing is once it's packaged like this you can simply just download the package and use it yourself So that's a really cool thing about cloud code Once all of the process is boiled down into a clean set of instructions Anyone can then use it easily so It's now gonna go and create a trading agent that will model that strategy now the steps of that process I won't get into too much detail here because it does take a bit of explaining But essentially what it does it's gonna read all these files and turn that strategy Into a set of criteria if you think about any trading strategy to really a set of criteria Now there's hard criteria and soft criteria Hard criteria is simply criteria that we can program with computer like Enter this trade if the RSI is below third hard criteria. There's no judgment required The soft criteria is really where most of the edges because it requires discretion and judgment So it will determine what's hard criteria and what's soft criteria and then we'll focus a lot of its intention on trying to solve the problem of how do you determine the soft criteria and that requires The AI agent doing lots of research Studying more than just the numbers, but the words right it will go and do research on the actual Asset itself if it's at stock or equities it will go and study the company study the management team study Whatever it needs to do to make the judgment for the criteria that was set So we'll go through that process and eventually we'll come up with a decision for us And here's just going through it's building it out. I'm gonna skip this process for now and just show you one that's already built out So here is one of my favorites this is Monish Pabrai and he's a Great investor he follows kind of like a strategy similar to a Warren Buffett if you will value investor so this is gonna be an example that's more of a swing trading example The other one that I was just showing here. This is more of a prop firm Style, you know futures example, so it really can work for whatever type of trading strategy you have But let me jump here to this one now same process. I grab it grab the YouTube link I go in here. I do the study strategy. We get a strategy folder. I go in and create discretionary agent and Then I can run that agent every day and I'll dive into more details later So I'll explain this but for now. I just want to show this agent Actually running see if I have it open somewhere. Yeah, here it is. Okay, the value investor Okay, so the value investor is running right now. We have and I'll show this in more detail later. We have a couple options that it's given us or potential trades for tomorrow and again I'll do this in more detail later, but it comes up with a full report for us. We can see exactly Why it's suggesting entering these trades? It's following the full criteria. We can see any yellow flags red flags why you know again this is the best trade for based on the strategy for today and It will give us whatever we ask it for we can say hey I want the entry the stop loss to take profit, etc And I can even place the trades here So I'll show this later But I have a skill same thing where I say place my orders and I can place the orders in One second as many orders as I want straight from cloud code, right? So now I want to take it from theory that this is really cool. I get it. We can turn any strategy into an agent But does it actually work? So here is the last 30 days using these agents This is the value investor and you can actually see their returns. These are real trades that I took in my account and These are the returns from the value investor from the bunch of different agents that I have I have an inciting trade insider trader agent. I'll talk about that later But you can see 25% return 9% 4% 13% 8% a loss here 3% a loss here 15% then 14% gain 15% gain 10% gain total percent cumulative gain 89% this is over the last month or two Now this obviously is just the total cumulative if you were to add all these up, okay, but as you can see it's an effective process and The beauty of this as I'll show later is the simplicity The amount of time that I spend trading now is pretty much zero Like I I only spend maybe all I have to do is go forward slash You just show you real quick Forward slash vic That's all I do then this agent runs it does lots and lots and lots of work Behind the scenes, but I don't have to do it. I don't have to look at a chart I don't even look at these charts anymore I'll go ahead and say this later But I just take the ones that it tells me to take at this point because I built trust with this agents I didn't just do this from the beginning when we build an agent We always paper trade it and we we build trust with it over time We see that it's working then we can start putting some capital behind it and as we get more comfortable We can put more and more size on right So that's the process now when you have these agents you can see You how little time you can spend doing this because they're gonna do all the work for me They're gonna place the trades for me and my job is just to Find new strategies do the fun part go and study these different videos go and study these different ideas anything I can think of and I can turn it into a strategy. So I'll dive into you know more details here in a second But uh here's just one more quick example We can take a strategy that You know is from somebody else's ideas Or we can make up our own strategy and just see what happens So here's a random one that I made recently just to show how simple this is And I intentionally tried to be vague here because I I wanted the AI agent to have to figure out and use judgment for the soft criteria So I said find stocks with an RSI less than 30 And I also want them to be in an uptrend meaning both the 50 and the 200 SMA are positive And I also want it to be surfing the 50 and the 200 SMA So I didn't explain what surfing meant It had to kind of figure out what that was going to be the criteria behind up and I want the 15 200 or close together Okay, so let's take a look at the strategy and end up calling that strategy Find the agent here oversold uptrend We can take a look at some of the criteria that it decided For the strategy which I thought was pretty amazing actually the criteria came up with So we have the hard criteria right here I know this looks maybe complicated for those of you who don't use cloud code or anything Don't worry. I didn't write this code. Okay, it did it, but we're just going to take a look at some of the just the criteria so we can see We're looking for a rising 50 SMA rising 50 or rising 200 SMA cool, but here's where it gets really interesting the soft criteria Right. So what is it looking for? Question does the price surf the 50 and 200? Well, now it's going to look at Look at the price And it's going to look at for choppy. It's going to look for extended It's going to actually start taking screenshots of this charts and see what's working Here we have a very complicated question here. It's going to look at the news filings It's going to look at the price action of the last four weeks Here, it's looking at the spread over the last two years In terms of the 15 200 so it's doing all these things that I didn't ask it to do Right. I just simply said hey, this is what I'm looking for And it is it went through and created a simple scanner as far as the Softcrate the hard criteria, but then it's also doing this massive amount of research behind the scenes Right. So that's a little preview of how this process works. Now. Let's dive in and I'll uh I'll kind of break this down a little bit slower So we can hopefully everybody can understand as we go, but I'll try to keep it Um, you know, just on pace so that if you guys have any questions, let me know and I'll answer them at the end All right, so let's dive into just going to check the chat real quick Okay Um, yeah, there's some questions that have to be youtube video You can do this with any kind of video like as long as the cloud code can pretty much download any video And then it can do it. So yeah, all right cool So how to build a team of AI trading agents in cloud code without knowing how to code And we're also going to as I showed, you know watch finding some of tomorrow's trades live All right, so this is a brand new way to trade AI trading agents Would that you build in cloud code? This didn't exist 18 months ago, you know, this wasn't a thing like and and a AI agents or llms They just weren't smart enough Up until recently there they've hit like this inflation point where now they're so powerful And this is a skill that you have to learn. This is going to be 100% the way that people trade in like three to five years Everybody will be doing this, but you're early that if you're learning this now Okay, so here's my promise to you You can build a team of AI trading agents in cloud code that trade for you without you knowing how to code, okay so What this feels like when you have this setup, it's like hiring the best Traders in the world the top professionals that but they're working for you 24 seven they never get emotional They're always watching the chart, but you don't have to pay them. You don't have to manage them Uh, you don't have to do the work. You just you just clone as many of them as you want As as I just showed, you know, we can find all these amazing traders. They're so generous They give their strategies out for free. They explain what they do Like martin luke who was a us investing champion 1969 return last year There's a four-hour interview where he explains exactly like how he thinks in his process and we can do the same thing We can take that turn it into an agent, right? And now the whole game is how do I get these professional traders Turned into agents so I can have a roster a team of agents that work for me, okay? So before there were really only algorithms But now there's intelligence Right, the old way is just number crunching following rules But now we have agents that can read the chart. They can read the news They can weigh the setups. They can reason out loud and we can actually see what they're saying It's not it's not a black box We don't have to you know Back in the day there was AI trading but it was machine learning. We didn't really know what was happening now We have large language models. They actually explain with language. What's happening what they're thinking so I've uh I've been doing this for a while. I've as a passion This has always been a passion of mine actually wrote a thesis in college about modeling financial market choosing mass spring systems as a robotics engineer by trade um and just over the past 10 years or longer actually uh All the time I would just be coding up different strategies I've been so fascinated by the idea of coming up with an algorithm that could you know find an edge in the market And I remember over many years oftentimes I'd be on vacation And you know my wife would find me like in the room the hotel room like coding up working on something like this Even though i'm supposed to be all having fun. I'm like, I just can't get away from it. I love this stuff. So You know, this is the game algorithms were around for a very long time and i've been playing with algorithms for so long But the truth about algorithms is that they do work but they're slow and expensive and this is where Billions of dollars and decades of compute have been focused right on maximizing the utility of algorithms So if we come into the game trying to play the algorithm Uh, you know trying to make our own algorithms. It can work It's possible and we can use AI agents to help us make algorithms, but there's a bigger edge now And i'll explain what an algorithm is right now. Just just for those of you who don't know It's basically a rule, right? It's just an if then statement if the price blows is above the moving average Buy it if it goes below it sell it right it's a very simple algorithm So you can see here price goes You know we buy it etc now That's great, but obviously it can only be so smart Sometimes for like this an algorithm like this will get chopped out, right? It's disciplined, but it's blind it only can see so much So a couple of years ago LLMs arrived large language models came onto the scene, right? We have chat gbt clawed etc And i'm sure many of you have done this The first thing I did when chat gbt could take images Is I started throwing images of stocks at it and saying which one should I buy right? I'm sure we've all done that And that was like the first step now obviously that doesn't just really work that well you can't just throw an image of a of a stock chart and hope it hope it's gonna Give you a good return took me a while to figure that out. I tried but then I was like, okay, what if I If I use the api the api came out a little bit a little while after and I was like, let me try to give it many images Let me throw a bunch of data at it. Let me throw a bunch of you know A numerical data and images and see what happens and I spent hundreds of dollars And I couldn't really find an edge and I was like, well, does this not work then? And I just realized I was doing it wrong. This isn't the right way to use AI agents for trading or even chat gbt or anything like that for trading So I was doing it. I was just feeding the agent or the AI I was feeding it numbers price volume indicators I was giving it the same data That an algorithm was seeing So how was I going to expect to get anything new out of it if again, I just mentioned Algorithms have been around for a long time and algorithms already know how to look at price and volume and indicators and things like that So if we just give the same data to chat gbt or took blood Why should we expect there to be a massive edge like that? So I was even you know pacing charts in but at the end of the day even pacing a chart is just it's just a form of the numerical data So I thought is there a better way to do this and then I realized that If we if we treat chat gbt as a calculator, we're not getting much out of it But we need to treat it as an analyst And an analyst is something that makes good discretionary trading decisions It's able to weigh things not just the numbers But it's able to make judgment calls So it reads the morning news and it weighs it against the setup It reads the filing and say what actually changes quarter. It weighs the macro climate before it takes a risk It knows why a stock is moving not just that it's that it is moving It can change it change its mind when the reasons break when it trade becomes invalidated It can say wait it hold on this. Uh, there's no longer fits. Let's let's change it change the strategy, right? So then I realized hey, we need to give it a different level of data to get the most out of this So we have these two worlds, right? We have the technical analysis And we have fundamental analysis You got the quants They're looking at all the numbers and then you got the fundamentals the people that are looking at you know the management team the earnings and the filings things like that and for a long time These were two separate worlds And there was no way to automate the fundamentals and that judgment side so we focused all of our energy on technicals But things have fundamentally changed. We can now automate Both of these worlds and bring them together with AI agents So the first breakthrough I had was when I realized I could take an algorithm The same system that I just showed earlier, but we can add something onto it called a supervisor This is where we add an AI agents at the point the algorithm is triggered We can have a supervisor Study That snapshot and decide hey, is this a good trade or not? Let me look at the movement of the price. Let me go ahead and look at the broader market today Let me go and do some research And then we can grade that setup and say okay, this is actually b plus setup. Maybe I'm going to take it with half size And also on the flip side same algorithms running Normally, it's going to take this trade. We take a snapshot with our supervisor. Now the AI says wait, hold on There's some red flags here that don't like this is a seep setup And now we're just going to skip that trade the algorithm Automatically would have entered it but with a supervisor we can now filter those bad trades and ultimately reduce our risk And increase our performance. Okay, so that was the first breakthrough The next breakthrough was when cloud code made real agents So we go from like a snapshot system, which was just kind of like Can they be you know putting some data into the chat gbt to now we have an agent An agent is able to Not just follow An automated process but make its own decisions. It can think for itself. It can say okay. Let me let me get the chart data Let me now take a screenshot. Let me go and do some research. Let me look at the economic data Let me read the news. Okay. This looks good. Let's place an order now It can do all these different things. It has all these different tools And now we get closer to what a real trader is acting like Okay, and then The breakthrough number three was when we started having these agents not just look at one point in time But start to manage the entire trade the lifetime of that trade So now the agent is constantly monitoring the trade and whenever something happens. It's getting triggered It's reading again doing research again. It's trailing. It stops. It's changing its targets Maybe it's getting out early because it realizes hey There's some red flags here or maybe it extends the profit target because it realized hey This is looking like a great trade. Let's maximize it. So now we have fully managed A trading right so we go from algorithms all the way to here and this is where we are today So this is what they're able to actually read here Just some quick examples and I'll show you some of these later We have as I mentioned like the insider scout one of my favorite agents. It looks up the SEC filings It checks if they're open market buys it studies the CEOs and the board It weighs where they're the size of the buys are meaningful and it does some technical analysis and gives us a grade Value investors I showed earlier holds the 13f filings Tracks what some of the best investors are doing it looks into the company's balance sheet It looks into some of their contracts and it does some first principles analysis And it does some technical analysis and it makes a decision and grades it Then There are other ones that are more technical like martin luke that we have as whole criteria that we can do similar process Okay, so This in the beginning can look Complicated I understand maybe if you're not used to cloud code and you saw the demo that did earlier You're like, well, hold on. This is a lot of a lot of things going on here uh, I don't know if I can do this well If you were to build a lego set and I put all the lego pieces on table You you probably think the same thing like well, how am I supposed to turn that all those pieces into Into something useful, right? And it's really Actually simple the same way you build a lego set You have an end goal. You know what you're trying to build and then you have a manual that says hey Here step one just build this little piece together and then we should keep we keep sticking things together It's the same exact process and in the end We end up with this beautiful skill similar to what I just showed you earlier I like to think of it as a beautiful piece of architecture Something that was complex in pieces. We put it together and it becomes very simple Okay, and useful. So that's all we're doing here. So don't get overwhelmed. It looks like it's a lot of pieces on table There is a manual. Okay. I'm gonna give you the manual and it's really simple And i'll show you what we're trying to build and then you just put the pieces together and it compounds Okay, once you build one thing then it's useful for the next step and you keep adding them together So It really ends up becoming just one command that I run every morning So I sit down and I send my agents out and I say forward slash insider scout forward slash xyz Whatever that agent is that I want to run And that's it. They do the analysis They manage the portfolio and this has been the most consistently profitable That I've ever been as a trader and I spend the least amount of time that I ever have and the best part Is it's so much fun because I get to build these agents and it's like building a lego piece like a lego set It's fun. You have you enjoy building it and once it's done. You have it. You have it forever You don't have to rebuild it every time Okay, so i'll show you some more live. I know that we we did some examples Here's just some other examples sector rotation breakout. This one will study and rank the sectors The top 11 sectors it picks it picks the top three It will study the money flow as of the current date And then it will scan several of the stocks in there does some technical analysis and looks for breakouts And we have this one the valing investor already mentioned love this one and I already talked about a little bit But we look for again things like the pe ratio we look at the Price to book ratio. It looks at these technical analysis and fundamental analysis And then there's a series of questions that soft judgment that the AI uses to actually look through is this company? a Valuable company to purchase and it's just underpriced. Okay, then we have other traders that do things like look up on open insider if you're familiar with open insider, but it's a website where all of the You know, quote unquote insider trades. It's basically the trades where executives are buying their own style They have to post that and we can see exactly what's happening and there's hundreds of them every day And it's it's difficult as a human to go through but we can have an agent go through and actually scrape that data from the website And then it will go and study which ones are the best ones for today. It will study Things like again, it goes through a series of questions. It studies the management team it studies. Okay, if this purchase was made Is this a meaningful purchase? Is it a large person purchase? Was there cluster buys for example? And it does all that analysis for us and gives us A grade and a target and a stop loss and all the criteria to execute that trade I have other agents like the opening range break that looks you can even have agents that look at liquidity as well if you're into You know future trading and things like that So i'll skip this one a little bit, but we're looking for breakout. We can pull the liquidity data agent can study that as well so any kind of indicator any kind of You know data that you want to use there's a way to get it to the agent Okay, so let's dive into the demo Again, I know I spent some time on this but for those of you who missed it. I'll just do a quick example This one's already done, but basically as I showed earlier I'll just run it open up a new cloud code terminal And I'll run the insider scout. Okay And that's all I have to do now. It's going to go through the process Um, I ran this earlier so we can take a look at the end result Takes about it depends on the complexity of the skill Sometimes it could just be let's say it takes five minutes. Sometimes it could take 30 minutes depends on How in depth you want that agent to go into studying and how many you know, um For example in this case it's equities, right? So how many stocks you want to study So if i'm having it scan 2,000 stocks and then we get that down We narrow it down a couple times eventually gets down to 30 stocks. Maybe then I have multiple agents Spawn and do deep dives into all 30 of those stocks Obviously that can take a little bit longer But then once I get it down to let's say two stocks and i'm actually monitoring Those could take you know less than less than a minute to make come to a decision So it's you know, we're narrowing down in the case of equities and then we're you know monitoring closely for two stocks Um or just a few right now if you're Future trading or if you're doing something differently, there's a lot less There's not that whole narrowing process, right? So it could be a bit faster So i'll stop this and we'll just jump over to the end result and we can actually see Some of the trades here that it picked for tomorrow And I like to rank them you can rank them however you want just the beauty of this process you can Customize this as much as you want. You can just like the lego pieces I'll show you how to build a a You know the architecture, but then once you do it a couple of times you're like wait a minute What if I put you know, what if I put the door over here? Or what if I you know change the ceiling or whatever you can do it however you want eventually So I like to look at the expected value of a trade And then I like to also think about what is my potential return and my potential risk and also What is the time horizon? All right? Those are the three factors So some people don't factor in the time horizon, but we have to consider that when we're making a decision So I'd like to look at the expected value per day. This one has the highest expected value So I'll say it's a B tier trade. So I'll just put a smaller size on now. Just do a quick example I'll say place trade your orders and I'm just gonna say Let's do SU and GA and I'll say max risk in this case Since it's a B tier. I'll just say 150 dollars Okay, so that means that my My stop loss would be a risk. We'll be risking 150. That's just a small example. Obviously. I'm just You know doing this as a demo, but okay, so let me Jump to the value investor and then we can actually see The trades as well. So let's go ahead. Here are the insider scout trades Okay, so we can see this one was closed. We can actually see where this one entered This is a this was a live trade. We entered here on this day I really like how it shows. This is the risk ban And again, you can customize this for however you want. We can see exactly why In plain english Why we're taking this trade, right? This is really important like oftentimes here's another example Why the agent entered? This is not some black box, right? This isn't Um, you're not guessing Why it's doing this you can actually read and it helps you to learn also to become a better trader You can actually read all the different reasons why it's entering this trade Five five named insiders bought Every one of them underwater eight consecutive days down. Okay We can see what it graded it as Some more examples here We can see that you can put little annotations on here like this, which is awesome CFO bought underwater private placement price So that's really cool. We can see all this CEO bought at 105 pretty cool 105k here So you get the idea. This was a pass You can see which one's takes okay, so that's how this works. We can actually see All these trades and on the chart and we can see why Why these trades are good trades and so on so forth. We can do that for any kind of agent Okay All right, so i'll keep moving here. I know we did some demos earlier. So i'll keep it moving But hopefully you guys get the point how simple this is you guys if you can do forward slash xyz you can run these agents It's that simple And then the place to order is you saw forward slash place order and you can set that up for any kind of broker as long as there's api So we have the value investor We just have one trade for tomorrow And we can see it gives us the entry the stop the target and things like that So we can we can even place the orders right now And then we have those orders ready to go All right, let's keep moving And for those of you who missed it, this is just a quick example of some of the trades of their past uh month or two Of these different agents. So this is like a live performance log of the agents There's a couple different agents that are working here And total cumulative return if you were to you know, just take the the sum of all the uh, the returns for these agents all right So Here's some quick caveats. You can do this fully automated Or you can totally not do it fully automated. Okay, it's it's up to you how you want to do it You can call it your co-pilot. So for example, we got this narrowed down to one trade here And like a couple B tier trades here Right So as a co-pilot I can use it like that and then I I can make the decision I can go and I can just study those four or five charts now I don't have to spend my day studying a hundred different charts And looking through all these different research research. I can just narrow it down to four or five. So now I can really take get the most out of my attention Right, so it can manage all of the details It can even set up alerts and it can set and ping me when I want to make a decision Maybe we can have that set up so that I can ultimately make the final call So that's what we call a co-pilot agent and I highly recommend that When you're first getting started and obviously we're doing paper trading Co-pilot, we're in the process of making decisions later on as you build more trust with the agent you can increase the autonomy And then again, eventually you can have your agent managing the full trade Or it's making decisions continuously Okay, now this protects your attention your attention is most valuable asset the agent watches The chart for you every second and then when something that matters happens It can message you right so now you can spend your time on the best setups nothing else So we can back test the agent as well There's a couple of ways to do this Some agents like fully fully Agentic agents we just forward test them we paper trade them if they're doing lots and lots of research And we need to forward test it other agents like the supervisor We can completely back test but we have to do it again I have a skill for this the forward slash supervisor skill where we set up the agent in its own little back test sandbox where we can With a reliable system back test even with an agent in a supervisor fashion. Okay, so we can back test them But then we can run them forward on real data. So do you need to be technical? No, as we already showed it's this simple forward slash xyz and that's how you get it running Now you do need to be willing to learn vlog code, right? You do need to be willing to understand you know how How agents works you need to have a learner's mindset, but that's really it. I've taught people who uh one of my friends he He's a police officer and he doesn't really like get on the computer too often So Not only did he have zero vlog code experience He has like very little computer experience But we sat down and for an hour and by the end of that hour he was using cloud code He was making things and now he's building websites doing all kinds of really cool stuff Okay, and anybody can learn this i've people in my in my training programs who are much younger much older Who never touched a line of code before you don't have to know how to code you just got to be willing to jump in Okay All right, so we talked about tomorrow setups. Will this work for me For your broker your pro firm for your rules Yes, so this is how it works Again, you can have these agents completely automated, but you don't have to right? They don't have to place a single trade. They could just find the setups for you and alert you and then you Can go in place to trade yourself But like let's say you're using pro firms right now and you're manually placing the trades You can do the exact same thing except the agent now is going to message you Hey, here's a potentially good trade Do you what do you want to do and you can go place it yourself? Right? So it doesn't have to connect to your broker. It doesn't have to Do this automatically you can just do exactly what you're doing now and use it like a tool the same way You would use some kind of indicator, right? And you can place it yourself now on the flip side You can also have it, you know alert you and some bro I'll talk about this later what some pro firms do allow you to connect with an API through automation So you can do that. But like I said, you can just have an alert if you want That send you something like this. Here's a potential trade And you can get that connected we use Telegram is a really simple to connect and then you can simply get any kind of agent giving you this alert Okay So it doesn't matter who you are if you have a funded account if you're trying to pass challenges It doesn't matter. You can use an agent It may not be some some pro firms allow you to connect through an API and automate it Some of them don't if it doesn't allow you to automate it No problem your agent just messages you and you just place a trade like you're doing now So no big deal. Okay. Now if you manage your own capital if you if you trade your own funds Then you can connect this up to You know, there's no rules basically, right? You can connect it directly to an API have it run automatically All that good stuff. So it just depends What you're using and obviously this can work for anything for futures for options equities crypto forex doesn't matter The idea is we can take any discretionary training method and turn it into an agent whether it's for crypto or for equities whatever all right, so we talked about how to build these agents but The main thing to keep in mind is that it's not just about building one agent one agent is just the start Not sure if you guys are familiar with ray daleo from bridge water It's one of the best hedge fund managers in history and he says the holy grail of investing is Having uncorrelated streams of investments Right so that have a positive return. So the whole idea here is that we need to Find agents that are uncorrelated if we have two trend following agents It's really just like Having one agent that does does trend following right like at the end of the day those are going to move together What we want to do is have These incredible agents, but also have them uncorrelated. So we need to understand Which ones we call then we have a correlation matrix and we can see which agents work best together and we want to pair The ones that work best together and that's how you have diversification in your portfolio And now you can think more for like a portfolio manager When we're trading we're so focused on just one strategy Which makes sense because as a human we can only like become an expert in one strategy but now Because we have this incredible tool and we have these tools these AI agents These agents do all of that nad gritty research and they can dive into the specifics for us So we can focus more on being a coach and not so much the players on the field We can add the best players into our roster and pick the ones that work the best together and build a portfolio as uncorrelated So this is what what it looks like when you build a uncorrelated Portfolio you'll have these different This is an example like one equity curve a second equity curve You have all these different equity curves and you can see how some of them dip the other ones go up And that's what you want you want them to move in opposite directions at different times And on the bottom here you can see what the equity curve looks like When you combine all of them right what the true your true equity curve would look like If you're trading all those at the same time, it would be much much smoother And that's the whole goal of investing. We want to reduce our risk We want to reduce our max drawdown and maintain or improve our returns And you get a very smooth curve. This works great for you know, if you're trading futures You want to have the least amount of drawdown possible obviously with problems things like that But that's true about any investor. We always want to minimize our drawdowns and get a smooth equity curve Okay, and that's how you do it uncorrelated agents. So it doesn't make sense for you to build again A bunch of agents that all do the same thing. We got to make sure they're uncorrelated. All right So with that said, can I show you something? I've been building I took Everything that I just walked you through and put it in one program It's a 30-day four-week program for me and you are going to build your first real agent Live so put it be okay if I showed you what's inside this So it's called the trading agent accelerator Where you build your first trading agent in 30 days. Okay, so here is exactly what we're going to build together We're going to build In week one, we're going to go through The setup process for cloud code for those of you who are new to cloud code I'm going to help you get set up and we're going to find your first edge So we're going to find a simple strategy that has an edge in it Then we're going to in week two. We're going to build the actual agent itself. I'll dive into more details here in a second Week three. We're going to forward test it week four. We're going to automate it and then stack more agents So you have the uncorrelated agent system So as I mentioned The first thing we're going to do is just get you confident in cloud code fluent in cloud code As I told you earlier, I've worked with a lot of people who in one hour they go from knowing nothing to being Confident but in one week, we're going to get you fully up to speed And we're going to start finding your first strategy. Maybe you already have one great We can use that if you want to go and find a strategy You just saw what I did earlier we can find a strategy We can even do some quick back test to determine if that strategy has edge From a purely algorithmic perspective, then we're going to enhance it with agents Okay, so we're going to build and improve the agent So we're going to use the infrastructure Then I'm going to give you just like giving you that lego manual And I'm going to give you the skills that I showed you earlier like forward slash create discretionary agent So you won't have to build all that I'm going to give you the infrastructure so that you can focus on actually making The the actual agents themselves and not so much on all of the behind the scenes and the the engine Right, you're already get a Ferrari that has the engine in it and now you just get to drive it Okay Then we're going to forward test it. Just like I showed you we want to take an agent We want to run it every day. We want to get the results I'm going to show you how to forward test it run it document have the agent journal its own trades and get better automatically So instead of a human having to log our trades and having to see what worked and what didn't work We have an agent that will log its own trades and it will get better and then we'll have An agent that can study all of its trades and co you know what the things that you're doing really well These 10 trades worked really well. This is what you had in common with those trades. These trades didn't work so well Let's get rid of that type of trading and it will self optimize Okay, then we automate it We we can connect it to either an alert system and then you can place a trade or we can connect it directly to a broker Obviously, we're going to start with just like a paper trading to make sure everything is super safe and Then you can have it as automated as you want and that's the main idea. So Then obviously after that we want to stack uncorrelated agents Okay, so it's the 30-day trading accelerator again You're going to get the four-week guided build with me Once you just saw all those all the processes You're going to get the back test harness and all of like I mentioned all of the Infrastructure that I've built you just get to use it right out the gates You're going to get the forward test co-pilot system where you're going to be able to run it every single day Get the data get the journaling get the self improvement process And then the autopilot deployment kit I'm going to show you how to run these on autopilot I'm going to show you how to deploy them how to have them automated whether you want to run them locally or remotely It's up to you. I'm going to show you how to do all of that And also we have some other things that we talk about like prop firm agents This is where we focus we do have like some modules where we focus specifically on prop firms building out strategies Backtesting for prop firms and futures day trading But a lot of people are interested in that so we spent a lot of time building out strategies and agents for that specifically And of course, this is all going to be live. So there's gonna be live calls You're gonna there's also a discord where with a community so you'll be able to chat with all the other people in the community. They're very Helpful it's a great community very positive community. We're all learning together Sharing what we're learning And whenever you have a question you can pop in there ask a question You also ask a question to me and I shoot out videos to people Asynchronously, then we have synchronous calls as well where we can come in like a zoom call like this And we we do a teaching and I get answer questions And then also we're going to cover the uncorrelated stack and roadmap We're we're going to cover to make sure that you have the agents that you're building are uncorrelated Right because we want to pair the best ones that play together Alright, so that's everything you're going to get 30-day trading accelerator the backtest harness forward test copilot system autopilot deployment system Propped from agents building live with me and the uncorrelated stacking roadmap The normal price for this is two thousand dollars You get to build your first AI trading agent in 30 days right now the price is $997 and i'll put the The link here the link for this it's a special offer So you got to go to the correct link i'll put it in the chat The link is not forward slash go actually it's forward slash go question mark v equals 0 9 0 3 because today's September 3rd v goes here i put it in the chat so It's there you can see the link forward slash go question mark v equals 0 9 0 3 it's in the chat alpha agents.ai for such go, okay Some quick Questions that I want to answer I know that there's some questions in the chat so i'll go through that in a second But let me just um cover any questions right now Do I need to know how to code? No You just need to be willing to follow the process You need to be willing to learn Put on your learner's hat But that's about it again as i mentioned i've taken people who know nothing about cloud code and learned this pretty quickly What if my pro firm doesn't allow automation? Well, you don't have to automate it again. You could just get the alerts use it like a tool like an indicator And you can place your trays like that How do I know the agent actually work well for one Don't don't trust the agent right away. That's not the idea We're gonna back test the agent. We're gonna get real data and then we're gonna forward test the agent and you're gonna have the copilot system So that before you risk a dollar You're gonna be proving the agent to yourself, right? You're gonna actually see it running You're gonna actually see it placing trades or you know paper trades And you're gonna build trust with it over time what happens after 30 days You get to keep everything okay? You get to keep all the all the training you get to keep all the code that you made all the all this up It's all saying on your computer, which is the cool part throughout this process Most people will come on here and they will learn so much about how to build All these different things that if like right now you might be paying for different services Many people end up turning off so many services where they they pretty much make back They make back the price of the program just in all the things that they turn off Because you're gonna learn how to build so much if there's indicators that you're paying for you learn how to build in two seconds If there's certain you know data streams or whatever It becomes once you unlock this ability with cloud code you can make whatever you want So that's a really fun added bonus of this is that you're gonna really learn so much and get really proficient At using cloud code and this is the future. This is the skill that everybody needs to learn No matter what hands down for trading for for for anything in life You learning this is gonna 10x your productivity. Okay. Is this a subscription? No, it's a one-time payment all right, so Here's the main idea stop staring at charts Okay, build a team that trades for you. You spent years trading by hand glued to the screen Fighting your own emotions. Okay. I know I have This removes all that no more emotional trading no more looking at the screens Basically, you don't even have to worry about the trading anymore. You're focused on building the AI trading team the fun part Okay, they're gonna do the watching and the reasoning and the work for you But you get to do the fun part you get to do the exploring the research and development and building the agents Okay So that's what you're gonna do in 30 days now The whole idea here is we want to stack The next one and the next one we want to build an agent team And now you can think of yourself as a fund manager not just a trader, but you're building a portfolio, right? So go ahead. You can get access right now. Again the link here. I put in the chat I'll just zoom in on it real quick Alpha agents calm. Sorry alpha agents.ai forward slash go Question mark v equals 0 9 0 3. It's in the chat So you can jump in there 0 9 0 3 is for September 3rd All right Let me go ahead and read through the questions And feel free to add more questions in there. Okay, so we had a question earlier Do you have to use a youtube video as I was showing earlier with youtube now you can use You can use you know any kind of video as long as you can download it. You're good. Okay. Okay, so it said We have so much say we'll be helpful if we have a working session with you building agents to place trades from youtube video Hands-on session. Well, that's exactly what the agent accelerator is You get hands-on sessions with me where i'm going to walk you through literally building this step-by-step I'm going to show you how it was built to so i'm going to show you like i'm going to give you the Ferrari to use And if it's like hey if you just want to use Ferrari great, but then i'm also going to show you like here Here's what's underneath the hood. Here's how this actually works Here's how I built the engine if you're interested in that And the good thing about knowing how the engine was built was then you can be like well, you know I kind of want to customize my car Well, now that you know how it was built, you can do that so you're going to become an expert in cloud code essentially You'll be you'll know so much more than anybody Guaranteed you'll be like top 1% of AI agent Automation expert Because and you're going to learn it through the process of automating your agents for trading Okay, and it's going to be easy. I'm going to give you the lego manual. I'm going to give you the steps So it's it's going to be simple. I'm going to keep it and you're going to learn one step at a time So we go through like lesson number one we keep it really simple and we slowly add a little bit more But it's all building on top of each other so it never feels overwhelming So how do you manage the cost of the agents are running through cloud? And trading view API full-time Well, so We use for example like what I showed here This is a free trading view Trade view chart setup. So this is completely free trading view itself here the lightweight charts is free And then I have a cloud code subscription. So I recommend you just get a subscription. There's a $20 version when which might be enough for you There's higher tiers, whatever And then you just you bay monthly subscription. So I never have to pay extra or anything like that It's more than enough um And I just run my subscription you guys would be great with even just starting with a $20 subscription And later on if you have lots of agents maybe you bump it up to a higher tier But that's all you really need just a subscription You don't have to worry about like the agents going and spending a budget or anything because it's again It can't go more than your subscription amount Okay Can the system use futures data real-time and making decisions? Yes, absolutely So we can absolutely use futures data. We have agents that use future data. We have agents I'm going to show you how to build the automated trading system that does real-time trading Um, you can do intraday trading you can trade, you know, as small of a time period as you want Uh, the tighter you go in time frame the more algorithms you would rely on but then you can have Supervisors on top of that process. So I'm going to dive into all of that. It's really what you want to make out of it In the program we go through an entire series on a what we call the backtest lab Where I show we have an agent system that can backtest any strategy Same way we did here. We pulled a strategy and we backtest it So purely algorithmic which is great for futures and things like that So you're going to get that whole process But then we also show how to build the discretionary agents, which isn't just algorithms But also has the agent to glare on top of it. Okay, how do you connect it to a broker? I'm going to show you all of this But it's the answer to that question is really like how do you get clog code to use an api? So it's like the very first thing I teach you is here's how we get clog code to build Tools for us and I do a whole lesson on just building any kind of tool And you could think of anything you can say, okay, well, I want to connect clog code to Gemini's nano banana image generator and I want to tell clog code. I want a picture of a bicycle and then All of a sudden it gives me a picture of my school very simple project But we do you know we can make these really simple projects where you learn how to connect to any kind of API And then from there we're like, okay, same concept applies. How do I connect to a broker? We get the API then we just run some tests and we can see we can place different orders It's very simple. You just build it up slowly And I have an agent that will help you build any kind of tool Okay, where all you got to do is just tell clog code what you want The agent will ask you a bunch of questions and it's designed to pull out exactly what you want out of it And it asks you questions where you're kind of just like multiple multiple choice You can answer them and then it builds it for you Okay, are the agents you're speaking of in the AI floor? No, the AI trading floor was designed for back testing So the AI trading floor is a back testing system for algorithms Right, this is for agent trading. This is the next level If algorithmic trading then we have agent trading so this is like More advanced right the AI trading floor was built mostly for Again, just basic back testing This system is we have advanced back testing And we have agent trading which is where we take algorithms and we put agents on top of it Okay, so somebody said scott said an mcp is used to connect clog to stock for extra future data We actually don't use any mcp's we say no no to mcp's mcp's are Extremely context inefficient So we built our own set of Systems that pull data in extremely efficient ways so that we don't waste our tokens We don't spend our tokens on just blasting You know things that we don't need so we I teach you how to build In the right way a lot of this is about here's the right way to efficiently run clog code here's the most effective patterns and through my 10 15 years of software development I'm able to bring that to the table so you get the best practices right about the gate Okay, do you have any back test or walk forward results from your strategies if you do share those How do you take on risk? Yeah, so I shared those earlier to some quick examples, right? These are these are these are live trades that over the past One or two months. This is just from different agents the VIC agent the value investment thing like that Um, yeah, so How do I how do I take on risk? I slowly increase the size So you start with like when I first started using these agents I would put on let's say, I don't know half a percent of the account Not even I would start with just pure paper trading just see if they work Then once I started seeing good results is occasionally put a little bit more size on let me put more size on so dip each agent You can give different size too, right? Once you get really comfortable with an agent You know, you can you can put more size on and you can do less due diligence So now like with the value investor, I pretty much do zero due diligence Like the truth is I just run it and I say place the orders on the best ones and I don't even look at it Um Sometimes I'll place a trade and I won't look at it for like a week or two and I'll be like wow that thing's working really great You know, I mean should I take some profit? Um, and yeah, it's a pretty cool feeling to be honest All right. Um, how do you figure out the strategy are not correlated? So what we do with this To figure out if it's strategies correlated what we need is the is a trade log So again, I'm going to show you guys how to build the trade log In the uncorrelated stacking roadmap and in the you know forward testing and autopilot department We're gonna One of the steps is we actually have the agent tracking its own traits. So every single day It's taking it's taking stock of its trades. It's documenting and then it's journaling Right And then we're going to basically be able to get a p&l curve or an equity curve for that agent And then we have multiple agents that have their own equity curves And then we can put all those equity curves together and we can create our correlation matrix and we can see which ones go together All right, uh, these classes are Wednesday nights for the next four weeks. How long is each class? Yes, we do Wednesday night at 5 p.m. Eastern Um, it's all recorded obviously Uh, the classes are like normally an hour, but you have all of the recorded classes um, and You have more than just classes. You also have the lessons so I take time to build out the lessons in a way where they're like um To go through this tutorial and you can ask me in the discord. Hey, I need help with xyz And I can shoot uh loom videos like recorded videos that I can send so we have asynchronous communication To make it effective and useful for everybody Because other people can see oh you asked this question about I had the same question So we kind of do it like that and then we have the one call a week Where you can kind of ask questions in real time So I normally go through a lesson and then ask questions in real time But again There's recorded calls and we have the discord so you can always ask questions really whenever you want In the discord other people will answer you I just you know again everybody supports each other so like as soon as you ask a question There's probably going to be somebody that answers it anyways Um, but then there's specific places where you can ask me questions and I'll send loom videos Okay, but do we have access to the skill and agents you built so far the 30-day class will teach us how to use those and build new ones So i'm going to give you Some of the skills the main skills that you're going to need for to do this So there's a lot of skills that I have, but I don't want to overwhelm you I'm going to give you the ones that I talked about here Like I'm going to give you the Ferrari Right, I'm going to give you the infrastructure for you to do the back testing for you to build a discretionary agents for you to deploy it Live for it to do the auto Auto journal loop and improving itself. Okay, so when does it begin? Uh, you can join now so do you All right Will I have access to future class videos? No, so it's a 30-day program And then that's it like you have access for the 30 days you get access to all everything that you build if you want to continue Staying in the program then there's ways to continue, but what this is for getting you building your first AI trading agent in 30 days So this is focused more on like we want to get you moving right away Okay, this we want to see you building that agent We don't want it to take you know six months. We wanted to see you do it in four weeks So you can get up and running you know how to do this in the shortest amount of time possible All right Cool. So again, I'll drop that link one more time in the chat Appreciate all the great questions If you have any other questions for me, let me know And again, so it's 30-day program. We're going to go through every week. You'll be able to get access to Me and you'll be able to ask me any questions the discord you will get all the trainings for this And yeah, again, we're going to go through Just one more time. I'll go through all the things that you're going to learn So 30 days where you go through each of the steps where we build out the back test harness You're going to learn how to build the supervisor So I kind of talked I touched on the supervisor earlier But you do get a full lesson on and the skill on how to build a supervisor where you have an an algorithm plus the supervisor Right here to learn how to get the you'll get the back test lab We will learn how to fully back test any strategy Simply grab a youtube video drop it in and the back test system will start cranking finding algorithms at work Then we're going to upgrade those algorithms with Uh with agents So we're going to turn these into discretionary trading agents. We're going to forward test them We call this a copilot system. You'll use those agents every day. They're going to Track themselves and they're going to journal their trades. You'll get a dashboard for that You'll get to see all the agents and their trading systems And the performance then from there will deploy those live So you'll be able to automate that either remotely Or locally so you'll be able to wherever you want to keep them You can do that and I'll walk through the pros and cons of doing it remotely or locally And yeah, so then you'll have your entire system and then we want to stack them Okay, we also have the prop firm agents. We're going to focus specifically for the section where we talk about prop firms We can learn all of that and you get the back test engines really great for that Okay, again building live with me uncorrelated stacking roadmap once we have the journals of all of our agents you'll be able to see them and uh see their Equity curves and we'll figure out the best pairings for those So all right guys, that's pretty much it. That's everything you're getting get it now again normal price 2000 You can get it now for 997 $7 just go to Again, I put in the chat alpha agents.ai for just go question mark v equals 0 9 0 3 and this is the special code for Today, okay, so um again if you go to this length later, you'll see the 2k price Um, so grab it while you can Would be excited to see you guys in there. I love this topic very exciting The community and the discord's amazing a lot of wonderful people in there So excited to see you guys in there grab it now and i'll talk to you soon
