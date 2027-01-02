# What if Abhimanyu knew the way out? One full film, serious, film style. An imagined turn in the Mahabharata, told with respect.
# (First made in three parts on 2 January 2027, commit 5086725. This is the same story in one film: same drawings, best lines, no part cards.)
# ONE CHANGE: Subhadra stays awake, so the unborn Abhimanyu hears the whole secret of the Chakravyuha.
# THEN: he comes out alive, and his father holds him. WRONG: the gap he opened never closed, the king is taken, the war is lost at the dice.
# WORST: the one who knew the way out is the one who can never leave, and his mother once more tells him the way out, through a wall.
# TEST (delete the "what if"): nothing is left, because every scene after the first 20 seconds depends on it. Passed.
#
# SOURCES for the "why so" fact (checked on 2 Jan 2027). Mahabharata, Book 7, Drona Parva, section 33, K. M. Ganguli translation of Vyasa:
# - Abhimanyu: "I have been taught by my father the method of (penetrating and) smiting this kind of array. I shall not be able, however, to come out
#   if any kind of danger overtakes me." Yudhishthira and Bhima promise to follow him in, and he goes.
#   https://sacred-texts.com/hin/m07/m07033.htm   https://mahabharataonline.com/translation/mahabharata_07033.php   https://www.vyasaonline.com/?p=26634
# - THE WOMB STORY IS NOT IN THAT SECTION: it only says his father taught him. https://en.wikipedia.org/wiki/Abhimanyu calls the womb story "a later folklore".
#   So the film says "in the story many of us heard" for the womb, and "in Vyasa's Mahabharata" only for his own words.
# What the Kauravas really wanted (so the taken king, the dice and the forest are not pulled out of the air): Drona Parva, section 12.
#   Duryodhana wants Yudhishthira alive, to beat him at dice again and send the Pandavas back to the woods; Drona says it can be done only when Arjuna is drawn away.
#   https://www.sacred-texts.com/hin/m07/m07012.htm   https://mahabharataonline.com/translation/mahabharata_07012.php
# "Sixteen years": Adi Parva, section 67.
SERIES="What if Abhimanyu knew the way out?"; FILE="What if Abhimanyu knew the way out"; SINGLE=True; ALIGN="near"
# line: id, speaker (E storyteller, AB Abhimanyu, DU Duryodhana, KU Subhadra), caption, spoken text, gap after, True = no caption (title shows it)
PARTS={
1:dict(lines=[
 ("q","E","One boy comes out alive. And the whole war is lost.",None,.6,True),
 ("sec","E","One night, Arjuna tells Subhadra how to break the Chakravyuha.","One night, {Arjuna} tells {Subhadra} how to break the {Chakravyuha}.",.4),
 ("ring","E","A wheel of soldiers. Ring inside ring.",None,.5),
 ("sleep","E","In the story many of us heard, she falls asleep. And the child in her womb hears only the way in.",None,.6),
 ("wake","E","But what if she stayed awake?",None,.8),
 ("war","E","Sixteen years later, the wheel comes. And Arjuna is far away.","Sixteen years later, the wheel comes. And {Arjuna} is far away.",.45),
 ("know","AB","I know the way in. And I know the way out.",None,.45),
 ("in","E","He breaks through. Behind him, the gap slams shut. He is alone.",None,.5),
 ("die","E","In the story we know, he dies here.",None,.5),
 ("out","E","This time, he turns. He finds the way out. He is alive.",None,.7),
 ("sun","E","At sunset, Arjuna comes home. And his son runs into his arms.","At sunset, {Arjuna} comes home. And his son runs into his arms.",.8),
 ("kri","E","Only Krishna is silent. He looks at the empty throne.","Only {Krishna} is silent. He looks at the empty throne.",.5),
 ("gap","E","The gap Abhimanyu opened never closed. The enemy came through it.","The gap {Abhimanyu} opened never closed. The enemy came through it.",.4),
 ("take","E","They took King Yudhishthira. Alive.","They took King {Yudhishthira}. Alive.",.6),
 ("bow","E","To save their king, the brothers put down their bows.",None,.5),
 ("dice","E","And Duryodhana brings out the dice. One more game.","And {Duryodhana} brings out the dice. One more game.",.55),
 ("lose","E","They lose everything. Again.",None,.5),
 ("boy","DU","Go to the forest, all of you. But the boy stays.",None,.8),
 ("walk","E","His family walks into the forest. And Duryodhana builds a new wheel. Of stone.","His family walks into the forest. And {Duryodhana} builds a new wheel. Of stone.",.5),
 ("iron","E","The boy who knew the way out can never leave.",None,.6),
 ("year","E","Years pass. Then one night, through the wall, he hears a voice.",None,.55),
 ("voi","KU","Stay awake, my son. I will tell you the way out.",None,.8),
 ("why","E","Why so? In Vyasa's Mahabharata, Abhimanyu says this himself.","Why so? In {Vyasa's} {Mahabharata}, {Abhimanyu} says this himself.",.35),
 ("self","AB","My father taught me to break in. In danger, I cannot come out.",None,.5),
 ("brave","E","He knew. And he went in anyway.",None,.7),
 ("ask","E","If you knew the price, would you come out? Or stay inside?",None,1.1)],
 scenes=[("hook","q"),("secret","sec"),("lamps","ring"),("asleep","sleep"),("awake","wake"),("comes","war"),("face","know"),("breakin","in"),("grey","die"),("outside","out"),("home","sun"),("silent","kri"),("gap","gap"),("taken","take"),("bows","bow"),("dice","dice"),("lost","lose"),("stays","boy"),("walk","walk"),("cell","iron"),("years","year"),("voice","voi"),("why","why"),("self","self"),("anyway","brave"),("ask","ask")],
 moods=dict(hook="e_open",secret="e_krishna",lamps="e_krishna",asleep="e_sad",awake="e_rise",comes="e_war",face="e_war",breakin="e_war",grey="e_sad",outside="e_glory",home="e_glory",silent="e_twist",gap="e_war",taken="e_war",bows="e_sad",dice="e_twist",lost="e_sad",stays="e_twist",walk="e_sad",cell="e_sad",years="e_sad",voice="e_krishna",why="e_krishna",self="e_krishna",anyway="e_open",ask="e_open"),
 cues=lambda g,s,T,W:[("boom",.05,1),("wind",0,.7,0,4),("boom",W("q",5),1.1),("whoosh",s["secret"]-.1,.5),("wind",s["secret"],.3,0,5),("low",W("sec",5),.5),("whoosh",s["lamps"]+.1,.5),("boom",W("ring",0)+.5,.8),("whoosh",W("ring",4)-.1,.6),
  ("low",W("sleep",7),.5),("heart",W("sleep",12),.8,0,2.2),("heart",s["awake"]+.1,.9,0,1.2),("boom",W("wake",5),1.3),("whoosh",W("wake",5)-.1,1,0,1.1),
  ("boom",s["comes"]+.1,.9),("wind",s["comes"],.6,0,5),("whoosh",W("war",6)-.1,.6,.4,1.2),("heart",s["face"]+.1,.7,0,3),("boom",W("know",5),.6)]+[("step",s["breakin"]+k*.2,.5,(-.3,.1)[k%2]) for k in range(8)]+[
  ("whoosh",W("in",0),.9,-.3,.9),("crack",W("in",1)+.1,.8),("stamp",W("in",7),1.2),("boom",W("in",7),1),("heart",W("in",9),.9,0,1.8),
  ("boom",s["grey"]+.05,.7),("whoosh",s["grey"]+.5,.7,-.4,1),("whoosh",s["grey"]+1.3,.7,.4,1),("whoosh",W("out",2),.7),("whoosh",W("out",4),.7,.3,1.2),("boom",W("out",10),1.2),
  ("step",W("sun",0)+.2,.8),("step",W("sun",0)+.75,.8),("whoosh",W("sun",8)-.1,.5),("heart",W("sun",9),.6,0,2),("low",W("kri",0)+.3,.5),("wind",W("kri",4),.5,0,3.2),("boom",W("kri",8),.8),
  ("boom",s["gap"]+.1,1),("wind",s["gap"],.6,0,3),("boom",W("gap",4),.9),("whoosh",W("gap",6),.9,0,1.2)]+[("step",W("gap",7)+k*.17,.8,(-.3,.3)[k%2]) for k in range(9)]+[
  ("whoosh",s["taken"]+.3,.7,-.4,1),("whoosh",s["taken"]+.8,.7,.4,1),("stamp",W("take",4),1.1),("boom",W("take",4),1.1)]+[("crack",W("bow",5)+k*.42,.55,(-.3,.3,-.1,.2)[k]) for k in range(4)]+[("boom",W("bow",5)+1.68,.8),
  ("whoosh",W("dice",5)-.1,.7),("crack",W("dice",6)+.35,.6),("crack",W("dice",6)+.65,.5),("boom",W("lose",2),1),("boom",W("lose",3),.9),("heart",s["stays"]+.2,.8,0,3),("boom",W("boy",10),1.2),
  ("wind",s["walk"],.9,0,3)]+[("step",s["walk"]+.3+k*.4,.6,(-.2,.2)[k%2]) for k in range(5)]+[("stamp",W("walk",6)+.1+k*.4,1,(-.2,.2)[k%2]) for k in range(5)]+[
  ("stamp",s["cell"]+.1,.9),("wind",s["cell"],.5,0,4),("boom",W("iron",8),.9),("wind",s["years"],.6,0,5)]+[("tick",s["years"]+.35+k*.22,.5,0,.13) for k in range(4)]+[("heart",W("year",9),.6,0,1.8),("low",W("voi",4),.4),("bells",W("voi",9),.35),
  ("boom",s["why"]+.2,.6),("whoosh",s["why"],.5),("wind",s["anyway"],.7,0,4),("boom",s["anyway"]+.1,.9),("step",W("brave",3),.9),("step",W("brave",4)+.2,.9),("boom",W("brave",6),.9),
  ("boom",s["ask"]+.1,.8),("boom",W("ask",7),.9),("boom",W("ask",10),1.1)])}
CAPTIONS={1:"What if Abhimanyu knew the way OUT of the Chakravyuha? 🌀 One night, his mother stays awake. He comes home alive... and that is how the war is lost.\n\nThe real part: in Vyasa's Mahabharata (Drona Parva, section 33), Abhimanyu says it himself. His father taught him to break in, but in danger he cannot come out. He knew it, and he still went in. The story of hearing the secret in the womb comes from later tellings.\n\nIf you knew the price, would you come out, or stay inside? Tell us 👇\n\n#whatif #whyso #mahabharata #mahabharat #abhimanyu #chakravyuha #arjuna #subhadra #itihasa #animatedstory"}
COVER={1:1500}
