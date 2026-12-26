# How To Automate Trading — Transcript

**Source:** `loom-videos/how-to-automate-trading.mp4`
**Duration:** 205.4s (3.4 min)
**Language:** en (prob 1.00)

---

[0.0s - 2.1s] So in this video, I'm going to walk through how to set up

[2.1s - 6.1s] a very simple automated trading system.

[6.1s - 7.7s] And this will get your feet wet.

[7.7s - 9.7s] It will allow you to start understanding

[9.7s - 13.5s] how you can use Cloud Code to set up really any kind

[13.5s - 16.1s] of trading automated trading system you'd want.

[16.1s - 17.8s] Okay, so I'm going to go through it very slowly.

[17.8s - 19.7s] We're going to start with a very simple basics

[19.7s - 22.1s] and then we'll add onto it from there, okay?

[22.1s - 24.4s] And you might see some lines of code.

[24.4s - 27.0s] Don't worry when we're in Cloud

[27.0s - 27.9s] and we're using Cloud Code.

[27.9s - 29.1s] It's going to write the code for us.

[29.1s - 31.1s] So we're just going to talk in plain English,

[31.1s - 33.2s] but I just want to walk through some of the steps here, all right?

[33.2s - 36.1s] So we're going to start from just a simple line of code

[36.1s - 38.3s] and then we're going to end up building that brain,

[38.3s - 39.7s] that trading agent, okay?

[39.7s - 42.2s] And it's going to be using an algorithmic trading.

[42.2s - 45.4s] Okay, there's really four steps.

[45.4s - 48.9s] Okay, first is we want to fetch the data.

[48.9s - 52.6s] Next, we want to just test it with a very simple,

[52.6s - 55.6s] let's say just simple line, can we get the system

[55.6s - 58.0s] to document that it would have entered a trade

[58.0s - 60.6s] if it crossed a simple threshold?

[60.6s - 64.4s] Then we'll change that static line into an indicator, right?

[64.4s - 67.1s] So we go from just like an example static

[67.1s - 70.0s] to now we're using an indicator like an EMA or something like that.

[70.0s - 72.9s] And then later we can start stacking signals

[72.9s - 75.5s] so we can start having a compound condition, okay?

[75.5s - 77.9s] So if that sounds confusing, don't worry.

[77.9s - 79.3s] I'm going to break this down.

[79.3s - 80.3s] The first thing that we're going to do

[80.3s - 81.3s] is we're going to get the data, okay?

[81.3s - 83.8s] So again, I'll walk you through this in a second.

[83.8s - 84.9s] We'll actually jump in the Cloud Code

[84.9s - 86.7s] and show you how to do it line by line.

[86.7s - 88.7s] And again, you don't have to worry about the code here.

[88.7s - 90.3s] But the point is we're going to be using

[90.3s - 92.5s] the Yahoo Finance for our test here.

[92.5s - 94.3s] We don't need any API keys or anything like that.

[94.3s - 96.3s] So we can just get started testing.

[97.2s - 99.7s] What we'll see is that we'll get data back, okay?

[99.7s - 101.0s] So we'll start seeing data coming in

[101.0s - 102.6s] and that's like the first good sign.

[102.6s - 105.7s] Now we have data, we can actually start using the data,

[105.7s - 108.3s] we can plot it, we can add indicators, et cetera, okay?

[108.3s - 111.0s] So first step, do we see the data coming in?

[111.0s - 112.4s] And again, we're going to walk through all these steps

[112.4s - 115.2s] but I just want to show you theoretically what we're going to do.

[115.2s - 117.9s] Then we'll do a very simple example.

[117.9s - 121.1s] If the price goes above a certain line, buy it.

[121.1s - 124.1s] If it goes past that cell target, sell it, okay?

[124.1s - 125.0s] Very simple.

[125.0s - 126.7s] So it's going to look something like this.

[126.7s - 128.3s] We'll just have, we'll get the price in

[128.3s - 130.3s] and then we'll say, okay, if it crosses this line,

[130.3s - 132.7s] buy it across this line, sell it, okay?

[132.7s - 134.3s] Very simple.

[134.3s - 137.5s] Now, again, I'll walk through all this

[137.5s - 140.4s] but basically we'll be able to see exactly what's happening.

[140.4s - 142.1s] We'll be able to see the position.

[142.1s - 143.6s] We'll be able to see when we buy something,

[143.6s - 145.2s] we'll be able to see all that, okay?

[145.2s - 150.3s] Then what we're going to do is we're going to add a condition

[150.3s - 154.1s] where we have an actual moving average.

[154.1s - 157.9s] So now instead of using a line like this, okay,

[157.9s - 162.3s] now we can see as soon as the price crosses that EMA in this case,

[162.3s - 165.3s] we buy it and we'd sell it when it crosses back over, okay?

[165.3s - 167.8s] So then we'll build this out and we can see

[167.8s - 170.6s] a little bit more of an advanced strategy than later on.

[170.6s - 172.7s] You can learn how to start stacking these, right?

[172.7s - 175.9s] You can say the price is above the EMA and the 14,

[175.9s - 178.2s] sorry, the RSI 14 is above 50

[178.2s - 182.5s] and the volume is above it's 1.5 of its 20-day average

[182.5s - 184.8s] or however you want to set it up relative volume is high.

[184.8s - 187.1s] Then you can start stacking these conditions

[187.1s - 188.6s] and the compound conditions

[188.6s - 191.3s] and then you can really start creating a trading strategy

[191.3s - 192.2s] that you can automate, right?

[192.2s - 193.8s] So that's the idea here.

[193.8s - 194.6s] So that's what we're going to do.

[194.6s - 196.8s] I just want to show you the theory first of what we're doing.

[196.8s - 198.7s] We're starting with something very simple,

[198.7s - 201.6s] just getting the data first, moving into simple lines

[201.6s - 203.9s] and then we'll do an actual indicator

[203.9s - 205.5s] and then we'll start stacking them.


---

## Clean Transcript

So in this video, I'm going to walk through how to set up a very simple automated trading system. And this will get your feet wet. It will allow you to start understanding how you can use Cloud Code to set up really any kind of trading automated trading system you'd want. Okay, so I'm going to go through it very slowly. We're going to start with a very simple basics and then we'll add onto it from there, okay? And you might see some lines of code. Don't worry when we're in Cloud and we're using Cloud Code. It's going to write the code for us. So we're just going to talk in plain English, but I just want to walk through some of the steps here, all right? So we're going to start from just a simple line of code and then we're going to end up building that brain, that trading agent, okay? And it's going to be using an algorithmic trading. Okay, there's really four steps. Okay, first is we want to fetch the data. Next, we want to just test it with a very simple, let's say just simple line, can we get the system to document that it would have entered a trade if it crossed a simple threshold? Then we'll change that static line into an indicator, right? So we go from just like an example static to now we're using an indicator like an EMA or something like that. And then later we can start stacking signals so we can start having a compound condition, okay? So if that sounds confusing, don't worry. I'm going to break this down. The first thing that we're going to do is we're going to get the data, okay? So again, I'll walk you through this in a second. We'll actually jump in the Cloud Code and show you how to do it line by line. And again, you don't have to worry about the code here. But the point is we're going to be using the Yahoo Finance for our test here. We don't need any API keys or anything like that. So we can just get started testing. What we'll see is that we'll get data back, okay? So we'll start seeing data coming in and that's like the first good sign. Now we have data, we can actually start using the data, we can plot it, we can add indicators, et cetera, okay? So first step, do we see the data coming in? And again, we're going to walk through all these steps but I just want to show you theoretically what we're going to do. Then we'll do a very simple example. If the price goes above a certain line, buy it. If it goes past that cell target, sell it, okay? Very simple. So it's going to look something like this. We'll just have, we'll get the price in and then we'll say, okay, if it crosses this line, buy it across this line, sell it, okay? Very simple. Now, again, I'll walk through all this but basically we'll be able to see exactly what's happening. We'll be able to see the position. We'll be able to see when we buy something, we'll be able to see all that, okay? Then what we're going to do is we're going to add a condition where we have an actual moving average. So now instead of using a line like this, okay, now we can see as soon as the price crosses that EMA in this case, we buy it and we'd sell it when it crosses back over, okay? So then we'll build this out and we can see a little bit more of an advanced strategy than later on. You can learn how to start stacking these, right? You can say the price is above the EMA and the 14, sorry, the RSI 14 is above 50 and the volume is above it's 1.5 of its 20-day average or however you want to set it up relative volume is high. Then you can start stacking these conditions and the compound conditions and then you can really start creating a trading strategy that you can automate, right? So that's the idea here. So that's what we're going to do. I just want to show you the theory first of what we're doing. We're starting with something very simple, just getting the data first, moving into simple lines and then we'll do an actual indicator and then we'll start stacking them.
