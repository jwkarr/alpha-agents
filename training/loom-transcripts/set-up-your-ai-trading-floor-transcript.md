# Set Up Your Ai Trading Floor — Transcript

**Source:** `loom-videos/set-up-your-ai-trading-floor.mp4`
**Duration:** 513.6s (8.6 min)
**Language:** en (prob 1.00)

---

[0.0s - 2.4s] Hey, and welcome to the AI trading floor in this video.

[2.4s - 5.3s] We're going to go ahead and get started and build out your AI trading team.

[5.7s - 9.3s] It's going to be a lot faster than you would expect because I have everything

[9.6s - 14.7s] packaged up into a skill that you can simply download and install in just a few

[14.7s - 19.4s] minutes. So in this video, I'm going to assume that you've already installed

[19.4s - 22.0s] cloud code and that you're familiar with cloud code.

[22.9s - 25.7s] If you want to learn how to install it, you can go below into the content sections.

[25.7s - 27.6s] You'll see the cloud code install module.

[28.4s - 32.4s] Okay. So the first thing you're going to do to get started is just download this zip

[32.4s - 36.0s] file. It will be below this video. You just click the button, download it and just

[36.0s - 39.0s] drop it into the folder or the workspace that you're going to be working out of

[39.0s - 41.2s] inside of Visual Studio or inside of cursor.

[41.4s - 44.7s] So just open up the workspace and drop that zip file right in there.

[44.7s - 48.0s] Okay. So that's what I've already done. I'm going to go ahead and double click

[48.0s - 50.9s] and unzip this and I'm just going to delete this. Now we don't need it.

[51.3s - 55.1s] So now I have the AI trading floor. It's right here and now we'll go ahead and get

[55.1s - 62.0s] started. So for this example, I'm going to use the extension for cloud code.

[63.3s - 67.0s] Again, I show how to do this already in the installation.

[67.2s - 69.9s] So I'm assuming again that you're semi familiar with cloud code.

[70.3s - 74.6s] I'll go ahead and get started. All right.

[74.6s - 81.3s] The first thing I'm going to do is simply load the AI trading floor skill.

[90.9s - 94.6s] Okay. Now it's going to ask you what do you want to do?

[94.7s - 97.1s] If it's the first time, go ahead and say guide a tutorial.

[107.2s - 109.1s] Okay. And here are the things that it's going to run through.

[109.5s - 112.1s] First, it's going to ask you about permissions and things like that.

[112.6s - 114.4s] Then it's going to set up the toolbox.

[114.4s - 118.9s] So we're going to make sure that we have Python installed as well as all the

[119.2s - 124.3s] libraries we need, then it's going to connect to market data, download some data

[124.3s - 127.3s] so that you can get started. Then we're going to run our first test.

[128.4s - 134.0s] So here it's just asking if we want to make a cloud.md file and set up our

[134.0s - 135.9s] dot cloud. So we're going to check if it exists.

[135.9s - 139.8s] If it doesn't, it's going to do this properly where we want dot cloud

[139.8s - 142.5s] folder. This is just the proper structure that cloud uses.

[149.5s - 151.8s] Okay. So you can see that it's adding these permissions.

[151.8s - 156.0s] This is useful. This way you don't have to say yes to everything,

[156.0s - 160.7s] but you can deny this if you want to actually just have it have to manually

[160.7s - 166.8s] prove everything. Okay. Now we're installing the cloud.md file.

[166.9s - 168.4s] Again, this is just our basic setup.

[169.4s - 172.9s] So worth doing here, you see our cloud.md file.

[180.7s - 183.2s] Okay. All right.

[183.2s - 186.9s] So we'll be at this step now. You'll see that we'll have a dot cloud folder with

[186.9s - 191.1s] the skills and the AI trading floor inside the skills folder, settings.json,

[191.7s - 195.9s] which has this experimental agents team, as well as our permissions.

[197.0s - 199.6s] And if you ever want to get rid of the permissions, you can just delete this,

[199.6s - 201.6s] by the way, we'll just ask you again for everything.

[202.2s - 203.5s] And then we got our cloud.md.

[203.5s - 206.2s] So the repository is properly set up.

[206.3s - 210.2s] You'll also notice here, you won't be able to see, at least on a Mac,

[210.4s - 214.0s] that because it's a dot cloud, you won't see like a dot folders here.

[214.4s - 217.8s] But it is here when you open up the repository inside a visual studio or

[217.8s - 219.7s] cursor, you'll see it right here. Okay.

[220.5s - 223.2s] Now it's asking if you want to create a virtual environment, install the

[223.2s - 228.4s] requirements. So yes, we want to do that. And that's going to create essentially

[228.6s - 231.7s] all the packages that we need in order to run all the back tests and things like

[231.7s - 251.3s] that. Okay, cool. Now we will have our virtual environment set up.

[252.3s - 255.9s] And the next thing we're going to do is install the market data.

[256.5s - 260.1s] To get started, you can just use free Yahoo Finance data.

[260.3s - 262.2s] There's no API key required, anything.

[262.2s - 263.5s] So let's go ahead and get started with that.

[264.5s - 268.9s] And then we can just do a simple test with Apple, for example.

[277.0s - 280.6s] Okay, you'll see a data folder here now, and we have the Apple data.

[282.8s - 284.2s] It's going to run our first back test.

[284.9s - 287.4s] You click on the out here, you'll be able to see exactly what's happening.

[287.9s - 289.0s] Okay. And there we go.

[289.0s - 290.2s] We got our first test.

[291.5s - 293.8s] Pretty cool. Now, this is the fun part.

[293.9s - 297.8s] If you go and click into reports, just go ahead and open this HTML file.

[297.8s - 301.4s] I normally just reveal it in the Finder or if you're on Mac,

[301.4s - 305.8s] wherever it is in your computer, double click it and it will pull up on your

[305.8s - 306.9s] browser. Okay.

[306.9s - 309.5s] So here is the first test that we just ran.

[310.4s - 314.7s] It will be saved here under Apple and yeah,

[314.7s - 319.6s] you can go ahead and zoom in if you want and you can see the equity curve here.

[321.8s - 322.8s] And yeah.

[322.8s - 327.0s] So we can see the total return, the compound annual growth rate,

[327.0s - 330.3s] the max drawdown, the win rate, the number of trades, final equity.

[330.6s - 332.4s] I get just assuming starting with $10,000.

[333.0s - 335.4s] And then the calmer ratio, I think is really important.

[335.4s - 339.1s] It's basically taking the CAGR and dividing it by the max drawdown.

[340.0s - 341.6s] If you're not familiar with these terms, don't worry.

[341.6s - 343.0s] Over time, they'll make more sense.

[343.0s - 345.8s] The sharp ratio is essentially the smoothness of the equity curve.

[346.0s - 350.7s] You can think of it like that in the calmer ratio is the compound annual

[350.7s - 352.1s] growth rate divided by the max drawdown.

[352.1s - 356.1s] So ideally what I like to see is like a calmer of at least one.

[356.3s - 359.6s] That's like a great strategy because it means that your compound annual growth

[359.6s - 364.0s] rate is effectively each year equivalent to the max drawdown of the

[364.0s - 365.8s] entire duration of that strategy.

[365.8s - 367.4s] So that usually is a good sign.

[367.6s - 370.1s] Again, as you do this more and as we go through this, these things will

[370.1s - 371.7s] become more and more intuitive for you.

[371.9s - 375.0s] So let's go ahead and do another test here.

[377.6s - 381.6s] So now you pretty much have your AI trading team set up and ready to go.

[381.9s - 386.0s] You can at this point really just start adding as many strategies as you want.

[386.0s - 386.9s] And that's what we'll do now.

[386.9s - 389.6s] I'll just go through a couple of examples and then we'll start digging

[389.6s - 391.9s] into kind of how this works and how you can really build this out.

[391.9s - 392.5s] So, okay.

[392.5s - 395.3s] So here it's coming up with different ideas and just going to start testing them.

[399.8s - 401.8s] All right, let's see.

[402.8s - 404.0s] I'm just going to refresh this page.

[405.2s - 405.4s] Okay.

[406.0s - 411.5s] So now we have the Nvidia crossover and we have a mean

[411.5s - 415.9s] reversion strategy here for Apple.

[416.9s - 420.0s] And then you can also see that the indicators get put on the screen as well

[420.0s - 421.8s] when you start adding these different strategies.

[423.9s - 424.2s] Okay.

[424.6s - 427.1s] So this is obviously Nvidia, right?

[427.1s - 430.4s] It's just us choosing a trend falling strategy on Nvidia, which of course

[430.4s - 431.4s] would have worked really well.

[432.1s - 435.8s] You can see here is where we're entering this trade.

[437.8s - 439.1s] Here's where it exits the trade.

[440.9s - 444.3s] And you can see some of the losses that would have happened here during the

[444.3s - 445.6s] chop, right?

[445.6s - 449.1s] So we have entering here and exit here.

[449.2s - 452.7s] So we're going to take some losses there and you can see equity curve goes down.

[453.1s - 455.5s] Then on the trends, obviously it does really well.

[455.5s - 459.3s] So here's a huge win from here to here.

[460.3s - 464.4s] Yeah, you can see it better here, okay, and you can see the equity

[464.4s - 465.1s] to really increase there.

[465.3s - 465.6s] Okay.

[465.6s - 470.0s] So now we can look again, total return, camera ratio here.

[471.2s - 472.8s] And yeah, there you have it.

[472.8s - 477.0s] So now we're in a good position to really start testing a lot of different ideas.

[477.0s - 478.9s] In the next video, we're going to dive into more details.

[479.2s - 482.3s] The next things we want to do is start testing lots of different strategies.

[482.3s - 483.3s] I'm going to show you how to do that.

[483.3s - 485.7s] Then I'm going to show you how to set up a goal and have cloud code try to

[485.7s - 488.1s] achieve that goal without you having to manually prompt it.

[488.3s - 490.7s] It's going to go through and try to solve a problem on its own.

[490.9s - 494.4s] This is where you can get it to work for you for a long period of time and keep

[494.4s - 495.6s] testing and keep trying things.

[496.0s - 496.6s] So we'll go through that.

[496.9s - 500.5s] I'll also show you how we can set up the portfolio optimization and different

[500.5s - 502.2s] out of sample tests and things like that.

[502.2s - 506.0s] So yeah, very excited to dive into this, but at this point you'll officially

[506.0s - 509.6s] have your AI trading team, you'll officially be able to start testing

[509.6s - 511.1s] whatever ideas you can come up with.

[511.3s - 512.9s] So let's go ahead and dive into the next video now.


---

## Clean Transcript

Hey, and welcome to the AI trading floor in this video. We're going to go ahead and get started and build out your AI trading team. It's going to be a lot faster than you would expect because I have everything packaged up into a skill that you can simply download and install in just a few minutes. So in this video, I'm going to assume that you've already installed cloud code and that you're familiar with cloud code. If you want to learn how to install it, you can go below into the content sections. You'll see the cloud code install module. Okay. So the first thing you're going to do to get started is just download this zip file. It will be below this video. You just click the button, download it and just drop it into the folder or the workspace that you're going to be working out of inside of Visual Studio or inside of cursor. So just open up the workspace and drop that zip file right in there. Okay. So that's what I've already done. I'm going to go ahead and double click and unzip this and I'm just going to delete this. Now we don't need it. So now I have the AI trading floor. It's right here and now we'll go ahead and get started. So for this example, I'm going to use the extension for cloud code. Again, I show how to do this already in the installation. So I'm assuming again that you're semi familiar with cloud code. I'll go ahead and get started. All right. The first thing I'm going to do is simply load the AI trading floor skill. Okay. Now it's going to ask you what do you want to do? If it's the first time, go ahead and say guide a tutorial. Okay. And here are the things that it's going to run through. First, it's going to ask you about permissions and things like that. Then it's going to set up the toolbox. So we're going to make sure that we have Python installed as well as all the libraries we need, then it's going to connect to market data, download some data so that you can get started. Then we're going to run our first test. So here it's just asking if we want to make a cloud.md file and set up our dot cloud. So we're going to check if it exists. If it doesn't, it's going to do this properly where we want dot cloud folder. This is just the proper structure that cloud uses. Okay. So you can see that it's adding these permissions. This is useful. This way you don't have to say yes to everything, but you can deny this if you want to actually just have it have to manually prove everything. Okay. Now we're installing the cloud.md file. Again, this is just our basic setup. So worth doing here, you see our cloud.md file. Okay. All right. So we'll be at this step now. You'll see that we'll have a dot cloud folder with the skills and the AI trading floor inside the skills folder, settings.json, which has this experimental agents team, as well as our permissions. And if you ever want to get rid of the permissions, you can just delete this, by the way, we'll just ask you again for everything. And then we got our cloud.md. So the repository is properly set up. You'll also notice here, you won't be able to see, at least on a Mac, that because it's a dot cloud, you won't see like a dot folders here. But it is here when you open up the repository inside a visual studio or cursor, you'll see it right here. Okay. Now it's asking if you want to create a virtual environment, install the requirements. So yes, we want to do that. And that's going to create essentially all the packages that we need in order to run all the back tests and things like that. Okay, cool. Now we will have our virtual environment set up. And the next thing we're going to do is install the market data. To get started, you can just use free Yahoo Finance data. There's no API key required, anything. So let's go ahead and get started with that. And then we can just do a simple test with Apple, for example. Okay, you'll see a data folder here now, and we have the Apple data. It's going to run our first back test. You click on the out here, you'll be able to see exactly what's happening. Okay. And there we go. We got our first test. Pretty cool. Now, this is the fun part. If you go and click into reports, just go ahead and open this HTML file. I normally just reveal it in the Finder or if you're on Mac, wherever it is in your computer, double click it and it will pull up on your browser. Okay. So here is the first test that we just ran. It will be saved here under Apple and yeah, you can go ahead and zoom in if you want and you can see the equity curve here. And yeah. So we can see the total return, the compound annual growth rate, the max drawdown, the win rate, the number of trades, final equity. I get just assuming starting with $10,000. And then the calmer ratio, I think is really important. It's basically taking the CAGR and dividing it by the max drawdown. If you're not familiar with these terms, don't worry. Over time, they'll make more sense. The sharp ratio is essentially the smoothness of the equity curve. You can think of it like that in the calmer ratio is the compound annual growth rate divided by the max drawdown. So ideally what I like to see is like a calmer of at least one. That's like a great strategy because it means that your compound annual growth rate is effectively each year equivalent to the max drawdown of the entire duration of that strategy. So that usually is a good sign. Again, as you do this more and as we go through this, these things will become more and more intuitive for you. So let's go ahead and do another test here. So now you pretty much have your AI trading team set up and ready to go. You can at this point really just start adding as many strategies as you want. And that's what we'll do now. I'll just go through a couple of examples and then we'll start digging into kind of how this works and how you can really build this out. So, okay. So here it's coming up with different ideas and just going to start testing them. All right, let's see. I'm just going to refresh this page. Okay. So now we have the Nvidia crossover and we have a mean reversion strategy here for Apple. And then you can also see that the indicators get put on the screen as well when you start adding these different strategies. Okay. So this is obviously Nvidia, right? It's just us choosing a trend falling strategy on Nvidia, which of course would have worked really well. You can see here is where we're entering this trade. Here's where it exits the trade. And you can see some of the losses that would have happened here during the chop, right? So we have entering here and exit here. So we're going to take some losses there and you can see equity curve goes down. Then on the trends, obviously it does really well. So here's a huge win from here to here. Yeah, you can see it better here, okay, and you can see the equity to really increase there. Okay. So now we can look again, total return, camera ratio here. And yeah, there you have it. So now we're in a good position to really start testing a lot of different ideas. In the next video, we're going to dive into more details. The next things we want to do is start testing lots of different strategies. I'm going to show you how to do that. Then I'm going to show you how to set up a goal and have cloud code try to achieve that goal without you having to manually prompt it. It's going to go through and try to solve a problem on its own. This is where you can get it to work for you for a long period of time and keep testing and keep trying things. So we'll go through that. I'll also show you how we can set up the portfolio optimization and different out of sample tests and things like that. So yeah, very excited to dive into this, but at this point you'll officially have your AI trading team, you'll officially be able to start testing whatever ideas you can come up with. So let's go ahead and dive into the next video now.
