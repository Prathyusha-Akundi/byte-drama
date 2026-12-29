"""Builds 05-script-its-okay.md. Rows are (seconds, picture, voice, sound). Timestamps are calculated."""
import re
S=[]
def ch(title,form,rows,q=""): S.append((title,form,rows,q))
_="none"
ch("1. Hook","six windows, one lie",[
(3,"Night. One lit window. Divya, phone at her ear, dinner in front of her, smiling too hard",'DIVYA: "It\'s okay!"',"Soft guitar"),
(12,'Pull back, window by window, faster each time. Sameer at his phone. Meera at her front door with guests. Nikita at a crowded table. Kavita putting on earrings for a date, phone at her ear. Tanvi under a blanket, phone at her ear. Same smile on all of them','SAMEER: "It\'s okay, bro." MEERA: "It\'s okay, she\'s shy." NIKITA: "It\'s okay, Aunty." KAVITA: "It\'s okay, Ma, just a work dinner." TANVI: "It\'s okay, tell me."','One guitar note on each okay, climbing'),
(6,"The whole building, six yellow windows in the dark, three on each side. The guitar stops",'N: "It\'s nine o\'clock. Six people in this building just said \'it\'s okay\'."',"Silence, then crickets"),
(3,"Hold on the six smiles",'N: "Thing is... none of them wanted to."',"Crickets"),
(6,"The camera climbs the building. The six smiles drop, one after another, and each window dims",'N: "They wanted to say no. They just couldn\'t, because they\'ve never set any boundaries."',"The same guitar notes, coming back down"),
(8,"The whole building again, waiting",'N: "So let\'s see what life is like for them without boundaries. And then, what changes once they have some."',"One low guitar note"),
],"what does it cost them, and what changes?")
ch("2. Why they say it","fast and warm",[
(7,"Back to the smiles. People beam, pat a shoulder, send hearts. The first dark ink seeps in at the edges of the windows",'N: "To be fair, it does work. You say \'it\'s okay\', and everyone thinks you\'re so sweet."','Music warms'),
(5,'The same people, imagined, frowning with folded arms','N: "And no just feels rude, doesn\'t it? Kind of selfish."','Music stumbles'),
(6,'The ink keeps coming. Push in to Divya. A small scribbled knot in her stomach. Painted on the stairwell wall, ground floor: NOTICE','N: "But then your stomach does this."','Music thins, one wooden knock'),
(4,"Divya's phone lights up again. Her son Ishaan sees it and quietly puts his spoon down. He knows",'none','Buzz, spoon on steel'),
],"what will she say this time?")
RW="**REWIND.** Pencil lines undo themselves, the ink pours backwards, the colours come back"
ch("3. Time: Divya's dinner","one call, one rewind",[
(6,"Divya, her husband and small son Ishaan at the table. Hot dal, steam rising. TIME",'BOSS: "Divya, quick one. Two minutes?"',"Steel plates"),
(3,"The smile from the hook",'DIVYA: "It\'s okay!"',"One guitar note"),
(9,"Dark ink seeps out of the phone, across the wall and the table. The steam stops. The clock spins. Ishaan falls asleep next to his plate. She's still on the call",'N: "It was not two minutes."',"Clock, speeding up"),
(4,"She finally puts the phone down. Cold dal. A sleeping boy. Ink everywhere",_,"Silence"),
(5,RW+". Ishaan sits up, the steam rises again. It stops dead on Divya, phone at her ear, mouth just opening to say it's okay",'N: "Okay, wait. Let\'s go back."',"Tape rewind, played on pencil and guitar"),
(7,"She closes her mouth. Looks at Ishaan. Then, on her words, a coral stem shoots up between her and the ink",'DIVYA: "I\'m having dinner. I\'ll look at it first thing tomorrow morning."','Clean coral stroke, growing leaves'),
(3,"The ink stops at the stem. A beat",'BOSS: "Okay. Tomorrow is fine."','Phone voice, click'),
(7,"The stem curls over her into a flowering vine, open on her family's side. The ink drains away. Phone face down. She eats, and the dal is hot",'N: "That\'s a boundary. She just told him what she\'s going to do."','Flowers opening, spoon on steel'),
(6,"Up and across to the next lit window. Sameer is eating too: instant noodles, out of the pan",'N: "And upstairs, it\'s noodles for dinner. It\'s been noodles since March, actually."',"Fork on pan"),
],"what happened in March?")
ch("4. Material: Sameer's five thousand","a phone screen comedy, one rewind",[
(8,'Sameer scrolling. Vicky in Goa. Vicky on a jet ski. Vicky with a lobster','N: "In March he lent his friend Vicky five thousand rupees. And this is Vicky... in Goa."','Pop, pop, pop'),
(5,'He opens the chat. His own message from April, still unanswered, two blue ticks. MATERIAL','SAMEER: "Bro, when will you return my five thousand?"','Quiet'),
(8,'A new voice note lands right under it. Vicky, in sunglasses, very sincere','VICKY: "Bro, can you please lend me two thousand more? Next month I\'ll repay you, pakka."','Ping, waves behind the voice'),
(4,"The smile from the hook. He sends the money",'SAMEER: "It\'s okay, bro."',"One guitar note, coins"),
(7,"Ink leaks out of the phone and into his pan of noodles. A new photo arrives: Vicky, with two lobsters",'N: "So now it\'s seven thousand. And a second lobster."',"Pop"),
(4,RW+". The second lobster disappears. It stops with his thumb over Send, the words it's okay, bro typed but not sent",_,"Rewind"),
(8,'He deletes it. Types a long angry paragraph. Deletes that too. Stairwell, first floor: NAME','N: "So what\'s actually bothering him? He\'s fine helping Vicky. He\'s just not fine paying for the lobster."','Fast taps, delete, knock'),
(5,'He types one line and sends it. The stem shoots up beside the phone','SAMEER: "Bro, I can\'t lend you any more money."','Coral stroke, send'),
(6,'Vicky, on a beach chair, sits up','VICKY: "Seriously? For two thousand rupees?" SAMEER: "Seven, bro. But yes."','Waves'),
(6,"The vine grows round him, marigolds opening. Typing... stops. Typing... stops. He's watching the dots and doesn't see the flowers",_,"Fridge hum"),
(7,'He puts the phone down, screen up, and looks at his noodles','N: "This one\'s hard, by the way. I\'d start with something small. Like, your charger."','Soft note'),
(5,'The dots are still going. From the flat below, somebody shouts happily','UNCLE: "Where is my hug?"','Muffled party'),
],"has he lost Vicky, and who is being told to hug?")
ch("5. Physical: Anu's namaste","seen from a child's height, one rewind",[
(6,"Low angle: knees, saris, shoes. Guests leaving at Meera's front door. Anu, six, behind her mother's leg. A huge, cheerful uncle opens his arms. PHYSICAL",'UNCLE: "Come, come! Big hug!"',"Party noise"),
(5,"Meera laughs it off, the smile from the hook. A guest gives Anu a little push",'MEERA: "It\'s okay, she\'s shy." GUEST: "Go, na."',"One guitar note"),
(7,"He hugs her. Ink spreads over the floor and up her small shoes. Anu, stiff as a board, looks at her mother over his shoulder",'N: "Nobody asked her."',"Everything goes underwater"),
(4,RW+". It stops on Meera, mouth just opening to say it's okay, the uncle's arms still wide",_,"Rewind"),
(6,"She doesn't say it. She sees Anu's hand gripping her dupatta. She lifts the guest's hand off Anu's back and nods to her: you decide",_,"Noise fades"),
(7,"Anu steps back half a pace. Her hands come together. The stem shoots up between her and the uncle. Stairwell, second floor: SAY",'ANU: "I\'ll do namaste."',"Quiet, coral stroke, knock"),
(6,"Uncle, arms still out. Meera puts a hand on Anu's shoulder",'UNCLE: "Arre, just one!" MEERA: "She said namaste."',"Quiet"),
(7,"A small vine, exactly Anu's height, full of jasmine. Uncle folds his hands and bows so low his glasses fall off. Anu laughs",_,"Glasses on tile, laughter"),
(7,"Anu, hands still together, bows to the lift. To a shoe. A voice booms from upstairs",'N: "Her mum backed her up. I like that. And upstairs, somebody is..." AUNTY: "Twenty-nine already!"',"Lift bell, thump"),
],"what's going on upstairs?")
ch("6. Intellectual: Nikita and the question","one wide shot, one rewind",[
(5,"A packed family dinner. Aunty slides a drawing of a ring across the table to Nikita. INTELLECTUAL",'AUNTY: "So when are you getting married?"',"Plates, chatter"),
(6,"Nikita starts to answer. A cousin gets there first. Laughter scribbles over her speech bubble",'NIKITA: "I actually think..." COUSIN: "She\'ll marry her laptop!"',"Laughter, scribble"),
(3,"The smile from the hook",'NIKITA: "It\'s okay, Aunty."',"One guitar note"),
(8,"Ink runs down the table from chair to chair until it reaches her plate. She looks smaller. Everyone else is talking",'N: "And she didn\'t say another word all evening."',"Chatter, far away"),
(4,RW+". It stops on Nikita, everyone laughing, her mouth just opening to say it's okay",_,"Rewind"),
(6,"She doesn't say it. She slides the ring back and points at Aunty's knee. The stem shoots up out of the table",'NIKITA: "I\'m not discussing that today. How\'s your knee, Aunty?"',"Coral stroke, paper sliding"),
(6,"The table goes quiet. A long, bad silence. Nikita nearly fills it. Doesn't. Stairwell, third floor: STAY",_,"One spoon, knock"),
(5,"Aunty is offended, and turns her chair away",'AUNTY: "Fine. Don\'t tell me." NIKITA: "Okay, Aunty."',"Chair scrape"),
(7,"Then, very slowly, Aunty's chair turns back. She points at her knee through the open side of the vine. Lotuses open",'AUNTY: "...The left one."',"Spoons, then chair scrape"),
(5,"The bowls are empty. The whole table is leaning over the knee",'N: "Nobody\'s said a word about marriage for eleven minutes."',"Clock, chatter"),
(5,"A scooter light sweeps across the building. The table noise fades out completely",'N: "Oh, and Kavita\'s back. From her \'work dinner\'."',"Scooter, then almost nothing"),
],"what really happened on that date?")
ch("7. Sexual: Kavita and Arjun","one front door, one rewind. No music",[
(8,"Kavita's front door, one warm light. Kavita and Arjun, dressed up, still laughing at something. He thinks tonight is the night. SEXUAL",'ARJUN: "This was so nice. So... shall I come in?"',"Night, crickets"),
(4,"She doesn't want him to. The smile from the hook",'KAVITA: "Um... it\'s okay. Come."',"One guitar note"),
(9,"Her sofa. He shifts closer. She moves away, still smiling. He shifts closer again. Ink spreads along the sofa towards her. No touching is shown",'N: "She\'s not comfortable. She\'s moved away twice now. He should\'ve noticed."',"Clock, sofa creak"),
(6,"She has run out of sofa. Close on her: the smile, hands tight around a cushion. The ink reaches her",_,"Clock stops"),
(5,RW+". Slowly this time. It stops at the front door, on Kavita, about to say it's okay",_,"Rewind, very soft"),
(4,"She breathes out. Looks at him. The stem rises, thin and steady, along the doorstep",'KAVITA: "Not tonight."',"**All sound stops**"),
(4,"**The quietest second.** No camera move. Nothing is drawn",_,"Silence"),
(4,"He's puzzled, not angry",'ARJUN: "Oh. I thought tonight..."',"Silence"),
(4,"Her old smile starts to come up. It stops. She shakes her head, kindly",'KAVITA: "I know. Not tonight."',"Silence"),
(5,"He takes a second. Then he nods, and means it. Steps back",'ARJUN: "Okay. Goodnight."',"Footsteps"),
(7,"He's at the stairs. She closes the door by its only handle, on her side",'KAVITA: "Text me when you reach!" N: "She didn\'t have to give him a reason."',"Door, latch"),
(25,"The vine grows all the way round her door, one water lily for each line",'N: "A nice evening doesn\'t mean yes. And if she\'d said yes last week, that wouldn\'t count for tonight. She can change her mind whenever she wants, even if they were married. And going quiet, or smiling through it, isn\'t a yes either. If someone doesn\'t stop, that\'s on them. Never on her."',"Crickets"),
(9,"Along the corridor. Lights come on one by one. At the end a neighbour's door stands open, someone in it. Behind us, Kavita checks her phone. Nothing yet",'N: "And if someone won\'t listen to your no, you don\'t have to keep explaining. Get somewhere safe, and call someone you trust."',"Soft footsteps"),
(6,"Up to the top floor. The last lit window. Tanvi under her blanket, phone at her ear, eyes closing",'N: "One window left. And this one\'s tricky, because nobody\'s being mean."',"Faint crying on a phone"),
],"will he text, and what's wrong in the last window?")
ch("8. Emotional: Tanvi and Isha","one unbroken shot that rewinds",[
(5,"Tanvi listening. Beside the bed, seven mugs, one for each night. EMOTIONAL",'ISHA: "And then he just... he didn\'t even call back."',"Phone voice"),
(3,"The smile from the hook, very tired",'TANVI: "It\'s okay, tell me."',"One guitar note"),
(10,"Ink comes out of the phone, soft and green-black, and fills the bed to her chin. The window goes from night to sunrise. An eighth mug",'N: "Same breakup, seventh night. She hasn\'t slept properly all week. But how do you say that to a friend who\'s crying?"',"Clock, first birds"),
(4,RW+". The sun goes back down. It stops on Tanvi, about to say it's okay, tell me",_,"Rewind"),
(6,"She sits up instead",'TANVI: "Isha, wait. Tell me honestly. Are you safe?" ISHA: "Haan. Just sad."',"Clock stops"),
(8,"The stem grows slowly, a little unsteady",'TANVI: "I love you, but I can\'t tonight. Can we talk on Sunday? Properly?"',"Quiet"),
(5,"A long gap. Then the call ends",'ISHA: "...Okay."',"Line goes dead"),
(8,"Tanvi stares at the phone. Nearly calls back. Circles Sunday on the calendar instead, and switches off the light. Hibiscus on the vine, almost invisible in the dark. Stairwell, top floor: DO",_,"Pencil, switch, knock"),
(9,"Tanvi's window, dark",'N: "If Isha wasn\'t safe, Tanvi would\'ve stayed on and got help. But she\'s safe. She\'s just sad, and it\'s one in the morning."',"Crickets"),
(13,"The building, all six windows dark. One corridor light stays on",'N: "And if somebody\'s threatening you, or hurting you, please don\'t try to fix it with a sentence. Saying no can make it worse. Get help first, and get somewhere safe."',"Crickets"),
],"is Isha hurt, and has Vicky replied?")
ch("9. What it cost","six people awake in the dark",[
(6,"Dark windows. Inside each one, a pair of open eyes",'N: "And now nobody can sleep. I didn\'t expect that part."',"Crickets"),
(16,'Kavita, Nikita and Tanvi, all staring at ceilings. A grey scribble sits on each blanket like a cat','N: "I think that\'s guilt. Funny, it shows up even when you\'ve done nothing wrong. So maybe just ask, was I mean, or was I only clear? If you were mean, you can say sorry for that. The answer can still be no."','A low purr'),
(6,"Kavita's phone lights up: Arjun, on his sofa, helmet still on. She smiles. Her scribble gets up and leaves, and Nikita's follows. Tanvi's stays",'ARJUN: "Reached. Goodnight."','Buzz, soft paws'),
(5,"Sameer's phone lights his face. The dots stop. Vicky's photo turns to a grey circle",'N: "Oh. Vicky\'s blocked him."','One small blip'),
(8,"Sameer looks through years of photos of the two of them, long before Goa. To a mutual friend he types that he'll send the money after all. His thumb waits. He deletes it",'N: "He misses him already."','Typing, delete'),
(7,'The marigold on his sill. This time he sees it','N: "Some people come back. Some don\'t. I don\'t think he did anything wrong, though."','Quiet'),
(4,"Tanvi's phone, dark, beside the circled Sunday",'none','Quiet'),
],"will Isha pick up on Sunday?")
ch("10. Ending: Sunday","the first line again, and now it's true",[
(8,"Sunday morning. The building in full colour. Tanvi's window: she's dialling before the kettle boils. The grey scribble on her blanket is gone",'TANVI: "Okay. Tell me everything." ISHA: "I slept, finally."','Kettle, birds'),
(6,"Sameer's doorbell. Ishaan, holding a dead tablet. Divya waves from the end of the corridor",'ISHAAN: "Sameer bhaiya, can I borrow your charger?"','Doorbell'),
(5,"Sameer looks at the charger. Really thinks about it. Smiles, smaller than the smiles in the first shot",_,"Quiet"),
(5,"He hands it over",'SAMEER: "It\'s okay. Take it."',"Quiet"),
(5,"Ishaan peers past him",'ISHAAN: "And your headphones?" SAMEER: "No."',"Quiet"),
(4,"Ishaan shrugs, completely fine",'ISHAAN: "Okay."',"Running feet"),
(13,"He runs off. Pull back past each window: Divya eating hot food, Anu doing namaste to a cat, Nikita with a hot-water bag on Aunty's knee, Kavita and Arjun sharing breakfast on the front steps, Tanvi laughing on the phone. The five words climb the stairwell in order. Vines across every balcony, six kinds of flowers, a front door standing open",'none','Music returns'),
])
f=lambda s:f"{s//60}:{s%60:02d}"
t=0;W=0;tight=[];body=""
for title,form,rows,q in S:
    a=t;b=""
    for d,act,v,snd in rows:
        L=re.findall(r'"([^"]*)"',v); w=sum(len(x.split()) for x in L);W+=w
        need=w/2.7+0.4*max(0,len(L)-1)+0.4
        if w and need>d: tight.append((f(t),d,round(need,1)))
        b+=f"| {f(t)} | {act} | {v} | {snd} |\n";t+=d
    body+=f"\n---\n\n## {title} ({f(a)}-{f(t)})\n\n**Form:** {form}\n\n| Time | Shot and action | Voice | Sound |\n|---|---|---|---|\n{b}"
    if q: body+=f"\n**Keeps them watching:** {q}\n"
head=f'''# It's Okay: final script

**Logline:** At nine o'clock, six people in one apartment building say "it's okay". None of them wanted to. We see what happens next. Then we rewind to the second before they said it, and this time they say no.

**Length:** {f(t)}, plus a 5-second end card. **Spoken words:** {W}. English voice, English subtitles.

N is the narrator, a woman who sounds curious, as if she's wondering aloud to a friend. Calm, never preachy.

**Each story:** the moment happens once with "it's okay". Then it rewinds and stops on the breath just before the \"it's okay\". Nothing is replayed. This time they say no.

**The six windows**
| Window | Who | What they're facing |
|---|---|---|
| Time | **Divya**, 36, with her husband and son **Ishaan**, 7 | Her boss calls during dinner |
| Material | **Sameer**, 26, lives alone | **Vicky** hasn't returned ₹5,000 and wants ₹2,000 more |
| Physical | **Meera**, 34, and daughter **Anu**, 6 | Relatives insist on hugs |
| Intellectual | **Nikita**, 29 | "When are you getting married?" |
| Sexual | **Kavita**, 29, lives alone; **Arjun**, her date | He thinks tonight is the night. She doesn't want it to be |
| Emotional | **Tanvi**, 28 | **Isha** cries on the phone every night |

**How it works in this style**
- One cream page with one building on it. The two-finger camera moves from window to window and never leaves the page.
- Finished marks never move. People act by being rubbed out and redrawn in the next pose, one clear pose per beat.
- **Ink:** when there's no boundary, dark ink seeps from the other person, or from the phone, and creeps towards our person. The room's colours go dull. It's very dark with a little of the other person's colour in it, never pure black.
- **Vine:** on the boundary line a coral stem shoots up between them. It becomes a flowering vine around our person, always open on one side, because a boundary doesn't shut people out. **Coral is only for boundaries.**
- **Rewind:** drawings undo themselves and the ink pours backwards, then stop dead on the breath just before the "it's okay", mouth already opening. No line is repeated.
- Each person has their own flower: morning glory, marigold, jasmine, lotus, water lily, hibiscus. By the end the whole building is in bloom.
- On-screen words: the type name, the key sentence, and the five steps (NOTICE, NAME, SAY, STAY, DO), painted one per floor up the stairwell so they read as a list in the last shot. Phones and photos are props.
'''
open("07-script-its-okay.md","w").write(head+body+"\n**End card (5s, silent):** Which window is yours?\n")
print("length",f(t),"words",W,"tight",tight)
x=0
for title,_f,rows,q in S:
    n=sum(r[0] for r in rows); print(f(x),title,n); x+=n
