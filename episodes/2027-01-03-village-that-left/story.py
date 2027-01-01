# The Village That Left: Kuldhara, near Jaisalmer, Rajasthan. Why it emptied is still argued about.
# SOURCES (read or checked 1 Jan 2027)
# - S. A. N. Rezavi, "Kuldhara in Jaisalmer State: Social and Economic Implications of the Remains of a Medieval Settlement", Proc. Indian History Congress, 1995 (site survey):
#   https://archive.org/stream/TheMedievalSiteOfKuldharaInJaisalmer/KuldharaSocEconImplications_djvu.txt
# - A. B. Roy, H. Bhu, P. Sharma, K. Vaishnav, Current Science 112(2), 2017 (the earthquake idea): https://i-scholar.in/index.php/CURS/article/download/133415/121706
# - T. Bahadur, A. Pandya, R. Singh, "Kuldhara Devastation and the Great Exodus", reply in Current Science (against the earthquake idea): https://i-scholar.in/index.php/CURS/article/download/169190/156686
# - Wikipedia, "Kuldhara": https://en.wikipedia.org/wiki/Kuldhara
# - Deccan Herald, 30 April 2017 (wells, legend, heritage site): https://www.deccanherald.com/archives/restoring-ruins-building-resort-2002061
# - Gulf News (1825 full moon night, rainwater farming, where families went): https://gulfnews.com/entertainment/arts-culture/kuldhara-an-abandoned-ghost-town-in-india-1.1865751
# - Newslaundry, 18 March 2018 (legend, 1825, water, earthquake study)
# - Rainwater fields (khadeen) that grow wheat near Jaisalmer: https://scroll.in/article/1060360/
# - Teaser, Magnetic Hill is an optical illusion: https://www.incredibleindia.gov.in/en/ladakh/leh/magnetic-hill and https://en.wikipedia.org/wiki/Magnetic_Hill_(India)
# FACTS: about 410 ruined buildings in the main town, three long roads; about 1,588 people once (Rezavi's estimate from houses; another way he gets about 2,000, so we say "maybe sixteen hundred");
#   800 people in 1815 (James Tod); 37 people in 1890 (Lakshmi Chand, Tawarikh-i-Jaisalmer, as given by Rezavi); by 1850 only the step-well and two deep wells worked; tax demand stayed at the old level (Rezavi).
# WHERE SOURCES DIFFER: the reply paper accepts one sudden night (29 July 1825) because of cruel taxes; Rezavi sees a slow decline because of water; Roy and others an earthquake. So Part 3 says nobody is sure.
# LEFT OUT ON PURPOSE: the community's caste, the minister's name, the curse, and the year's festival. The legend is always called a legend. 
SERIES="The Village That Left"; FILE="The Village That Left"
# line: id, speaker (W Whiskers, I Iffy, Y Yuso), caption, spoken text if different, gap after, True = no caption (title shows it)
PARTS={
1:dict(lines=[
 ("q","W","What if a whole village left in just one night, and nobody was sure why?",None,.45,True),
 ("real","W","This is Kuldhara, in the desert of Rajasthan. It is a real place.","This is Kuuldharaa, in the desert of Rajasthan. It is a real place.",.4),
 ("houses","W","About four hundred houses. Long, straight streets.",None,.35),
 ("where","I","So where is everybody?",None,.35),
 ("gone","W","Gone. For a very long time.",None,.45),
 ("wheat","Y","The Paliwal people lived here. So clever, they grew wheat in the desert!","The Pahliwal people lived here. So clever, they grew wheat in the desert!",.45),
 ("tax","W","Then, legend says, a powerful minister wanted huge taxes.",None,.25),
 ("marry","W","And he wanted to marry the village chief's daughter, by force.",None,.5),
 ("night","W","So one night, around 1825, every family packed its bags.","So one night, around eighteen twenty five, every family packed its bags.",.3),
 ("walk","W","They walked into the dark. And nobody came back, the story says.",None,.5),
 ("ask","I","Everyone? In one night?",None,.35),
 ("num","Y","Hmm. I found a number in an old record. And it breaks the story.","Hmm. I found a number, in an old record. And it breaks the story.",.8),
 ("next","W","Part two, coming today.",None,.6,True)],
 scenes=[("hook","q"),("place","real"),("town","houses"),("field","wheat"),("legend","tax"),("leave","night"),("record","ask")],
 moods=dict(hook="mystery",place="calm",town="mystery",field="wonder",legend="tension",leave="mystery",record="tension"),
 cues=lambda g,s,T:[("wind",0,.8,0,4.5),("boom",g["q"]["t1"]-.7,.7),("whoosh",s["place"],.5),("pop",g["real"]["t0"]+.5),("wind",s["place"]+.3,.5,0,4),("whoosh",s["town"],.5),("pop",g["houses"]["t0"]+.6),("pop",g["where"]["t0"]),("low",g["gone"]["t0"],.8),("bells",g["wheat"]["t0"]+.3,.7),("ding",g["wheat"]["t1"]-1.3,.7),("stamp",g["tax"]["t1"]-.8),("stamp",g["marry"]["t1"]-.55,.9),("wind",s["leave"],.8,0,7)]+[("step",s["leave"]+.6+k*.34,.7,(-.2,.2)[k%2]) for k in range(20)]+[("bells",g["walk"]["t0"]+.6,.4),("pop",g["ask"]["t0"]),("low",g["num"]["t0"]+.2,.7),("heart",g["num"]["t1"]-1.6,.6,0,1.8),("sting",g["num"]["t1"]-.5,.9),("boom",g["next"]["t0"]-.25,.7)]),
2:dict(lines=[
 ("q","W","If everyone left in one night, who are these thirty-seven people?","If everyone left in one night, who are these thirty seven people?",.45,True),
 ("rec","Y","An old record from 1890 says thirty-seven people lived here. That is long after the famous night!","An old record from eighteen ninety says, thirty seven people lived here. That is long after the famous night!",.4),
 ("back","I","Did they stay? Or did they come back?",None,.3),
 ("no","Y","Nobody wrote that down. But look at the older numbers.",None,.4),
 ("old","W","Once, maybe sixteen hundred people lived here. By 1815, only eight hundred.","Once, maybe sixteen hundred people lived here. By eighteen fifteen, only eight hundred.",.3),
 ("half","I","So maybe half the village was gone before that night!",None,.45),
 ("wells","W","Why? Look at the wells. By 1850, only three still had water.","Why? Look at the wells. By eighteen fifty, only three still had water.",.35),
 ("dry","Y","One historian says: no water, no wheat. But the tax stayed the same.","One historian says, no water, no wheat. But the tax stayed the same.",.35),
 ("solved","I","So the dry wells did it. Case closed!",None,.45),
 ("roof","W","Not so fast. Look at the roofs. Almost all have fallen.",None,.35),
 ("shook","W","Beams down. Pillars down. As if… the ground shook.","Beams down. Pillars down. As if... the ground shook.",.9),
 ("next","W","Part three, this evening.",None,.6,True)],
 scenes=[("hook2","q"),("book","rec"),("count","no"),("wells","wells"),("roofs","roof")],
 moods=dict(hook2="mystery",book="mystery",count="calm",wells="mystery",roofs="tension"),
 cues=lambda g,s,T:[("boom",.1,.7),("sting",g["q"]["t1"]-1.3,.6),("whoosh",s["book"],.5),("stamp",g["rec"]["t0"]+1.2,.6),("pop",g["rec"]["t0"]+2.5),("pop",g["back"]["t0"]),("whoosh",s["count"]+.1,.5),("ding",g["old"]["t0"]+1.0,.6),("low",g["old"]["t1"]-1.2,.8),("pop",g["half"]["t0"]),("wind",s["wells"],.6,0,4),("low",g["wells"]["t0"]+.9,.7),("stamp",g["wells"]["t1"]-1.3,.7),("stamp",g["dry"]["t1"]-.7,.8),("ding",g["solved"]["t0"]+.2,.8),("stamp",g["solved"]["t1"]-.6),("whoosh",s["roofs"],.6),("crack",g["roof"]["t1"]-.9),("crack",g["shook"]["t0"]+.3,.9,-.3),("crack",g["shook"]["t0"]+1.2,.9,.3),("boom",g["shook"]["t1"]-.9),("crack",g["shook"]["t1"]-.7),("sting",g["next"]["t0"]-.25,.8)]),
3:dict(lines=[
 ("q","W","Did the ground shake, and empty a whole village? Scientists do not agree.",None,.45,True),
 ("geo","W","In 2017, geologists studied the fallen roofs and pillars. Maybe an earthquake, they said.","In twenty seventeen, geologists studied the fallen roofs and pillars. Maybe an earthquake, they said.",.4),
 ("but","W","Other researchers said no. Many walls still stand, in neat lines.",None,.35),
 ("rec","W","No big earthquake is on record for that year. And people took away the doors and windows.",None,.4),
 ("right","I","So who is right?",None,.3),
 ("three","Y","Nobody is sure. Hard taxes, dry wells, shaking ground. Maybe more than one.",None,.45),
 ("slow","Y","And maybe they left slowly, family by family. Later, the story made it one night.",None,.45),
 ("ghost","I","But people say it has ghosts!",None,.3),
 ("fam","W","No ghosts. Just families who had to go, and began again somewhere new.",None,.6),
 ("ask","I","What do you think emptied the village? Tell us!",None,.45),
 ("tom","W","Tomorrow: a road in Ladakh, where cars seem to roll uphill, all by themselves.","Tomorrow... a road in Ladakh, where cars seem to roll uphill, all by themselves.",.7)],
 scenes=[("hook3","q"),("geo","geo"),("lines","but"),("taken","rec"),("three","right"),("slow","slow"),("dawn","fam"),("end3","ask")],
 moods=dict(hook3="tension",geo="mystery",lines="mystery",taken="calm",three="wonder",slow="calm",dawn="wonder",end3="wonder"),
 cues=lambda g,s,T:[("boom",.1,.9),("crack",.3),("crack",1.3,.7,.3),("whoosh",s["geo"],.5),("pop",g["geo"]["t0"]+.4),("crack",g["geo"]["t1"]-1.5,.6),("whoosh",s["lines"],.5),("stamp",g["but"]["t0"]+1.2,.7),("ding",g["but"]["t1"]-.9,.7),("pop",g["rec"]["t0"]+.3),("whoosh",g["rec"]["t1"]-2.2,.6,.3,1.4),("pop",g["right"]["t0"]),("stamp",g["three"]["t0"]+1.5,.6),("stamp",g["three"]["t0"]+2.5,.6),("stamp",g["three"]["t0"]+3.5,.6),("wind",s["slow"],.6,0,6)]+[("step",s["slow"]+.6+k*.42,.5,(-.2,.2)[k%2]) for k in range(13)]+[("pop",g["ghost"]["t0"]),("bells",g["fam"]["t0"]+1.2,.8),("ding",g["fam"]["t1"]-.9,.6),("pop",g["ask"]["t0"]),("sting",g["tom"]["t0"]+.1,.7),("whoosh",g["tom"]["t0"]+1.8,.7,0,1.6)]),
}
CAPTIONS={
1:"What if a whole village left in just one night? 🏜️ This one is real: Kuldhara, in the desert of Rajasthan. Part 1 of 3. What do you think happened?\n\n#whatif #whyso #kuldhara #jaisalmer #rajasthan #indianhistory #mystery",
2:"If everyone left in one night, who were these 37 people? 🤔 Part 2 of 3. Part 3 is out this evening!\n\n#whatif #whyso #kuldhara #jaisalmer #rajasthan #indianhistory #mystery",
3:"Hard taxes, dry wells, or shaking ground? 🏚️ Experts still do not agree about Kuldhara. Part 3 of 3. What do you think happened?\n\nBased on a historian's survey of the site (1995) and two papers in Current Science that disagree with each other.\n\n#whatif #whyso #kuldhara #jaisalmer #rajasthan #indianhistory #mystery"}
COVER={1:2400,2:2600,3:2600}  # cover frame for Instagram, in milliseconds: title complete, eyes open
