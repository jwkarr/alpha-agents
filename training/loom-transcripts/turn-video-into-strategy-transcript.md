# Turn Video Into Strategy — Transcript

**Source:** `loom-videos/turn-video-into-strategy.mp4`
**Duration:** 499.1s (8.3 min)
**Language:** en (prob 1.00)

---

[0.0s - 3.4s] Now in this video, we're gonna dive into taking a strategy

[3.4s - 6.5s] that we see maybe in a video or YouTube video

[6.5s - 8.4s] or course or anything like that

[8.4s - 10.8s] and converting it into a strategy

[10.8s - 12.8s] that we can use on our AI trading floor.

[12.8s - 13.8s] So I'm gonna go here,

[13.8s - 16.6s] I like watching these trade line interviews.

[16.6s - 18.4s] If you don't know about trade line,

[18.4s - 20.7s] definitely check it out, great YouTube channel

[20.7s - 23.8s] and they explained a lot of interesting strategies.

[23.8s - 25.4s] So what I'm gonna do,

[25.4s - 28.0s] I just saw this one recently pop up.

[28.0s - 30.5s] We're gonna take the transcript

[30.5s - 35.5s] so you can go here and go to transcript, show transcript

[36.9s - 38.4s] and you can copy the transcript

[38.4s - 40.4s] or you can just scroll and copy and paste it.

[41.7s - 45.5s] Okay, now I'm gonna go here, I'm gonna click,

[45.5s - 48.2s] I'm just gonna say transcript.md

[48.2s - 50.9s] and I'm just gonna paste it in here, okay.

[50.9s - 52.9s] And MD stands for Markdown File,

[52.9s - 55.7s] it's a useful file format,

[55.7s - 57.9s] so just recommend using that.

[57.9s - 62.9s] Okay, so now I'm gonna say study the transcripts.md, okay.

[64.1s - 65.6s] And while it's doing that, I'm gonna go ahead

[65.6s - 67.8s] and see if I can get some screenshots

[67.8s - 69.2s] that might be helpful for it.

[70.5s - 75.5s] Okay, so I'm gonna grab some screenshots.

[78.1s - 83.4s] Here's the summary of what we have here.

[83.4s - 85.7s] Okay, this is great.

[85.7s - 90.7s] Now I'm also gonna give it a couple images as well.

[91.3s - 92.6s] Unfortunately, in this podcast,

[92.6s - 97.3s] there's not that many great images,

[97.3s - 99.2s] but I'll just show you how I do this,

[99.2s - 100.8s] just so you have a reference.

[100.8s - 103.8s] What I like to do is use a command on Mac,

[103.8s - 107.6s] it's shift, control, command four,

[108.5s - 110.9s] and it's worth learning how to do this

[110.9s - 112.3s] where you can easily take a screenshot

[112.3s - 114.3s] and saves it to your clipboard.

[114.3s - 116.9s] And then I'll just come here and paste it.

[116.9s - 120.5s] So command V and I'll just paste that image.

[120.5s - 122.8s] It's really convenient because you can quickly paste

[122.8s - 127.8s] lots of screenshots without saving them to your computer.

[127.8s - 129.3s] It just saves to your clipboard.

[129.3s - 130.9s] So it's worth learning the command.

[130.9s - 133.8s] And if you're on Windows, definitely search whatever

[133.8s - 135.0s] that command is, I'm not sure what it is

[135.0s - 136.4s] for Windows because I'm using Mac.

[136.4s - 138.8s] But again, just taking some screenshots here,

[138.8s - 148.1s] I go ahead and add it.

[148.1s - 151.4s] Now, in this case, in order to implement this,

[151.4s - 154.3s] we don't have some of these pieces inside the AI trading floor.

[154.3s - 155.3s] We don't have some of these indicators,

[155.3s - 158.2s] so I'm just gonna go ahead and let Cloud Code

[158.2s - 162.2s] add these pieces to our indicators script

[162.2s - 163.0s] and things like that.

[163.0s - 164.9s] So now we're gonna be actually adding on

[164.9s - 166.8s] to what was originally in here.

[166.8s - 170.0s] And when you download the AI trading floor,

[170.0s - 172.5s] what I add here today will be included as well.

[172.5s - 175.0s] But the point is you can also add onto it, right?

[175.0s - 177.2s] By just letting Cloud know what you wanna add.

[177.2s - 182.2s] So let's go ahead and install some new indicators

[182.2s - 185.6s] and we'll see if we can start to mimic some of these trades

[185.6s - 187.4s] and start to see if we can create an algorithm

[187.4s - 191.9s] to find some of these setups.

[191.9s - 193.1s] Okay, so now it's asking me which idea

[193.1s - 194.8s] do we wanna build into the floor first?

[194.8s - 197.3s] I'm gonna go ahead with the anchored VWOP strategy.

[198.3s - 199.9s] And by the way, I gave those images

[199.9s - 202.2s] and here's what it says, these are great.

[202.2s - 203.4s] This is useful.

[203.4s - 210.8s] Now I can see some more information about how this works.

[210.8s - 213.4s] Now it's building a set of to-dos.

[213.4s - 215.3s] It's gonna start adding those indicators.

[215.3s - 218.4s] We'll go from there.

[218.4s - 219.9s] All right, so we can see that it's adding

[219.9s - 225.4s] the anchored VWOP trend.

[225.4s - 233.1s] Here's what's getting added.

[233.1s - 235.4s] All right, so now let's check this strategy out.

[235.4s - 237.8s] We can see that it's making a few more adjustments

[237.8s - 239.7s] to the actual display here,

[239.7s - 241.1s] but I'll go ahead and get started.

[241.1s - 243.8s] One thing I'm noticing is that the anchor VWOP trend

[243.8s - 246.9s] is actually beating most of the other strategies

[246.9s - 248.7s] that we're currently in there.

[248.7s - 250.9s] So that's a pretty cool sign.

[250.9s - 254.3s] Let's see, anchor VWOP, it seems to be doing really well.

[254.3s - 256.5s] Let's see, on NVIDIA, interestingly enough,

[256.5s - 260.2s] it didn't beat just a simple SMA crossover.

[261.2s - 263.8s] But on Apple, it's doing better.

[263.8s - 267.9s] In most assets, it's doing better, not on Microsoft.

[267.9s - 269.9s] Let's see, let's see here.

[271.1s - 276.3s] Yeah, did the best on Gold, on Bitcoin.

[276.3s - 277.3s] You can see the difference here

[277.3s - 282.3s] between the simple crossover, which was 8,000%.

[282.7s - 284.4s] Obviously, this is Bitcoin, right?

[284.4s - 286.0s] So it's a trending asset.

[286.0s - 287.8s] You would have done great just to hold it.

[287.8s - 290.6s] But what we're looking at is the difference

[290.6s - 294.0s] between these strategies versus just holding something

[294.0s - 296.2s] is the max drawdown, okay?

[296.2s - 300.4s] In most cases, if you were to still hold very volatile assets,

[300.4s - 303.3s] the max drawdown is gonna be pretty high.

[304.4s - 307.5s] But with, if you combine strategies,

[307.5s - 309.2s] obviously we're trying to reduce our max drawdown.

[309.2s - 311.0s] So let's look at the anchor VWOP.

[311.0s - 312.3s] Max drawdown's still high,

[312.3s - 314.5s] but you can see the total equity curve

[314.5s - 316.7s] actually looks much smoother

[316.7s - 318.3s] than even just the Bitcoin chart in general.

[318.3s - 321.8s] If you look here, look at this is really interesting.

[321.8s - 324.0s] Here you can see there was a huge dip

[324.0s - 326.8s] in Bitcoin, but if you look at the equity curve here,

[326.8s - 329.4s] that dip is basically not even there.

[329.4s - 330.8s] It just stops trading, right?

[330.8s - 333.1s] Which is really what we wanna see.

[333.1s - 336.1s] It flans out a lot of those dips

[336.1s - 338.5s] and maintains the uptrends.

[338.5s - 341.3s] So that's a really good sign, okay?

[341.3s - 343.6s] And you can see that the anchored VWOP

[343.6s - 346.8s] did significantly better than anything else here for Bitcoin,

[346.8s - 347.8s] which is really cool.

[347.8s - 352.5s] Tesla as well, the previous strategy we had was 500%.

[352.6s - 355.3s] This one is now 1,900% for anchored VWOP.

[355.3s - 357.8s] So really cool to see that whole process

[357.8s - 360.4s] where I didn't know that this one was gonna be great.

[360.4s - 362.9s] I just literally picked the most recent strategy

[362.9s - 364.5s] I found on trade line.

[364.5s - 366.4s] And you just saw that in real time,

[366.4s - 368.6s] how I did into the AI trading team.

[368.6s - 370.8s] And look, we found a new potential strategy

[370.8s - 372.3s] that we'd wanna potentially do, right?

[372.3s - 376.3s] So here is the diverse approach for all the anchored VWOPs.

[376.3s - 378.3s] We have six different legs that are being combined

[378.3s - 379.8s] into this portfolio.

[379.8s - 381.8s] And we see the sharp ratio is two,

[381.8s - 382.7s] which is great.

[382.7s - 383.5s] This is in sample though.

[383.5s - 385.1s] So this is like, this is optimized.

[385.1s - 387.2s] This is, in some sense, you can say this is cheating

[387.2s - 388.7s] because this is in sample.

[388.7s - 392.5s] You can see the total return if we started in 2016.

[392.5s - 394.8s] So yeah, it looks great and all.

[394.8s - 397.0s] But let's look at the out of sample.

[397.0s - 399.0s] There's not that much time on the out of sample.

[399.0s - 403.4s] It's just a year here and it's 10% return to nothing fantastic,

[403.4s - 405.4s] but the sharp ratio is still solid.

[405.4s - 406.4s] Calmar is great.

[406.4s - 409.1s] You can see that the max drawn on is very low, right?

[409.1s - 411.4s] And the compound annual growth rate was 10.

[411.4s - 412.3s] So this is what we're looking at.

[412.3s - 413.6s] The main things we wanna look at,

[413.6s - 416.4s] the difference between these two, again,

[416.4s - 420.2s] here we can see calmar ratio is 2.36, right?

[420.2s - 423.1s] So what I like to think about is,

[423.1s - 426.0s] if my compound annual growth rate is 36%,

[426.0s - 428.2s] and my extra amount is negative 15%,

[428.2s - 430.9s] that's negative 15% over the entire duration

[430.9s - 432.4s] of the 10 years, by the way.

[433.4s - 436.5s] So that's a max drawdown for this entire 10 year period,

[436.5s - 439.4s] but on average every 10 years, this is in sample.

[439.4s - 443.5s] Again, cheating, a quote unquote cheating in sample is a 36%.

[443.5s - 445.2s] So the way I like to think about this is,

[445.2s - 447.7s] I could potentially consider using leverage in this case,

[447.7s - 450.5s] because I'm more than happy with a 15% max drawdown.

[450.5s - 454.4s] Maybe I'd be willing to go 20, 25%, 30% max drawdown,

[454.4s - 455.8s] which means I could, if I'm willing

[455.8s - 458.0s] to accept a 30% max drawdown,

[458.0s - 459.8s] then I can potentially double this as well.

[459.8s - 461.9s] So that's where it gets interesting.

[461.9s - 465.1s] What you really wanna focus on is what's my calmar ratio?

[465.1s - 467.0s] And if my calmar ratio is very high,

[467.0s - 469.2s] then I can start potentially considering using leverage.

[469.9s - 471.9s] This is just, let's say theoretical,

[471.9s - 473.6s] and this is not financial advice or anything,

[473.6s - 475.2s] this is just for educational purposes,

[475.2s - 477.6s] but you get the point, we can start to consider,

[477.6s - 479.4s] if I can get my max drawdown low enough,

[479.4s - 482.5s] that opens up the door for me to consider other options,

[482.5s - 485.1s] like adding leverage, if I wanna increase my max compound,

[485.1s - 486.2s] you know, the growth rate.

[486.2s - 488.8s] So yeah, some different ideas here,

[488.8s - 491.4s] I'm definitely happy with the way that this came out,

[491.4s - 493.5s] but hopefully you see the pattern where we can go

[493.5s - 496.0s] and we can add things to the AI trading floor,

[496.0s - 497.7s] and immediately start testing new ideas.


---

## Clean Transcript

Now in this video, we're gonna dive into taking a strategy that we see maybe in a video or YouTube video or course or anything like that and converting it into a strategy that we can use on our AI trading floor. So I'm gonna go here, I like watching these trade line interviews. If you don't know about trade line, definitely check it out, great YouTube channel and they explained a lot of interesting strategies. So what I'm gonna do, I just saw this one recently pop up. We're gonna take the transcript so you can go here and go to transcript, show transcript and you can copy the transcript or you can just scroll and copy and paste it. Okay, now I'm gonna go here, I'm gonna click, I'm just gonna say transcript.md and I'm just gonna paste it in here, okay. And MD stands for Markdown File, it's a useful file format, so just recommend using that. Okay, so now I'm gonna say study the transcripts.md, okay. And while it's doing that, I'm gonna go ahead and see if I can get some screenshots that might be helpful for it. Okay, so I'm gonna grab some screenshots. Here's the summary of what we have here. Okay, this is great. Now I'm also gonna give it a couple images as well. Unfortunately, in this podcast, there's not that many great images, but I'll just show you how I do this, just so you have a reference. What I like to do is use a command on Mac, it's shift, control, command four, and it's worth learning how to do this where you can easily take a screenshot and saves it to your clipboard. And then I'll just come here and paste it. So command V and I'll just paste that image. It's really convenient because you can quickly paste lots of screenshots without saving them to your computer. It just saves to your clipboard. So it's worth learning the command. And if you're on Windows, definitely search whatever that command is, I'm not sure what it is for Windows because I'm using Mac. But again, just taking some screenshots here, I go ahead and add it. Now, in this case, in order to implement this, we don't have some of these pieces inside the AI trading floor. We don't have some of these indicators, so I'm just gonna go ahead and let Cloud Code add these pieces to our indicators script and things like that. So now we're gonna be actually adding on to what was originally in here. And when you download the AI trading floor, what I add here today will be included as well. But the point is you can also add onto it, right? By just letting Cloud know what you wanna add. So let's go ahead and install some new indicators and we'll see if we can start to mimic some of these trades and start to see if we can create an algorithm to find some of these setups. Okay, so now it's asking me which idea do we wanna build into the floor first? I'm gonna go ahead with the anchored VWOP strategy. And by the way, I gave those images and here's what it says, these are great. This is useful. Now I can see some more information about how this works. Now it's building a set of to-dos. It's gonna start adding those indicators. We'll go from there. All right, so we can see that it's adding the anchored VWOP trend. Here's what's getting added. All right, so now let's check this strategy out. We can see that it's making a few more adjustments to the actual display here, but I'll go ahead and get started. One thing I'm noticing is that the anchor VWOP trend is actually beating most of the other strategies that we're currently in there. So that's a pretty cool sign. Let's see, anchor VWOP, it seems to be doing really well. Let's see, on NVIDIA, interestingly enough, it didn't beat just a simple SMA crossover. But on Apple, it's doing better. In most assets, it's doing better, not on Microsoft. Let's see, let's see here. Yeah, did the best on Gold, on Bitcoin. You can see the difference here between the simple crossover, which was 8,000%. Obviously, this is Bitcoin, right? So it's a trending asset. You would have done great just to hold it. But what we're looking at is the difference between these strategies versus just holding something is the max drawdown, okay? In most cases, if you were to still hold very volatile assets, the max drawdown is gonna be pretty high. But with, if you combine strategies, obviously we're trying to reduce our max drawdown. So let's look at the anchor VWOP. Max drawdown's still high, but you can see the total equity curve actually looks much smoother than even just the Bitcoin chart in general. If you look here, look at this is really interesting. Here you can see there was a huge dip in Bitcoin, but if you look at the equity curve here, that dip is basically not even there. It just stops trading, right? Which is really what we wanna see. It flans out a lot of those dips and maintains the uptrends. So that's a really good sign, okay? And you can see that the anchored VWOP did significantly better than anything else here for Bitcoin, which is really cool. Tesla as well, the previous strategy we had was 500%. This one is now 1,900% for anchored VWOP. So really cool to see that whole process where I didn't know that this one was gonna be great. I just literally picked the most recent strategy I found on trade line. And you just saw that in real time, how I did into the AI trading team. And look, we found a new potential strategy that we'd wanna potentially do, right? So here is the diverse approach for all the anchored VWOPs. We have six different legs that are being combined into this portfolio. And we see the sharp ratio is two, which is great. This is in sample though. So this is like, this is optimized. This is, in some sense, you can say this is cheating because this is in sample. You can see the total return if we started in 2016. So yeah, it looks great and all. But let's look at the out of sample. There's not that much time on the out of sample. It's just a year here and it's 10% return to nothing fantastic, but the sharp ratio is still solid. Calmar is great. You can see that the max drawn on is very low, right? And the compound annual growth rate was 10. So this is what we're looking at. The main things we wanna look at, the difference between these two, again, here we can see calmar ratio is 2.36, right? So what I like to think about is, if my compound annual growth rate is 36%, and my extra amount is negative 15%, that's negative 15% over the entire duration of the 10 years, by the way. So that's a max drawdown for this entire 10 year period, but on average every 10 years, this is in sample. Again, cheating, a quote unquote cheating in sample is a 36%. So the way I like to think about this is, I could potentially consider using leverage in this case, because I'm more than happy with a 15% max drawdown. Maybe I'd be willing to go 20, 25%, 30% max drawdown, which means I could, if I'm willing to accept a 30% max drawdown, then I can potentially double this as well. So that's where it gets interesting. What you really wanna focus on is what's my calmar ratio? And if my calmar ratio is very high, then I can start potentially considering using leverage. This is just, let's say theoretical, and this is not financial advice or anything, this is just for educational purposes, but you get the point, we can start to consider, if I can get my max drawdown low enough, that opens up the door for me to consider other options, like adding leverage, if I wanna increase my max compound, you know, the growth rate. So yeah, some different ideas here, I'm definitely happy with the way that this came out, but hopefully you see the pattern where we can go and we can add things to the AI trading floor, and immediately start testing new ideas.
