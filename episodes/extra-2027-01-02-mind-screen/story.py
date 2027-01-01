# One full video. An imagined story with invented teams and players; no real person is shown or meant.
# Why so: scalp EEG of an awake person is about 10 to 100 microvolts (Taylor & Francis b11148 ch. 9; EPFL Graph Search "Electroencephalography": 20 to 100).
# A torch cell is 1.5 volts, so even 100 microvolts is 15,000 times weaker: "over ten thousand times".
SERIES="The Mind Reading Screen"; FILE="The Mind Reading Screen"; SINGLE=True; ALIGN="near"
PARTS={
1:dict(lines=[
 ("q","W","What if the big screen showed what every player is really thinking?",None,.3,True),
 ("set","W","Last over. Mangoes versus Coconuts. Everybody looks so fierce!",None,.25),
 ("oops","I","Oops! I spilled my chai on the scoreboard!",None,.3),
 ("bz","W","Uh-oh. Now the screen is reading minds!",None,.45),
 ("geyser","P","Did I switch off the geyser?","Did I switch off the geezer?",.85,True),
 ("dont","B","Please don't hit me. Please don't hit me!",None,.45,True),
 ("plan","W","The captain has a secret plan. Not any more!",None,.3),
 ("buck","W","So the fielders hide their heads in buckets!",None,.75),
 ("look","I","Look! Now it's reading the crowd!",None,.25),
 ("boss","U","My boss thinks I have a fever!",None,.35,True),
 ("does","Z","Does he?",None,.7),
 ("broom","B","His moustache looks like a broom!",None,.35,True),
 ("what","P","What did you say?",None,.2),
 ("only","B","I didn't say it! I only thought it!",None,.25),
 ("fight","W","Too late! Now both teams are fighting!",None,.9),
 ("quiet","W","Then the screen shows one quiet thought.",None,.5),
 ("sorry","B","I want to say sorry. But what if he laughs?",None,.5,True),
 ("school","P","We shared one bat in school. I miss him.",None,.5,True),
 ("hug","W","So they hug. And nobody said a word!",None,.5),
 ("ball","W","One ball left. The screen says, slow ball!",None,.3),
 ("fast","I","But it's super fast!",None,.35),
 ("lie","B","Ha! I thought a lie!",None,.5),
 ("why","Y","Why so? A thought is a tiny electric signal. Outside your head, it is over ten thousand times weaker than a torch battery.",None,.3),
 ("say","Y","No stadium screen can catch it. So if you are sorry, you have to say it.",None,.95),
 ("mind","W","Good thing nobody can read my mind!",None,.5),
 ("ate","I","You ate my laddu?",None,.45),
 ("ask","I","What would the screen show about you?",None,.9)],
 scenes=[("hook","q"),("vs","set"),("oops","oops"),("zap","bz"),("geyser","geyser"),("dont","dont"),("plan","plan"),("buck","buck"),("crowd","look"),("broom","broom"),("fight","fight"),("hush","quiet"),("hug","hug"),("final","ball"),("why","why"),("say","say"),("end","mind")],
 moods=dict(hook="wonder",vs="tension",oops="wonder",zap="mystery",geyser="wonder",dont="wonder",plan="wonder",buck="wonder",crowd="wonder",broom="tension",fight="tension",hush="silent",hug="calm",final="tension",why="mystery",say="calm",end="wonder"),
 cues=lambda g,s,T:[("pop",1.9),("pop",2.4),("boom",s["vs"]+.1,.9),("whoosh",s["vs"],.8),("stamp",g["set"]["t0"]+.63,.6),("stamp",g["set"]["t0"]+1.52,.6),
  ("whoosh",g["oops"]["t0"]+.95,.5),("zap",g["oops"]["t1"]-.5,.9),("zap",s["zap"]+.1,1),("crack",s["zap"]+.35,.5),("boom",g["bz"]["t1"]-.5,.7),
  ("pop",g["geyser"]["t0"]),("ha",g["geyser"]["t1"]+.1,1),("ding",g["geyser"]["t1"]+.05,.5),("pop",g["dont"]["t0"]),("ha",g["dont"]["t1"]+.05,.7),
  ("ding",g["plan"]["t0"]+1.2,.7),("low",g["plan"]["t1"]-.8,.9)]+[("bonk",g["buck"]["t0"]+.93+k*.25,.7,(-.4,.4)[k%2]) for k in range(4)]+[("bonk",g["buck"]["t1"]+.25,1.2),("ding",g["buck"]["t1"]+.3,.5),
  ("cheer",s["crowd"],.7,0,2.2),("pop",g["boss"]["t0"]),("sting",g["does"]["t0"]-.15,.9),("pop",g["broom"]["t0"]),("low",g["broom"]["t1"],.8),("stamp",g["what"]["t0"],.7),
  ("crack",s["fight"]+.1,1),("cheer",s["fight"],1,0,3)]+[("bonk",s["fight"]+.35+k*.33,.9,(-.5,.5)[k%2]) for k in range(8)]+[("heart",g["quiet"]["t0"]+.2,.6,0,2.6),("pop",g["sorry"]["t0"],.6),("pop",g["school"]["t0"],.6),
  ("bells",g["hug"]["t0"],.8),("cheer",g["hug"]["t0"]+.3,.8,0,2.6),("heart",g["ball"]["t0"],.6,0,2),("whoosh",g["fast"]["t0"]+.1,1.3,0,.7),("crack",g["fast"]["t0"]+.75,1.3),("cheer",g["fast"]["t0"]+.85,1,0,2.4),
  ("whoosh",s["why"],.5),("zap",g["why"]["t0"]+1.3,.35),("boom",g["why"]["t0"]+6.4,.6),("ding",g["say"]["t0"]+4.3,.9),("pop",g["mind"]["t1"]+.05),("sting",g["mind"]["t1"]+.1,.7),("stamp",g["ate"]["t0"],.6),("pop",g["ask"]["t0"])])}
CAPTIONS={1:"What if the stadium screen showed what every player is REALLY thinking? 🏏🧠 Secret plans, buckets on heads, one big fight... and one thought that stops it. What would the screen show about you? Tell us!\n\n#whatif #whyso #cricket #cricketlovers #funnyanimation #imagination #animatedstory"}
COVER={1:2950}
