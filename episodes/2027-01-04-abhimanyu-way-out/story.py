# What if Abhimanyu knew the way out? Three parts, serious, film style. An imagined turn in the Mahabharata, told with respect.
# ONE CHANGE: Subhadra stays awake, so the unborn Abhimanyu hears the whole secret of the Chakravyuha.
# THEN: 1 he comes out alive. 2 the gap he opened stays open and King Yudhishthira is taken. 3 the war is lost, the dice come back, and the boy is kept.
# TWIST: the one who knew the way out is the one who can never leave, and his mother once more tells him the way out, through a wall.
# TEST (delete the "what if"): nothing is left, because every scene after the first minute depends on it. Passed.
#
# SOURCES for the real parts (read or checked 2 Jan 2027). Mahabharata = K. M. Ganguli translation of Vyasa, Book 7, Drona Parva:
# - Section 33: Abhimanyu says his father taught him to penetrate and smite this array, but "I shall not be able, however, to come out if any kind of danger overtakes me".
#   https://sacred-texts.com/hin/m07/m07033.htm and https://mahabharataonline.com/translation/mahabharata_07033.php
# - Section 12: Drona is to seize Yudhishthira alive once Arjuna is drawn away; Duryodhana plans to beat him at dice again and send the Pandavas back to the woods.
#   https://www.sacred-texts.com/hin/m07/m07012.htm   (so the capture, the dice and the forest in Part 2 are what the Kauravas really wanted)
# - Section 41: Jayadratha closes the path behind Abhimanyu and holds the others back. https://sacred-texts.com/hin/m07/m07040.htm
# - Section 73: Arjuna's vow after his son's death. https://www.ibiblio.org/sripedia/ebooks/mb/m07/m07070.htm
# - "Sixteen years": Adi Parva, section 67.
# - THE WOMB STORY IS NOT VYASA'S: section 33 only says his father taught him. Called later folklore or a popular retelling by
#   https://en.wikipedia.org/wiki/Abhimanyu and https://eternalraga.com/en/universe/abhimanyu . So the film says "the story many of us heard" and "the womb story came later".
# HEARING BEFORE BIRTH:
# - Kisilevsky and Hains: fetuses begin to respond to the mother's voice at 32 to 34 weeks. https://pubmed.ncbi.nlm.nih.gov/22213896/
# - Voegtline and others, 2013: near-term babies hear and respond to their mother's voice. https://pmc.ncbi.nlm.nih.gov/articles/PMC3858412
# - Granier-Deferre and others, 2011: a tune heard in weeks 35 to 37 was still known a month after birth. https://pmc.ncbi.nlm.nih.gov/articles/PMC3044162
# They hear voice and melody. Nobody has shown that they understand words, so the film says only "hear their mother's voice".
SERIES="What if Abhimanyu knew the way out?"; FILE="What if Abhimanyu knew the way out"; ALIGN="near"
# line: id, speaker (E storyteller, AB Abhimanyu, DU Duryodhana, KU Subhadra), caption, spoken text, gap after, True = no caption (title shows it)
W=lambda g,i,n:[x for ch in g[i]["chunks"] for x in ch][n][1]   # time of the n-th word
PARTS={
1:dict(lines=[
 ("q","E","What if Abhimanyu knew the way out?","What if {Abhimanyu} knew the way out?",.6,True),
 ("sec","E","One night, Arjuna tells Subhadra a secret of war. How to break the Chakravyuha.","One night, {Arjuna} tells {Subhadra} a secret of war. How to break the {Chakravyuha}.",.4),
 ("ring","E","A wheel of soldiers. Ring inside ring.",None,.5),
 ("sleep","E","In the story many of us heard, she falls asleep. And the child in her womb hears only the way in.",None,.6),
 ("wake","E","But what if she stayed awake?",None,.9),
 ("war","E","Sixteen years later, the wheel comes. And Arjuna is far away.","Sixteen years later, the wheel comes. And {Arjuna} is far away.",.5),
 ("know","AB","I know the way in. And I know the way out.",None,.5),
 ("in","E","He breaks through. Behind him, the gap slams shut. He is alone.",None,.6),
 ("die","E","In the story we know, he dies here.",None,.6),
 ("out","E","This time, he turns. He finds the way out. He is alive.",None,.8),
 ("back","E","Then he looks back. The gap he opened will not close.",None,1.0),
 ("next","E","Part two, coming today.",None,.5,True)],
 scenes=[("hook","q"),("secret","sec"),("lamps","ring"),("asleep","sleep"),("awake","wake"),("comes","war"),("face","know"),("breakin","in"),("grey","die"),("outside","out"),("gap","back"),("card2","next")],
 moods=dict(hook="e_open",secret="e_krishna",lamps="e_krishna",asleep="e_sad",awake="e_rise",comes="e_war",face="e_war",breakin="e_war",grey="e_twist",outside="e_glory",gap="e_twist",card2="e_twist"),
 cues=lambda g,s,T:[("boom",.05,1),("wind",0,.7,0,4),("whoosh",s["secret"]-.1,.5),("wind",s["secret"],.3,0,5),("low",g["sec"]["t0"]+2.6,.5),("whoosh",s["lamps"]+.1,.5),("boom",g["ring"]["t0"]+.5,.8),("whoosh",g["ring"]["t1"]-1.1,.6),
  ("low",g["sleep"]["t0"]+2.0,.5),("heart",g["sleep"]["t1"]-2.4,.8,0,2.2),("heart",s["awake"]+.1,.9,0,1.2),("boom",g["wake"]["t1"]-.45,1.3),("whoosh",g["wake"]["t1"]-.55,1,0,1.1),
  ("boom",s["comes"]+.1,.9),("wind",s["comes"],.6,0,5),("whoosh",g["war"]["t1"]-1.5,.6,.4,1.2),("heart",s["face"]+.1,.7,0,3),("boom",g["know"]["t0"]+1.5,.6),
  ("whoosh",g["in"]["t0"],.9,-.3,.9),("crack",g["in"]["t0"]+.55,.8),("whoosh",g["in"]["t0"]+1.5,.7,.3,.9),("stamp",g["in"]["t0"]+2.95,1.2),("boom",g["in"]["t0"]+2.95,1),("heart",g["in"]["t1"]-.9,.9,0,1.8),
  ("boom",s["grey"]+.05,.7),("whoosh",s["grey"]+.5,.7,-.4,1),("whoosh",s["grey"]+1.3,.7,.4,1),("whoosh",g["out"]["t0"]+.3,.7),("whoosh",g["out"]["t0"]+1.5,.7,.3,1.2),("boom",g["out"]["t1"]-.75,1.2),
  ("low",g["back"]["t0"]+.2,.6),("heart",g["back"]["t0"]+.8,.8,0,2.6),("boom",g["back"]["t1"]-.5,1),("boom",g["next"]["t0"]-.25,1.2)]+[("step",s["breakin"]+k*.2,.5,(-.3,.1)[k%2]) for k in range(12)]),
2:dict(lines=[
 ("q","E","Abhimanyu came out alive. And that is how they lost the war.","{Abhimanyu} came out alive. And that is how they lost the war.",.6,True),
 ("door","E","The gap is open. And Drona's whole army comes through it.","The gap is open. And {Drona's} whole army comes through it.",.45),
 ("want","E","They want one man. King Yudhishthira. Alive.","They want one man. King {Yudhishthira}. Alive.",.5),
 ("take","E","Nobody is left to guard him. The king is taken.",None,.7),
 ("sun","E","At sunset, Arjuna comes back. In the story we know, he finds his son dead. Tonight, he holds him.","At sunset, {Arjuna} comes back. In the story we know, he finds his son dead. Tonight, he holds him.",.8),
 ("kri","E","Only Krishna is silent. He is looking at the empty throne.","Only {Krishna} is silent. He is looking at the empty throne.",.6),
 ("bow","E","To save their king, the brothers put down their bows.",None,.6),
 ("dice","E","And Duryodhana brings out the dice. One more game.","And {Duryodhana} brings out the dice. One more game.",.7),
 ("lose","E","They lose everything. Again.",None,.7),
 ("boy","DU","Go to the forest, all of you. But the boy stays.",None,1.0),
 ("next","E","Part three, this evening.",None,.5,True)],
 scenes=[("hook2","q"),("pour","door"),("king1","want"),("taken","take"),("return","sun"),("silent","kri"),("bows","bow"),("dice","dice"),("lost","lose"),("stays","boy"),("card3","next")],
 moods=dict(hook2="e_open",pour="e_war",king1="e_war",taken="e_twist",**{"return":"e_sad"},silent="e_krishna",bows="e_sad",dice="e_twist",lost="e_sad",stays="e_twist",card3="e_twist"),
 cues=lambda g,s,T:[("boom",.05,1),("wind",0,.7,0,4.5),("boom",g["q"]["t1"]-.6,1.1),("whoosh",s["pour"],.9,0,1.2),("crack",g["door"]["t0"]+.5,.6),("heart",s["king1"]+.1,.8,0,3),("boom",g["want"]["t0"]+1.4,.8),("boom",g["want"]["t1"]-.5,.9),
  ("whoosh",g["take"]["t0"]+.6,.7,-.4,1),("whoosh",g["take"]["t0"]+1.2,.7,.4,1),("stamp",g["take"]["t1"]-.35,1.1),("boom",g["take"]["t1"]-.35,1),("wind",s["return"],.5,0,4),("step",g["sun"]["t0"]+.2,.9),("step",g["sun"]["t0"]+.75,.9),("step",g["sun"]["t0"]+1.3,.9),
  ("low",g["sun"]["t0"]+3.4,.7),("heart",g["sun"]["t1"]-1.6,.7,0,2.2),("low",g["kri"]["t0"]+.3,.5),("wind",g["kri"]["t0"]+1.5,.5,0,3.2),("boom",g["kri"]["t1"]-.6,.7)]+[("crack",g["bow"]["t0"]+1.1+k*.55,.55,(-.3,.3,-.1,.2)[k]) for k in range(4)]+[("boom",g["bow"]["t0"]+2.75,.8),
  ("whoosh",g["dice"]["t0"]+1.3,.7),("crack",g["dice"]["t0"]+2.0,.6),("crack",g["dice"]["t0"]+2.3,.5),("boom",g["lose"]["t0"]+.5,1),("boom",g["lose"]["t1"]-.35,.9),("heart",s["stays"]+.2,.8,0,4),("boom",g["boy"]["t1"]-.5,1.2),("boom",g["next"]["t0"]-.25,1.2)]),
3:dict(lines=[
 ("q","E","What do you do with a boy who knows the way out?",None,.6,True),
 ("let","AB","Let them go. I will stay.",None,.7),
 ("walk","E","His family walks into the forest. And Duryodhana builds a new wheel. Of stone.","His family walks into the forest. And {Duryodhana} builds a new wheel. Of stone.",.5),
 ("iron","E","The boy who knew the way out can never leave.",None,.6),
 ("year","E","Years pass. Then one night, through the wall, he hears a voice.",None,.6),
 ("voi","KU","Stay awake, my son. I will tell you the way out.",None,.8),
 ("why","E","Why so? In Vyasa's Mahabharata, Abhimanyu says this himself.","Why so? In {Vyasa's} {Mahabharata}, {Abhimanyu} says this himself.",.35),
 ("self","AB","My father taught me to break in. In danger, I cannot come out.",None,.5),
 ("real","E","The womb story came later. But in the last months before birth, babies can hear their mother's voice.",None,.5),
 ("ask","E","If you knew the price, would you come out? Or stay inside?",None,.8),
 ("tom","E","Tomorrow. What if nobody reminded Hanuman who he was?","Tomorrow. What if nobody reminded {Hanuman} who he was?",.5)],
 scenes=[("hook3","q"),("let","let"),("walk","walk"),("cell","iron"),("years","year"),("voice","voi"),("why","why"),("self","self"),("womb","real"),("ask","ask"),("teaser","tom")],
 moods=dict(hook3="e_twist",let="e_sad",walk="e_sad",cell="e_twist",years="e_sad",voice="e_krishna",why="e_krishna",self="e_krishna",womb="e_krishna",ask="e_open",teaser="e_open"),
 cues=lambda g,s,T:[("boom",.05,1),("heart",.3,.7,0,3),("boom",g["let"]["t0"]+1.1,.7),("wind",s["walk"],.9,0,3)]+[("step",s["walk"]+.3+k*.4,.6,(-.2,.2)[k%2]) for k in range(6)]+[("stamp",W(g,"walk",6)+.1+k*.4,1,(-.2,.2)[k%2]) for k in range(5)]+[("boom",g["walk"]["t1"]-.45,1.1),
  ("stamp",s["cell"]+.1,.9),("wind",s["cell"],.5,0,4),("boom",g["iron"]["t1"]-.5,.9),("wind",s["years"],.6,0,5)]+[("tick",s["years"]+.35+k*.22,.5,0,.13) for k in range(5)]+[("heart",g["year"]["t1"]-1.2,.6,0,1.8),("low",g["voi"]["t0"]+1.2,.4),("bells",g["voi"]["t1"]-.9,.35),
  ("boom",s["why"]+.2,.6),("whoosh",s["why"],.5),("whoosh",s["womb"],.5),("heart",g["real"]["t0"]+2.0,.55,0,4.6),("boom",s["ask"]+.1,.8),("boom",g["ask"]["t0"]+1.9,.8),("boom",g["ask"]["t1"]-.6,1),("wind",s["teaser"],.8,0,5),("boom",g["tom"]["t0"]+.1,.8),("boom",g["tom"]["t1"]-.3,.9)]),
}
CAPTIONS={
1:"What if Abhimanyu knew the way OUT of the Chakravyuha? 🌀 One night, one mother stays awake, and everything changes. Part 1 of 3.\n\nAn imagined story. Why will the gap not close? Tell us 👇\n\n#whatif #whyso #mahabharata #mahabharat #abhimanyu #chakravyuha #arjuna #subhadra #animatedstory",
2:"Abhimanyu came out alive. And that is how they lost the war. 🎲 Part 2 of 3. Part 3 is out this evening!\n\nImagined, but one thing is from the text: in the Drona Parva, the Kauravas really do plan to take Yudhishthira alive and beat him at dice again.\n\n#whatif #whyso #mahabharata #mahabharat #abhimanyu #yudhishthira #krishna #animatedstory",
3:"The boy who knew the way out can never leave. 🌙 Part 3 of 3.\n\nThe real part: in Vyasa's Mahabharata (Drona Parva, section 33), Abhimanyu says his father taught him to break in, but that in danger he cannot come out. The story of hearing it in the womb comes from later tellings. And in the last months before birth, babies really can hear their mother's voice.\n\nIf you knew the price, would you come out, or stay inside? Tell us 👇\n\n#whatif #whyso #mahabharata #mahabharat #abhimanyu #subhadra #chakravyuha #animatedstory"}
COVER={1:1500,2:2600,3:2000}  # cover frame for Instagram, in milliseconds: title complete
