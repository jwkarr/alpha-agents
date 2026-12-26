# Backtesting Intraday Futures — Transcript

**Source:** `loom-videos/backtesting-intraday-futures.mp4`
**Duration:** 309.1s (5.2 min)
**Language:** en (prob 1.00)

---

[1.3s - 4.3s] All right, in this video, we're going to walk through doing

[4.3s - 7.2s] intraday data, testing on intraday data.

[7.2s - 9.8s] So I'm going to go ahead and run the AI trading floor.

[9.8s - 13.7s] And then I'm going to say intraday tutorial.

[13.7s - 14.9s] All right, and walk me through this.

[14.9s - 19.5s] Basically, it's going to first get us set up with intraday data.

[19.5s - 21.5s] I'm going to be using futures data,

[21.5s - 26.3s] and we need to be able to source the data.

[26.3s - 30.2s] So first off, we're going to do this.

[30.2s - 32.8s] Check the toolbox is asking me if I'm ready to get started

[32.8s - 36.0s] with set number one.

[36.0s - 38.3s] Now, I'm going to say I want to use futures data,

[38.3s - 40.2s] and we're going to use data bento.

[40.2s - 42.9s] Data bento is a great resource.

[42.9s - 47.6s] It requires an API key, but it gives you about $125 worth

[47.6s - 49.6s] of free credits, which is more than enough.

[49.6s - 52.3s] We probably only need $5 worth of credits

[52.3s - 56.3s] in order to get plenty of intraday data for us to test with.

[56.3s - 60.9s] So it's going to go ahead and ask you to go to data bento.

[60.9s - 65.6s] You'll be able to create a trial count where you get $125 worth

[65.6s - 67.5s] of credits.

[67.5s - 69.5s] So you're going to go and you're going to sign up

[69.5s - 73.0s] at data bento, and then you'll get your free credits.

[73.0s - 77.3s] And then you just drop your API key inside of a .env folder.

[77.3s - 79.7s] So we're going to, sorry, .env file.

[79.7s - 83.9s] So I'm going to say .env, all right.

[83.9s - 87.9s] And again, .env is our environment variables.

[87.9s - 92.0s] This is where we keep our passwords, AKA or API keys.

[92.0s - 95.4s] All right, they always go in a .env file.

[95.4s - 96.7s] That's best practice.

[96.7s - 99.5s] So I'm going to go to data bento real quick and grab it.

[99.5s - 102.2s] I already have an API key, but I'll just quickly show

[102.2s - 103.9s] what this looks like.

[103.9s - 108.9s] So you go to data bento.com, sign up and get $125 in free credits.

[108.9s - 109.9s] And there you go.

[109.9s - 112.7s] Once you're in there, you'll see it's very easy to find

[112.7s - 114.1s] where to set up your API key.

[114.1s - 115.8s] If you're not sure, you can just say,

[115.8s - 121.8s] how do I set up my API key, and I'll walk you through it.

[121.8s - 127.4s] This quick tip, by the way, whenever you get stuck in anything

[127.4s - 131.7s] with Cloud Code, always be ready to screenshot.

[131.7s - 133.7s] Screen shotting is your friend, OK?

[133.7s - 135.6s] You can just take a screenshot.

[135.6s - 138.7s] And on every stage of the process, screenshot,

[138.7s - 141.3s] and it will help cloud so much that you can also

[141.3s - 142.7s] connect Cloud to your Chrome browser,

[142.7s - 146.7s] but it's not really necessary for this, OK?

[146.7s - 148.3s] I have my data bento key.

[148.3s - 152.1s] I just truncated it real quick for the purposes of this video.

[152.1s - 156.4s] But you should be able to just find your key or get your key

[156.4s - 160.6s] and then drop it in the .env folder and just paste it.

[160.6s - 163.9s] Now I'm going to go ahead and tell Cloud that I have the key.

[163.9s - 167.3s] By the way, I'd like to use the dictation feature.

[167.3s - 170.8s] It's very useful, so you just click this right here

[170.8s - 174.0s] and you can just chat with Cloud.

[174.0s - 175.6s] So I have the key ready to go.

[175.6s - 180.2s] What are the next steps?

[180.2s - 181.2s] It says we're good to go.

[181.2s - 183.8s] It's going to do a small test download.

[183.8s - 188.0s] Let's see how that works.

[188.0s - 190.3s] OK, it's asking me how much data do I want to get for now.

[190.3s - 191.2s] I'm just going to get 12 months.

[191.2s - 192.5s] That's fine.

[192.5s - 194.4s] Later on, I'll probably get several years

[194.4s - 195.8s] when we want to do real testing.

[195.8s - 198.8s] But for the sake of just getting this set up,

[198.8s - 202.0s] we'll just grab one year's worth of data.

[202.0s - 202.9s] We'll see how much I cost.

[202.9s - 205.8s] I think that's probably going to cost like $1 or $2,

[205.8s - 208.1s] which is just as a point of reference.

[208.1s - 211.5s] Depends on how granular you want the data,

[211.5s - 213.3s] but I'm pulling here five minute bars,

[213.3s - 219.8s] so let's see how much that costs.

[219.8s - 223.1s] OK, it's about $1.30 for all that data.

[223.1s - 224.5s] OK, now it's asking me which strategy

[224.5s - 225.0s] do I run?

[225.0s - 226.7s] I'm just going to run all of them.

[226.7s - 228.7s] We have a couple standard strategies

[228.7s - 231.9s] that come with the floor as a tutorial,

[231.9s - 235.4s] so we'll go ahead and run the strategies on that.

[235.4s - 236.7s] OK, everything is ready to go.

[236.7s - 238.1s] Tutorial is complete.

[238.1s - 239.8s] And now I'm going to take a look at the dashboard.

[239.8s - 241.3s] So I just said, show me the dashboard.

[241.3s - 244.2s] It's also right here in Reports.

[244.2s - 245.3s] We can see the dashboard.

[245.3s - 247.5s] I'm going to go Reveal and Finder.

[247.5s - 250.6s] And now we can see our intraday trades.

[250.6s - 254.2s] And you can see when the trade took place,

[254.2s - 258.7s] we'll see our in-sample out-of-sample data.

[258.7s - 261.3s] So we can see which ones we're kind of looking for.

[261.3s - 263.9s] This is a good example of it worked during our testing,

[263.9s - 266.9s] but not out-of-sample, which is a bad sign.

[266.9s - 268.3s] So we don't trust that.

[268.3s - 270.8s] This one worked in our testing.

[270.8s - 272.8s] It also worked for the most part out of sample,

[272.8s - 275.4s] so that's a good sign.

[275.4s - 277.5s] All right, so we can move around.

[277.5s - 280.1s] Obviously, these are just examples.

[280.1s - 282.1s] But you can see all the trades.

[282.1s - 286.4s] And you can see their performance in-sample now-of-sample.

[286.4s - 287.7s] If you're not sure what that means,

[287.7s - 292.9s] you can go through the course.

[292.9s - 296.0s] You'll see strategy and portfolio.

[296.0s - 301.3s] And this is where it explains what all these different terms mean.

[301.3s - 304.3s] If you're not familiar with back-testing

[304.3s - 305.9s] and the methodologies and things like that.

[305.9s - 308.9s] So you can definitely check that out in strategy and portfolio.


---

## Clean Transcript

All right, in this video, we're going to walk through doing intraday data, testing on intraday data. So I'm going to go ahead and run the AI trading floor. And then I'm going to say intraday tutorial. All right, and walk me through this. Basically, it's going to first get us set up with intraday data. I'm going to be using futures data, and we need to be able to source the data. So first off, we're going to do this. Check the toolbox is asking me if I'm ready to get started with set number one. Now, I'm going to say I want to use futures data, and we're going to use data bento. Data bento is a great resource. It requires an API key, but it gives you about $125 worth of free credits, which is more than enough. We probably only need $5 worth of credits in order to get plenty of intraday data for us to test with. So it's going to go ahead and ask you to go to data bento. You'll be able to create a trial count where you get $125 worth of credits. So you're going to go and you're going to sign up at data bento, and then you'll get your free credits. And then you just drop your API key inside of a .env folder. So we're going to, sorry, .env file. So I'm going to say .env, all right. And again, .env is our environment variables. This is where we keep our passwords, AKA or API keys. All right, they always go in a .env file. That's best practice. So I'm going to go to data bento real quick and grab it. I already have an API key, but I'll just quickly show what this looks like. So you go to data bento.com, sign up and get $125 in free credits. And there you go. Once you're in there, you'll see it's very easy to find where to set up your API key. If you're not sure, you can just say, how do I set up my API key, and I'll walk you through it. This quick tip, by the way, whenever you get stuck in anything with Cloud Code, always be ready to screenshot. Screen shotting is your friend, OK? You can just take a screenshot. And on every stage of the process, screenshot, and it will help cloud so much that you can also connect Cloud to your Chrome browser, but it's not really necessary for this, OK? I have my data bento key. I just truncated it real quick for the purposes of this video. But you should be able to just find your key or get your key and then drop it in the .env folder and just paste it. Now I'm going to go ahead and tell Cloud that I have the key. By the way, I'd like to use the dictation feature. It's very useful, so you just click this right here and you can just chat with Cloud. So I have the key ready to go. What are the next steps? It says we're good to go. It's going to do a small test download. Let's see how that works. OK, it's asking me how much data do I want to get for now. I'm just going to get 12 months. That's fine. Later on, I'll probably get several years when we want to do real testing. But for the sake of just getting this set up, we'll just grab one year's worth of data. We'll see how much I cost. I think that's probably going to cost like $1 or $2, which is just as a point of reference. Depends on how granular you want the data, but I'm pulling here five minute bars, so let's see how much that costs. OK, it's about $1.30 for all that data. OK, now it's asking me which strategy do I run? I'm just going to run all of them. We have a couple standard strategies that come with the floor as a tutorial, so we'll go ahead and run the strategies on that. OK, everything is ready to go. Tutorial is complete. And now I'm going to take a look at the dashboard. So I just said, show me the dashboard. It's also right here in Reports. We can see the dashboard. I'm going to go Reveal and Finder. And now we can see our intraday trades. And you can see when the trade took place, we'll see our in-sample out-of-sample data. So we can see which ones we're kind of looking for. This is a good example of it worked during our testing, but not out-of-sample, which is a bad sign. So we don't trust that. This one worked in our testing. It also worked for the most part out of sample, so that's a good sign. All right, so we can move around. Obviously, these are just examples. But you can see all the trades. And you can see their performance in-sample now-of-sample. If you're not sure what that means, you can go through the course. You'll see strategy and portfolio. And this is where it explains what all these different terms mean. If you're not familiar with back-testing and the methodologies and things like that. So you can definitely check that out in strategy and portfolio.
