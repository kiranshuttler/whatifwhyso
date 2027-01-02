# One full film. An imagined turn in the Mahabharata, told with respect. Draupadi's humiliation is never shown.
# Real facts: Sabha Parva 57 and 58 (Ganguli): Yudhishthira does not want to gamble but has vowed never to refuse a challenge.
#   Vana Parva 36 and 37: in the forest Vyasa tells Yudhishthira to send Arjuna to win the weapons of the gods; 38 to 41: he gets them. Vana Parva 145 to 150: Bhima meets Hanuman.
#   Dice that never lose: the popular version of Shakuni's skill and deceit.
SERIES="What if Yudhishthira refused the dice?"; FILE="What if Yudhishthira refused the dice"; SINGLE=True; ALIGN="near"
PARTS={
1:dict(lines=[
 ("q","E","One small word could have saved the Pandavas. No.","One small word could have saved the {Pandavas}. No.",.5,True),
 ("inv","E","Duryodhana calls Yudhishthira for a game of dice. Shakuni is waiting, with dice that never lose.","{Duryodhana} calls {Yudhishthira} for a game of dice. {Shakuni} is waiting, with dice that never lose.",.45),
 ("sh","SH","Come, my king. Just one game.",None,.5),
 ("know","E","We know what happened. He played. He lost his kingdom, his brothers, even Draupadi.","We know what happened. He played. He lost his kingdom, his brothers, even {Draupadi}.",.7),
 ("if","E","But what if he stood up, and said no?",None,.5),
 ("no","YU","No. I will not play.",None,.8),
 ("happy","E","No insult. No exile. Draupadi smiles in her palace. Indraprastha shines.","No insult. No exile. {Draupadi} smiles in her palace. {Indraprastha} shines.",.6),
 ("years","E","Thirteen easy years go by. Arjuna's bow gathers dust. Bhima grows slow.","Thirteen easy years go by. {Arjuna's} bow gathers dust. {Bhima} grows slow.",.5),
 ("but","E","But Duryodhana never stopped preparing.","But {Duryodhana} never stopped preparing.",.6),
 ("atk","E","One night, his army is at the gates. Bhishma. Drona. Karna. All of them.","One night, his army is at the gates. {Bhishma}. {Drona}. {Karna}. All of them.",.5),
 ("bow","E","Arjuna lifts his bow. But he has no divine weapons. He never went to the Himalayas to earn them.","{Arjuna} lifts his bow. But he has no divine weapons. He never went to the {Himalayas} to earn them.",.5),
 ("hnm","E","Bhima calls out to Hanuman. But they never met.","{Bhima} calls out to {Hanuman}. But they never met.",.6),
 ("fall","E","By sunrise, Indraprastha has fallen.","By sunrise, {Indraprastha} has fallen.",1.0),
 ("why","E","Why so? Because in the Mahabharata, it was in the forest that Arjuna won his divine weapons, and Bhima met Hanuman.","Why so? Because in the {Mahabharata}, it was in the forest that {Arjuna} won his divine weapons, and {Bhima} met {Hanuman}.",.5),
 ("strong","E","That pain made them strong enough to win.",None,.7),
 ("ask","E","So tell me. Should he have said no?",None,1.2)],
 scenes=[("hook","q"),("invite","inv"),("shakuni","sh"),("lost","know"),("stand","if"),("no","no"),("happy","happy"),("years","years"),("prepare","but"),("attack","atk"),("weak","bow"),("bhima","hnm"),("fallen","fall"),("why","why"),("strong","strong"),("end","ask")],
 moods=dict(hook="e_open",invite="e_twist",shakuni="e_twist",lost="e_sad",stand="e_rise",no="e_rise",happy="e_glory",years="e_krishna",prepare="e_twist",attack="e_war",weak="e_war",bhima="e_sad",fallen="e_sad",why="e_krishna",strong="e_glory",end="e_open"),
 cues=lambda g,s,T,W:[("boom",.05,1),("wind",0,.6,0,4),("crack",.5,.5),("crack",.72,.4),("whoosh",s["invite"]-.1,.6),("low",W("inv",8),.7),("crack",g["sh"]["t0"]+.4,.35),("crack",g["sh"]["t0"]+.55,.3),
  ("crack",W("know",5)+.1,.8),("crack",W("know",5)+.3,.6),("boom",W("know",9),.8),("boom",W("know",11),.8),("boom",W("know",13),1.1),("heart",s["stand"],.8,0,2.2),("boom",W("if",4),.9),("boom",g["no"]["t0"],1.4),("whoosh",g["no"]["t0"]-.15,1,0,1.1),
  ("whoosh",s["happy"],.5),("whoosh",s["years"],.5,0,2),("wind",W("years",6),.4,0,2.4),("boom",s["prepare"]+.1,.9),("crack",s["prepare"]+.7,.5),("crack",s["prepare"]+1.5,.5),("boom",s["attack"]+.1,1)]+[("step",s["attack"]+.3+k*.42,.9,(-.4,.4)[k%2]) for k in range(7)]+[
  ("boom",W("atk",8),1),("boom",W("atk",9),1),("boom",W("atk",10),1.2),("whoosh",s["weak"]+.1,.7),("low",W("bow",4),.9),("wind",W("bow",12),.6,0,2.6),("heart",s["bhima"],.6,0,2),("low",W("hnm",5),.8),("boom",s["fallen"]+.1,1.3),("wind",s["fallen"],.9,0,4),
  ("boom",s["why"]+.2,.6),("whoosh",W("why",12)-.1,.8),("boom",W("why",12),.7),("whoosh",W("why",18)-.1,.8),("boom",W("why",18),.8),("boom",s["strong"]+.1,1),("crack",s["end"]+.3,.5),("boom",W("ask",6),1.1)])}
CAPTIONS={1:"What if Yudhishthira had refused the dice game? 🎲 No insult. No exile. Everyone is happy... until Duryodhana comes to the gates.\n\nThe real part: Yudhishthira did not want to play, but he had vowed never to refuse a challenge. And it was in the forest that Arjuna won his divine weapons and Bhima met Hanuman.\n\nShould he have said no? Tell us 👇\n\n#whatif #whyso #mahabharata #mahabharat #pandavas #yudhishthira #arjuna #draupadi #itihasa #animatedstory"}
COVER={1:2600}
