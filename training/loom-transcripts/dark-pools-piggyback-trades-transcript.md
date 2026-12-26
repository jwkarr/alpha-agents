# Dark Pools Piggyback Trades — Transcript

**Source:** `loom-videos/dark-pools-piggyback-trades.mp4`
**Duration:** 348.0s (5.8 min)
**Language:** en (prob 1.00)

---

[0.0s - 4.7s] Everybody likes the story about the trader who reads the charts, the patterns, the lines,

[4.7s - 9.4s] the screens full of candles. This is not one of those stories. In her words,

[9.4s - 15.8s] I have no idea how to read charts. Is it someone's sandal on there? Her name is Annie. She's a full-time

[15.8s - 21.6s] litigator in Texas, and she trades on a laptop between court hearings. In her first four years,

[21.6s - 28.9s] she made about $10,000. In the 20 months after that, 1.3 million, verified by her broker. I watched her

[28.9s - 34.6s] explain it for an hour and a half. And I kept wondering how. He comes down to three things.

[35.1s - 40.9s] Whales, hiding in the dark. A number the market makers never show you and a cage. So by the end of

[40.9s - 47.1s] this video, I'm going to turn her exact strategy into an AI trading agent and run it live. And if

[47.1s - 56.3s] you want to build one of your own, stay to the end. I'll show you how. Annie didn't start with options.

[56.3s - 61.5s] She started with real estate, rentals paying four or five percent a year. Then Texas got hit by

[61.6s - 67.4s] storms back to back. And the real estate was wiped out. So a friend showed her something on a phone,

[67.4s - 73.1s] seller put, push this button, then this one. She says she didn't even know what an option was.

[73.1s - 78.3s] For four years, it barely worked. Then she changed what she was looking at. In her words,

[78.3s - 83.8s] I need to piggyback on someone who knows better than me. Think of the stock market as a public auction.

[83.8s - 88.8s] Everyone sees the bids. But the biggest funds don't want you to see them coming. So they trade

[88.8s - 94.6s] in private rooms called dark pools. The trade still shows up on the tape, just not who made it.

[94.6s - 100.2s] So when a print of a million dollars or more hits that tape, Annie wants to know in her words,

[100.2s - 107.0s] I'm about to leech onto that whale. So that's her secret. She follows the whales. Except her own

[107.0s - 113.4s] slides say the opposite. The whale is confirmation, never the entry. First the price. When Annie sells

[113.4s - 118.6s] a put, she's selling insurance. And she only sells when that insurance is overpriced. When people are

[118.6s - 122.5s] paying for more fear than the stock has actually shown. In her words,

[122.5s - 128.2s] IV is the most important aspect of trading for me. But expensive insurance can still pay out.

[128.2s - 133.7s] A stock can still crash straight through. So she needs something else. Every time you buy an option,

[133.7s - 138.9s] someone sells it to you, usually a market maker. And market makers don't want to bet on the stock,

[138.9s - 144.8s] so they hedge. They buy or sell the stock to stay flat. How hard they have to hedge has a name.

[144.8s - 151.0s] Gamma. When gamma is positive, the market makers buy when the stock drops and sell when it rises.

[151.0s - 157.2s] They pin the price in place. When it's negative, they chase it and the moves get bigger. In her words,

[157.2s - 161.3s] negative doesn't mean it's going to go down. Negative means it's going to be volatile.

[161.9s - 167.1s] She calls gamma the queen of everything I trade. So here's a stock. A whale just bought.

[167.1s - 173.2s] The insurance is expensive. The market makers are pinning it. What would you do? In 2025,

[173.8s - 180.2s] Annie made $763,000. Hold on to these pieces. Because at the end of this video,

[180.2s - 184.8s] every one of them goes into an AI agent. And I'll show you exactly how we built it.

[184.8s - 191.0s] One piece left. The cage. Below the stock. There's a price where a huge pile of put options sits.

[191.6s - 196.2s] Above it, a price where the calls pile up. These aren't orders. They're the market makers' pressure

[196.2s - 202.1s] points. And in a positive gamma market, the price bounces between them. Her slide says it plainly.

[202.1s - 205.4s] I sell premium against those walls instead of trading breakouts.

[206.0s - 210.7s] So Annie sells her put under the floor or buys the stock right on it. In other words,

[210.7s - 215.5s] she isn't predicting anything. She's standing where the market makers have to defend. And if the

[215.5s - 222.5s] floor breaks, there's no stop loss. In her words, I have no losses. I become an investor.

[222.5s - 227.6s] She'll hold the shares for months if she has to. It's also the riskiest thing she does.

[227.7s - 232.2s] So I tried to build her. The agent has six parts. The tape finds the whales.

[232.2s - 236.7s] The screen throws out anything too small to trust. The cage maps the walls.

[236.7s - 242.1s] The volatility checks the price of the insurance. Those are just calculators. They never decide.

[242.1s - 247.6s] The decision belongs to the analyst. An AI model that reads the evidence the way Annie would.

[247.6s - 253.5s] And the plan writes the order. And it follows her rules to the letter. A whale is a reason to look.

[253.6s - 259.0s] Never a reason to buy. The insurance has to be expensive. The market makers have to be pinning

[259.0s - 264.7s] the price. And the stock has to be sitting on the floor of the cage. If any piece is missing,

[264.7s - 271.0s] it walks away, just like she does. Remember her slide? Confirmation. Never the entry.

[271.0s - 277.1s] This morning before the market opened, the agent went to work. It started with 1,146 stocks with a

[277.1s - 286.2s] whale. 518 past the screen. 174 were inside a cage. It read 12 of them closely. And it threw out 11.

[286.9s - 294.1s] Took one. Ingersoll ran. Someone bought $37.8 million of it, paying above the asking price.

[294.8s - 300.8s] The put wall sits at $75. So that's where the agent placed its order. The target is just under

[300.8s - 307.4s] the $80 core wall. And no stop, just like Annie. So how does a lawyer who can't read a chart make

[307.4s - 314.8s] $1.3 million? She stacks the pieces in order. The whale, the price of the insurance, the gamma,

[314.8s - 321.4s] the cage. And then the hardest part, she says no. 11 times out of 12. That's what we built.

[322.2s - 327.7s] Every morning at 8, before the bell, it reads the tape the way she does. It finds the whale,

[327.7s - 333.9s] it checks the cage, and it decides, I promised I'd show you how. We help traders turn any strategy,

[333.9s - 339.5s] their own or one they find in a video like this, into an automated AI trading agent. If you want

[339.5s - 344.4s] to build one, click the button below and chat with me. Tell me the strategy you want to build,

[344.4s - 347.8s] and I'll show you how to get started with the agent accelerator.


---

## Clean Transcript

Everybody likes the story about the trader who reads the charts, the patterns, the lines, the screens full of candles. This is not one of those stories. In her words, I have no idea how to read charts. Is it someone's sandal on there? Her name is Annie. She's a full-time litigator in Texas, and she trades on a laptop between court hearings. In her first four years, she made about $10,000. In the 20 months after that, 1.3 million, verified by her broker. I watched her explain it for an hour and a half. And I kept wondering how. He comes down to three things. Whales, hiding in the dark. A number the market makers never show you and a cage. So by the end of this video, I'm going to turn her exact strategy into an AI trading agent and run it live. And if you want to build one of your own, stay to the end. I'll show you how. Annie didn't start with options. She started with real estate, rentals paying four or five percent a year. Then Texas got hit by storms back to back. And the real estate was wiped out. So a friend showed her something on a phone, seller put, push this button, then this one. She says she didn't even know what an option was. For four years, it barely worked. Then she changed what she was looking at. In her words, I need to piggyback on someone who knows better than me. Think of the stock market as a public auction. Everyone sees the bids. But the biggest funds don't want you to see them coming. So they trade in private rooms called dark pools. The trade still shows up on the tape, just not who made it. So when a print of a million dollars or more hits that tape, Annie wants to know in her words, I'm about to leech onto that whale. So that's her secret. She follows the whales. Except her own slides say the opposite. The whale is confirmation, never the entry. First the price. When Annie sells a put, she's selling insurance. And she only sells when that insurance is overpriced. When people are paying for more fear than the stock has actually shown. In her words, IV is the most important aspect of trading for me. But expensive insurance can still pay out. A stock can still crash straight through. So she needs something else. Every time you buy an option, someone sells it to you, usually a market maker. And market makers don't want to bet on the stock, so they hedge. They buy or sell the stock to stay flat. How hard they have to hedge has a name. Gamma. When gamma is positive, the market makers buy when the stock drops and sell when it rises. They pin the price in place. When it's negative, they chase it and the moves get bigger. In her words, negative doesn't mean it's going to go down. Negative means it's going to be volatile. She calls gamma the queen of everything I trade. So here's a stock. A whale just bought. The insurance is expensive. The market makers are pinning it. What would you do? In 2025, Annie made $763,000. Hold on to these pieces. Because at the end of this video, every one of them goes into an AI agent. And I'll show you exactly how we built it. One piece left. The cage. Below the stock. There's a price where a huge pile of put options sits. Above it, a price where the calls pile up. These aren't orders. They're the market makers' pressure points. And in a positive gamma market, the price bounces between them. Her slide says it plainly. I sell premium against those walls instead of trading breakouts. So Annie sells her put under the floor or buys the stock right on it. In other words, she isn't predicting anything. She's standing where the market makers have to defend. And if the floor breaks, there's no stop loss. In her words, I have no losses. I become an investor. She'll hold the shares for months if she has to. It's also the riskiest thing she does. So I tried to build her. The agent has six parts. The tape finds the whales. The screen throws out anything too small to trust. The cage maps the walls. The volatility checks the price of the insurance. Those are just calculators. They never decide. The decision belongs to the analyst. An AI model that reads the evidence the way Annie would. And the plan writes the order. And it follows her rules to the letter. A whale is a reason to look. Never a reason to buy. The insurance has to be expensive. The market makers have to be pinning the price. And the stock has to be sitting on the floor of the cage. If any piece is missing, it walks away, just like she does. Remember her slide? Confirmation. Never the entry. This morning before the market opened, the agent went to work. It started with 1,146 stocks with a whale. 518 past the screen. 174 were inside a cage. It read 12 of them closely. And it threw out 11. Took one. Ingersoll ran. Someone bought $37.8 million of it, paying above the asking price. The put wall sits at $75. So that's where the agent placed its order. The target is just under the $80 core wall. And no stop, just like Annie. So how does a lawyer who can't read a chart make $1.3 million? She stacks the pieces in order. The whale, the price of the insurance, the gamma, the cage. And then the hardest part, she says no. 11 times out of 12. That's what we built. Every morning at 8, before the bell, it reads the tape the way she does. It finds the whale, it checks the cage, and it decides, I promised I'd show you how. We help traders turn any strategy, their own or one they find in a video like this, into an automated AI trading agent. If you want to build one, click the button below and chat with me. Tell me the strategy you want to build, and I'll show you how to get started with the agent accelerator.
