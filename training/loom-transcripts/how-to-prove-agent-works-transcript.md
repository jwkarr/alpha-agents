# How To Prove Agent Works — Transcript

**Source:** `loom-videos/how-to-prove-agent-works.mp4`
**Duration:** 445.2s (7.4 min)
**Language:** en (prob 1.00)

---

[0.0s - 2.3s] just not to get too complicated too fast,

[2.3s - 3.7s] but you can also loop these agents.

[3.7s - 7.7s] So I can say loop every one hour.

[7.7s - 9.9s] And now these agents are gonna run every hour.

[9.9s - 11.4s] You can run them every five minutes.

[11.4s - 14.0s] So you can kind of see how these can become,

[14.0s - 16.2s] once you get this process consolidated,

[16.2s - 18.5s] it can start being automated as well.

[18.5s - 20.6s] And these, you don't have to have them placing trades.

[20.6s - 22.4s] I'm doing that here, just an example.

[22.4s - 23.9s] You can see the orders placed.

[23.9s - 28.0s] But you could just have this set up as an alert.

[28.0s - 30.0s] So the agent's job will be,

[30.0s - 33.0s] hey, send me a message on WhatsApp or a message in Slack

[33.0s - 35.8s] or Discord, wherever you want that message to go.

[35.8s - 38.6s] So the agent can be studying the chart

[38.6s - 41.3s] every minute if you want, watching it all the time.

[41.3s - 44.0s] And as soon as that agent sees a potential opportunity,

[44.0s - 45.4s] you get that message on your phone

[45.4s - 48.4s] and the agent explains exactly why it sees that opportunity

[48.4s - 50.4s] in the way that you like to see the trade setup,

[50.4s - 51.8s] it grades it for you.

[51.8s - 53.8s] And that's the whole process.

[53.8s - 56.1s] So you can see there's levels here of automation.

[56.1s - 57.4s] It doesn't have to be,

[57.4s - 59.4s] and I'm gonna get into that in a second.

[59.4s - 62.0s] It doesn't have to be something that is completely automated.

[62.0s - 64.8s] You can be in as much control as you want.

[64.8s - 67.4s] So that's what I call co-pilot agent,

[67.4s - 70.9s] where it does the majority of the heavy lifting.

[70.9s - 75.0s] So it's not necessarily,

[75.0s - 77.2s] like you just saw it could place a trades if you want,

[77.2s - 79.0s] but it could just filter things down,

[79.0s - 80.9s] like you saw as well,

[80.9s - 83.9s] it filtered it down to just a handful of trades.

[83.9s - 86.2s] So rather than me having a look through 100 charts,

[86.2s - 88.0s] now I'm just looking at three charts,

[88.0s - 89.7s] and I can read why these are good opportunities.

[89.7s - 92.0s] And I can go and spend five minutes

[92.0s - 94.3s] looking at the things that actually matter,

[94.3s - 96.1s] rather than my entire day,

[96.1s - 97.6s] looking at a bunch of charts that weren't great

[97.6s - 98.8s] to begin with, right?

[98.8s - 100.8s] So that's what this is all about.

[100.8s - 105.4s] It's really consolidating this into a simple process

[105.4s - 108.2s] and managing your attention, right?

[108.2s - 109.2s] And this is again just showing

[109.2s - 111.0s] you could also do forward slash manage trade,

[111.0s - 112.8s] where it will look at all your positions

[112.8s - 115.4s] and it will go and deploy each agent

[115.4s - 118.0s] and manage them on whatever time interval that you want.

[119.2s - 121.0s] So again, it protects your attention,

[121.0s - 123.4s] your most valuable asset becomes your attention, right?

[123.4s - 127.1s] Because now you no longer have to be doing so many things,

[127.1s - 129.1s] the agents are gonna do the work for you,

[129.1s - 130.5s] give you the best opportunities,

[130.5s - 133.2s] and then you can just spend the least amount of time

[133.2s - 135.6s] on the most important opportunities

[135.6s - 137.2s] and find those best setups.

[137.2s - 139.3s] So it's like a curation and filtration process,

[139.3s - 141.5s] specifically built for your trading style.

[141.5s - 143.6s] And again, if you don't have a trading style,

[143.6s - 145.4s] you can go and find those expert traders,

[145.4s - 147.2s] like I showed you earlier.

[147.2s - 148.8s] You can find people, you can find strategies

[148.8s - 151.0s] that already work and turn them into agents.

[152.3s - 154.1s] Okay, so now you might be thinking,

[154.1s - 155.9s] well, how do you know an agent works?

[155.9s - 159.5s] Well, we're gonna back test our agents.

[159.5s - 163.3s] So this is something that I'm gonna teach you guys.

[163.3s - 167.0s] And the way that we back test is with a,

[167.0s - 169.3s] what I call a sandbox.

[169.3s - 174.2s] So back testing and algorithm is pretty easy.

[174.2s - 175.6s] It's just an, you know, if then,

[175.6s - 177.2s] stay a minute to run it on some brackets.

[177.2s - 180.6s] Back testing an agent is a bit more complicated,

[180.6s - 183.8s] but I've packaged it and again, into a simple command.

[183.8s - 187.0s] And what we do is we essentially build

[187.0s - 188.4s] what's called a data harness.

[188.4s - 191.1s] So we take the data, we put it in a sandbox

[191.1s - 192.9s] and we allow that agent to only look at the data

[192.9s - 195.0s] in the sandbox and then make its decisions

[195.0s - 195.8s] and work through that.

[195.8s - 197.2s] So there's ways to do that

[197.2s - 200.2s] where we can actually back test our agents.

[200.2s - 202.6s] And then what we can do is we'll forward test the agent,

[202.6s - 203.4s] right?

[203.4s - 206.4s] So then we validate, hey, this idea has legs.

[206.4s - 207.9s] Now let's forward test it

[207.9s - 210.6s] and just basically have the agent paper trade.

[210.6s - 212.7s] And once we see that, then we can start adding size to our,

[212.7s - 215.2s] and actually, you know, trading with the agent.

[215.2s - 217.0s] Okay, so do you need to be technical?

[218.0s - 219.5s] No, I mean, as long as you can do this,

[219.5s - 222.9s] you can use agents, right?

[222.9s - 226.2s] I'm gonna show you, I've already built the infrastructure,

[226.2s - 227.1s] right?

[227.1s - 230.4s] So I'm gonna give you like the skills that literally

[230.4s - 232.3s] they're called skills, their files,

[232.3s - 234.8s] what you just saw that forward slash commands.

[234.8s - 236.6s] These are called cloud code skills

[236.6s - 239.2s] and they're packaged up so that it's gonna,

[239.2s - 241.1s] does the heavy lifting for you?

[241.1s - 243.0s] You know, so you don't have to know

[243.0s - 246.8s] how to do all these pieces.

[246.8s - 249.0s] And again, as you just saw,

[249.0s - 250.7s] we do run a forward slash command

[250.7s - 252.2s] and we can get tomorrow set up.

[252.2s - 254.2s] And that was just on the daily timeframe.

[254.2s - 257.0s] You can do this on hourly timeframe, five minute time,

[257.0s - 258.2s] whatever timeframe you wanna do it on,

[258.2s - 260.3s] you can run that command as much as you want.

[260.3s - 263.5s] The only constraint to that is how much tokens

[263.5s - 266.2s] is being used by your agent.

[266.2s - 269.5s] And you can just get a max account for cloud.

[269.5s - 272.0s] I use a max account and I have more than enough tokens.

[273.1s - 274.3s] So will this work for me?

[274.3s - 276.5s] Some people use, you know, prop firms

[276.5s - 279.1s] or different brokers, things like that.

[279.1s - 281.6s] At the end of the day, this is simply a tool, right?

[281.6s - 285.9s] So you don't have to connect this to your,

[285.9s - 288.6s] like this doesn't have to be automated trading, right?

[288.6s - 291.4s] It's just gonna be filtering trades for you.

[291.4s - 293.5s] You'll get the trade and you can manually place your order.

[293.5s - 296.1s] So no matter what account you're using,

[296.1s - 297.5s] no matter what broker you're using,

[297.5s - 300.4s] no matter what prop firm you're using, you can do this.

[300.4s - 302.4s] Now, some of you might be,

[302.4s - 304.5s] hey, I actually want to be automated,

[304.5s - 306.2s] then obviously you're gonna need, you know,

[306.2s - 308.2s] prop from that allows for automation

[308.2s - 311.7s] or you're gonna need a broker that has an API that you can access.

[311.7s - 315.1s] So there's like, you know, different levels of automation here,

[315.1s - 317.8s] but at the end of the day, anybody can use this

[317.8s - 318.6s] on any account,

[318.6s - 321.2s] because you can think of it like a tool, right?

[321.2s - 323.0s] It doesn't, that doesn't have to plug directly

[323.0s - 324.0s] into your broker anything.

[325.5s - 327.5s] Okay, so I kind of just explained that.

[328.8s - 330.5s] So the moment, again, the idea here is you,

[330.5s - 332.1s] the moment you find a setup, it will alert you

[332.1s - 334.9s] and then you can go and, you know, place your trades.

[334.9s - 338.8s] And you get an alert like this wherever you'd want to get it.

[338.8s - 340.3s] You know, here's a potential trade.

[340.3s - 342.1s] It would show you the reasoning, you can click on it

[342.1s - 344.3s] and you can understand like how it works, right?

[345.5s - 347.4s] So whether that's WhatsApp or, you know,

[347.4s - 348.3s] I could show you how to connect it

[348.3s - 352.7s] to wherever you want to get an alert.

[352.7s - 354.7s] Okay, so what about funded accounts?

[354.7s - 356.7s] Can it pass the challenge?

[356.7s - 358.7s] And here's one of the things that's really interesting

[358.7s - 363.1s] is like you can build an agent that fully understands

[363.1s - 365.0s] your prop firms.

[365.0s - 367.5s] So again, this is for people who use like funded accounts

[367.5s - 370.7s] that fully understands the rules for your prop firm, right?

[370.7s - 374.5s] So there's very specific rules.

[374.5s - 376.2s] You know, you can't have a certain amount of drawdown.

[376.2s - 378.0s] You can't have a certain amount of losses each day

[378.0s - 382.0s] and your wins even have to be within a certain,

[382.0s - 384.9s] what they're looking for is very reliable trading, right?

[384.9s - 387.3s] So you can build your agent and backtest it

[387.3s - 390.3s] to make sure it would pass the challenge

[390.3s - 393.1s] and to make sure that it would actually get paid out.

[393.1s - 398.0s] Right, so the agent will study the criteria

[398.0s - 401.9s] for whatever firm you're using and then it will learn that.

[401.9s - 405.1s] And then as it's back to, as we're back testing it,

[405.1s - 408.5s] it will run its results across the criteria

[408.5s - 411.1s] and it will understand what actually success is

[411.1s - 414.7s] and it will train it to learn how to trade the right way

[414.7s - 418.4s] for that particular, for that particular prop firm, right?

[418.4s - 421.5s] So that's a, you can build, the point is you can do this

[421.5s - 423.4s] for prop firms, you can do this for any kind of trading.

[423.4s - 425.7s] If a human can do it, an agent can do it.

[425.7s - 427.9s] And yeah, we're gonna do a whole series specifically

[427.9s - 431.3s] on prop firms and funded accounts and things like that.

[431.3s - 434.2s] It's something I'm really interested in diving deep into,

[434.2s - 436.2s] like specifically futures day trading.

[436.2s - 441.1s] And yeah, I think that there's a lot of exciting agents

[441.1s - 444.4s] that we can build there.

[444.4s - 445.2s] Okay.


---

## Clean Transcript

just not to get too complicated too fast, but you can also loop these agents. So I can say loop every one hour. And now these agents are gonna run every hour. You can run them every five minutes. So you can kind of see how these can become, once you get this process consolidated, it can start being automated as well. And these, you don't have to have them placing trades. I'm doing that here, just an example. You can see the orders placed. But you could just have this set up as an alert. So the agent's job will be, hey, send me a message on WhatsApp or a message in Slack or Discord, wherever you want that message to go. So the agent can be studying the chart every minute if you want, watching it all the time. And as soon as that agent sees a potential opportunity, you get that message on your phone and the agent explains exactly why it sees that opportunity in the way that you like to see the trade setup, it grades it for you. And that's the whole process. So you can see there's levels here of automation. It doesn't have to be, and I'm gonna get into that in a second. It doesn't have to be something that is completely automated. You can be in as much control as you want. So that's what I call co-pilot agent, where it does the majority of the heavy lifting. So it's not necessarily, like you just saw it could place a trades if you want, but it could just filter things down, like you saw as well, it filtered it down to just a handful of trades. So rather than me having a look through 100 charts, now I'm just looking at three charts, and I can read why these are good opportunities. And I can go and spend five minutes looking at the things that actually matter, rather than my entire day, looking at a bunch of charts that weren't great to begin with, right? So that's what this is all about. It's really consolidating this into a simple process and managing your attention, right? And this is again just showing you could also do forward slash manage trade, where it will look at all your positions and it will go and deploy each agent and manage them on whatever time interval that you want. So again, it protects your attention, your most valuable asset becomes your attention, right? Because now you no longer have to be doing so many things, the agents are gonna do the work for you, give you the best opportunities, and then you can just spend the least amount of time on the most important opportunities and find those best setups. So it's like a curation and filtration process, specifically built for your trading style. And again, if you don't have a trading style, you can go and find those expert traders, like I showed you earlier. You can find people, you can find strategies that already work and turn them into agents. Okay, so now you might be thinking, well, how do you know an agent works? Well, we're gonna back test our agents. So this is something that I'm gonna teach you guys. And the way that we back test is with a, what I call a sandbox. So back testing and algorithm is pretty easy. It's just an, you know, if then, stay a minute to run it on some brackets. Back testing an agent is a bit more complicated, but I've packaged it and again, into a simple command. And what we do is we essentially build what's called a data harness. So we take the data, we put it in a sandbox and we allow that agent to only look at the data in the sandbox and then make its decisions and work through that. So there's ways to do that where we can actually back test our agents. And then what we can do is we'll forward test the agent, right? So then we validate, hey, this idea has legs. Now let's forward test it and just basically have the agent paper trade. And once we see that, then we can start adding size to our, and actually, you know, trading with the agent. Okay, so do you need to be technical? No, I mean, as long as you can do this, you can use agents, right? I'm gonna show you, I've already built the infrastructure, right? So I'm gonna give you like the skills that literally they're called skills, their files, what you just saw that forward slash commands. These are called cloud code skills and they're packaged up so that it's gonna, does the heavy lifting for you? You know, so you don't have to know how to do all these pieces. And again, as you just saw, we do run a forward slash command and we can get tomorrow set up. And that was just on the daily timeframe. You can do this on hourly timeframe, five minute time, whatever timeframe you wanna do it on, you can run that command as much as you want. The only constraint to that is how much tokens is being used by your agent. And you can just get a max account for cloud. I use a max account and I have more than enough tokens. So will this work for me? Some people use, you know, prop firms or different brokers, things like that. At the end of the day, this is simply a tool, right? So you don't have to connect this to your, like this doesn't have to be automated trading, right? It's just gonna be filtering trades for you. You'll get the trade and you can manually place your order. So no matter what account you're using, no matter what broker you're using, no matter what prop firm you're using, you can do this. Now, some of you might be, hey, I actually want to be automated, then obviously you're gonna need, you know, prop from that allows for automation or you're gonna need a broker that has an API that you can access. So there's like, you know, different levels of automation here, but at the end of the day, anybody can use this on any account, because you can think of it like a tool, right? It doesn't, that doesn't have to plug directly into your broker anything. Okay, so I kind of just explained that. So the moment, again, the idea here is you, the moment you find a setup, it will alert you and then you can go and, you know, place your trades. And you get an alert like this wherever you'd want to get it. You know, here's a potential trade. It would show you the reasoning, you can click on it and you can understand like how it works, right? So whether that's WhatsApp or, you know, I could show you how to connect it to wherever you want to get an alert. Okay, so what about funded accounts? Can it pass the challenge? And here's one of the things that's really interesting is like you can build an agent that fully understands your prop firms. So again, this is for people who use like funded accounts that fully understands the rules for your prop firm, right? So there's very specific rules. You know, you can't have a certain amount of drawdown. You can't have a certain amount of losses each day and your wins even have to be within a certain, what they're looking for is very reliable trading, right? So you can build your agent and backtest it to make sure it would pass the challenge and to make sure that it would actually get paid out. Right, so the agent will study the criteria for whatever firm you're using and then it will learn that. And then as it's back to, as we're back testing it, it will run its results across the criteria and it will understand what actually success is and it will train it to learn how to trade the right way for that particular, for that particular prop firm, right? So that's a, you can build, the point is you can do this for prop firms, you can do this for any kind of trading. If a human can do it, an agent can do it. And yeah, we're gonna do a whole series specifically on prop firms and funded accounts and things like that. It's something I'm really interested in diving deep into, like specifically futures day trading. And yeah, I think that there's a lot of exciting agents that we can build there. Okay.
