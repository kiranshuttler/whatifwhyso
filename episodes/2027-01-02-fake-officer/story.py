# The Fake Officer: the 19 March 1987 Opera House robbery, Bombay. Still unsolved.
# SOURCES (read or checked 1 Jan 2027)
# - Wikipedia, "1987 Opera House heist" (cites India Today, 15 April 1987; Economic Times; NDTV; Mid-Day, 9 May 2010): https://en.wikipedia.org/wiki/1987_Opera_House_heist
# - "How a Rs 30 lakh burglary at Opera House inspired making of Special 26", Feb 2013, retells a Times of India report with Arvind Inamdar, then in the crime division: http://everydayindia.blogspot.com/2013/02/how-rs-30-lakh-burglary-at-opera-house.html
# - "Mumbai's X-Files" column, about 2000: http://edward.nygma.tripod.com/jewel.htm
# - Now I Know (cites Economic Times, NDTV, Yahoo News): https://nowiknow.com/a-unique-way-to-get-some-jewelry-on-the-cheap/
# - Homegrown: https://homegrown.co.in/homegrown-explore/5-epic-heists-to-have-been-pulled-off-in-india
# - The Socians (quotes two police officers): https://www.thesocians.com/post/1987-heist-at-tribhovandas-bhimji-zaveri-the-real-story-that-inspired-indian-film-special-26
# - Authority bias: https://en.wikipedia.org/wiki/Authority_bias ; advice to check callers and visitors who claim to be officers: Ministry of Home Affairs, https://pib.gov.in/PressReleasePage.aspx?PRID=2020570
# WHERE SOURCES DIFFER: recruits 26 or 28 (we say "more than twenty" and "around twenty-six"); raid 30 or 45 minutes and the wait one to four hours (we give no number);
#   ad on 17 or 18 March (we say "that same week"); value 20 to 35 lakh rupees (we give none).
# LEFT OUT ON PURPOSE: names of the shop, the owner, the hotel and a man in Kerala who was wrongly suspected, and the false name the leader used. The film based on this is not copied.
SERIES="The Fake Officer"; FILE="The Fake Officer"
# line: id, speaker (W Whiskers, I Iffy, Y Yuso, M a voice on the phone), caption, spoken text if different, gap after, True = no caption (title shows it)
PARTS={
1:dict(lines=[
 ("q","W","What if the officer at the door was not an officer at all?","What if the officer at the door, was not an officer at all?",.45,True),
 ("real","W","This one is real. Bombay, 1987. A big jewellery shop, near Opera House.","This one is real. Bombay, nineteen eighty seven. A big jewellery shop, near Opera House.",.4),
 ("bus","W","One afternoon, a bus stops outside. More than twenty people walk in.",None,.4),
 ("cbi","W","We are CBI officers, they say. This is a raid!","We are C B I officers, they say. This is a raid!",.35),
 ("shut","W","Shutters down. Cameras off.",None,.5),
 ("take","W","The boss picks up gold and diamonds. Only samples, he says, for testing.",None,.3),
 ("test","I","Testing? For what?",None,.3),
 ("pure","Y","To see if the gold is pure. That is what he told them.",None,.45),
 ("leave","W","Then he takes the bags to the bus. One more shop to check. Wait here!","Then he takes the bags to the bus. One more shop to check... Wait here!",.5),
 ("wait","W","So everyone waits. And waits. And waits.","So everyone waits... and waits... and waits.",.4),
 ("call","W","At last, the owner calls the real police. And they say…","At last, the owner calls the real police. And they say...",.4),
 ("what","M","Raid? What raid?",None,.8),
 ("next","W","Part two, coming today.",None,.6,True)],
 scenes=[("hook","q"),("where","real"),("bus","bus"),("raid","cbi"),("take","take"),("leave","leave"),("wait","wait")],
 moods=dict(hook="mystery",where="calm",bus="mystery",raid="tension",take="tension",leave="mystery",wait="tension"),
 cues=lambda g,s,T:[("low",.1,.6),("stamp",g["q"]["t1"]-.95),("whoosh",s["where"],.5),("pop",g["real"]["t0"]+1.5),("whoosh",s["bus"]+.2,.9,-.3,1.6),("stamp",g["cbi"]["t1"]-.45),("crack",g["shut"]["t0"]+.25,.6),("stamp",g["shut"]["t0"]+.95,.7),("pop",g["shut"]["t1"]-.3)]+[("step",s["bus"]+2.0+k*.28,.7,.3) for k in range(9)]+[("ding",g["take"]["t0"]+.9+k*.5,.5) for k in range(4)]+[("pop",g["test"]["t0"]),("whoosh",g["leave"]["t1"]-.3,1,.3,1.6),("tick",g["wait"]["t0"],1,0,g["wait"]["t1"]-g["wait"]["t0"]),("low",g["call"]["t0"]+.2,.7),("heart",g["call"]["t1"]-1.2,.6,0,1.6),("sting",g["what"]["t0"]-.05),("boom",g["next"]["t0"]-.25,.7)]),
2:dict(lines=[
 ("q","W","The boss was gone. The gold was gone. But his team was still inside the shop!",None,.45,True),
 ("gang","I","So the police caught the whole gang!",None,.35),
 ("look","Y","Look closer. Nobody is running. Nobody is hiding.",None,.5),
 ("ad","W","That same week, a newspaper ad was looking for bright graduates, to be intelligence officers.",None,.4),
 ("hotel","W","They were called to a grand hotel. Around twenty-six were picked, and given identity cards.","They were called to a grand hotel. Around twenty six were picked, and given identity cards.",.3),
 ("job","I","Just like a real job!",None,.45),
 ("mock","Y","Then the boss told them, this is a practice raid. Only training.",None,.5),
 ("twist","W","So the fake officers did not know that they were fake.","So, the fake officers, did not know, that they were fake.",.5),
 ("one","W","Only one man knew the truth. And he was already far away.",None,.8),
 ("next","W","Part three, this evening.",None,.6,True)],
 scenes=[("hook2","q"),("team","gang"),("ad","ad"),("hotel","hotel"),("mock","mock"),("twist","twist"),("road","one")],
 moods=dict(hook2="mystery",team="wonder",ad="mystery",hotel="calm",mock="mystery",twist="tension",road="tension"),
 cues=lambda g,s,T:[("boom",.1,.7),("pop",g["q"]["t1"]-1.2),("stamp",g["gang"]["t0"]+.9),("low",g["look"]["t0"],.7),("whoosh",s["ad"],.6),("pop",g["ad"]["t0"]+1.6),("bells",g["hotel"]["t0"]+.2,.7),("ding",g["hotel"]["t1"]-.9,.8),("pop",g["job"]["t0"]),("tick",g["mock"]["t0"]+.9,.8,0,1.2),("low",g["mock"]["t1"]-.8,.8),("heart",g["twist"]["t0"],.6,0,2),("sting",g["twist"]["t1"]-.6),("whoosh",g["one"]["t0"]+1.4,.8,.2,1.6),("wind",s["road"],.6,0,5),("sting",g["next"]["t0"]-.25,.8)]),
3:dict(lines=[
 ("q","W","One man fooled a whole shop, and his own team too. Who was he?",None,.45,True),
 ("trail","W","The bus dropped him near his hotel. Then he took a taxi. Then an auto rickshaw. And then…","The bus dropped him near his hotel. Then he took a taxi. Then an auto rickshaw. And then...",.35),
 ("gone","I","He disappeared?",None,.3),
 ("name","W","Yes. He had given a name, but it led nowhere.",None,.45),
 ("search","W","The police looked in Kerala. They even went to Dubai. They did not find him.",None,.45),
 ("why","I","But why did everyone believe him?",None,.35),
 ("sure","Y","Because he sounded so sure. Our brain likes to trust a person who acts like the boss.",None,.3),
 ("bias","Y","It is called authority bias. It can happen to anyone.",None,.45),
 ("tip","W","So if a stranger says he is an officer? Stop. Call the police yourself, and check.",None,1.1),
 ("open","W","Almost forty years later, nobody knows who he was.",None,.6),
 ("ask","I","Where do you think he went? Tell us!",None,.45),
 ("tom","W","Tomorrow: the desert village where, legend says, everyone left in one night.","Tomorrow... the desert village where, legend says, everyone left in one night.",.7)],
 scenes=[("hook3","q"),("trail","trail"),("search","search"),("brain","why"),("tip","tip"),("night","open"),("end3","ask")],
 moods=dict(hook3="mystery",trail="tension",search="mystery",brain="wonder",tip="calm",night="calm",end3="wonder"),
 cues=lambda g,s,T:[("boom",.1,.7),("sting",g["q"]["t1"]-.8,.6),("whoosh",s["trail"]+.2,.8,0,1.2),("whoosh",g["trail"]["t0"]+2.1,.7,0,1),("whoosh",g["trail"]["t0"]+3.5,.7,0,1),("low",g["gone"]["t0"]-.2,.8),("stamp",g["name"]["t1"]-.5,.7),("pop",g["search"]["t0"]+.8),("stamp",g["search"]["t1"]-.9,.7),("pop",g["why"]["t0"]),("ding",g["sure"]["t0"]+.3,.7),("stamp",g["bias"]["t0"]+.8,.6),("stamp",g["tip"]["t0"]+2.4,.8),("pop",g["tip"]["t0"]+3.2),("ding",g["tip"]["t1"]-.4),("wind",s["night"],.8,0,5),("heart",g["open"]["t1"]-1.2,.5,0,1.8),("pop",g["ask"]["t0"]),("sting",g["tom"]["t0"]+.1,.8),("wind",g["tom"]["t0"]+.5,.9,0,4)]),
}
CAPTIONS={
1:"What if the officer at the door was not an officer at all? 🕵️ This one is real: Bombay, March 1987. Part 1 of 3. What do you think happened next?\n\n#whatif #whyso #truecrime #mumbaihistory #bombay #unsolved #indianhistory",
2:"The boss was gone. So why did his team stay? 🤔 Part 2 of 3. Part 3 is out this evening!\n\n#whatif #whyso #truecrime #mumbaihistory #bombay #unsolved #indianhistory",
3:"He fooled the shop. He fooled his own team. And nobody knows who he was. 👤 Part 3 of 3. Where do you think he went?\n\nStay safe: if a stranger says he is an officer, stop, call the police yourself, and check.\n\nBased on news reports about the 1987 Opera House robbery.\n\n#whatif #whyso #truecrime #mumbaihistory #bombay #unsolved #indianhistory"}
COVER={1:3000,2:2600,3:2600}  # cover frame for Instagram, in milliseconds: title complete, eyes open
