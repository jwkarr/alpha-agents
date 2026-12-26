# Claude Code For Beginners — Transcript

**Source:** `loom-videos/claude-code-for-beginners.mp4`
**Duration:** 3792.5s (63.2 min)
**Language:** en (prob 1.00)

---

[1.4s - 8.1s] cool. Okay, so I guess we'll get started with the basics. First off, we just need to like

[8.1s - 15.4s] download the pieces. But let me explain like what the what you're actually downloading

[15.4s - 28.0s] and like what you need and go through that real quick. Okay, so we talked about how the

[28.0s - 34.1s] first step to using any kind of agent system is or using an alum is just like chat, right?

[34.1s - 42.7s] So like chat GBT or Claude, things like that. And what we're about to do is go into the

[42.7s - 50.2s] next level where we take an LOM and we put it inside of like a program like on our computer

[50.2s - 57.5s] where it can actually access files on our computer. So chat GBT, you know, it's just remotely,

[57.5s - 61.1s] it doesn't access any files on your computer. Now we're going to bring it so that it can

[61.1s - 67.2s] modify files, edit files, make new files on our computer. And that's going to kind of change

[67.2s - 75.7s] structurally the utility and like how useful it can be. So what we're going to is we're

[75.7s - 81.2s] going to use a cloud code specifically. But there's these is like the category here is

[81.2s - 87.7s] like an agentic coding tool, I guess you can call up that. But there's other agent in

[87.7s - 97.1s] coding tools like codex, codex is chat GBT's version of code. So chat GBT is to codex as

[97.1s - 102.7s] Claude is to Claude code. There's like Gemini, I don't know, I don't know the other ones

[102.7s - 107.1s] like CLI and stuff. But anyways, point is a lot of these companies are building their own

[107.1s - 112.5s] agentic coding tools. But the one that so far is really like the best is called code

[112.6s - 122.3s] search. And now what I want to try to explain here is what tools are we using and how this

[122.3s - 135.2s] all works together. So Claude code is is something that runs in a terminal. Okay, and I'll explain

[135.3s - 143.4s] what that means in a second runs in a terminal. Okay, and then we're going to be doing this

[143.4s - 150.4s] inside of what's called an IDE. We're going to be using Visual Studio. Visual Studio is

[150.4s - 157.3s] ID that we're going to be using. Okay. And then the other thing that we're going to be

[157.3s - 163.8s] using is a terminal. Okay, so there's really three pieces that you need to kind of wrap

[163.8s - 172.5s] your head around. One is the IDE. Another one is the terminal. And then another one is

[172.5s - 180.6s] Claude code. Okay. And what's going to happen is inside of the IDE, and I'll explain this

[180.6s - 188.3s] in a lot more detail, we're going to run the terminal. Okay, so an IDE is really, it's really

[188.3s - 200.0s] just a way of editing files and seeing files. So to open up an IDE, you'll see a bunch of

[200.0s - 207.1s] files and you can make files. So there's like the file explorer. And then there's like the,

[207.8s - 215.2s] we'll call it like the file maker section. Okay, that's really what the ID is. Okay, but

[215.2s - 220.0s] the way it's set up is going to look like this, file explores on the left like this. And then

[220.0s - 229.1s] like the file maker is going to be like this. Okay. Now, we can then make a file and then we

[229.1s - 237.7s] can run, we want to run the files that we're making are Python files. Okay, so let me explain

[237.7s - 242.6s] what the file types are going to be using. This will like all make sense of it. It'll look

[242.6s - 250.8s] like, okay, so like, okay, so we're going to talk about file types. Okay, so one file

[250.8s - 256.1s] type is like dot txt, a text file, right? What is a text file? Well, literally, like, you can

[256.1s - 262.4s] just put text in it and save it. That's pretty much all I can do, right? Maybe what's another

[262.4s - 268.1s] file type that you know, like back in the day, people usually like Doc X, right? Excel or

[268.2s - 274.1s] PNG yet. Exactly. PNGs got JPEGs, right? Then you got like movie files. We're going to be

[274.1s - 280.4s] mostly focusing on on text based files. Okay, so there's dot txt, which we're not really going

[280.4s - 284.8s] to use. There's not MD, which we're going to use a lot. And then there's dot pi. There's a lot

[284.8s - 293.4s] of other file types. But this is mostly all it does is store text. Okay, a markdown file. It

[293.4s - 301.6s] also stores text. Python file, it's stores text, but it's actually code file. It's used

[301.6s - 308.4s] to run code dot pi is Python file. There are other file types, like, and on dot JS, like

[308.4s - 313.8s] different types of code. This is a code file. There's a bunch of different languages. The

[313.8s - 319.2s] same way, like you can speak English or Spanish. And all of those are languages. These are different

[319.2s - 323.6s] languages of code. But there's one that's most useful. Like you can kind of say, like English

[323.6s - 327.6s] is the most language that most people use. Python is the language that most people use

[327.6s - 330.9s] for what we're going to be doing. So you don't really need to worry about the other types of

[330.9s - 337.4s] file or other types of languages. Some languages are better at other things like Python is really

[337.4s - 343.6s] good at running scripts for like back end and then there's other languages that are better

[343.6s - 347.4s] for like the front end, which means if I'm designing a website, design it with a different

[347.4s - 352.9s] type of language. So I don't know the best analogy for that. But maybe you could say in

[352.9s - 356.9s] some, the romantic language, languages have their own purposes and then like other language

[356.9s - 361.4s] type. Anyways, good idea. The different languages, all you need to know is like the category and

[361.4s - 366.7s] like dot txt, store a text file dot MD is a text file. This is a code file is a profile.

[366.7s - 370.9s] Okay, we don't need, we don't care about any of the others. We don't care about JS or anything.

[370.9s - 373.3s] We just care about Python and we don't care about this one either.

[374.2s - 379.5s] And MD, why Python, again, it's like the most useless, like English, or it's the most

[379.5s - 386.3s] used, there's the most libraries that we can take off the shelf. But if I want to do something,

[386.3s - 390.4s] I can just like find something that's already been built. And most of the work's done already.

[390.4s - 395.6s] So that's why we just take default to that. Right. And then Markdown, this is essentially

[395.6s - 403.1s] exactly the same as a text file, plus formatting. Okay. So it's just a text file doesn't have

[403.1s - 407.3s] any form you can't like when you look at it, like you don't see like a headline. And then

[407.3s - 413.2s] you can't see bullet points. It's just all it's just that. Yeah. But Markdown, it's designed

[413.2s - 417.0s] to be a text file with formatting automatically. So when you look at it, you can actually read

[417.0s - 421.1s] easier. That's that's the only difference. Okay. So these are two, these are the file types

[421.1s - 427.1s] that we're going to be working with. Okay. So in the file explorer, you'll see folders, and

[427.1s - 432.5s] then a bunch of markdown files and Python files. That's, that's what's happening. In the

[432.5s - 436.8s] file maker, you'll see we're either making, we're looking at a Python file or a markdown

[436.8s - 442.1s] file. Okay. Okay. So that's what it's going to look like. Now, inside the ID, you'll be

[442.1s - 447.9s] able to like, if there'll be a little button that says like, Hey, do you want to run this

[447.9s - 453.5s] file? Is a green button, whatever. And if I click that, it's going to pull up a terminal

[453.5s - 458.4s] and it's going to run the file, what I mean by run the file. That's when we have a code like

[458.4s - 467.0s] a Python script. Let's say this file is like, uh, two plus two, print, print the answer,

[467.0s - 472.4s] right? So when I click go, I want to see it print for, right? So that's going to run in

[472.4s - 480.9s] the terminal. And the terminal can run on your computer, like terminal. This is a terminal,

[481.0s - 489.9s] all right. But, and then I can also have a file, uh, you know, explore here. But this is

[489.9s - 492.7s] a kind of like, not very convenient. And if I want to make new file, I got to like right

[492.7s - 497.2s] click, make it up. But what's all that's happening is we're just putting that in one

[497.2s - 501.3s] place. So like the terminal is here and the file explores here. And it's really so just,

[501.7s - 505.9s] it's what you just saw, like, but it's just easier to use. Okay. That's all it is. Okay.

[506.4s - 510.2s] So the terminal is like living here, we can make files, we can explore files here. Okay.

[510.2s - 514.8s] So that's, that's it. This is what, this is how you code. This is how you make what developers

[514.8s - 520.4s] have done for decades. Okay. So it's making a bunch of processes that are separated into

[520.4s - 525.5s] one single process. What is kind of, yeah, we're just like organizing documents. I'll

[525.5s - 529.0s] show you literally inside here in a second. We're just organizing documents, we're making

[529.0s - 533.1s] documents and then we're running in, right? Someone up. But what, how does cloud code

[533.1s - 539.5s] come into play? Well, cloud code is this magical thing that was made recently,

[539.5s - 550.7s] where you can like put the cloud code in the terminal. Okay, anyways, cloud code is like in

[550.7s - 557.6s] the terminal. And now, cloud code can run files. Okay. So instead of you having to click the button,

[557.6s - 563.7s] like run this, cloud code can, can run this and cloud code, basically imagine like this,

[564.3s - 569.6s] I'm a human, I can go and I can make files here, I can edit files here, and I can, and I can run

[569.6s - 574.8s] them. I put cloud code in here, and now cloud code is like the human. Okay, so cloud code can

[574.8s - 579.6s] access can make files, it can organize files, it can run them. That's where the agency comes in.

[579.6s - 583.8s] That's where the agency comes in. It's like, replace human and now cloud code has X, right?

[584.5s - 592.1s] So that's, that's pretty much how this all works. Okay. So let me show you an example. So this is,

[594.3s - 598.9s] this is what visual studio looks like. I use one, a slightly different version. It's called

[598.9s - 606.8s] cursor, just doesn't matter. But the point is, this is the ID. Okay. So I'm gonna, let me just make

[606.8s - 633.0s] a new project. So here's a, this is ID. Okay, what we're looking at right now is,

[635.0s - 640.0s] this isn't here, this isn't here yet. We're just looking at, looking at this. Okay.

[640.9s - 645.8s] And I'm gonna make a, I'm gonna make a folder now, or actually, no, I'm gonna make a file.

[646.8s - 656.7s] I'm gonna call it test.md. Okay. Now we have a test. Okay. So we have a file now. Okay.

[656.7s - 660.8s] All we're looking at, this is the file explorer. That's this right here. This is the file maker.

[660.8s - 665.0s] That's, now I can, I can make this file and I'm typing and I'm saving the file. Okay.

[665.5s - 674.0s] All right. Yeah. Okay. So now what we're gonna do is, I just wanna show you where this file actually

[674.0s - 684.9s] lives, my computer's like freezing in a second. Okay. So this is the file. Now what I wanna show you,

[684.9s - 694.3s] just so it like really clicks open. Okay. Like there it is. You know, this is a folder and here's the

[694.3s - 699.1s] file. There's nothing, there's like, I could, I could do this entire thing without this ID

[699.1s - 703.7s] technically, but just be really inconvenient. I'd have to like, how am I gonna make the file? I

[703.7s - 708.3s] got what? I don't even know how we do, like make new file or something. I don't know,

[708.3s - 712.2s] it'd be really annoying. And then, yeah, and then obviously when you have like a bunch of folders

[712.2s - 717.9s] and stuff, it's really nice to be able to just move quickly, right? Um, anyway, so that's all it is.

[718.0s - 726.0s] Okay. So now I'm gonna make a new file, test2.md and, uh, you know, the file will pop up here.

[727.0s - 733.3s] Give it a second refresh. There it is. Yeah. Okay. Easy enough, right? Um, now if I wanna do like,

[734.8s - 741.8s] um, yeah. So, so that's, that's what we're doing. Okay. Now markdown files are not code.

[741.8s - 747.2s] You can't run, uh, uh, yeah. But what we're gonna do now is we're gonna make a Python script

[747.2s - 751.7s] that will just run a code so that ideally that will make more motions. Before I do that, I'm gonna

[751.7s - 757.1s] show you, I'm gonna make it open a terminal and this is the terminal. Okay. There's the same exact

[757.1s - 764.4s] thing that's, that's this. It just happens to be here. Then you see how it says documents, Python code?

[764.4s - 768.7s] Yeah. If I, so basically it's all it's saying is this terminal is located in this, in this file.

[768.7s - 775.5s] This terminal right now is not located anywhere. So I gotta go to cd, um, cd documents. Okay. So you

[775.5s - 778.4s] can have to break down Python. Exactly.

[778.4s - 783.4s] Yeah. Demo project. Now they're exactly the same. If I run something here, it's as if I was running

[783.4s - 788.0s] here. Okay. That's the only difference. The difference is that when I click terminal here,

[788.8s - 793.1s] it will automatically start in this folder because it knows, hey, this is the word project is.

[793.1s - 797.7s] If I do it outside, I gotta like tell it where to go. That's it. Okay. So like nothing,

[797.7s - 802.9s] calculate, right? So now here's starting, hopefully to like kind of look the same. We have,

[803.9s - 812.6s] we have a file explorer, right? Then we have the file maker, which is this area. And you can see,

[812.6s - 820.0s] I can like do, um, I can open like multiple. See, now I have like, this one's open. This one's open.

[820.8s - 825.6s] I can kind of like share them on side by side. So you can see how this can get really convenient

[825.6s - 829.6s] when I have like lots of different files I want to look at. Okay. You see now I like this file here

[829.7s - 837.0s] and I got this file over here, you know, um, okay. So that's all it is. Now what I'm going to do is

[837.0s - 849.5s] I'm going to inject cloud code into this now. Okay. So I'm going to say, what is the bigger?

[851.6s - 856.3s] Yes, I trust this folder. I'm already signed into the cloud's in here. Okay. Now I'm going to say,

[856.3s - 868.8s] make a new file called test three.md and write a I could in it. So you can see I made a mistake

[868.8s - 874.2s] here. I didn't, but it will learn like I could pretty much not like I could misspell every single

[874.2s - 878.7s] word and it will, it will figure it out. So you could consider it's like a very intelligent human.

[879.2s - 884.6s] So even if I just wrote test three to MD, it will probably figure out like, okay, I'll probably make

[884.6s - 889.7s] you know, it will try to work with you. Okay. So now here's what it wrote. So let's check test three,

[890.3s - 897.7s] pull it up, haiku cursor blinks in wait lines of logic shortly blooms the bill passes green.

[901.7s - 906.8s] Okay. Now make a Python file that writes

[907.0s - 916.5s] I could actually know it. Let's just start simpler. That right. That does two plus two. Okay. So now I'm

[916.5s - 927.1s] jumping from markdown to Python. Okay. So here's the Python file. Python is different than a markdown

[927.1s - 933.6s] file as we talked about. You can see it's going to look different. You see how in this text file,

[933.7s - 943.0s] like it's just text. Let me just tell it this. Let me go here. I just want to show you one more thing.

[944.7s - 949.4s] Okay. Remember how I told you markdown file is useful for this reason? Like you can actually

[949.4s - 957.5s] see the formatting. So you can see here it did a pound sign. That's what's making this headline.

[958.4s - 965.2s] Oh, how do you view that the markdown formatting? Yeah, I'll show you. Okay. So you can see it's like

[965.2s - 980.9s] nicely formatted. So I'll just show and example, very nicely formatted markdown file. Okay.

[982.0s - 987.5s] Yeah, I'll show you how to do that. But basically I just add an extension and then I do command shift

[987.5s - 995.2s] V and it will show me the preview. There's like a little, there's probably a way to open preview.

[997.3s - 1001.3s] But anyway, there's a little easy way to do it. Okay. Here's an example of a nicely formatted markdown.

[1001.3s - 1011.3s] So I'm like, man, shift V and you can see we have like, you know, this is just way nicer than a regular

[1011.3s - 1015.6s] text file. Like if I was going to read this, well, actually, even this looks better than a regular

[1015.6s - 1020.0s] text file, you get the idea. That's why we use markdown. That's literally the reason. Same as the text

[1020.0s - 1026.9s] file, but it just makes it easier. Yeah, correct it. There's, there's one other

[1026.9s - 1035.0s] file format that we use. I guess I'll, I guess I'll do it. Now, make it nice, you know.

[1035.9s - 1039.7s] And one other file format that we use, I'm kind of jumping ahead here, is called,

[1043.3s - 1054.5s] is called HTML. Okay, it's like a website page, right? You can use HTML to make a file that's really

[1054.5s - 1060.5s] like easy to read. So again, kind of jumping ahead, but normally best practice is becoming,

[1061.1s - 1065.5s] if the human is going to read the document, it's actually an extra to make an HTML.

[1066.1s - 1071.9s] If a agent is going to read the document, then you use markdown. So if I'm just having the,

[1071.9s - 1075.1s] the file, like I want Claude to be able to reference this later, it can be all be marked

[1075.1s - 1080.0s] down. But if I personally want to be able to go and read it, then it's sometimes nice to use HTML.

[1080.0s - 1087.5s] So here's like an example. It's a little bit nicer. And there's like, you can get these

[1087.5s - 1102.3s] things to be super nice. I'll maybe do an example. Okay. I'll show you an example in a second, but

[1103.0s - 1106.7s] these can get really nicely formatted and even show like graphs and like you can get way more

[1107.6s - 1111.5s] detailed. Yeah. So whenever you're like, Hey, I want to show this to a human.

[1112.1s - 1117.6s] Or even you yourself read through, it's kind of nice to use HTML. So it's not necessary for our

[1117.6s - 1127.9s] lesson, but I'll put it here as like the HTML. It's kind of like, you know, it's, it's kind of like

[1127.9s - 1134.5s] text and code combined. But anyways, the point is you can use it to read through the documents. So

[1134.5s - 1139.8s] I'll say those are the three that we're going to be working on. Now let's go back to the Python,

[1139.8s - 1144.5s] because this is the main. This is like the really important thing to understand.

[1145.4s - 1150.6s] This Python script, if I want to run this script, I got to go to terminal.

[1156.6s - 1160.6s] Okay. So what just happened is I'm going to have two terminals running now. It's equivalent,

[1160.6s - 1165.8s] and but again, if I just had to literally pull the terminal twice, right? So two terminals. Now,

[1165.9s - 1176.4s] I want to say, um, Python, and I, okay, and you see how it says four, this is very tiny four here.

[1178.5s - 1182.8s] That's, that's what's happening here. It's the answer. Literally, that's it. You can say,

[1183.8s - 1192.1s] print the answer is, and I'll, I'll do it again.

[1198.6s - 1206.4s] Yeah, the answer is, all right. That's it. Um, okay. So now I can also click this button,

[1207.2s - 1212.4s] and it'll open up a new terminal and then run it. So it's just more convenient. Okay.

[1213.4s - 1220.6s] So hopefully that's like clicking, making a really nice,

[1222.1s - 1227.5s] making a really nice HTML right now. So that right now it's just working, and it's taking

[1227.5s - 1235.0s] it's time to do that. So, um, any questions before I keep going? Um, all right. So, uh,

[1237.5s - 1240.4s] in order to run that Python code, do you necessarily, sorry,

[1240.4s - 1245.1s] no, you're good. In order to run that Python code, do you necessarily need the two terminals,

[1245.1s - 1250.9s] or are you just using that to show an example? You don't need the two terminals. Um, it's just that

[1251.7s - 1257.4s] this one is occupied. Okay. Yeah. So, um, I could run another script in here. All right,

[1257.4s - 1265.9s] so we're going to have, well, let's say I make one called, um, let's do this, and this one does

[1266.4s - 1278.0s] three. Right. I can now say this file is called, um, hopefully this is making sense. I'm just going

[1278.0s - 1283.3s] to, I'm just doing another, uh, V two, right. So now I'm just going to run,

[1284.9s - 1290.6s] two in the same terminal, and, you know, so I can run any file. It's just a command, right? So I

[1290.6s - 1295.8s] can say Python, whatever file name and run it here. So this terminal is not doing anything right now.

[1295.9s - 1301.2s] It ran for like a millisecond and it's done. And now it's just sitting, and I can just call

[1301.2s - 1307.2s] another one. Now, sometimes the script might take a minute to run because there's doing a lot of

[1307.2s - 1311.9s] computation, and then it's going to be busy until it's done. Okay. Yeah. All right. So,

[1311.9s - 1317.9s] you start with creating the file, and then it's going to create this, the terminal. Oh, here we

[1317.9s - 1325.0s] go, as a channel. Oh, correct. Yes, this. If you want to make it look cool, you know what I'm saying?

[1325.0s - 1331.3s] Sick. Like this just happened in four seconds, you know. Okay. So you're like, hey, uh, document

[1331.3s - 1338.9s] this thing and make it look awesome, you know, get why, uh, it's, you know, a lot of work. That's,

[1338.9s - 1343.7s] that's insane. Yeah. Okay. It's making sense. Yeah. Yeah. Yeah. Look through this thing is awesome,

[1344.3s - 1355.0s] okay. So, let's, uh, what we're about to do now is combine, I showed you how Cloud Code

[1356.0s - 1362.6s] could make a Python script, right? Well, sorry. I showed you how Cloud Code can make a Markdown file.

[1363.4s - 1372.1s] Now I'm going to say, okay, make a new Python script that multiplies.

[1374.3s - 1379.3s] Three new numbers. Okay. So it's going to make a Python script real quick. But what I want to

[1379.3s - 1386.6s] show you now is that Cloud Code can not just make files, it can run them. Okay. So there's

[1386.6s - 1392.0s] get, it's going to have access to a terminal. The same way I just made a terminal and ran it,

[1392.7s - 1401.1s] it will have its own terminal and run things. So that like structurally changes how the utility,

[1401.1s - 1409.2s] that one thing, the ability to use a terminal is basically what makes it like it's its own human

[1409.2s - 1415.0s] basically at that point, because imagine I didn't have access to a terminal. All I could do is write

[1415.0s - 1419.5s] files. Yeah. I can do anything. I can't interact with anything. The second I have a terminal,

[1420.3s - 1427.3s] now I can make code. And once I have code, I mean, I can go and interact with the internet, right?

[1427.4s - 1432.6s] I can interact with the database. I can pull data, I can push data, I can make a website,

[1432.6s - 1438.2s] I can do anything that happens on the internet at that point, I can do with a terminal. But before

[1438.2s - 1444.8s] that, I'm like just playing with files on my computer. So that's why this one thing structurally changes

[1444.8s - 1451.1s] like the efficacy of what's able to do. So let's do this now. Okay, okay, run the file. So I'm

[1451.1s - 1458.1s] telling it now to actually, it made this code, multiply, and now I'm going to allow it to run

[1458.1s - 1464.7s] the actual script. Okay. And here it ran it here. And just so you saw that we were running this,

[1464.7s - 1471.1s] and we saw the product is, or, you know, 24. So I can run it here. I'm going to click this button,

[1471.1s - 1477.6s] run it. And we'll see the product is 24. It did the same exact thing. Okay, output product is 24.

[1478.2s - 1489.4s] Now, this part right here is, it's telling us it's reading this, and then telling us. So again, I,

[1490.5s - 1494.0s] I clicked on this, and then we can see the output, but imagine you didn't click on this,

[1494.0s - 1498.3s] you wouldn't know the answer. So it's telling you, so it's like, it's acting as a human.

[1498.3s - 1502.3s] So it's running the script, seeing the output saying, okay, I see the product 24. And so,

[1502.3s - 1506.7s] hey, Brendan, the product is 24. That's what this part is right here. Got it. So this is a different,

[1506.7s - 1512.7s] this isn't output from the agent, not not the original output. Does it make sense? It's

[1512.7s - 1518.3s] important to understand because this could be a super long, you know, list of numbers. And it kind

[1518.3s - 1522.7s] of shows like how we got to that. No, and then it will just say, Hey, the, like maybe,

[1523.5s - 1531.7s] maybe I'm like, Hey, I want to book a flight for six p.m. tomorrow, whatever. And then it runs

[1531.8s - 1537.8s] this script, and it pulls 100 different flights. And then it sees there's one at six 30. And then

[1537.8s - 1543.2s] the answer is, Hey, there's one at six 30. It didn't show you all 100 flights. It knew what you wanted,

[1543.2s - 1547.3s] and it will just tell you it's like a human that looked through the internet and they can't use as

[1547.3s - 1551.5s] an assistant said, Hey, there's one at six 30. You know what I mean? So this output is going to be

[1551.5s - 1555.7s] different from this one. It's going to be like the useful output, because it's using intelligence

[1556.1s - 1561.9s] going to be everything that it ran through. Exactly. Exactly. So yeah, that's pretty much it. I think

[1561.9s - 1574.2s] you're ready here. You can now control the internet, you know. So, okay, so what we're going to do

[1574.2s - 1581.1s] first is install, like the IDE, and then we'll install, there's a couple things we got to install

[1581.1s - 1586.7s] Python, because that's what he goes running on. And then you got to install cloud code.

[1587.5s - 1606.7s] And then pretty much you can do anything at that point. Okay, so,

[1608.7s - 1614.9s] let's start off with Visual Studio. So go to Visual Studio Code. Yeah, Visual Studio Code.

[1624.7s - 1633.2s] Yeah, yeah, just go ahead and demo it. Okay, so now we're going to keep.

[1634.2s - 1638.8s] Okay, cool. I can actually draw on your screen. So that's really helpful. Yeah, if you want to just

[1638.8s - 1648.8s] like double click this thing to make it full screen for a second. Okay, cool. So where you're

[1648.8s - 1656.0s] at right now is you're basically just in Visual Studio, but there's no, you know, there's no folder

[1656.0s - 1662.4s] anything. You're like a welcome screen, you can actually just exit that. And then, okay, so all

[1662.4s - 1667.9s] you see right now is kind of like the files for so click here. Let's see, there should be

[1667.9s - 1673.1s] nothing in there, but open folder. Okay, yeah, let's do open folder. If you want to just make a new

[1673.1s - 1678.1s] folder, just like a test folder, you know, as long as you remember where this would be,

[1678.1s - 1683.2s] you could even just put up like anywhere, just test project or something in this

[1689.1s - 1692.8s] open. So one other thing I want to teach you about is

[1695.5s - 1703.9s] the way that we name files, sometimes minor useful thing with files, we never use spaces,

[1703.9s - 1710.0s] we try not to use a space. So we would say like, oh, test underscore project. Yeah, usually,

[1711.0s - 1715.9s] or, or you could just do test project with no space degree. The reason why is because like when we're

[1716.8s - 1722.3s] trying to enter into a file path, the space is kind of messed it up. It's not a big deal,

[1722.3s - 1726.7s] just something that you were okay. Okay, so cool. So what what you're seeing right now is just the

[1726.7s - 1731.2s] folder. There's nothing in it. So this button will make new files and this one will make you

[1731.2s - 1739.5s] folders. So you want to make a file, call it test or something, MD. So this is basically like,

[1739.5s - 1743.1s] it doesn't know what file type. So it's just kind of defaulting to this probably a text or

[1743.1s - 1752.9s] something. But so if you right click it, and then do rename, yeah, here, and then put dot MD.

[1754.4s - 1762.5s] Yeah. And now I'll just type in here, just type, yeah, just type right in there. Okay, cool.

[1762.5s - 1767.0s] Now you'll notice there's this white dot up here. That means that you didn't save the file yet.

[1767.0s - 1773.7s] So it's useful to know. So just, you can just type hello and then save it. Command S, I think it is,

[1774.4s - 1780.1s] or like control. Command S, I think, on Mac. Yeah, there you go. See how it's it turned into an

[1780.1s - 1785.3s] X now. It's not white dot. That's how you know it's saved. Okay. Okay. And you can X out of this

[1785.9s - 1790.5s] welcome one again. I don't know why that pops up there. Okay. So there you have it. So you have

[1790.5s - 1794.8s] the file explorer and you have the file maker on calling it. This thing on the right side is like,

[1795.4s - 1800.2s] about building with agents. We don't really need that because we're going to be using cloud code,

[1800.2s - 1804.4s] which is essentially the same thing. It's an agent. This is just kind of like it's built in

[1804.4s - 1811.5s] version of it. Okay. So now what we need to do is we need to get cloud code. We'll actually

[1811.5s - 1818.7s] we need to pipe on first. Actually, let's get cloud code first and then cloud code will help

[1818.7s - 1830.7s] us install Python. Okay. So what we're going to do to get cloud code. Let's see this way to do this.

[1831.4s - 1835.4s] Well, we'll just use my account so you have to sign up for cloud right now, you know, so the

[1835.4s - 1840.7s] be easier. So but you know, if you were just starting from scratch, you sign into cloud.ai and just

[1840.7s - 1848.7s] make an account, you know, just log in or whatever. So we're going to skip that step. And then normally,

[1848.7s - 1853.7s] to install cloud code, I would go into cloud and ask it, how do I install cloud? So

[1854.4s - 1861.8s] let's just use, I mean, you can Google it, I guess. This is the one thing you'll ever have to Google.

[1861.8s - 1866.9s] Once you have cloud code, you'll never have to Google anything ever yet. But let's just see how

[1866.9s - 1873.8s] it keeps changing. That's why you could probably just go, how do I install cloud code? And it will

[1873.8s - 1877.2s] tell you most recently, it will probably take you to cloud and then we'll just go see.

[1881.7s - 1902.7s] Okay, cool. So let's copy that. Okay, now let's go back to the visual studio.

[1903.8s - 1911.9s] Now we're going to go to terminal, new terminal. Okay, trust the folder and you made it. Okay,

[1911.9s - 1926.9s] then pace. Can you pace it? Okay, well, okay, then let's go back and just copy it the normal way,

[1926.9s - 1948.1s] I guess, try highlight, yeah, highlight and just copy it. Try right click and paste. Okay, now

[1948.1s - 1962.2s] enter. Nothing. Oh, setting up logo. There you go. It's pretty, pretty, pretty easy. All right.

[1968.5s - 1971.9s] Insulin. Awesome. Okay, so now what you're going to do is you're going to type cloud,

[1980.0s - 1987.8s] like that with the D or sorry, with an E at the end of it. Enter. Okay, that's good.

[1991.5s - 2002.3s] Sounds okay. So, I mean, normally what I would do is I would just ask cloud what the problem is.

[2004.0s - 2009.1s] Let's try Google. Let's go back to Google. I'm trying to find an option where that if that

[2009.1s - 2014.0s] wasn't because so scroll down here. Oh, see how it says ask anything? We're kind of like in Google's

[2014.1s - 2020.7s] AI. So let's just treat it like it's called. So go back to the visual studio. And now what you're

[2020.7s - 2024.8s] going to do is you're going to, you're going to highlight all of this stuff and copy it.

[2032.2s - 2040.3s] I just did this and then I did two fingers. Ah, okay. That's cool. Let's see. Okay.

[2041.9s - 2044.1s] There you go. So let's read what it says there.

[2044.1s - 2049.4s] You're not going to find the clock command because the installation folder is not a link

[2049.4s - 2053.5s] to your terminal search path. We're going to run this exact command and fix it. Okay.

[2062.9s - 2075.6s] Okay. Now try it. Boom. You're in. All right. Dark mode. If you want.

[2075.6s - 2080.3s] Okay. Cool. You can just click enter. And then

[2080.3s - 2095.0s] yeah, use it with a subscription to that first one. So let's, I guess we can start over. So you can

[2098.2s - 2102.3s] yeah. Well, no, sorry. You're good here. What you can do, like if you ever wanted to stop

[2102.3s - 2107.2s] on code, you do control C. I think a couple, like two or three times.

[2109.4s - 2112.8s] Do it again. Let's see. Yeah, there you go. When you see this line come up like that.

[2113.6s - 2120.3s] That's how you know you're like, you're back at just the terminal being resting. Okay. Okay.

[2121.6s - 2130.3s] So now you're going to type Claude. Okay. You click on the subscription. Okay.

[2130.3s - 2135.7s] And you click authorize. Now that you have an account. Okay. This is done. Now you can go back.

[2136.4s - 2143.8s] Click enter and enter again. Enter again. Just saying you want to use recommended settings.

[2143.8s - 2146.4s] I trust this folder. Now you made this folder. Okay. And you're in.

[2148.2s - 2156.3s] All right. Now let's start with some. Oh, you know what? Right now we're using Cloud Code in

[2156.3s - 2162.8s] the terminal. There is a user friendly version of Cloud Code that you can use that looks,

[2162.8s - 2166.7s] that's a little bit easier. So I think we'll go, we'll start there. So what you're going to do is

[2166.7s - 2170.9s] you're going to click here. This is the extensions for Visual Studio.

[2172.5s - 2178.8s] And then, oh, it's install already here. Okay. So click on, click on that. Oh, I don't know why.

[2178.8s - 2183.1s] I guess it came like automatically installed, but normally we would type Claude up here.

[2183.1s - 2186.6s] We would find the Cloud Code extension. We would click install. It's already in there.

[2186.6s - 2192.5s] I guess maybe now it comes like standard, which means you see this right here. That's like

[2193.4s - 2198.7s] the Claude. You can click that to open up a Claude. Okay. So now let's just exit this.

[2202.7s - 2205.9s] So we don't need that anymore. And then what we're also going to do.

[2208.6s - 2212.9s] Let's, let's click here just to like get rid of the popup for the extension. Yeah.

[2212.9s - 2219.3s] And now let's also, you'll notice here, this is the terminal. Okay. You'll notice that we have like

[2219.3s - 2225.5s] an X and a garbage can. The X is kind of confusing. It doesn't turn the terminal off.

[2226.6s - 2230.8s] It just closes this screen. Okay. The terminal's still running. So you want to click the garbage

[2230.8s - 2236.9s] can and that will like completely stop any process that's running. I'll click that. Okay. Now the

[2236.9s - 2244.2s] terminal is disappeared, but also the process stop. Let's now just say hello.

[2244.6s - 2252.5s] See if it's working. Okay. Cool. I guess I'll go process. I don't know if this is looks like

[2252.5s - 2268.5s] there's a result in terminal. Oh, update our policy. Okay. Sure. Okay.

[2271.7s - 2279.8s] Let me just improve our AI models, whatever. Okay. Now go back here and type again, see.

[2279.8s - 2298.8s] All right. Yeah, that's fine. See if that works. So yes, type anything. And okay. Looks like it's

[2298.8s - 2309.4s] working. Okay. So just to recap, like what just happened? This is exactly the same as the terminal

[2309.4s - 2315.5s] that we were just using, but just more user. It looks nicer, easier to use. There are some

[2315.5s - 2320.2s] pros and cons to this. When you're using the terminal, you get a little bit more advanced

[2320.2s - 2325.8s] like features. You can see if you have a lot of agents running, you can see them easier. This is

[2325.8s - 2329.8s] kind of like beginner mode and then you can go advanced one later. So we'll keep it here for now.

[2329.8s - 2333.8s] Now I just want you to get used to getting to the screen. Okay. Actually, I want you to be able

[2333.8s - 2339.6s] to do both. So close this. Okay. So now we're like, this is equivalent size. If you just opened up

[2339.7s - 2344.5s] Visual Studio, you clicked on open a folder. You're in the test project, right? Now,

[2345.1s - 2350.5s] how do you get started? You can go there. You can go there and you could go right. But there's

[2350.5s - 2359.0s] a faster way. So you can exit those. Normally, what I do is I just click here and then you click

[2359.0s - 2364.1s] like on any file. And you'll notice that thing pops. So there's always this thing, that cloud

[2364.1s - 2370.2s] code thing is always going to pop up when you're on a file. Sometimes you got to click these three

[2370.3s - 2374.1s] dots. Like on my version, I guess maybe you have an older version. I have to click the three dots. So

[2374.1s - 2379.6s] just click those three dots real quick. And then you normally had to see open cloud code there.

[2380.3s - 2385.6s] But it looks like you have them here. Anyways, I think it's fine. You get how to open them.

[2386.8s - 2398.1s] Exit this first again. Okay. So yeah, let's see. Looks like you had it here. Okay, click this.

[2399.0s - 2402.2s] I just want you to be able to open up multiple because sometimes it's useful as well.

[2402.2s - 2405.3s] So let's say we wanted another cloud code. How would you do it? Look it again.

[2406.5s - 2410.0s] Yeah, there you go. Now you have to now drag this one here.

[2412.4s - 2419.7s] There you go. Now you have to side by side. Now click it again and drag it here, like underneath

[2419.7s - 2429.8s] like halfway. And you should go to drag it like to the bottom section. So yeah, there you go.

[2429.8s - 2435.4s] Cool. Now you have three, right? Just eventually you'll want to paralyze. But for now, we don't need

[2435.4s - 2443.0s] just so you can exit those. Okay. And cool. So you're like officially ready.

[2443.9s - 2461.5s] So let's let's try something simple. Let's say make a Python script that adds two numbers together.

[2461.5s - 2472.7s] Okay. Okay. Cool. So this is like showing you what's being edited. You'll notice you can click

[2472.8s - 2478.2s] this check mark up here, which don't do it yet. And then you can go back to here to the original.

[2479.9s - 2488.3s] You can also just click yes here. And then so that would be, you know, so you can either click

[2488.3s - 2494.5s] that check mark or you I normally just click it right in here. Now let's click here for some.

[2496.6s - 2500.8s] So you see how it says edit automatically. If you do that, then you won't have to click yes

[2500.9s - 2504.9s] every time it wants to do things. So just useful. Now we can keep it on that.

[2507.3s - 2511.3s] Yeah, up to you. Let's keep it manual and then we'll switch it. Just I want you to see how annoying

[2511.3s - 2516.5s] it gets basically. And when you would want to know like when to switch things. Okay, click on add

[2516.5s - 2526.5s] numbers. Let's take a look at that here. Yeah. Cool. So this is the script. You can let's run it.

[2526.5s - 2534.1s] So you can ask Claude to. To run it. Okay, so that would be. Oh, this is this.

[2537.1s - 2545.7s] Okay. Yeah, this is a good question. So I want you to try to figure that out. So where are you

[2545.7s - 2557.5s] right now? Okay, so there you go. Yeah. Now it should fail because I don't think you have Python yet.

[2557.5s - 2569.1s] Let's try it. Okay, I guess you do have it. Do you want to install a recommended Python?

[2569.1s - 2575.7s] I would say yeah, let's install this. So it's to be. Now what's going to happen? It looks like

[2575.7s - 2579.6s] you already had Python on your computer globally. So you don't live. So you don't do that. But now

[2579.6s - 2586.1s] it's also inside of your ID. So I'll show you what that means. Go to here again. Now you see this

[2586.1s - 2589.9s] appeared after you installed this wasn't here a second ago. Now it's here. Now you can just click it.

[2590.8s - 2595.8s] You know, it will run. Does it enter the first number? 10, whatever. Sure. Enter.

[2598.0s - 2602.3s] Yeah, there you go. So that's what's happening. This is a Python script. The first thing it does

[2602.3s - 2608.8s] is ask the user input number, input second number, which would happen and then it adds the result.

[2608.8s - 2612.7s] Right. So that's the script outside of what you didn't use. You didn't use Claude at all

[2612.7s - 2618.8s] to run this. Is that clear? Yeah. Okay. So we can run scripts. Once Claude makes the script,

[2618.9s - 2625.6s] we can run it 100 times and it's not going to use any tokens. Right. So our resource that

[2626.2s - 2631.1s] that we're doing when we're working with thought is we have a token limit. So in order for Claude

[2631.1s - 2636.9s] to make things, it kind of taps into that resource. But once it makes the thing, we can then use that

[2636.9s - 2644.6s] thing as much as we want. Right. So let's go back here and to Claude and then go forward slash usage.

[2644.7s - 2652.6s] Yeah. Click enter. Now scroll down. We can see here your limit. You have a five hour limit and

[2652.6s - 2656.9s] you have a seven day limit right now you're at zero percent. It's great. You have plenty to use.

[2656.9s - 2663.1s] Right. This resets every five hour. You get the idea. So if you ever need to see where you're at,

[2663.1s - 2671.2s] that's how you do that. Okay. So you are in a pretty good spot. Now I kind of want you to just

[2671.2s - 2675.6s] play with this for a little bit until you get comfortable and then we'll like maybe work on

[2675.6s - 2691.7s] the next steps. But maybe you can think of something like, okay, that's next level. Okay. So you just

[2691.7s - 2710.2s] jumped a little bit. I don't know what it's going to do here. Okay. So, okay, it's working.

[2711.1s - 2715.7s] Um, now we don't actually have to tell it to create a script. We can just say,

[2716.3s - 2722.6s] make the, make the cat or whatever. And it will know to do that. Okay. So you can go back here.

[2724.6s - 2730.2s] And then you can put guess. Okay. Cool. We can also this extension. We don't really need this,

[2730.2s - 2741.0s] like tab anymore. So you can close that. Okay. Also, there's, there's a, if you want to just,

[2741.1s - 2744.0s] I just want to show you how to organize the screen a little bit if you want to.

[2744.0s - 2749.9s] So you can click this guy to get rid of this. If you want to see the file explorer,

[2749.9s - 2757.0s] you can bring it up here. You could also, you know, move this side side by side, you know,

[2757.0s - 2761.2s] like things like that. So create a script. Okay. You can ask it to run the script.

[2761.9s - 2773.4s] Okay. Ran it. Oh, it did work. Okay. Okay. And now if you want, you can change it to automatic.

[2780.0s - 2785.6s] Yeah. Good question. You should ask it. It's probably, if you click here, you'll see it, but it's good. So,

[2786.9s - 2789.6s] I want you to get into the habit of just like, when you don't know something,

[2789.6s - 2807.4s] ask Claude. That's great. Okay. Now tell it, say, okay, but I want to know where is it on my computer?

[2811.9s - 2815.3s] Another way asking that question is, what's the file path? But you can just ask it like that.

[2822.2s - 2826.6s] Okay. And yeah, there's a file path. Okay. Now click here on the file explorer,

[2827.2s - 2831.3s] and you'll, you'll see it. There it is. Okay. Now right click it.

[2834.1s - 2836.5s] Right click it and go to reveal and finder.

[2838.4s - 2842.3s] And yeah, here's your folder and your files, right? So like, I'm just trying to connect the dots

[2842.3s - 2845.7s] over and over again. Like, there's nothing fancy about like, this is just a fault.

[2845.7s - 2851.1s] This is just containing your files, right? Now, there's this white dot here and my OCD is killing me.

[2852.6s - 2864.1s] You can just say that. Okay, cool. To go back here and then say, I don't like the,

[2865.0s - 2874.0s] the directory is a mess. Clean up these files. Now we want to say that, but sometimes I talk to

[2874.0s - 2886.0s] a lot like that. Okay. So let's, let's watch the directory and see what it does.

[2887.6s - 2889.5s] Sure. This is a cool one. Ask me questions.

[2892.2s - 2902.9s] Okay. You can allow. Cool. So now check it out. We have like a nice, cleaner directory.

[2904.9s - 2910.1s] Now it's got to fix some paths here. Yeah. So you can, it's just taking you here,

[2910.1s - 2922.1s] you could go back to this one and then, like, yes. Okay. And you're pretty much,

[2922.1s - 2925.9s] you know, you actually can delete this term. They're trash can is terminal. We don't need it.

[2927.9s - 2937.3s] Okay. Sometimes what I like to do is like, bring this to the right. Yeah. See who, yeah,

[2937.3s - 2943.8s] because now it won't be as annoying. Make this edit to generate cat. Yeah. Are we still in manual

[2944.4s - 2951.8s] or? Yeah. Okay. Yeah. Cool. Okay.

[2959.6s - 2962.7s] Oh, and you can, you can delete this actually now. Yeah. And you can, uh,

[2963.4s - 2967.3s] so this is crossed off because this file path no longer exists because it's in a new folder.

[2967.9s - 2973.7s] So that's why it's like freaking out. And you, okay. What was that? Yeah. Cool. Okay. So like,

[2973.7s - 2976.6s] you're doing it, man. You're like using log code and making stuff, made a cat already.

[2977.4s - 2982.4s] Now let's say you're like, this is nice cat, but I want like a real, real cat, you know, um,

[2983.5s - 2991.4s] hold on. Wait, wait, wait, wait, wait. Okay. Um, what I want to do now is show you

[2993.6s - 3000.6s] the next level. This is us interacting with your computer. We want to go to the next step

[3000.6s - 3005.4s] where it's like, I can interact with the internet. Okay. Basically what that means is we want to be

[3005.4s - 3012.2s] able to use services that have APIs. Let's say I want to connect to my Gmail account.

[3013.1s - 3018.3s] And then I want to be able to, uh, you know, have it read my emails really in order to do that. I have

[3018.3s - 3026.1s] to get access to like that API. Right. So let's make a cat. Um, let me just get you an API key real

[3026.1s - 3042.4s] quick. What we're going to do is we'll make a nice cat. So an API key is basically, um, a password

[3042.4s - 3050.5s] to a website. So right now I'm using this website. It has access to, um, like these different models.

[3050.7s - 3077.4s] So for example, we have a banana here. Okay. So I'm going to go to this website real quick. Okay.

[3077.4s - 3083.7s] Now you'll notice, uh, in there it, yeah, open up that page. Okay. You see how it says copy page

[3083.7s - 3095.8s] or you can right click that. Yeah. Um, you can say, you can say, um, copy page as markdown for LLM.

[3096.5s - 3102.8s] Um, yeah. Now just go to cloud and paste that. So, uh, then just open it. Oh, it worked. Okay.

[3102.8s - 3120.1s] Now just and paste it. Okay. Cool. So now cloud just like knows everything about this now. You just

[3120.1s - 3133.9s] gave it a Python script to generate image. Okay. At one second, let me just give you, all right. I'm

[3134.0s - 3139.9s] going to give you an API key. Okay. So you're going to take that. That's basically like my

[3139.9s - 3145.3s] password to the account. Okay. Now, uh, I'm going to delete that after this so that if anybody

[3145.3s - 3150.1s] watches this later and tries to steal my password, you know, it won't work. Okay. But the point is

[3150.1s - 3156.2s] that, um, API keys are sensitive. It's not something that you, so you can just, uh, exit out of this

[3156.2s - 3160.0s] for now. We don't, we don't need it just yet. Okay. So what you're going to do here, and this is going

[3160.0s - 3165.4s] to get kind of like this, a new concept. Okay. There's a memory I told you about the files that we

[3165.4s - 3172.0s] have.env. There's a new file I want you to do, and you're going to type dot, sorry, I said dot,

[3172.0s - 3181.5s] dot, dot, E and V. So make a new file. Put dot, E and V. Okay. Yeah. Enter. Okay. Now in here,

[3182.2s - 3199.9s] type, um, API key. Okay. Um, and now paste API key. Okay. Um, now save that.

[3204.2s - 3208.3s] And this isn't actually how we put the API key. That's totally okay. We're going to go here to

[3208.3s - 3215.1s] Claude and say, Hey, I've pasted my chi, uh, K I E API key. Clean up the E and V.

[3216.7s - 3234.0s] K I E. Yeah. Uh, API key in the dot, E and V, clean it up. Now let me explain what a

[3234.0s - 3239.3s] document is. A dot E and V is a file where we store all of our passwords.

[3239.6s - 3245.4s] Mm hmm. We only want to put them there. Okay. It's best practice. You could make a script

[3246.7s - 3252.2s] with that keeps your, that puts the API key directly in the script. But imagine you do that

[3252.2s - 3256.8s] for 10 different services. Now you have your eight, your passwords all over your repository and

[3256.8s - 3261.1s] different files, like you don't even know where they are. So we do, as we put them all in one spot,

[3261.1s - 3266.6s] the dot environment variables are called environment variables dot, E and V. And now all your passwords

[3266.7s - 3274.3s] are in one location. And the reason why we do this is because later on, if you learn how to use

[3274.3s - 3279.1s] GitHub, which is basically like where we store code, it's, it's kind of like Google Drive, but for

[3279.1s - 3285.6s] code, or it's just like a cloud, cloud to go. What happens is it will, it will copy over all the

[3285.6s - 3290.7s] files into Google Drive, except the dot E and V. So you'll notice here, there's a git ignore

[3291.2s - 3297.4s] to click on that real quick. So the dot E and V is already in the git ignore. That's because

[3297.4s - 3302.2s] that's the standard. It will, it'll ignore that file. It will just put all the other ones. So this

[3302.2s - 3308.2s] way we can put things onto a cloud without ever exposing our passwords. Okay. So our password

[3308.2s - 3312.7s] always going to dot E and V, the git ignore. Claude already knows to do this because it's like the

[3312.7s - 3317.8s] best practice has been around for decades. You put your dot E and get nor always has got dot E and V.

[3317.8s - 3321.7s] So if you ever do learn to put to GitHub, how to push to GitHub, which I can show you another time,

[3322.2s - 3328.0s] it's not report right now, your E and V will stay locally on your computer and won't go to the cloud.

[3328.0s - 3332.3s] Oh, okay. So this way, when you share, let's say you want to share your code with me or with

[3332.3s - 3336.2s] anybody, but you can give them access to your GitHub repository, but they don't get your

[3336.2s - 3344.8s] password. So you got to put their own passwords, right? Okay. So let's go back here. Okay. So now

[3344.8s - 3349.4s] you see how it cleaned up the file. If you want to click on the dot E and V, you'll see,

[3349.5s - 3355.3s] this is how you properly do it dot E and V. So you see like the name of the, of the, you know, service

[3355.3s - 3361.4s] and then API key. It doesn't matter. But the point is, as long as Claude knows in the code,

[3361.4s - 3366.6s] like what's a reference. But now it's going to pull the API key in the code. It's not going to pull the

[3366.6s - 3371.9s] password. It's just going to pull the variable, right? So that this can get swapped out. All right.

[3371.9s - 3376.1s] So now go here, and you're going to say, now make an image of a cat using nano banana.

[3385.8s - 3401.4s] Yeah, yeah, nano banana. Yeah. Cool. Now while we're, yeah, allow, okay, while we're waiting for that.

[3406.4s - 3410.2s] Just a couple of other things that I need to teach you about, but some more like patterns

[3410.2s - 3416.6s] that are useful, but we can, we can skip that for now. So say I want to like do something

[3416.7s - 3421.7s] kind of like useful, the organized files in my computer.

[3426.2s - 3430.9s] What, is that something that I'm able to build right now? Or is that something that kind of like,

[3430.9s - 3437.4s] yeah, I mean, you could, yeah, you could do that. Yeah, I'm just not trying to take too

[3437.4s - 3444.9s] time. You got some stuff. Okay, we got another 15 minutes. We got church at one, but okay. So while

[3444.9s - 3454.3s] we're waiting for this, let's go back to CHI. Yeah, the website, and then go into video.

[3458.7s - 3468.9s] Let's do, let's do, let's do, let's do cling three. I don't actually use that one very else in

[3468.9s - 3476.4s] village three games. Okay, now you're going to do the same thing. Copy the page. Copy that. Okay.

[3478.4s - 3482.8s] Okay, now I want to do something different this time. You're going to make a markdown file

[3486.9s - 3496.1s] and call it cling doc documents or whatever, cling underscore. Yeah, docs, that's fine.md. Okay,

[3496.1s - 3511.6s] equal or enter now paste here. Okay, cool. Save this. Okay, cool. Let's go back and see if I made the

[3511.6s - 3522.2s] image. Okay, just image regenerated is an output. Okay, so it's here. Yeah, I think if you click it,

[3522.2s - 3528.3s] it would probably open. Okay. All right, you've upgraded row. Nice. The first one was up. That's

[3528.3s - 3538.7s] great. Okay, so now what I want you to do is right click this document and go to copy path.

[3539.5s - 3543.3s] You don't have to do this, but it's a good part. I'd like to do this. I'm teaching go here now

[3543.4s - 3551.6s] and back to clock and paste. Now has a path that this document just made. So now say this. Now just

[3553.1s - 3556.0s] yeah, now it's going to read that, right? And then you're going to say, okay, now make a video

[3556.0s - 3566.2s] of a cat. But actually, the one other thing, before you do that, click this here, you can you can

[3566.2s - 3576.7s] exit is just asking you what you want, but click this right here. And I'll talk to it. Okay, now make

[3576.7s - 3600.5s] a video of a cat. Let me crunch. It's great. Okay, so hopefully it's like, you're starting to see

[3600.5s - 3607.5s] how it can stack, right? Yeah. And it's just like piecing together, like how it all connects and

[3607.5s - 3613.5s] what I need to go to first in order to do another thing is yeah. But dude, I mean, you went from like

[3614.7s - 3620.7s] not knowing anything about code or anything to like now making cats, you know, like in an hour, you

[3620.7s - 3629.9s] know. So you can imagine how quickly like you can. Now it's like figuring out how to

[3631.2s - 3639.3s] create things that, you know, are useful, you know, not just making. Yeah, yeah, exactly. So

[3639.3s - 3642.8s] there are like kind of building blocks. So now it's trying to read, I guess some of the blocks.

[3646.7s - 3650.4s] So the reason why it's asking you this is a difference between edit automatically,

[3650.4s - 3655.8s] which is editing files automatically and doing things like reading like running this tool automatically,

[3655.8s - 3659.1s] which is fetching from the internet. There's something called permissions where you can set

[3659.1s - 3665.2s] this so it doesn't ask you over time. It's like another minor lesson. Other things I'd want to teach

[3665.2s - 3671.9s] you. Okay, yeah, run it. Or like right now, if you let's look at the actual code it made,

[3671.9s - 3680.7s] just go into scripts and just go to the generate now, but yeah. So in here, if you scroll down,

[3680.8s - 3685.4s] let's try to find the prompt. Actually, I think I see it. Scroll down a little bit more.

[3686.6s - 3694.8s] Here prompt equals a cute flow realistic cat. This is what we call hard coding. This file is

[3694.8s - 3701.6s] pretty much useless because all it does is it can just make cats. Okay, what we want to do is we

[3701.6s - 3707.8s] want to overlay what we call like best practice patterns or patterns in which your code becomes a

[3707.8s - 3713.1s] lot more useful. If you want to make a picture of a dog, it would probably make generate dog

[3713.1s - 3718.4s] nano banana and then generate XYZ nano, which is really inefficient. What we want to avoid is

[3718.4s - 3724.8s] having it rewrite code. We want to have not duplicate code. So what you tell it is you can

[3724.8s - 3729.4s] say, Hey, and we'll get into this later, but it's like, make this a variable, essentially, so that

[3729.4s - 3734.7s] you can just change the variable and then it will use the same code, but just the prompt changes.

[3734.7s - 3736.9s] Okay, so it's gonna be more useful. Okay, go here.

[3742.3s - 3746.5s] Let's see if that video is done. Let's just check real quick. Go here,

[3748.5s - 3759.8s] or go to go to cloud, see what it says. It'll take like 60 seconds maybe to make, but it'd be great if

[3759.8s - 3763.1s] we could get this before.


---

## Clean Transcript

cool. Okay, so I guess we'll get started with the basics. First off, we just need to like download the pieces. But let me explain like what the what you're actually downloading and like what you need and go through that real quick. Okay, so we talked about how the first step to using any kind of agent system is or using an alum is just like chat, right? So like chat GBT or Claude, things like that. And what we're about to do is go into the next level where we take an LOM and we put it inside of like a program like on our computer where it can actually access files on our computer. So chat GBT, you know, it's just remotely, it doesn't access any files on your computer. Now we're going to bring it so that it can modify files, edit files, make new files on our computer. And that's going to kind of change structurally the utility and like how useful it can be. So what we're going to is we're going to use a cloud code specifically. But there's these is like the category here is like an agentic coding tool, I guess you can call up that. But there's other agent in coding tools like codex, codex is chat GBT's version of code. So chat GBT is to codex as Claude is to Claude code. There's like Gemini, I don't know, I don't know the other ones like CLI and stuff. But anyways, point is a lot of these companies are building their own agentic coding tools. But the one that so far is really like the best is called code search. And now what I want to try to explain here is what tools are we using and how this all works together. So Claude code is is something that runs in a terminal. Okay, and I'll explain what that means in a second runs in a terminal. Okay, and then we're going to be doing this inside of what's called an IDE. We're going to be using Visual Studio. Visual Studio is ID that we're going to be using. Okay. And then the other thing that we're going to be using is a terminal. Okay, so there's really three pieces that you need to kind of wrap your head around. One is the IDE. Another one is the terminal. And then another one is Claude code. Okay. And what's going to happen is inside of the IDE, and I'll explain this in a lot more detail, we're going to run the terminal. Okay, so an IDE is really, it's really just a way of editing files and seeing files. So to open up an IDE, you'll see a bunch of files and you can make files. So there's like the file explorer. And then there's like the, we'll call it like the file maker section. Okay, that's really what the ID is. Okay, but the way it's set up is going to look like this, file explores on the left like this. And then like the file maker is going to be like this. Okay. Now, we can then make a file and then we can run, we want to run the files that we're making are Python files. Okay, so let me explain what the file types are going to be using. This will like all make sense of it. It'll look like, okay, so like, okay, so we're going to talk about file types. Okay, so one file type is like dot txt, a text file, right? What is a text file? Well, literally, like, you can just put text in it and save it. That's pretty much all I can do, right? Maybe what's another file type that you know, like back in the day, people usually like Doc X, right? Excel or PNG yet. Exactly. PNGs got JPEGs, right? Then you got like movie files. We're going to be mostly focusing on on text based files. Okay, so there's dot txt, which we're not really going to use. There's not MD, which we're going to use a lot. And then there's dot pi. There's a lot of other file types. But this is mostly all it does is store text. Okay, a markdown file. It also stores text. Python file, it's stores text, but it's actually code file. It's used to run code dot pi is Python file. There are other file types, like, and on dot JS, like different types of code. This is a code file. There's a bunch of different languages. The same way, like you can speak English or Spanish. And all of those are languages. These are different languages of code. But there's one that's most useful. Like you can kind of say, like English is the most language that most people use. Python is the language that most people use for what we're going to be doing. So you don't really need to worry about the other types of file or other types of languages. Some languages are better at other things like Python is really good at running scripts for like back end and then there's other languages that are better for like the front end, which means if I'm designing a website, design it with a different type of language. So I don't know the best analogy for that. But maybe you could say in some, the romantic language, languages have their own purposes and then like other language type. Anyways, good idea. The different languages, all you need to know is like the category and like dot txt, store a text file dot MD is a text file. This is a code file is a profile. Okay, we don't need, we don't care about any of the others. We don't care about JS or anything. We just care about Python and we don't care about this one either. And MD, why Python, again, it's like the most useless, like English, or it's the most used, there's the most libraries that we can take off the shelf. But if I want to do something, I can just like find something that's already been built. And most of the work's done already. So that's why we just take default to that. Right. And then Markdown, this is essentially exactly the same as a text file, plus formatting. Okay. So it's just a text file doesn't have any form you can't like when you look at it, like you don't see like a headline. And then you can't see bullet points. It's just all it's just that. Yeah. But Markdown, it's designed to be a text file with formatting automatically. So when you look at it, you can actually read easier. That's that's the only difference. Okay. So these are two, these are the file types that we're going to be working with. Okay. So in the file explorer, you'll see folders, and then a bunch of markdown files and Python files. That's, that's what's happening. In the file maker, you'll see we're either making, we're looking at a Python file or a markdown file. Okay. Okay. So that's what it's going to look like. Now, inside the ID, you'll be able to like, if there'll be a little button that says like, Hey, do you want to run this file? Is a green button, whatever. And if I click that, it's going to pull up a terminal and it's going to run the file, what I mean by run the file. That's when we have a code like a Python script. Let's say this file is like, uh, two plus two, print, print the answer, right? So when I click go, I want to see it print for, right? So that's going to run in the terminal. And the terminal can run on your computer, like terminal. This is a terminal, all right. But, and then I can also have a file, uh, you know, explore here. But this is a kind of like, not very convenient. And if I want to make new file, I got to like right click, make it up. But what's all that's happening is we're just putting that in one place. So like the terminal is here and the file explores here. And it's really so just, it's what you just saw, like, but it's just easier to use. Okay. That's all it is. Okay. So the terminal is like living here, we can make files, we can explore files here. Okay. So that's, that's it. This is what, this is how you code. This is how you make what developers have done for decades. Okay. So it's making a bunch of processes that are separated into one single process. What is kind of, yeah, we're just like organizing documents. I'll show you literally inside here in a second. We're just organizing documents, we're making documents and then we're running in, right? Someone up. But what, how does cloud code come into play? Well, cloud code is this magical thing that was made recently, where you can like put the cloud code in the terminal. Okay, anyways, cloud code is like in the terminal. And now, cloud code can run files. Okay. So instead of you having to click the button, like run this, cloud code can, can run this and cloud code, basically imagine like this, I'm a human, I can go and I can make files here, I can edit files here, and I can, and I can run them. I put cloud code in here, and now cloud code is like the human. Okay, so cloud code can access can make files, it can organize files, it can run them. That's where the agency comes in. That's where the agency comes in. It's like, replace human and now cloud code has X, right? So that's, that's pretty much how this all works. Okay. So let me show you an example. So this is, this is what visual studio looks like. I use one, a slightly different version. It's called cursor, just doesn't matter. But the point is, this is the ID. Okay. So I'm gonna, let me just make a new project. So here's a, this is ID. Okay, what we're looking at right now is, this isn't here, this isn't here yet. We're just looking at, looking at this. Okay. And I'm gonna make a, I'm gonna make a folder now, or actually, no, I'm gonna make a file. I'm gonna call it test.md. Okay. Now we have a test. Okay. So we have a file now. Okay. All we're looking at, this is the file explorer. That's this right here. This is the file maker. That's, now I can, I can make this file and I'm typing and I'm saving the file. Okay. All right. Yeah. Okay. So now what we're gonna do is, I just wanna show you where this file actually lives, my computer's like freezing in a second. Okay. So this is the file. Now what I wanna show you, just so it like really clicks open. Okay. Like there it is. You know, this is a folder and here's the file. There's nothing, there's like, I could, I could do this entire thing without this ID technically, but just be really inconvenient. I'd have to like, how am I gonna make the file? I got what? I don't even know how we do, like make new file or something. I don't know, it'd be really annoying. And then, yeah, and then obviously when you have like a bunch of folders and stuff, it's really nice to be able to just move quickly, right? Um, anyway, so that's all it is. Okay. So now I'm gonna make a new file, test2.md and, uh, you know, the file will pop up here. Give it a second refresh. There it is. Yeah. Okay. Easy enough, right? Um, now if I wanna do like, um, yeah. So, so that's, that's what we're doing. Okay. Now markdown files are not code. You can't run, uh, uh, yeah. But what we're gonna do now is we're gonna make a Python script that will just run a code so that ideally that will make more motions. Before I do that, I'm gonna show you, I'm gonna make it open a terminal and this is the terminal. Okay. There's the same exact thing that's, that's this. It just happens to be here. Then you see how it says documents, Python code? Yeah. If I, so basically it's all it's saying is this terminal is located in this, in this file. This terminal right now is not located anywhere. So I gotta go to cd, um, cd documents. Okay. So you can have to break down Python. Exactly. Yeah. Demo project. Now they're exactly the same. If I run something here, it's as if I was running here. Okay. That's the only difference. The difference is that when I click terminal here, it will automatically start in this folder because it knows, hey, this is the word project is. If I do it outside, I gotta like tell it where to go. That's it. Okay. So like nothing, calculate, right? So now here's starting, hopefully to like kind of look the same. We have, we have a file explorer, right? Then we have the file maker, which is this area. And you can see, I can like do, um, I can open like multiple. See, now I have like, this one's open. This one's open. I can kind of like share them on side by side. So you can see how this can get really convenient when I have like lots of different files I want to look at. Okay. You see now I like this file here and I got this file over here, you know, um, okay. So that's all it is. Now what I'm going to do is I'm going to inject cloud code into this now. Okay. So I'm going to say, what is the bigger? Yes, I trust this folder. I'm already signed into the cloud's in here. Okay. Now I'm going to say, make a new file called test three.md and write a I could in it. So you can see I made a mistake here. I didn't, but it will learn like I could pretty much not like I could misspell every single word and it will, it will figure it out. So you could consider it's like a very intelligent human. So even if I just wrote test three to MD, it will probably figure out like, okay, I'll probably make you know, it will try to work with you. Okay. So now here's what it wrote. So let's check test three, pull it up, haiku cursor blinks in wait lines of logic shortly blooms the bill passes green. Okay. Now make a Python file that writes I could actually know it. Let's just start simpler. That right. That does two plus two. Okay. So now I'm jumping from markdown to Python. Okay. So here's the Python file. Python is different than a markdown file as we talked about. You can see it's going to look different. You see how in this text file, like it's just text. Let me just tell it this. Let me go here. I just want to show you one more thing. Okay. Remember how I told you markdown file is useful for this reason? Like you can actually see the formatting. So you can see here it did a pound sign. That's what's making this headline. Oh, how do you view that the markdown formatting? Yeah, I'll show you. Okay. So you can see it's like nicely formatted. So I'll just show and example, very nicely formatted markdown file. Okay. Yeah, I'll show you how to do that. But basically I just add an extension and then I do command shift V and it will show me the preview. There's like a little, there's probably a way to open preview. But anyway, there's a little easy way to do it. Okay. Here's an example of a nicely formatted markdown. So I'm like, man, shift V and you can see we have like, you know, this is just way nicer than a regular text file. Like if I was going to read this, well, actually, even this looks better than a regular text file, you get the idea. That's why we use markdown. That's literally the reason. Same as the text file, but it just makes it easier. Yeah, correct it. There's, there's one other file format that we use. I guess I'll, I guess I'll do it. Now, make it nice, you know. And one other file format that we use, I'm kind of jumping ahead here, is called, is called HTML. Okay, it's like a website page, right? You can use HTML to make a file that's really like easy to read. So again, kind of jumping ahead, but normally best practice is becoming, if the human is going to read the document, it's actually an extra to make an HTML. If a agent is going to read the document, then you use markdown. So if I'm just having the, the file, like I want Claude to be able to reference this later, it can be all be marked down. But if I personally want to be able to go and read it, then it's sometimes nice to use HTML. So here's like an example. It's a little bit nicer. And there's like, you can get these things to be super nice. I'll maybe do an example. Okay. I'll show you an example in a second, but these can get really nicely formatted and even show like graphs and like you can get way more detailed. Yeah. So whenever you're like, Hey, I want to show this to a human. Or even you yourself read through, it's kind of nice to use HTML. So it's not necessary for our lesson, but I'll put it here as like the HTML. It's kind of like, you know, it's, it's kind of like text and code combined. But anyways, the point is you can use it to read through the documents. So I'll say those are the three that we're going to be working on. Now let's go back to the Python, because this is the main. This is like the really important thing to understand. This Python script, if I want to run this script, I got to go to terminal. Okay. So what just happened is I'm going to have two terminals running now. It's equivalent, and but again, if I just had to literally pull the terminal twice, right? So two terminals. Now, I want to say, um, Python, and I, okay, and you see how it says four, this is very tiny four here. That's, that's what's happening here. It's the answer. Literally, that's it. You can say, print the answer is, and I'll, I'll do it again. Yeah, the answer is, all right. That's it. Um, okay. So now I can also click this button, and it'll open up a new terminal and then run it. So it's just more convenient. Okay. So hopefully that's like clicking, making a really nice, making a really nice HTML right now. So that right now it's just working, and it's taking it's time to do that. So, um, any questions before I keep going? Um, all right. So, uh, in order to run that Python code, do you necessarily, sorry, no, you're good. In order to run that Python code, do you necessarily need the two terminals, or are you just using that to show an example? You don't need the two terminals. Um, it's just that this one is occupied. Okay. Yeah. So, um, I could run another script in here. All right, so we're going to have, well, let's say I make one called, um, let's do this, and this one does three. Right. I can now say this file is called, um, hopefully this is making sense. I'm just going to, I'm just doing another, uh, V two, right. So now I'm just going to run, two in the same terminal, and, you know, so I can run any file. It's just a command, right? So I can say Python, whatever file name and run it here. So this terminal is not doing anything right now. It ran for like a millisecond and it's done. And now it's just sitting, and I can just call another one. Now, sometimes the script might take a minute to run because there's doing a lot of computation, and then it's going to be busy until it's done. Okay. Yeah. All right. So, you start with creating the file, and then it's going to create this, the terminal. Oh, here we go, as a channel. Oh, correct. Yes, this. If you want to make it look cool, you know what I'm saying? Sick. Like this just happened in four seconds, you know. Okay. So you're like, hey, uh, document this thing and make it look awesome, you know, get why, uh, it's, you know, a lot of work. That's, that's insane. Yeah. Okay. It's making sense. Yeah. Yeah. Yeah. Look through this thing is awesome, okay. So, let's, uh, what we're about to do now is combine, I showed you how Cloud Code could make a Python script, right? Well, sorry. I showed you how Cloud Code can make a Markdown file. Now I'm going to say, okay, make a new Python script that multiplies. Three new numbers. Okay. So it's going to make a Python script real quick. But what I want to show you now is that Cloud Code can not just make files, it can run them. Okay. So there's get, it's going to have access to a terminal. The same way I just made a terminal and ran it, it will have its own terminal and run things. So that like structurally changes how the utility, that one thing, the ability to use a terminal is basically what makes it like it's its own human basically at that point, because imagine I didn't have access to a terminal. All I could do is write files. Yeah. I can do anything. I can't interact with anything. The second I have a terminal, now I can make code. And once I have code, I mean, I can go and interact with the internet, right? I can interact with the database. I can pull data, I can push data, I can make a website, I can do anything that happens on the internet at that point, I can do with a terminal. But before that, I'm like just playing with files on my computer. So that's why this one thing structurally changes like the efficacy of what's able to do. So let's do this now. Okay, okay, run the file. So I'm telling it now to actually, it made this code, multiply, and now I'm going to allow it to run the actual script. Okay. And here it ran it here. And just so you saw that we were running this, and we saw the product is, or, you know, 24. So I can run it here. I'm going to click this button, run it. And we'll see the product is 24. It did the same exact thing. Okay, output product is 24. Now, this part right here is, it's telling us it's reading this, and then telling us. So again, I, I clicked on this, and then we can see the output, but imagine you didn't click on this, you wouldn't know the answer. So it's telling you, so it's like, it's acting as a human. So it's running the script, seeing the output saying, okay, I see the product 24. And so, hey, Brendan, the product is 24. That's what this part is right here. Got it. So this is a different, this isn't output from the agent, not not the original output. Does it make sense? It's important to understand because this could be a super long, you know, list of numbers. And it kind of shows like how we got to that. No, and then it will just say, Hey, the, like maybe, maybe I'm like, Hey, I want to book a flight for six p.m. tomorrow, whatever. And then it runs this script, and it pulls 100 different flights. And then it sees there's one at six 30. And then the answer is, Hey, there's one at six 30. It didn't show you all 100 flights. It knew what you wanted, and it will just tell you it's like a human that looked through the internet and they can't use as an assistant said, Hey, there's one at six 30. You know what I mean? So this output is going to be different from this one. It's going to be like the useful output, because it's using intelligence going to be everything that it ran through. Exactly. Exactly. So yeah, that's pretty much it. I think you're ready here. You can now control the internet, you know. So, okay, so what we're going to do first is install, like the IDE, and then we'll install, there's a couple things we got to install Python, because that's what he goes running on. And then you got to install cloud code. And then pretty much you can do anything at that point. Okay, so, let's start off with Visual Studio. So go to Visual Studio Code. Yeah, Visual Studio Code. Yeah, yeah, just go ahead and demo it. Okay, so now we're going to keep. Okay, cool. I can actually draw on your screen. So that's really helpful. Yeah, if you want to just like double click this thing to make it full screen for a second. Okay, cool. So where you're at right now is you're basically just in Visual Studio, but there's no, you know, there's no folder anything. You're like a welcome screen, you can actually just exit that. And then, okay, so all you see right now is kind of like the files for so click here. Let's see, there should be nothing in there, but open folder. Okay, yeah, let's do open folder. If you want to just make a new folder, just like a test folder, you know, as long as you remember where this would be, you could even just put up like anywhere, just test project or something in this open. So one other thing I want to teach you about is the way that we name files, sometimes minor useful thing with files, we never use spaces, we try not to use a space. So we would say like, oh, test underscore project. Yeah, usually, or, or you could just do test project with no space degree. The reason why is because like when we're trying to enter into a file path, the space is kind of messed it up. It's not a big deal, just something that you were okay. Okay, so cool. So what what you're seeing right now is just the folder. There's nothing in it. So this button will make new files and this one will make you folders. So you want to make a file, call it test or something, MD. So this is basically like, it doesn't know what file type. So it's just kind of defaulting to this probably a text or something. But so if you right click it, and then do rename, yeah, here, and then put dot MD. Yeah. And now I'll just type in here, just type, yeah, just type right in there. Okay, cool. Now you'll notice there's this white dot up here. That means that you didn't save the file yet. So it's useful to know. So just, you can just type hello and then save it. Command S, I think it is, or like control. Command S, I think, on Mac. Yeah, there you go. See how it's it turned into an X now. It's not white dot. That's how you know it's saved. Okay. Okay. And you can X out of this welcome one again. I don't know why that pops up there. Okay. So there you have it. So you have the file explorer and you have the file maker on calling it. This thing on the right side is like, about building with agents. We don't really need that because we're going to be using cloud code, which is essentially the same thing. It's an agent. This is just kind of like it's built in version of it. Okay. So now what we need to do is we need to get cloud code. We'll actually we need to pipe on first. Actually, let's get cloud code first and then cloud code will help us install Python. Okay. So what we're going to do to get cloud code. Let's see this way to do this. Well, we'll just use my account so you have to sign up for cloud right now, you know, so the be easier. So but you know, if you were just starting from scratch, you sign into cloud.ai and just make an account, you know, just log in or whatever. So we're going to skip that step. And then normally, to install cloud code, I would go into cloud and ask it, how do I install cloud? So let's just use, I mean, you can Google it, I guess. This is the one thing you'll ever have to Google. Once you have cloud code, you'll never have to Google anything ever yet. But let's just see how it keeps changing. That's why you could probably just go, how do I install cloud code? And it will tell you most recently, it will probably take you to cloud and then we'll just go see. Okay, cool. So let's copy that. Okay, now let's go back to the visual studio. Now we're going to go to terminal, new terminal. Okay, trust the folder and you made it. Okay, then pace. Can you pace it? Okay, well, okay, then let's go back and just copy it the normal way, I guess, try highlight, yeah, highlight and just copy it. Try right click and paste. Okay, now enter. Nothing. Oh, setting up logo. There you go. It's pretty, pretty, pretty easy. All right. Insulin. Awesome. Okay, so now what you're going to do is you're going to type cloud, like that with the D or sorry, with an E at the end of it. Enter. Okay, that's good. Sounds okay. So, I mean, normally what I would do is I would just ask cloud what the problem is. Let's try Google. Let's go back to Google. I'm trying to find an option where that if that wasn't because so scroll down here. Oh, see how it says ask anything? We're kind of like in Google's AI. So let's just treat it like it's called. So go back to the visual studio. And now what you're going to do is you're going to, you're going to highlight all of this stuff and copy it. I just did this and then I did two fingers. Ah, okay. That's cool. Let's see. Okay. There you go. So let's read what it says there. You're not going to find the clock command because the installation folder is not a link to your terminal search path. We're going to run this exact command and fix it. Okay. Okay. Now try it. Boom. You're in. All right. Dark mode. If you want. Okay. Cool. You can just click enter. And then yeah, use it with a subscription to that first one. So let's, I guess we can start over. So you can yeah. Well, no, sorry. You're good here. What you can do, like if you ever wanted to stop on code, you do control C. I think a couple, like two or three times. Do it again. Let's see. Yeah, there you go. When you see this line come up like that. That's how you know you're like, you're back at just the terminal being resting. Okay. Okay. So now you're going to type Claude. Okay. You click on the subscription. Okay. And you click authorize. Now that you have an account. Okay. This is done. Now you can go back. Click enter and enter again. Enter again. Just saying you want to use recommended settings. I trust this folder. Now you made this folder. Okay. And you're in. All right. Now let's start with some. Oh, you know what? Right now we're using Cloud Code in the terminal. There is a user friendly version of Cloud Code that you can use that looks, that's a little bit easier. So I think we'll go, we'll start there. So what you're going to do is you're going to click here. This is the extensions for Visual Studio. And then, oh, it's install already here. Okay. So click on, click on that. Oh, I don't know why. I guess it came like automatically installed, but normally we would type Claude up here. We would find the Cloud Code extension. We would click install. It's already in there. I guess maybe now it comes like standard, which means you see this right here. That's like the Claude. You can click that to open up a Claude. Okay. So now let's just exit this. So we don't need that anymore. And then what we're also going to do. Let's, let's click here just to like get rid of the popup for the extension. Yeah. And now let's also, you'll notice here, this is the terminal. Okay. You'll notice that we have like an X and a garbage can. The X is kind of confusing. It doesn't turn the terminal off. It just closes this screen. Okay. The terminal's still running. So you want to click the garbage can and that will like completely stop any process that's running. I'll click that. Okay. Now the terminal is disappeared, but also the process stop. Let's now just say hello. See if it's working. Okay. Cool. I guess I'll go process. I don't know if this is looks like there's a result in terminal. Oh, update our policy. Okay. Sure. Okay. Let me just improve our AI models, whatever. Okay. Now go back here and type again, see. All right. Yeah, that's fine. See if that works. So yes, type anything. And okay. Looks like it's working. Okay. So just to recap, like what just happened? This is exactly the same as the terminal that we were just using, but just more user. It looks nicer, easier to use. There are some pros and cons to this. When you're using the terminal, you get a little bit more advanced like features. You can see if you have a lot of agents running, you can see them easier. This is kind of like beginner mode and then you can go advanced one later. So we'll keep it here for now. Now I just want you to get used to getting to the screen. Okay. Actually, I want you to be able to do both. So close this. Okay. So now we're like, this is equivalent size. If you just opened up Visual Studio, you clicked on open a folder. You're in the test project, right? Now, how do you get started? You can go there. You can go there and you could go right. But there's a faster way. So you can exit those. Normally, what I do is I just click here and then you click like on any file. And you'll notice that thing pops. So there's always this thing, that cloud code thing is always going to pop up when you're on a file. Sometimes you got to click these three dots. Like on my version, I guess maybe you have an older version. I have to click the three dots. So just click those three dots real quick. And then you normally had to see open cloud code there. But it looks like you have them here. Anyways, I think it's fine. You get how to open them. Exit this first again. Okay. So yeah, let's see. Looks like you had it here. Okay, click this. I just want you to be able to open up multiple because sometimes it's useful as well. So let's say we wanted another cloud code. How would you do it? Look it again. Yeah, there you go. Now you have to now drag this one here. There you go. Now you have to side by side. Now click it again and drag it here, like underneath like halfway. And you should go to drag it like to the bottom section. So yeah, there you go. Cool. Now you have three, right? Just eventually you'll want to paralyze. But for now, we don't need just so you can exit those. Okay. And cool. So you're like officially ready. So let's let's try something simple. Let's say make a Python script that adds two numbers together. Okay. Okay. Cool. So this is like showing you what's being edited. You'll notice you can click this check mark up here, which don't do it yet. And then you can go back to here to the original. You can also just click yes here. And then so that would be, you know, so you can either click that check mark or you I normally just click it right in here. Now let's click here for some. So you see how it says edit automatically. If you do that, then you won't have to click yes every time it wants to do things. So just useful. Now we can keep it on that. Yeah, up to you. Let's keep it manual and then we'll switch it. Just I want you to see how annoying it gets basically. And when you would want to know like when to switch things. Okay, click on add numbers. Let's take a look at that here. Yeah. Cool. So this is the script. You can let's run it. So you can ask Claude to. To run it. Okay, so that would be. Oh, this is this. Okay. Yeah, this is a good question. So I want you to try to figure that out. So where are you right now? Okay, so there you go. Yeah. Now it should fail because I don't think you have Python yet. Let's try it. Okay, I guess you do have it. Do you want to install a recommended Python? I would say yeah, let's install this. So it's to be. Now what's going to happen? It looks like you already had Python on your computer globally. So you don't live. So you don't do that. But now it's also inside of your ID. So I'll show you what that means. Go to here again. Now you see this appeared after you installed this wasn't here a second ago. Now it's here. Now you can just click it. You know, it will run. Does it enter the first number? 10, whatever. Sure. Enter. Yeah, there you go. So that's what's happening. This is a Python script. The first thing it does is ask the user input number, input second number, which would happen and then it adds the result. Right. So that's the script outside of what you didn't use. You didn't use Claude at all to run this. Is that clear? Yeah. Okay. So we can run scripts. Once Claude makes the script, we can run it 100 times and it's not going to use any tokens. Right. So our resource that that we're doing when we're working with thought is we have a token limit. So in order for Claude to make things, it kind of taps into that resource. But once it makes the thing, we can then use that thing as much as we want. Right. So let's go back here and to Claude and then go forward slash usage. Yeah. Click enter. Now scroll down. We can see here your limit. You have a five hour limit and you have a seven day limit right now you're at zero percent. It's great. You have plenty to use. Right. This resets every five hour. You get the idea. So if you ever need to see where you're at, that's how you do that. Okay. So you are in a pretty good spot. Now I kind of want you to just play with this for a little bit until you get comfortable and then we'll like maybe work on the next steps. But maybe you can think of something like, okay, that's next level. Okay. So you just jumped a little bit. I don't know what it's going to do here. Okay. So, okay, it's working. Um, now we don't actually have to tell it to create a script. We can just say, make the, make the cat or whatever. And it will know to do that. Okay. So you can go back here. And then you can put guess. Okay. Cool. We can also this extension. We don't really need this, like tab anymore. So you can close that. Okay. Also, there's, there's a, if you want to just, I just want to show you how to organize the screen a little bit if you want to. So you can click this guy to get rid of this. If you want to see the file explorer, you can bring it up here. You could also, you know, move this side side by side, you know, like things like that. So create a script. Okay. You can ask it to run the script. Okay. Ran it. Oh, it did work. Okay. Okay. And now if you want, you can change it to automatic. Yeah. Good question. You should ask it. It's probably, if you click here, you'll see it, but it's good. So, I want you to get into the habit of just like, when you don't know something, ask Claude. That's great. Okay. Now tell it, say, okay, but I want to know where is it on my computer? Another way asking that question is, what's the file path? But you can just ask it like that. Okay. And yeah, there's a file path. Okay. Now click here on the file explorer, and you'll, you'll see it. There it is. Okay. Now right click it. Right click it and go to reveal and finder. And yeah, here's your folder and your files, right? So like, I'm just trying to connect the dots over and over again. Like, there's nothing fancy about like, this is just a fault. This is just containing your files, right? Now, there's this white dot here and my OCD is killing me. You can just say that. Okay, cool. To go back here and then say, I don't like the, the directory is a mess. Clean up these files. Now we want to say that, but sometimes I talk to a lot like that. Okay. So let's, let's watch the directory and see what it does. Sure. This is a cool one. Ask me questions. Okay. You can allow. Cool. So now check it out. We have like a nice, cleaner directory. Now it's got to fix some paths here. Yeah. So you can, it's just taking you here, you could go back to this one and then, like, yes. Okay. And you're pretty much, you know, you actually can delete this term. They're trash can is terminal. We don't need it. Okay. Sometimes what I like to do is like, bring this to the right. Yeah. See who, yeah, because now it won't be as annoying. Make this edit to generate cat. Yeah. Are we still in manual or? Yeah. Okay. Yeah. Cool. Okay. Oh, and you can, you can delete this actually now. Yeah. And you can, uh, so this is crossed off because this file path no longer exists because it's in a new folder. So that's why it's like freaking out. And you, okay. What was that? Yeah. Cool. Okay. So like, you're doing it, man. You're like using log code and making stuff, made a cat already. Now let's say you're like, this is nice cat, but I want like a real, real cat, you know, um, hold on. Wait, wait, wait, wait, wait. Okay. Um, what I want to do now is show you the next level. This is us interacting with your computer. We want to go to the next step where it's like, I can interact with the internet. Okay. Basically what that means is we want to be able to use services that have APIs. Let's say I want to connect to my Gmail account. And then I want to be able to, uh, you know, have it read my emails really in order to do that. I have to get access to like that API. Right. So let's make a cat. Um, let me just get you an API key real quick. What we're going to do is we'll make a nice cat. So an API key is basically, um, a password to a website. So right now I'm using this website. It has access to, um, like these different models. So for example, we have a banana here. Okay. So I'm going to go to this website real quick. Okay. Now you'll notice, uh, in there it, yeah, open up that page. Okay. You see how it says copy page or you can right click that. Yeah. Um, you can say, you can say, um, copy page as markdown for LLM. Um, yeah. Now just go to cloud and paste that. So, uh, then just open it. Oh, it worked. Okay. Now just and paste it. Okay. Cool. So now cloud just like knows everything about this now. You just gave it a Python script to generate image. Okay. At one second, let me just give you, all right. I'm going to give you an API key. Okay. So you're going to take that. That's basically like my password to the account. Okay. Now, uh, I'm going to delete that after this so that if anybody watches this later and tries to steal my password, you know, it won't work. Okay. But the point is that, um, API keys are sensitive. It's not something that you, so you can just, uh, exit out of this for now. We don't, we don't need it just yet. Okay. So what you're going to do here, and this is going to get kind of like this, a new concept. Okay. There's a memory I told you about the files that we have.env. There's a new file I want you to do, and you're going to type dot, sorry, I said dot, dot, dot, E and V. So make a new file. Put dot, E and V. Okay. Yeah. Enter. Okay. Now in here, type, um, API key. Okay. Um, and now paste API key. Okay. Um, now save that. And this isn't actually how we put the API key. That's totally okay. We're going to go here to Claude and say, Hey, I've pasted my chi, uh, K I E API key. Clean up the E and V. K I E. Yeah. Uh, API key in the dot, E and V, clean it up. Now let me explain what a document is. A dot E and V is a file where we store all of our passwords. Mm hmm. We only want to put them there. Okay. It's best practice. You could make a script with that keeps your, that puts the API key directly in the script. But imagine you do that for 10 different services. Now you have your eight, your passwords all over your repository and different files, like you don't even know where they are. So we do, as we put them all in one spot, the dot environment variables are called environment variables dot, E and V. And now all your passwords are in one location. And the reason why we do this is because later on, if you learn how to use GitHub, which is basically like where we store code, it's, it's kind of like Google Drive, but for code, or it's just like a cloud, cloud to go. What happens is it will, it will copy over all the files into Google Drive, except the dot E and V. So you'll notice here, there's a git ignore to click on that real quick. So the dot E and V is already in the git ignore. That's because that's the standard. It will, it'll ignore that file. It will just put all the other ones. So this way we can put things onto a cloud without ever exposing our passwords. Okay. So our password always going to dot E and V, the git ignore. Claude already knows to do this because it's like the best practice has been around for decades. You put your dot E and get nor always has got dot E and V. So if you ever do learn to put to GitHub, how to push to GitHub, which I can show you another time, it's not report right now, your E and V will stay locally on your computer and won't go to the cloud. Oh, okay. So this way, when you share, let's say you want to share your code with me or with anybody, but you can give them access to your GitHub repository, but they don't get your password. So you got to put their own passwords, right? Okay. So let's go back here. Okay. So now you see how it cleaned up the file. If you want to click on the dot E and V, you'll see, this is how you properly do it dot E and V. So you see like the name of the, of the, you know, service and then API key. It doesn't matter. But the point is, as long as Claude knows in the code, like what's a reference. But now it's going to pull the API key in the code. It's not going to pull the password. It's just going to pull the variable, right? So that this can get swapped out. All right. So now go here, and you're going to say, now make an image of a cat using nano banana. Yeah, yeah, nano banana. Yeah. Cool. Now while we're, yeah, allow, okay, while we're waiting for that. Just a couple of other things that I need to teach you about, but some more like patterns that are useful, but we can, we can skip that for now. So say I want to like do something kind of like useful, the organized files in my computer. What, is that something that I'm able to build right now? Or is that something that kind of like, yeah, I mean, you could, yeah, you could do that. Yeah, I'm just not trying to take too time. You got some stuff. Okay, we got another 15 minutes. We got church at one, but okay. So while we're waiting for this, let's go back to CHI. Yeah, the website, and then go into video. Let's do, let's do, let's do, let's do cling three. I don't actually use that one very else in village three games. Okay, now you're going to do the same thing. Copy the page. Copy that. Okay. Okay, now I want to do something different this time. You're going to make a markdown file and call it cling doc documents or whatever, cling underscore. Yeah, docs, that's fine.md. Okay, equal or enter now paste here. Okay, cool. Save this. Okay, cool. Let's go back and see if I made the image. Okay, just image regenerated is an output. Okay, so it's here. Yeah, I think if you click it, it would probably open. Okay. All right, you've upgraded row. Nice. The first one was up. That's great. Okay, so now what I want you to do is right click this document and go to copy path. You don't have to do this, but it's a good part. I'd like to do this. I'm teaching go here now and back to clock and paste. Now has a path that this document just made. So now say this. Now just yeah, now it's going to read that, right? And then you're going to say, okay, now make a video of a cat. But actually, the one other thing, before you do that, click this here, you can you can exit is just asking you what you want, but click this right here. And I'll talk to it. Okay, now make a video of a cat. Let me crunch. It's great. Okay, so hopefully it's like, you're starting to see how it can stack, right? Yeah. And it's just like piecing together, like how it all connects and what I need to go to first in order to do another thing is yeah. But dude, I mean, you went from like not knowing anything about code or anything to like now making cats, you know, like in an hour, you know. So you can imagine how quickly like you can. Now it's like figuring out how to create things that, you know, are useful, you know, not just making. Yeah, yeah, exactly. So there are like kind of building blocks. So now it's trying to read, I guess some of the blocks. So the reason why it's asking you this is a difference between edit automatically, which is editing files automatically and doing things like reading like running this tool automatically, which is fetching from the internet. There's something called permissions where you can set this so it doesn't ask you over time. It's like another minor lesson. Other things I'd want to teach you. Okay, yeah, run it. Or like right now, if you let's look at the actual code it made, just go into scripts and just go to the generate now, but yeah. So in here, if you scroll down, let's try to find the prompt. Actually, I think I see it. Scroll down a little bit more. Here prompt equals a cute flow realistic cat. This is what we call hard coding. This file is pretty much useless because all it does is it can just make cats. Okay, what we want to do is we want to overlay what we call like best practice patterns or patterns in which your code becomes a lot more useful. If you want to make a picture of a dog, it would probably make generate dog nano banana and then generate XYZ nano, which is really inefficient. What we want to avoid is having it rewrite code. We want to have not duplicate code. So what you tell it is you can say, Hey, and we'll get into this later, but it's like, make this a variable, essentially, so that you can just change the variable and then it will use the same code, but just the prompt changes. Okay, so it's gonna be more useful. Okay, go here. Let's see if that video is done. Let's just check real quick. Go here, or go to go to cloud, see what it says. It'll take like 60 seconds maybe to make, but it'd be great if we could get this before.
