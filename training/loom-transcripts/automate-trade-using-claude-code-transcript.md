# Automate Trade Using Claude Code — Transcript

**Source:** `loom-videos/automate-trade-using-claude-code.mp4`
**Duration:** 267.4s (4.5 min)
**Language:** en (prob 1.00)

---

[2.8s - 5.4s] All right, so we'll go ahead and get started here.

[5.4s - 7.8s] And this document, the text for this

[7.8s - 9.4s] will be right underneath this video.

[9.4s - 11.9s] So what you're gonna do is just basically go and copy this

[11.9s - 14.4s] and just open up Cloud Code,

[14.4s - 15.9s] which you should know how to do at this point

[15.9s - 17.5s] if you watch this setup guide and all that.

[17.5s - 20.6s] You can just literally paste all of that in.

[20.6s - 22.6s] And then now it will have everything you need to know

[22.6s - 25.2s] to get started with this setup

[25.2s - 28.3s] for our kind of automated environment.

[28.3s - 31.4s] So it is creating the Python file for us,

[31.4s - 33.0s] making that JSON file for us.

[33.0s - 34.5s] You don't have to worry about what this means.

[34.5s - 37.2s] Basically, all you need to know is when you drop in

[37.2s - 39.0s] that prompt that I gave you,

[39.0s - 41.0s] it will start making all this on its own.

[41.0s - 43.0s] And there we have it, it gave us the whole files now.

[43.0s - 44.1s] All we need to do to run it,

[44.1s - 47.1s] you can literally just ask it how would I run this file.

[47.1s - 48.0s] I'll show you that in a second,

[48.0s - 50.6s] but just open up the terminal,

[50.6s - 53.8s] and paste this in just the name of the script right here.

[54.8s - 58.1s] And now we'll be able to see Tesla.

[59.5s - 61.2s] And we can see the closing price

[61.2s - 62.8s] and our current position.

[62.8s - 65.8s] So now let's move on to the next phase.

[65.8s - 68.6s] And let's ask it to now add in those lines

[68.6s - 69.5s] that I talked about.

[69.5s - 71.8s] This way we'll actually start to enter a trade

[71.8s - 74.8s] in our simulation here when it crosses through a line.

[74.8s - 76.6s] So let's do that next.

[76.6s - 78.7s] It just zoomed in here just a little bit easier to see.

[78.7s - 79.7s] Now all you gotta do is say,

[79.7s - 82.1s] hey, let's do phase two now on the crossing line.

[82.1s - 85.2s] And it will go ahead and switch the configuration file for you.

[85.2s - 86.0s] Now it goes to static.

[86.0s - 88.5s] Right now we're gonna actually set a line

[88.5s - 90.4s] at which we want to enter that across.

[90.4s - 95.4s] So we can see that the buy above line was set to 379.02

[96.6s - 98.9s] and the cell target was 379.17.

[98.9s - 100.8s] And here you can actually see,

[100.8s - 103.8s] we had the close price above that target.

[103.8s - 106.1s] So it bought it and then we had the next minute.

[106.1s - 110.2s] We had a close price above our cell target.

[110.2s - 112.1s] So we sold it and there's pretty cool.

[112.1s - 113.4s] So a little P&L right there.

[113.4s - 115.4s] So that's the system working.

[115.4s - 116.9s] All right, we want to go into phase three now

[116.9s - 118.8s] and let's actually use an EMA

[118.8s - 121.9s] or some kind of more sophisticated target.

[121.9s - 123.6s] Okay, so all you gotta do is type in,

[123.6s - 125.2s] let's do phase three with EMA.

[125.2s - 128.2s] And now you can see it's setting the parameters here.

[128.2s - 133.3s] So now we are looking to enter when we cross above the EMA

[133.3s - 135.5s] and the logic is already set in here inside the script.

[135.5s - 138.1s] Again, all you had to do is type or enter that prompt

[138.1s - 139.4s] and it knows everything.

[139.4s - 141.7s] If you want to use other indicators, you can,

[141.7s - 143.3s] but for now we're just gonna look at the simple one.

[143.3s - 146.1s] Basically what it's looking for is when the buy signal

[146.1s - 148.5s] happens when the previous bars close

[148.6s - 152.7s] was less than the EMA and the current close is greater than.

[152.7s - 155.1s] So what it's gonna be looking for is that cross.

[155.1s - 157.3s] So now it's just gonna let it run here.

[157.3s - 159.6s] You can see that the current close is above the EMA.

[159.6s - 160.6s] So we haven't crossed over it.

[160.6s - 162.0s] We're technically above it right now.

[162.0s - 163.4s] We gotta come underneath it first

[163.4s - 165.5s] and then we can look for a cross.

[165.5s - 167.8s] Okay, so yeah, we're gonna wait for that to happen.

[167.8s - 170.0s] And then so here's a quick demo of what that looks like.

[170.0s - 173.2s] You can see the close is currently above the EMA here

[173.2s - 174.9s] and it drops underneath.

[174.9s - 176.6s] Now we're looking for that cross.

[176.6s - 178.2s] Then we just have the cross.

[178.2s - 179.8s] So purchases.

[179.8s - 183.0s] And now we're waiting for it to cross below the EMA

[183.0s - 184.6s] to exit that trade.

[184.6s - 186.0s] All right, so we can see the EMA here

[186.0s - 187.7s] and the closing price here.

[188.8s - 191.5s] We're still above it, still above it.

[192.5s - 193.9s] Waiting forward to cross below

[193.9s - 202.2s] and then we exit the trade and there's the exit.

[202.2s - 203.3s] And there you go, that's how that works.

[203.3s - 206.0s] So now we're actually doing an automated system

[206.0s - 209.3s] using an EMA process, right?

[209.3s - 210.5s] Or an EMA as our indicator.

[210.5s - 213.0s] And now we can just continue to expand on this.

[213.0s - 214.4s] You can literally just tell Claude,

[214.4s - 215.6s] whatever you wanna do at this point,

[215.6s - 217.5s] you have the basic setup here

[217.5s - 219.9s] and you have the kind of the engine, if you will,

[219.9s - 221.1s] to get started.

[221.1s - 222.6s] And now you can really expand on this.

[222.6s - 224.9s] You can start adding different conditions.

[224.9s - 228.4s] And now you can really just have fun testing all of this.

[228.4s - 231.0s] So those are the main stages of how you automate.

[231.0s - 233.5s] This is obviously a very simple first setup.

[233.5s - 234.8s] But as you start to test this out,

[234.8s - 235.6s] you start to play with it,

[235.6s - 239.1s] it'll become more and more intuitive for how to do this.

[239.1s - 240.7s] And then, yeah, so that's the main piece.

[240.7s - 242.9s] The next step is just connecting it to the broker,

[242.9s - 246.3s] where you just essentially, once these trigger,

[246.3s - 249.1s] you have Claude actually trigger that trade

[249.1s - 250.0s] on your broker accounts.

[250.0s - 252.5s] That's pretty much all the steps to getting started with this.

[252.5s - 254.0s] Obviously, it's an introduction.

[254.0s - 254.8s] We can go a lot deeper,

[254.8s - 257.3s] but I just wanted to show you the first couple steps.

[257.3s - 258.9s] I'm trying to make this as simple as possible.

[258.9s - 260.4s] So if you're interested in learning more about this,

[260.4s - 261.2s] let me know.

[261.2s - 262.1s] You can shoot me an email.

[262.1s - 263.7s] I'll make more advanced videos about this.

[263.7s - 265.5s] But this is a great place to get started

[265.5s - 267.6s] just to get your feet wet with automation.


---

## Clean Transcript

All right, so we'll go ahead and get started here. And this document, the text for this will be right underneath this video. So what you're gonna do is just basically go and copy this and just open up Cloud Code, which you should know how to do at this point if you watch this setup guide and all that. You can just literally paste all of that in. And then now it will have everything you need to know to get started with this setup for our kind of automated environment. So it is creating the Python file for us, making that JSON file for us. You don't have to worry about what this means. Basically, all you need to know is when you drop in that prompt that I gave you, it will start making all this on its own. And there we have it, it gave us the whole files now. All we need to do to run it, you can literally just ask it how would I run this file. I'll show you that in a second, but just open up the terminal, and paste this in just the name of the script right here. And now we'll be able to see Tesla. And we can see the closing price and our current position. So now let's move on to the next phase. And let's ask it to now add in those lines that I talked about. This way we'll actually start to enter a trade in our simulation here when it crosses through a line. So let's do that next. It just zoomed in here just a little bit easier to see. Now all you gotta do is say, hey, let's do phase two now on the crossing line. And it will go ahead and switch the configuration file for you. Now it goes to static. Right now we're gonna actually set a line at which we want to enter that across. So we can see that the buy above line was set to 379.02 and the cell target was 379.17. And here you can actually see, we had the close price above that target. So it bought it and then we had the next minute. We had a close price above our cell target. So we sold it and there's pretty cool. So a little P&L right there. So that's the system working. All right, we want to go into phase three now and let's actually use an EMA or some kind of more sophisticated target. Okay, so all you gotta do is type in, let's do phase three with EMA. And now you can see it's setting the parameters here. So now we are looking to enter when we cross above the EMA and the logic is already set in here inside the script. Again, all you had to do is type or enter that prompt and it knows everything. If you want to use other indicators, you can, but for now we're just gonna look at the simple one. Basically what it's looking for is when the buy signal happens when the previous bars close was less than the EMA and the current close is greater than. So what it's gonna be looking for is that cross. So now it's just gonna let it run here. You can see that the current close is above the EMA. So we haven't crossed over it. We're technically above it right now. We gotta come underneath it first and then we can look for a cross. Okay, so yeah, we're gonna wait for that to happen. And then so here's a quick demo of what that looks like. You can see the close is currently above the EMA here and it drops underneath. Now we're looking for that cross. Then we just have the cross. So purchases. And now we're waiting for it to cross below the EMA to exit that trade. All right, so we can see the EMA here and the closing price here. We're still above it, still above it. Waiting forward to cross below and then we exit the trade and there's the exit. And there you go, that's how that works. So now we're actually doing an automated system using an EMA process, right? Or an EMA as our indicator. And now we can just continue to expand on this. You can literally just tell Claude, whatever you wanna do at this point, you have the basic setup here and you have the kind of the engine, if you will, to get started. And now you can really expand on this. You can start adding different conditions. And now you can really just have fun testing all of this. So those are the main stages of how you automate. This is obviously a very simple first setup. But as you start to test this out, you start to play with it, it'll become more and more intuitive for how to do this. And then, yeah, so that's the main piece. The next step is just connecting it to the broker, where you just essentially, once these trigger, you have Claude actually trigger that trade on your broker accounts. That's pretty much all the steps to getting started with this. Obviously, it's an introduction. We can go a lot deeper, but I just wanted to show you the first couple steps. I'm trying to make this as simple as possible. So if you're interested in learning more about this, let me know. You can shoot me an email. I'll make more advanced videos about this. But this is a great place to get started just to get your feet wet with automation.
