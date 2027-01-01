# One full video, serious. An imagined turn in the Mahabharata, told with respect.
# Source for the real part: Mahabharata, Udyoga Parva, sections 140 and 141 (K. M. Ganguli translation, sacred-texts.com and mahabharataonline.com):
#   Krishna takes Karna on his chariot, tells him that he is Kunti's son and offers him the kingdom; the five brothers will clasp his feet.
#   Karna refuses, and says that if the kingdom became his he would certainly make it over to Duryodhana. He also says that the kingdom is already won by Yudhishthira and tells of a dream of defeat (143).
# The arena and the friendship with Duryodhana: Adi Parva, sections 138 and 139.
SERIES="What if Karna said yes?"; FILE="What if Karna said yes"; SINGLE=True; ALIGN="near"
PARTS={
1:dict(lines=[
 ("q","E","One word from Karna could have stopped the Mahabharata war.","One word from {Karna} could have stopped the {Mahabharata} war.",.55,True),
 ("car","E","Days before the battle, Krishna takes Karna on his chariot, and tells him a secret.","Days before the battle, {Krishna} takes {Karna} on his chariot, and tells him a secret.",.5),
 ("son","KR","You are Kunti's first son. The Pandavas are your brothers.","You are {Kunti's} first son. The {Pandavas} are your brothers.",.6),
 ("thr","KR","Come with me. The throne is yours.",None,.7),
 ("no","E","In the story we know, Karna says no.","In the story we know, {Karna} says no.",.7),
 ("yes","E","But what if he said yes?",None,.9),
 ("camp","E","He walks into the Pandava camp. Arjuna raises his bow.","He walks into the {Pandava} camp. {Arjuna} raises his bow.",.45),
 ("eld","KR","Arjuna. He is your eldest brother.","{Arjuna}. He is your eldest brother.",.6),
 ("fall","E","The bow falls. And five brothers bend to touch his feet.",None,.5),
 ("kun","E","And Kunti says the word she had hidden all his life.","And {Kunti} says the word she had hidden all his life.",.45),
 ("word","KU","My son.",None,.8),
 ("king","E","Karna is king. The war never begins.","{Karna} is king. The war never begins.",.45),
 ("live","E","Bhishma lives. Drona lives. And young Abhimanyu comes home.","{Bhishma} lives. {Drona} lives. And young {Abhimanyu} comes home.",.9),
 ("night","E","But that night, the new king cannot sleep.",None,.5),
 ("mem","E","He remembers the day a whole arena laughed at him, and one man called him friend.",None,.5),
 ("dur","E","Duryodhana. Now, he sits alone.","{Duryodhana}. Now, he sits alone.",.9),
 ("twist","E","So at sunrise, Karna takes off the crown, and gives it to Duryodhana.","So at sunrise, {Karna} takes off the crown, and gives it to {Duryodhana}.",.7),
 ("lose","E","No war. No arrows. And the Pandavas lose everything.","No war. No arrows. And the {Pandavas} lose everything.",.8),
 ("why","E","Why so? Because in the Mahabharata, Karna tells Krishna this himself.","Why so? Because in the {Mahabharata}, {Karna} tells {Krishna} this himself.",.4),
 ("give","KA","If the kingdom comes to me, I will give it to Duryodhana.","If the kingdom comes to me, I will give it to {Duryodhana}.",.6),
 ("knew","E","He knew his side would lose. He chose his friend anyway.",None,.7),
 ("ask","E","Was Karna right? Or was he wrong?","Was {Karna} right? Or was he wrong?",1.0)],
 scenes=[("hook","q"),("chariot","car"),("krishna","son"),("throne","thr"),("no","no"),("yes","yes"),("camp","camp"),("brother","eld"),("feet","fall"),("mother","kun"),("king","king"),("alive","live"),("night","night"),("arena","mem"),("alone","dur"),("give","twist"),("exile","lose"),("why","why"),("wheel","knew"),("end","ask")],
 moods=dict(hook="e_open",chariot="e_krishna",krishna="e_krishna",throne="e_krishna",no="e_twist",yes="e_rise",camp="e_war",brother="e_war",feet="e_glory",mother="e_sad",king="e_glory",alive="e_glory",night="e_sad",arena="e_sad",alone="e_twist",give="e_twist",exile="e_sad",why="e_krishna",wheel="e_open",end="e_open"),
 cues=lambda g,s,T:[("boom",.05,1),("wind",0,.7,0,4.2),("whoosh",s["chariot"]-.1,.6),("wind",s["chariot"],.4,0,5.5)]+[("step",s["chariot"]+.2+k*.21,.45,(-.3,.1)[k%2]) for k in range(26)]+[
  ("boom",g["son"]["t0"]+1.9,.8),("heart",g["son"]["t0"]+2.0,.8,0,2.6),("low",g["thr"]["t0"]+1.3,.5),("boom",s["no"]+.05,.7),("whoosh",s["no"]+.5,.8,-.4,1),("whoosh",s["no"]+1.2,.8,.4,1),("stamp",g["no"]["t1"]-.45,1),
  ("heart",s["yes"]+.1,.9,0,1.2),("boom",g["yes"]["t1"]-.4,1.3),("whoosh",g["yes"]["t1"]-.5,1,0,1.1),("step",g["camp"]["t0"]+.2,1),("step",g["camp"]["t0"]+.75,1),("step",g["camp"]["t0"]+1.3,1),("whoosh",g["camp"]["t0"]+2.0,.9),("crack",g["camp"]["t0"]+2.7,.35),
  ("heart",s["brother"],.7,0,2.4),("boom",g["eld"]["t0"]+1.5,.7),("whoosh",s["feet"]+.1,.5,0,.8),("crack",g["fall"]["t0"]+.85,.9),("boom",g["fall"]["t0"]+.85,1),("low",g["word"]["t0"]+.5,.7),
  ("boom",g["king"]["t0"]+.95,1),("wind",s["night"],.5,0,3),("wind",s["arena"],.4,0,3),("step",g["mem"]["t0"]+2.6,.8,.3),("step",g["mem"]["t0"]+3.1,.8,.2),("boom",g["dur"]["t0"],.8),("heart",s["give"]+.2,.6,0,4.4),("boom",g["twist"]["t1"]-.7,1.3),
  ("boom",g["lose"]["t0"]+1.6,.8),("wind",s["exile"],.9,0,5),("boom",s["why"]+.2,.6),("boom",s["wheel"]+.1,.9),("wind",s["wheel"],.6,0,8),("boom",g["ask"]["t0"]+.75,.9),("boom",g["ask"]["t1"]-.4,1.1)])}
CAPTIONS={1:"What if Karna had said YES to Krishna? 🌅 One word could have stopped the Mahabharata war. But at what price?\n\nThe real part: in the Udyoga Parva, Karna tells Krishna that if the kingdom came to him, he would give it to Duryodhana.\n\nWas Karna right or wrong? Tell us 👇\n\n#whatif #whyso #mahabharata #mahabharat #karna #krishna #arjuna #itihasa #animatedstory"}
COVER={1:2600}
