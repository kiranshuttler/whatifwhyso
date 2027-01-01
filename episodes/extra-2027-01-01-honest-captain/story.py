# One full video, not in parts. Sources: ESPNcricinfo (Partab Ramchand, 2001; Martin Williamson, 2006; Wisden match report and scorecard),
# CricketArchive scorecard f32966, The Press (NZPA-Reuter, 20 Feb 1980). The eclipse was partial in Bombay, total further south.
SERIES="The Honest Captain"; FILE="The Honest Captain"; SINGLE=True
PARTS={
1:dict(lines=[
 ("q","W","What if telling the truth cost you the match?","What if telling the truth... cost you the match?",.45,True),
 ("where","W","Bombay, 1980. India are playing England in a special Test match.","Bombay, nineteen eighty. India are playing England, in a special Test match.",.35),
 ("sun","W","But on day two, nobody plays. The Moon is about to cover the Sun!",None,.3),
 ("ecl","Y","A solar eclipse! So the rest day was moved. No cricket, just sky.",None,.45),
 ("fire","W","The next day, India are on fire. England are 58 for 5!","The next day, India are on fire. England are fifty eight for five!",.4),
 ("ball","W","Then a ball flies past Bob Taylor's bat, into the keeper's gloves.",None,.25),
 ("out","W","India appeal. The umpire says… out!","India appeal. The umpire says... out!",.35),
 ("never","I","Wait! The bat never touched it!",None,.45),
 ("cap","W","India's captain, Gundappa Viswanath, knew it. He was standing at slip.","India's captain, Gundappa Vishwanaath, knew it. He was standing at slip.",.35),
 ("quiet","W","No replays. No third umpire. He could have stayed quiet.",None,.5),
 ("call","W","Instead, he walked to the umpire, took back the appeal, and the batter was called back.",None,.45),
 ("won","I","Wow! So… India won?","Wow! So... India won?",.35),
 ("no","W","No. Taylor and Ian Botham added 171 runs together. India lost by 10 wickets.","No. Taylor and Ian Botham added a hundred and seventy one runs together. India lost, by ten wickets.",.35),
 ("fair","Y","Ian Botham also took 13 wickets in the match. So it wasn't only that one moment.","Ian Botham also took thirteen wickets in the match. So it wasn't only that one moment.",.45),
 ("rem","W","But more than forty years later, people still remember the captain who told the truth.",None,.45),
 ("ask","I","Would you have called him back? Tell us!",None,.9)],
 scenes=[("hook","q"),("where","where"),("sky","sun"),("fire","fire"),("ball","ball"),("slow","never"),("choice","cap"),("call","call"),("result","won"),("end","rem")],
 moods=dict(hook="mystery",where="wonder",sky="calm",fire="wonder",ball="tension",slow="mystery",choice="mystery",call="calm",result="mystery",end="wonder"),
 cues=lambda g,s,T:[("boom",g["q"]["t1"]-.6,.6),("whoosh",s["where"],.5),("pop",g["where"]["t0"]+.2),("pop",g["where"]["t0"]+1.9),("wind",s["sky"],.6,0,7),("bells",g["ecl"]["t0"]+.1,.7),("whoosh",s["fire"],.6),("crack",g["fire"]["t0"]+1.3,1),("ding",g["fire"]["t1"]-1.0,.8),("whoosh",g["ball"]["t0"]+.5,1,0,.9),("stamp",g["ball"]["t0"]+1.55,.35),("sting",g["out"]["t1"]-.5,.8),("whoosh",s["slow"],.5),("heart",g["quiet"]["t0"],.7,0,3),("low",g["quiet"]["t1"]-.9,.6)]+[("step",g["call"]["t0"]+.3+k*.36,.7,(-.2,.2)[k%2]) for k in range(6)]+[("ding",g["call"]["t1"]-1.0,1),("low",g["no"]["t0"],.8),("tick",g["no"]["t0"]+1.2,1,0,1.6),("boom",g["no"]["t1"]-.9,.6),("ding",g["rem"]["t1"]-.9,.9),("pop",g["ask"]["t0"]+.1)])}
CAPTIONS={1:"What if telling the truth cost you the match? 🏏 Bombay, 1980: India's captain Gundappa Viswanath took back an appeal and the batter was called back. India lost. Would you have done the same?\n\n#whatif #whyso #cricket #indiancricket #testcricket #cricketstories #sportsmanship"}
COVER={1:2080}
