# Simplicity Wins — Transcript

**Source:** `vsl-audio/simplicity-wins.m4a`
**Duration:** 329.0s
**Language:** en (prob 1.00)

---

[0.0s - 4.2s] This is a short video, but it's important, because it's deeply counterintuitive.

[4.2s - 8.5s] Here's the principle, across every strategy family I've tested, and every asset class

[8.5s - 14.4s] over every time period, the simplest version almost always beats the complex version.

[14.4s - 19.0s] More parameters make strategies worse, not better, additional filters degrade performance

[19.0s - 21.0s] more often than they improve it.

[21.0s - 23.6s] Every safety net costs more than it saves.

[23.6s - 27.8s] If you come from a software engineering background, this feels wrong, and software more features

[27.8s - 30.1s] more handled edge cases, more configurability.

[30.1s - 34.2s] Those are usually good things, they make the product more robust, so the instinct when you're

[34.2s - 37.0s] building a trading strategy is to do the same.

[37.0s - 41.6s] Add a filter for this edge case, add a rule for that situation, handle the exception, layer

[41.6s - 46.6s] on more nuance, but trading doesn't work like software, and here's why.

[46.6s - 50.0s] Every parameter you add is a knob, every knob has to be set to a value.

[50.0s - 52.7s] Every value is either right or wrong, and you don't know which.

[52.7s - 57.2s] You're essentially making more guesses, and more guesses means more ways to be wrong.

[57.2s - 61.7s] The math works against you, each additional parameter increases the chance that at least

[61.7s - 64.4s] one of them is miss set and hurting performance.

[64.4s - 68.6s] And here's the deeper issue, each parameter is also a chance to overfit.

[68.6s - 72.1s] We talked about this in the sweeping video, the more parameters you optimize, the easier

[72.1s - 76.2s] it is for your strategy to look amazing on historical data and fail on live data.

[76.2s - 80.9s] A strategy with three parameters might overfit a little, a strategy with 10 parameters might

[80.9s - 85.4s] overfit catastrophically, you can't tell the difference from the backtest alone, they both

[85.4s - 86.4s] look great.

[86.4s - 89.0s] I'll give you a pattern I've seen over and over.

[89.0s - 93.4s] Someone tests a simple strategy, just a moving average and a basic entry rule.

[93.4s - 95.6s] It shows a sharp of 0.8.

[95.6s - 98.4s] Decent but not amazing, then they think I can improve this.

[98.4s - 101.5s] They add a volume filter, sharp goes to 0.95.

[101.5s - 105.6s] They add an RSI confirmation, sharp goes to 1.1.

[105.6s - 108.7s] They add a time of day filter, sharp goes to 1.3.

[108.7s - 112.8s] By the time they're done, the strategy has eight filters and a sharp of 1.6.

[112.8s - 113.8s] They're thrilled.

[113.8s - 117.2s] They run it out of sample and the sharp collapses to 0.3.

[117.2s - 120.6s] The complex version was worse than the simple version would have been.

[120.6s - 123.4s] Every filter they added was fitting to in-sample noise.

[123.4s - 128.1s] Meanwhile, if they just traded the simple moving average version, they'd have had a real

[128.1s - 132.6s] 0.8 sharp live, ugly but honest, profitable but modest.

[132.6s - 137.0s] This happens constantly, I've done it myself probably a hundred times.

[137.0s - 141.7s] The thing is even knowing this, the urge to add complexity is really strong.

[141.7s - 144.8s] When you see a back test number go up, it feels like progress.

[144.8s - 148.8s] You don't realize until much later that most of that progress was fake.

[148.8s - 150.2s] So here's the discipline.

[150.2s - 153.9s] When you're designing a strategy, ask what's the minimum possible version?

[153.9s - 156.6s] What's the smallest set of rules that could capture the edge?

[156.6s - 158.0s] Then test that.

[158.0s - 162.2s] Don't add anything unless you can prove that it makes the strategy better out of sample,

[162.2s - 163.4s] not just in-sample.

[163.4s - 165.0s] And even then be suspicious.

[165.0s - 168.9s] A helpful test I use, can I explain the strategy in one sentence?

[168.9s - 173.6s] Buy when price is above the 200 day moving average and RSI is oversold.

[173.6s - 175.4s] Sell when RSI recovers.

[175.4s - 176.4s] That's one sentence.

[176.4s - 179.3s] That's a strategy I can understand, trust and debug.

[179.3s - 183.4s] If I can't explain it in one sentence, it's probably too complex.

[183.4s - 184.4s] Another test.

[184.4s - 186.9s] What's the oldest version of this idea that still works?

[186.9s - 190.5s] The base concept behind most strategies has been around for decades.

[190.5s - 196.8s] Moving average crossovers have been used since the 1970s, RSI since the 1970s, momentum

[196.8s - 198.4s] since the 1980s.

[198.4s - 203.9s] If you find yourself adding something novel on top of a classic idea, the novel part is

[203.9s - 205.5s] probably the thing that will fail.

[205.5s - 206.5s] Now I want to be clear.

[206.5s - 207.8s] I'm not saying don't try things.

[207.8s - 212.9s] Experimentation is how you learn sweet parameters, try different filters, test combinations.

[212.9s - 216.6s] But when you're choosing what to actually trade, pick the simplest version that shows

[216.6s - 221.9s] a real edge, not the most optimized, not the best performing on backtest, the simplest one

[221.9s - 222.9s] that works.

[222.9s - 227.7s] The concept in science called parsimony or Occam's razor, given two explanations, the

[227.7s - 231.0s] simpler one is usually right, same principle applies here.

[231.0s - 234.5s] Given two strategies with similar backtest performance, the simpler one will usually hold

[234.5s - 235.9s] up better in live trading.

[235.9s - 238.3s] This also makes your life easier in every other way.

[238.3s - 244.1s] A simple strategy is easier to implement, easier to debug, easier to monitor in production,

[244.1s - 248.5s] easier to explain to someone else, easier to trust when you're in a drawdown.

[248.5s - 251.8s] Simplicity isn't just a performance edge, it's an operational edge too.

[251.8s - 256.6s] The discipline I try to practice, before I add anything I ask, what can I remove?

[256.6s - 259.5s] Is there a rule in this strategy that's carrying its weight?

[259.5s - 262.1s] If I took it out, would the strategy collapse?

[262.1s - 263.9s] Or would it just get slightly worse?

[263.9s - 268.2s] If it's slightly worse or about the same, that rule is probably doing nothing real and should

[268.2s - 269.2s] come out.

[269.2s - 273.6s] Cut before you add, remove before you include, subtract before you sum.

[273.6s - 276.4s] One more thing, this principle also applies to the portfolio.

[276.4s - 282.2s] A portfolio of three simple, honest, uncorrelated strategies will almost always beat a portfolio

[282.2s - 287.4s] of one elaborate strategy, no matter how clever the elaborate one is.

[287.4s - 291.8s] Diversification beats optimization, we'll dig into that in the next module.

[291.8s - 292.8s] That's it.

[292.8s - 296.6s] Short video, simple message, the simplest version of a strategy usually wins.

[296.6s - 297.6s] Trust that.

[297.6s - 298.6s] Fight the urge to complicate.

[298.6s - 300.8s] All right, that wraps up the strategy basics module.

[300.8s - 302.7s] You now have a real toolkit.

[302.7s - 304.3s] You know the three main strategy families.

[304.3s - 305.9s] You know where to find ideas.

[305.9s - 308.2s] You know how to tune parameters without overfitting.

[308.2s - 311.0s] You know how to validate, honestly, with walk forward testing.

[311.0s - 314.1s] You know how to audit for bugs, and you know to keep it simple.

[314.1s - 318.0s] In the next module, we're going to start putting these pieces together.

[318.0s - 319.0s] Portfolio optimization.

[319.0s - 322.9s] Because remember, from the very first video, the edge isn't the strategy.

[322.9s - 324.6s] The edge is the portfolio.

[324.6s - 327.5s] And that's where everything we've learned so far starts paying off.

[327.5s - 328.8s] See you in the next module.


---

## Clean Transcript

This is a short video, but it's important, because it's deeply counterintuitive. Here's the principle, across every strategy family I've tested, and every asset class over every time period, the simplest version almost always beats the complex version. More parameters make strategies worse, not better, additional filters degrade performance more often than they improve it. Every safety net costs more than it saves. If you come from a software engineering background, this feels wrong, and software more features more handled edge cases, more configurability. Those are usually good things, they make the product more robust, so the instinct when you're building a trading strategy is to do the same. Add a filter for this edge case, add a rule for that situation, handle the exception, layer on more nuance, but trading doesn't work like software, and here's why. Every parameter you add is a knob, every knob has to be set to a value. Every value is either right or wrong, and you don't know which. You're essentially making more guesses, and more guesses means more ways to be wrong. The math works against you, each additional parameter increases the chance that at least one of them is miss set and hurting performance. And here's the deeper issue, each parameter is also a chance to overfit. We talked about this in the sweeping video, the more parameters you optimize, the easier it is for your strategy to look amazing on historical data and fail on live data. A strategy with three parameters might overfit a little, a strategy with 10 parameters might overfit catastrophically, you can't tell the difference from the backtest alone, they both look great. I'll give you a pattern I've seen over and over. Someone tests a simple strategy, just a moving average and a basic entry rule. It shows a sharp of 0.8. Decent but not amazing, then they think I can improve this. They add a volume filter, sharp goes to 0.95. They add an RSI confirmation, sharp goes to 1.1. They add a time of day filter, sharp goes to 1.3. By the time they're done, the strategy has eight filters and a sharp of 1.6. They're thrilled. They run it out of sample and the sharp collapses to 0.3. The complex version was worse than the simple version would have been. Every filter they added was fitting to in-sample noise. Meanwhile, if they just traded the simple moving average version, they'd have had a real 0.8 sharp live, ugly but honest, profitable but modest. This happens constantly, I've done it myself probably a hundred times. The thing is even knowing this, the urge to add complexity is really strong. When you see a back test number go up, it feels like progress. You don't realize until much later that most of that progress was fake. So here's the discipline. When you're designing a strategy, ask what's the minimum possible version? What's the smallest set of rules that could capture the edge? Then test that. Don't add anything unless you can prove that it makes the strategy better out of sample, not just in-sample. And even then be suspicious. A helpful test I use, can I explain the strategy in one sentence? Buy when price is above the 200 day moving average and RSI is oversold. Sell when RSI recovers. That's one sentence. That's a strategy I can understand, trust and debug. If I can't explain it in one sentence, it's probably too complex. Another test. What's the oldest version of this idea that still works? The base concept behind most strategies has been around for decades. Moving average crossovers have been used since the 1970s, RSI since the 1970s, momentum since the 1980s. If you find yourself adding something novel on top of a classic idea, the novel part is probably the thing that will fail. Now I want to be clear. I'm not saying don't try things. Experimentation is how you learn sweet parameters, try different filters, test combinations. But when you're choosing what to actually trade, pick the simplest version that shows a real edge, not the most optimized, not the best performing on backtest, the simplest one that works. The concept in science called parsimony or Occam's razor, given two explanations, the simpler one is usually right, same principle applies here. Given two strategies with similar backtest performance, the simpler one will usually hold up better in live trading. This also makes your life easier in every other way. A simple strategy is easier to implement, easier to debug, easier to monitor in production, easier to explain to someone else, easier to trust when you're in a drawdown. Simplicity isn't just a performance edge, it's an operational edge too. The discipline I try to practice, before I add anything I ask, what can I remove? Is there a rule in this strategy that's carrying its weight? If I took it out, would the strategy collapse? Or would it just get slightly worse? If it's slightly worse or about the same, that rule is probably doing nothing real and should come out. Cut before you add, remove before you include, subtract before you sum. One more thing, this principle also applies to the portfolio. A portfolio of three simple, honest, uncorrelated strategies will almost always beat a portfolio of one elaborate strategy, no matter how clever the elaborate one is. Diversification beats optimization, we'll dig into that in the next module. That's it. Short video, simple message, the simplest version of a strategy usually wins. Trust that. Fight the urge to complicate. All right, that wraps up the strategy basics module. You now have a real toolkit. You know the three main strategy families. You know where to find ideas. You know how to tune parameters without overfitting. You know how to validate, honestly, with walk forward testing. You know how to audit for bugs, and you know to keep it simple. In the next module, we're going to start putting these pieces together. Portfolio optimization. Because remember, from the very first video, the edge isn't the strategy. The edge is the portfolio. And that's where everything we've learned so far starts paying off. See you in the next module.
