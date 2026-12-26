# Connect Broker With Claude Code — Transcript

**Source:** `loom-videos/connect-broker-with-claude-code.mp4`
**Duration:** 836.8s (13.9 min)
**Language:** en (prob 1.00)

---

[1.0s - 6.0s] In this video, we're going to talk about how to connect to a broker account, I'm just going

[6.0s - 11.6s] to be connecting to swab, all right, and you'll see the skill here extracting vision.

[11.6s - 17.6s] Okay, I call it extracting vision because in cloud code, oftentimes we're trying to push

[17.6s - 21.6s] our idea into cloud and say, hey, this is what I want, and you're trying to describe what

[21.6s - 22.6s] you want.

[22.6s - 28.4s] And you're trying to explain your vision, but it's a lot easier to have cloud pull division

[28.4s - 31.0s] out of you with the set of questions.

[31.0s - 33.0s] So we're going to do extracting vision.

[33.0s - 38.3s] And now I'm just going to quickly dictate and explain what the objective is.

[38.3s - 47.1s] We want to build a process to be able to place trades on my Charles swab account.

[47.1s - 49.5s] So walk me through how to set that up.

[49.5s - 57.2s] And let's turn that into a tool that we can use.

[57.2s - 61.8s] So by the way, in order to get set up with this, if you go to developer.swab.com and you

[61.8s - 65.8s] have to sign up, and then you have to request the API access, which I already did.

[65.8s - 68.6s] I think it takes like, it took like 24 hours.

[68.6s - 71.5s] So it's not instantaneous.

[71.5s - 73.2s] So that's just the first step.

[73.2s - 75.7s] Okay, now it's going to start asking me the questions, right?

[75.7s - 79.2s] So I currently have the developer account, but no application.

[79.2s - 91.5s] So it's been approved or rather the application has been approved, but I have API access.

[91.5s - 93.4s] And it's aware of how the desk works.

[93.4s - 97.0s] So I want to say, I want to be able to do both, I want to be able to place it with

[97.0s - 103.8s] the CLI command, in other words, a command line interface or scale that's doing it by hand,

[103.8s - 118.0s] but also later on, the desks will be doing it by the way, whenever there are multiple check

[118.0s - 122.2s] marks in the current version of Glod, they might fix this by the time you watch this, but

[122.2s - 124.8s] there's no like next button.

[124.8s - 128.6s] Normally when you select something, it just immediately takes you next here.

[128.6s - 129.6s] There's no next button.

[129.6s - 133.8s] So you just come here and click the next tab manually.

[135.8s - 141.3s] Okay, now it's asking me some important questions about how I want to set up my guardrails.

[141.3s - 147.8s] So I'm going to just say other and I'm going to just chat with it about this.

[147.8s - 154.8s] I want to be able to review and preview the trades.

[154.8s - 165.0s] I think the best setup here is for us to have a configuration in the config folder.

[165.0s - 170.2s] We're going to put a Brokers.json and then inside the Brokers.json, we'll set all of

[170.2s - 174.1s] our broker accounts and we'll set all of our restrictions, right?

[174.1s - 182.8s] So like we can set our max trade, for example, all the safety parameters will go in that Brokers.json.

[182.8s - 186.0s] So what I'm doing now is I'm just creating some architecture.

[186.0s - 190.6s] We always want to have our configurations set in their own configuration files, so it makes

[190.6s - 192.2s] it very clean.

[192.2s - 196.4s] So now we're going to have a configuration specifically for Brokers.

[196.4s - 203.0s] And we can set up our max risk, et cetera, inside of one place, one configuration file

[203.0s - 207.0s] that will manage all of that.

[207.0s - 210.8s] Now it's showing me how it thinks we should set up the Brokers.json.

[210.8s - 215.6s] We're going to have a mode confirm or mode auto.

[215.6s - 217.3s] That sounds great.

[217.3s - 221.4s] Here's the config Brokers.json where all the accounts, limits and modes go.

[221.4s - 225.0s] Perfect.

[225.0s - 226.0s] This looks great.

[226.0s - 235.3s] Okay.

[235.3s - 236.3s] So we have the plan.

[236.3s - 244.6s] We'll see it makes a vision document and a progress document.

[244.6s - 248.3s] So it has everything that you talked about, the entire plan, as well as where you are in

[248.3s - 251.5s] the process so far, what are like all the steps.

[251.5s - 260.1s] So this allows you to keep track of building anything you want really in a very simple, easy

[260.1s - 261.1s] to follow process.

[261.1s - 266.0s] You simply explain what you want and then Claude will turn that into a project with your all

[266.0s - 270.9s] of your decisions in the vision MD and all of the progress as it moves through the project

[270.9s - 273.3s] in the progress MD file.

[273.3s - 275.6s] So I'm just going to basically start going through the steps.

[275.6s - 281.1s] Now this is kind of where I'm going to just again, go through the process, but you don't

[281.1s - 283.5s] have to follow this video.

[283.5s - 289.0s] The whole point is that you learn how to have Claude walk you through whatever you're trying

[289.0s - 290.0s] to set up.

[290.0s - 292.7s] So I'm just going to literally go through, listen to what Claude's telling me, and do

[292.7s - 293.7s] these steps.

[293.7s - 297.6s] I'll kind of share as I go, but again, I don't want you to think that this video is like a

[297.6s - 302.5s] tutorial on how to set up your Schwab account.

[302.5s - 309.3s] This is more so tutorial on how to have Claude understand your project objective and then kind

[309.3s - 313.5s] of build whatever you want and also have it walk you through the steps.

[313.5s - 320.0s] So I'm in the Schwab account now and it says login and then go to accounts or sorry, go to

[320.0s - 322.1s] dashboard apps create app, which is what I did.

[322.1s - 328.5s] I'm in the create app here and then it says under APIs, add accounts, but okay, I'm going

[328.5s - 329.5s] to do all this.

[329.5s - 336.2s] Now, if I get stuck and I'm not sure about something, what I'll do is I'll just screenshot.

[336.2s - 343.1s] So I highly recommend whatever on your computer, the screenshot command is the quick like keyboard

[343.1s - 350.3s] command for on Mac, it's control shift and command for so there's like three or four buttons

[350.3s - 353.9s] I have to click, but you just get used to it doing it quickly.

[353.9s - 356.7s] And now I can just screenshot, screenshot, right?

[356.7s - 359.3s] So it's like, I will do this all the time.

[359.3s - 363.3s] This is like one of the ways that I talk to Claude is screenshots and then you just paste

[363.3s - 364.8s] it like that, right?

[364.8s - 369.8s] And I'm pretty much in 50% of the prompts that I'm giving it, there's a screenshot of something

[369.8s - 374.3s] and it's just really useful and I'll just send that in.

[374.3s - 378.3s] And I highly recommend you getting used to knowing how to screenshot really quickly.

[378.3s - 381.3s] Again, the screenshot where you can just pick what you want, not necessarily the whole

[381.3s - 386.1s] entire screen, but just, you know, cutouts is really useful.

[386.1s - 391.7s] So you can see here, I need to select another section here, it says market data production.

[391.7s - 395.1s] So it's just walking you through whenever you get stuck, screenshot and go through is it's

[395.1s - 396.9s] really the easiest way to do this.

[396.9s - 398.6s] Okay, so I went through all of this.

[398.6s - 410.0s] Now I'm just going to zoom out a little bit and I'm going to take another screenshot, just

[410.0s - 418.1s] make sure we're good here, okay, says everything on the page is good.

[418.1s - 429.0s] Go ahead, oh, it says, by the way, alpha agents are already taken.

[429.0s - 434.8s] So if you try to, I guess make an app of the same name, it will throw an error there.

[434.8s - 439.7s] So just heads up, you can name it whatever you want, it's going to go ahead and click

[439.7s - 440.7s] create.

[440.7s - 444.4s] Okay, and there we have it.

[444.4s - 453.1s] I have my client ID, my client secret, and cool, now I'm going to go ahead and put that in

[453.1s - 459.6s] my environment variable and we'll see if we're good to go.

[459.6s - 463.4s] So I've pasted it into my ENV, exactly how it looks here.

[463.4s - 467.0s] So, and if you're not sure, obviously ask Claude, because it's a client ID.

[467.0s - 473.2s] So this, I'm going to say, is this the client ID?

[473.2s - 477.8s] And you know, and you basically end up, yeah, you can just copy and paste it like this and

[477.8s - 480.7s] a lot of help walk you through that.

[480.7s - 488.6s] So if you get lost on the, in the ENV part, just ask Claude about it.

[488.6s - 496.9s] Okay, can we run a test now, let's just see if this works.

[496.9s - 500.2s] Now the next step is actually log in.

[500.2s - 505.5s] So I'm just, again, I'm just following the process that Claude is saying, it's going to

[505.5s - 510.0s] open up a terminal, right, so I got to, I'm going to copy this, I'm going to go to terminal,

[510.0s - 517.6s] new terminal, and I like to move terminal into editor area.

[517.6s - 521.7s] So it's a little bit easier, it's kind of like having another Claude code little session

[521.7s - 526.1s] up, rather than being top and bottom, I like your side by side.

[526.1s - 528.1s] And again, I'm just going to copy and paste this.

[529.0s - 530.5s] Okay, and this is going to run the login test.

[530.7s - 532.3s] Now it's going to open up my accounts.

[534.1s - 534.8s] I can log in now.

[536.2s - 537.8s] Okay, and that worked great.

[537.9s - 538.8s] I was able to test it.

[538.8s - 544.4s] I was able to log in, I was able to pull my account and you just have the, you know,

[544.4s - 548.7s] read through the steps about, you know, again, just go through the process.

[548.8s - 553.4s] I had to copy and paste something from the address bar into the terminal.

[553.7s - 556.5s] Again, all the steps are right here.

[556.5s - 559.7s] I can't show like the actual login because it goes to my personal account.

[560.0s - 562.5s] But yeah, so it's working.

[562.5s - 566.4s] I was able to officially test the login.

[566.4s - 570.1s] Now what we can do is go ahead and actually test placing an order.

[570.1s - 573.8s] I can just do like a little pseudo test, maybe just some one, you know, stock or

[573.8s - 574.1s] something.

[574.7s - 577.3s] And I'm just going to validate that everything is working.

[578.6s - 580.7s] It's saying the next step is actually to build a tool itself.

[580.7s - 582.5s] What we agreed upon in the vision.

[582.6s - 585.0s] So I'll say, yes, start and build.

[589.0s - 597.0s] Now, we created this brokers that Jason, which has a lot of like guard rails.

[597.0s - 598.9s] So you can, this is just an experiment.

[598.9s - 603.6s] I don't know if I'm going to land on this particular guardrails or not.

[603.6s - 611.3s] I might change these, for example, allow naked options, allow shorts, a lot of the

[611.3s - 612.4s] regular hours only.

[612.8s - 614.9s] You can see there's a lot of, you know, specific articles.

[614.9s - 616.9s] I might simplify it, but it's a good place to start.

[616.9s - 618.6s] You can see like max position.

[619.6s - 623.7s] So you can change this to whatever you want, but this is a good idea to have some kind

[623.7s - 629.7s] of guardrails built in so that you can control, you know, the, the process.

[630.4s - 635.5s] Some of the things here, we have max daily loss and things like that.

[635.8s - 638.2s] So worth considering how you want to set up your guardrails.

[639.8s - 647.6s] One thing I just added was a max risk per trade, which is basically with, with a

[647.6s - 650.1s] stop loss, like what's that R value going to be?

[650.1s - 651.6s] So I just wanted to set that up.

[651.6s - 653.3s] I think that's probably one of the most important things.

[654.0s - 655.7s] But okay, so now I'm going to do a test run.

[657.9s - 658.2s] All right.

[658.4s - 660.7s] So let's see the live order test.

[672.6s - 678.0s] So I ran the test and we ran into a problem, a good problem.

[678.0s - 683.4s] It said that cloud code auto permissions blocked this as a real money transaction,

[683.4s - 684.2s] which is great.

[684.2s - 686.9s] It's like we have permissions that it's going to prevent cloud from doing things

[686.9s - 688.0s] that it shouldn't do.

[688.6s - 694.8s] So now we're just manually saying allow allow for this tool only at a bash allow

[694.8s - 695.2s] rule.

[695.2s - 697.6s] So we're just adding that to the settings JSON.

[698.2s - 703.2s] So inside of our cloud.md file, no, sorry, our cloud, our dot cloud folder.

[704.7s - 708.5s] Where our skills live, you also see settings.json.

[708.5s - 711.8s] So I'm just going to highlight this for a second.

[712.0s - 713.0s] It's like zoom in.

[716.8s - 717.0s] All right.

[717.0s - 722.4s] So right here, this is our cloud dot cloud folder.

[725.4s - 727.7s] Okay, let me just class everything.

[729.2s - 733.1s] Now your dot cloud folder is where you're going to.

[734.0s - 735.2s] You're going to see all your skills.

[735.2s - 737.9s] Everything related to cloud itself is going to be in here.

[737.9s - 738.6s] Important things.

[738.7s - 738.9s] Right.

[739.1s - 743.2s] So we see we have skills and we also have a settings.json.

[745.2s - 745.5s] Okay.

[746.3s - 750.1s] So the skills, obviously we have all the skills are going to be in here.

[750.8s - 754.0s] But the settings.json is going to include all the permissions.

[754.1s - 756.9s] So right now, like I'm pretty much don't have any permissions here, which is why

[756.9s - 757.7s] things are getting blocked.

[758.4s - 760.5s] So we're going to add to permissions.

[760.5s - 762.3s] I'm just going to do this.

[765.6s - 765.8s] Okay.

[765.8s - 767.1s] So I set up the permissions.

[767.5s - 771.3s] I just asked it to help me set that up and the permissions are something that it

[771.3s - 771.9s] can't do.

[771.9s - 777.0s] So it said, just copy and paste this into a terminal and then I ran it personally myself.

[777.8s - 778.4s] So that's good.

[778.5s - 783.9s] We want to not have a cloud automatically be able to change its own permissions.

[784.1s - 785.5s] So that's fine if we have to do that.

[786.1s - 788.3s] And now it can place those orders.

[788.3s - 792.8s] I went ahead and tested it and it ran the test.

[794.5s - 797.3s] And we're going to go live test work orders placed.

[798.9s - 799.1s] Okay.

[799.1s - 800.5s] And then cancel it right away.

[805.3s - 805.7s] Okay.

[805.8s - 807.6s] So we're pretty much there.

[807.9s - 811.6s] This is how you can, you know, get started connecting to a broker.

[812.1s - 814.3s] Um, go ahead, go through this process.

[814.3s - 819.2s] I, I highly recommend using the extract vision tool.

[819.2s - 820.9s] You can see how easy it is to get started.

[821.9s - 824.4s] And also setting up that broker's JSON.

[824.5s - 828.2s] I can't legally give out code on how to connect to your broker.

[828.2s - 831.7s] So that's something you do have to set up yourself, but hopefully with this tutorial,

[831.7s - 833.4s] as you just watched, you can set this up.

[833.4s - 834.3s] It's really not that difficult.

[835.7s - 836.1s] Okay.

[836.1s - 836.5s] Cool.


---

## Clean Transcript

In this video, we're going to talk about how to connect to a broker account, I'm just going to be connecting to swab, all right, and you'll see the skill here extracting vision. Okay, I call it extracting vision because in cloud code, oftentimes we're trying to push our idea into cloud and say, hey, this is what I want, and you're trying to describe what you want. And you're trying to explain your vision, but it's a lot easier to have cloud pull division out of you with the set of questions. So we're going to do extracting vision. And now I'm just going to quickly dictate and explain what the objective is. We want to build a process to be able to place trades on my Charles swab account. So walk me through how to set that up. And let's turn that into a tool that we can use. So by the way, in order to get set up with this, if you go to developer.swab.com and you have to sign up, and then you have to request the API access, which I already did. I think it takes like, it took like 24 hours. So it's not instantaneous. So that's just the first step. Okay, now it's going to start asking me the questions, right? So I currently have the developer account, but no application. So it's been approved or rather the application has been approved, but I have API access. And it's aware of how the desk works. So I want to say, I want to be able to do both, I want to be able to place it with the CLI command, in other words, a command line interface or scale that's doing it by hand, but also later on, the desks will be doing it by the way, whenever there are multiple check marks in the current version of Glod, they might fix this by the time you watch this, but there's no like next button. Normally when you select something, it just immediately takes you next here. There's no next button. So you just come here and click the next tab manually. Okay, now it's asking me some important questions about how I want to set up my guardrails. So I'm going to just say other and I'm going to just chat with it about this. I want to be able to review and preview the trades. I think the best setup here is for us to have a configuration in the config folder. We're going to put a Brokers.json and then inside the Brokers.json, we'll set all of our broker accounts and we'll set all of our restrictions, right? So like we can set our max trade, for example, all the safety parameters will go in that Brokers.json. So what I'm doing now is I'm just creating some architecture. We always want to have our configurations set in their own configuration files, so it makes it very clean. So now we're going to have a configuration specifically for Brokers. And we can set up our max risk, et cetera, inside of one place, one configuration file that will manage all of that. Now it's showing me how it thinks we should set up the Brokers.json. We're going to have a mode confirm or mode auto. That sounds great. Here's the config Brokers.json where all the accounts, limits and modes go. Perfect. This looks great. Okay. So we have the plan. We'll see it makes a vision document and a progress document. So it has everything that you talked about, the entire plan, as well as where you are in the process so far, what are like all the steps. So this allows you to keep track of building anything you want really in a very simple, easy to follow process. You simply explain what you want and then Claude will turn that into a project with your all of your decisions in the vision MD and all of the progress as it moves through the project in the progress MD file. So I'm just going to basically start going through the steps. Now this is kind of where I'm going to just again, go through the process, but you don't have to follow this video. The whole point is that you learn how to have Claude walk you through whatever you're trying to set up. So I'm just going to literally go through, listen to what Claude's telling me, and do these steps. I'll kind of share as I go, but again, I don't want you to think that this video is like a tutorial on how to set up your Schwab account. This is more so tutorial on how to have Claude understand your project objective and then kind of build whatever you want and also have it walk you through the steps. So I'm in the Schwab account now and it says login and then go to accounts or sorry, go to dashboard apps create app, which is what I did. I'm in the create app here and then it says under APIs, add accounts, but okay, I'm going to do all this. Now, if I get stuck and I'm not sure about something, what I'll do is I'll just screenshot. So I highly recommend whatever on your computer, the screenshot command is the quick like keyboard command for on Mac, it's control shift and command for so there's like three or four buttons I have to click, but you just get used to it doing it quickly. And now I can just screenshot, screenshot, right? So it's like, I will do this all the time. This is like one of the ways that I talk to Claude is screenshots and then you just paste it like that, right? And I'm pretty much in 50% of the prompts that I'm giving it, there's a screenshot of something and it's just really useful and I'll just send that in. And I highly recommend you getting used to knowing how to screenshot really quickly. Again, the screenshot where you can just pick what you want, not necessarily the whole entire screen, but just, you know, cutouts is really useful. So you can see here, I need to select another section here, it says market data production. So it's just walking you through whenever you get stuck, screenshot and go through is it's really the easiest way to do this. Okay, so I went through all of this. Now I'm just going to zoom out a little bit and I'm going to take another screenshot, just make sure we're good here, okay, says everything on the page is good. Go ahead, oh, it says, by the way, alpha agents are already taken. So if you try to, I guess make an app of the same name, it will throw an error there. So just heads up, you can name it whatever you want, it's going to go ahead and click create. Okay, and there we have it. I have my client ID, my client secret, and cool, now I'm going to go ahead and put that in my environment variable and we'll see if we're good to go. So I've pasted it into my ENV, exactly how it looks here. So, and if you're not sure, obviously ask Claude, because it's a client ID. So this, I'm going to say, is this the client ID? And you know, and you basically end up, yeah, you can just copy and paste it like this and a lot of help walk you through that. So if you get lost on the, in the ENV part, just ask Claude about it. Okay, can we run a test now, let's just see if this works. Now the next step is actually log in. So I'm just, again, I'm just following the process that Claude is saying, it's going to open up a terminal, right, so I got to, I'm going to copy this, I'm going to go to terminal, new terminal, and I like to move terminal into editor area. So it's a little bit easier, it's kind of like having another Claude code little session up, rather than being top and bottom, I like your side by side. And again, I'm just going to copy and paste this. Okay, and this is going to run the login test. Now it's going to open up my accounts. I can log in now. Okay, and that worked great. I was able to test it. I was able to log in, I was able to pull my account and you just have the, you know, read through the steps about, you know, again, just go through the process. I had to copy and paste something from the address bar into the terminal. Again, all the steps are right here. I can't show like the actual login because it goes to my personal account. But yeah, so it's working. I was able to officially test the login. Now what we can do is go ahead and actually test placing an order. I can just do like a little pseudo test, maybe just some one, you know, stock or something. And I'm just going to validate that everything is working. It's saying the next step is actually to build a tool itself. What we agreed upon in the vision. So I'll say, yes, start and build. Now, we created this brokers that Jason, which has a lot of like guard rails. So you can, this is just an experiment. I don't know if I'm going to land on this particular guardrails or not. I might change these, for example, allow naked options, allow shorts, a lot of the regular hours only. You can see there's a lot of, you know, specific articles. I might simplify it, but it's a good place to start. You can see like max position. So you can change this to whatever you want, but this is a good idea to have some kind of guardrails built in so that you can control, you know, the, the process. Some of the things here, we have max daily loss and things like that. So worth considering how you want to set up your guardrails. One thing I just added was a max risk per trade, which is basically with, with a stop loss, like what's that R value going to be? So I just wanted to set that up. I think that's probably one of the most important things. But okay, so now I'm going to do a test run. All right. So let's see the live order test. So I ran the test and we ran into a problem, a good problem. It said that cloud code auto permissions blocked this as a real money transaction, which is great. It's like we have permissions that it's going to prevent cloud from doing things that it shouldn't do. So now we're just manually saying allow allow for this tool only at a bash allow rule. So we're just adding that to the settings JSON. So inside of our cloud.md file, no, sorry, our cloud, our dot cloud folder. Where our skills live, you also see settings.json. So I'm just going to highlight this for a second. It's like zoom in. All right. So right here, this is our cloud dot cloud folder. Okay, let me just class everything. Now your dot cloud folder is where you're going to. You're going to see all your skills. Everything related to cloud itself is going to be in here. Important things. Right. So we see we have skills and we also have a settings.json. Okay. So the skills, obviously we have all the skills are going to be in here. But the settings.json is going to include all the permissions. So right now, like I'm pretty much don't have any permissions here, which is why things are getting blocked. So we're going to add to permissions. I'm just going to do this. Okay. So I set up the permissions. I just asked it to help me set that up and the permissions are something that it can't do. So it said, just copy and paste this into a terminal and then I ran it personally myself. So that's good. We want to not have a cloud automatically be able to change its own permissions. So that's fine if we have to do that. And now it can place those orders. I went ahead and tested it and it ran the test. And we're going to go live test work orders placed. Okay. And then cancel it right away. Okay. So we're pretty much there. This is how you can, you know, get started connecting to a broker. Um, go ahead, go through this process. I, I highly recommend using the extract vision tool. You can see how easy it is to get started. And also setting up that broker's JSON. I can't legally give out code on how to connect to your broker. So that's something you do have to set up yourself, but hopefully with this tutorial, as you just watched, you can set this up. It's really not that difficult. Okay. Cool.
