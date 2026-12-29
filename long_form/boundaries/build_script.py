"""Builds 04-script-final.md. Edit durations or lines here; every timestamp is recalculated."""
import re,math
S=[]
def ch(title,form,rows,note=""): S.append((title,form,rows,note))
_="none"
ch("1. Hook","",[
(5,"Close on Papa's face, night, phone at his ear, smiling warmly",'PAPA: "No problem, beta. I hadn\'t even left home."',"Quiet room tone"),
(7,"He lowers the phone. The smile stays a second too long, then goes. Pinch out: a station bench, an empty platform, a train's red light shrinking. Two helmets in his lap. The red one is the only full colour on the page",_,"Train fading"),
(4,"Ananya at her desk, phone squeezed at her shoulder, still typing",'ANANYA: "Next Friday, Papa. Pakka. Promise."',"Keys"),
(6,"Same bench redrawn: sweater. Again: umbrella. Two helmets every time",'PAPA: "No problem." PAPA: "No problem."',"Rain on the second"),
(5,"Hold on the bench",'N: "Three Fridays. She thinks he was at home."',"Pencil only"),
(10,"The track draws itself away from the bench toward the city, with six empty stops",'N: "This week, Ananya will say no seven times. One will cost her. And then someone will say one to her."',"One low guitar note"),
],"which no costs her, and who says no to her?")
ch("2. What it is","one call, three endings",[
(7,"The track reaches her office. Friday evening. Karan leans over with his laptop. A packed suitcase stands by her chair",'N: "Here\'s where she was." KARAN: "Two minutes?" ANANYA: "No problem."',"Office hum"),
(5,"His blue runs over her pencil outline and fills her sleeve",'N: "He asks every evening. She has three ways to handle it."',"Colouring"),
(6,"First drawing: she speaks; Karan has to stop himself, hand hovering over Call",'ANANYA: "Please don\'t call after six." N: "A request. Karan has to act."',"Pencil"),
(7,"Second: she stands on a chair, pointing. Everyone frozen, phones in the air",'ANANYA: "Nobody calls anybody after six!" N: "Control. Now she runs everyone\'s evening."',"Comic squeak"),
(5,"Third: she closes her own laptop. First coral line of the film",'ANANYA: "I log off at six. I\'ll ring you in the morning."',"Clean coral stroke"),
(12,"Karan frowns behind the line. It holds anyway",'N: "A boundary. What you need to feel safe and comfortable with someone, and what you\'ll do if that\'s ignored. Karan can hate it. It still works."',"One vibraphone note"),
(5,"That drawing is rubbed out. She's back at her desk. In the window behind her, the 6:40 leaves without her",'N: "So why has she never said it?"',"Eraser, train"),
],"why hasn't she?")
ch("3. Why it is hard","her outline fills up",[
(7,"Faces crowd in. Green, blue and purple pour into her outline. She glows",'RITU: "Lifesaver!" KARAN: "You\'re the best." MEENAL: "So sweet, yaar."',"Music warms"),
(4,"She beams",'N: "Because this feels wonderful."',"Music"),
(-7,"Ananya at six gives up a train window seat to a cousin. Adults pat her head. She looks at the window",'N: "She\'s been good at it since she was six."',"Train clack"),
(8,"Back to now. So many colours that her own yellow is one patch near the collar",'N: "And nobody has met the version of her that minds."',"Music thins"),
(9,"Phone lights up. The smile stays. Push in: a scribbled knot in her stomach. It unwinds into the track, and the first sleeper is laid: NOTICE",'N: "Notice that. It turns up before the words do."',"Buzz, one wooden knock"),
(5,"The track runs into her flat. A suitcase rolls through frame. The hand on it isn't hers",_,"Squeak. Squeak. Thud"),
],"whose hand is that?")
ch("4. Material, Monday","quick comedy",[
(6,"Ritu, wheeling Ananya's suitcase out of Ananya's room, her own things already half inside. It has three wheels",'RITU: "I took your suitcase. You weren\'t using it, no?"',"Squeak, squeak, thud"),
(6,"Insert: it leaves with four wheels, comes back with three and a Goa sticker",'N: "Last time, it left with four wheels."',"Pop"),
(9,"The knot tightens. Sleeper: NAME",'N: "Name it first, in your head. I\'m okay with sharing. I\'m not okay with three wheels."',"Wooden knock"),
(6,"One hand on the handle. MATERIAL. Coral line down the middle. Sleeper: SAY",'ANANYA: "Not this one. I\'ve stopped lending it."',"Coral stroke, knock"),
(5,"Ritu stares",'RITU: "Over a suitcase?" ANANYA: "Yes. Over a suitcase."',"Fridge hum"),
(9,"A long silence. Ananya opens her mouth to explain. Closes it. Sleeper: STAY",'N: "Stay. Give her a reason and she\'ll have an answer for it."',"Fridge, knock"),
(8,"Ritu lets go and moves her things into cloth bags. Marigold opens",'RITU: "Okay." N: "Start small, with things. Money gets harder."',"Soft note"),
(6,"At the door Ritu looks back, about to say something. Doesn't",'N: "Ritu never said what it was for."',"Door"),
(4,"Papa, at home, oiling the scooter. Friday is ringed on the calendar",_,"Oil can"),
],"what did Ritu need it for?")
ch("5. Time, Tuesday","the same call twice, page split",[
(8,"Left: last Friday, 5:50. The packed suitcase by her desk",'N: "She was packed last Friday too." KARAN: "Can you see my screen? Two minutes."',"Ringing"),
(7,"The window behind her turns orange, blue, black. The 6:40 crosses it, lit up. She's still nodding at his screen",_,"Train passes"),
(9,"Right: Tuesday, bright afternoon. Same desk, same ring, same pose. TIME",'KARAN: "Two minutes?" ANANYA: "I\'m in the middle of something. I\'m free at four, for twenty minutes."',"Coral stroke"),
(5,"Karan, his own boss's name flashing on his phone",'KARAN: "It\'s urgent." ANANYA: "I know. I can do four."',"Buzz"),
(9,"He rubs his eyes",'N: "He has a boss too. And he hands out the projects. When someone has that much power over you, the first no can be small."',"Buzz"),
(-9,"Four o'clock: heads together, really helping. He breathes out. Four-twenty: she stands. Sleeper: DO",'KARAN: "One last thing..." ANANYA: "Time\'s up, Karan. Tell me tomorrow."',"Clock tick stops, knock"),
(9,"4:25. He rings again. She looks at it, turns it face down, goes back to her own work. Morning glory opens",'N: "If he keeps pushing, she doesn\'t need a better sentence. Just shorter calls, and fewer of them."',"Buzzing on wood"),
(9,"Karan at the lift, a shade cooler. Behind him, a wall of office birthday photos",'KARAN: "Cake tomorrow, birthday girl. Wear something old." N: "The office has bought a cake. Nobody has bought plates."',"Lift ping"),
],"what happens to people at that cake?")
ch("6. Physical, Wednesday","almost wordless, seen from above",[
(7,"Overhead: cake in the middle, a ring of people. Close on the wall photos: every birthday face smeared with cream",_,"Off-key birthday song"),
(6,"The ring tightens. Creamy fingers from every side point at her face. PHYSICAL",_,"Song speeds up"),
(6,"Eye level. She steps back half a pace, palm up, smiling. Coral line at her palm",'ANANYA: "I\'ll eat it. I won\'t wear it."',"Song stops"),
(4,"Meenal, hand still out, laughing",'MEENAL: "Arre, it\'s tradition!"',"Room"),
(5,"Same smile. Same palm. Nobody moves",_,"One drip of cream"),
(6,"Meenal licks her own fingers. Everyone laughs. Jasmine opens. In the photo behind him Nikhil is the most smeared of all; he studies her hand and tries the pose",_,"Laughter"),
(5,"Karan, mouth full",'KARAN: "Oh, the release moved. Friday, six o\'clock."',"Everything drops"),
(5,"She stops chewing. Cut: Papa, at home, polishing the red helmet with his sleeve",_,"Cloth on plastic"),
],"is she about to miss a fourth train?")
ch("7. Intellectual, Thursday","one fixed wide shot, the speech bubbles act",[
(7,"Canteen table, side on. Her speech bubble floats up, neat",'ANANYA: "If we release on a Friday, it\'ll break and nobody will be here. I\'d do Monday."',"Canteen"),
(5,"Karan, to the table",'KARAN: "Here she comes. Miss Overthinker."',"Laughter"),
(5,"The laughter scribbles over her bubble. INTELLECTUAL. She watches it go",_,"Scribble"),
(9,"She puts her spoon down and pulls the bubble back out of the scribble. Coral line",'ANANYA: "Disagree with me, that\'s fine. If it\'s jokes about me, I\'m done talking about it."',"Quiet"),
(5,"Karan, half a smile",'KARAN: "See? Overthinking."',"Nobody laughs this time"),
(8,"The table has gone cold. She turns her chair toward Nikhil and eats. Lotus opens, half hidden under the table",'ANANYA: "Are you finishing that raita?" N: "The raita was excellent. The silence was awful."',"Spoons"),
(7,"Nikhil slides the bowl across, keeps his voice down",'NIKHIL: "I\'ll cover Friday. Go home."',"Bowl on steel"),
(8,"Back at her desk she writes to Karan. Drawn beside her: a clock at 6:00, a train at 6:40",'ANANYA: "I\'ve written down the Friday risks. I log off at six. Nikhil\'s covering."',"Keys, send"),
(7,"One grey tick. Then a different message lights her whole face",'N: "And tonight she\'s seeing Neel. Him, she wants to say yes to."',"Buzz"),
],"if she likes him, why is this a boundary story?")
ch("8. Sexual, Thursday night","still and quiet",[
(6,"Neel and Ananya outside her building, laughing, a dosa parcel. Clear space between them",'N: "It\'s been a lovely evening."',"Crickets"),
(5,"He puts the scooter on its stand, starts to unclip his helmet. SEXUAL",'NEEL: "Shall I park? I could stay." ANANYA: "Not tonight."',"**All sound stops**"),
(4,"**The quietest second.** No camera move. Nothing is drawn",_,"Silence"),
(6,"He's puzzled, not angry",'NEEL: "But last week..." ANANYA: "That was last week."',"Silence"),
(-5,"He takes a second. Clips the helmet shut. The stand goes back up",'NEEL: "Okay. Goodnight."',"Click"),
(6,"He goes. She closes the gate. It has one handle, on her side",'N: "She doesn\'t owe him a reason."',"Gate"),
(19,"A water lily opens beside the track, petal by petal, one for each line",'N: "A yes has to be free. It\'s for this, for tonight, and she can take it back halfway. Married or not. Going quiet isn\'t a yes. Freezing isn\'t a yes. Whoever crosses that line is responsible for crossing it. Always."',"Crickets return"),
(15,"She climbs the stairs. Each landing light comes on. A neighbour's door is open, a hand raised hello",'N: "If you ever feel unsafe, you don\'t have to explain anything. Where there are threats or violence, a firm no can raise the danger. Get somewhere safe. Call someone you trust."',"Footsteps"),
(-7,"Her phone: nothing from him. Then a line of light under her door. Ritu is on the floor outside it",'N: "She\'d planned to lie awake wondering if he\'d write."',"Footsteps stop"),
],"will he write, and what happened to Ritu?")
ch("9. Emotional, Thursday, very late","one unbroken shot",[
(8,"Corridor floor. Ritu among cloth bags, a lamp, some books",'RITU: "I went to get my things from his flat."',"Room"),
(7,"Ritu nods at Ananya's room, where the suitcase is. Ananya sits down on the floor beside her",'RITU: "I never told you what the suitcase was for."',"Quiet"),
(11,"Slow push. The moon crosses the window. Green fills Ananya. Her own yellow is nearly gone. EMOTIONAL",'N: "Third night this week, same breakup. What kind of friend gets tired of a friend?"',"Clock"),
(7,"Ananya turns to face her",'ANANYA: "Ritu. Honestly. Are you safe tonight?" RITU: "Yes. Just sad."',"Clock stops"),
(9,"Coral line, thin and slow",'ANANYA: "I love you, and I\'ve got nothing left tonight. Sunday night we\'ll sit properly. Okay?"',"Quiet"),
(9,"Ritu nods without looking up. Ananya carries the lamp and the bags into Ritu's room, and rings Sunday on her wall calendar. Ritu's light goes off",_,"Soft footsteps, switch"),
(9,"Ananya alone in the corridor. Hibiscus, slow",'N: "If Ritu weren\'t safe, she\'d stay, and call for help. Tonight she can love her and still go to sleep."',"Soft note"),
(7,"The window goes from black to grey. Her phone lights: Papa",'N: "That\'s six. The next one isn\'t hers."',"Ringing"),
],"what could Papa possibly say no to?")
ch("10. Papa's no, and the train","silence, then a race",[
(6,"Friday, dawn. Split: Ananya in bed, lanyard on; Papa at his kitchen table, both helmets beside his tea",'ANANYA: "I\'m coming tonight, Papa. Pakka."',"Morning birds"),
(6,"He looks at the helmets. Hangs both back on their hook",'PAPA: "Call me when you\'ve reached. Then I\'ll leave home."',"Hook"),
(7,"She sits up",'ANANYA: "You won\'t come to the station?" PAPA: "I came, beta. Three Fridays."',"Everything stops"),
(7,"The three benches from the hook come back, one by one. Now she can see them",_,"Silence"),
(6,"A coral line, drawn by him. She wants to argue. Doesn't",'ANANYA: "Okay." N: "Which is a complete answer."',"One breath"),
(9,"5:59 pm. Red error on every screen. All faces turn. The clock drops to six",'KARAN: "It\'s crashing. Two minutes?" ANANYA: "I log off at six, like I said. Nikhil\'s covering."',"Alarm beep"),
(4,"Karan stares. Nikhil, already typing, palm up like hers on Wednesday",'NIKHIL: "Go. I\'ve got it."',"Keys"),
(9,"Suitcase. Corridor. Auto. Traffic. Station clock 6:39. The train starts to move",_,"Squeak, squeak, thud, faster and faster"),
(7,"Papa at home, sweater on. Helmets on the hook. The phone is dark. The wall clock says half past nine",_,"Clock"),
],"did she miss it?")
ch("11. The bench","her turn to wait",[
(7,"The same station bench, at night. Someone is on it. It's Ananya",'ANANYA: "Papa? I\'ve reached."',"Train fading"),
(11,"Her phone: the whole team, pizza, a gap where she usually stands. Karan's blue creeps back over her line",'N: "The project she wanted went to Nikhil. Karan will be polite about it for months. So that\'s the one that cost her."',"Buzz"),
(12,"She types a long sorry. Thumb over Send. Deletes it. The blue goes back, wobbling",'N: "There\'s the guilt. She\'s new at this. It doesn\'t mean she did wrong, so she checks: was I cruel, or was I clear?"',"Typing, then delete"),
(6,"Two more messages light her face. She smiles at the first one longer",'N: "Neel wrote. Ritu wants sweets from home."',"Two buzzes"),
(7,"She looks down the empty road. Pulls her sleeves over her hands",'N: "Nobody has ever kept her waiting here before."',"Wind"),
],"what will they say to each other?")
ch("12. Ending","the first shot, reversed",[
(6,"A scooter light. Papa walks up with two helmets, in the framing of the first shot, reversed",'PAPA: "Waiting long?"',"Scooter ticks as it cools"),
(4,"She puts on his smile from the first shot. It stops halfway",'ANANYA: "No prob..."',"Quiet"),
(5,"A smaller, truer face",'ANANYA: "Twenty-five minutes."',"Quiet"),
(8,"He looks at the bench. At her. Holds out the red helmet",'PAPA: "Cold bench, no?"',"Quiet, held two full seconds"),
(10,"She laughs. Pinch out: the whole page, six stops in flower, one line, one scooter going home",_,"Scooter starts, music"),
])
f=lambda s:f"{s//60}:{s%60:02d}"
HEAD='''# The 6:40: final script

**Logline:** Ananya has missed three Friday trains home because she can't say no to anyone in the city, and she doesn't know her father was on the platform each time, holding two helmets.

**Length:** @LEN@. **Spoken words:** @W@. English voice, English subtitles.

N is the narrator, a warm woman's voice, a little wry.

**People**
- **Ananya**, 29. Loose bun, office lanyard she forgets to take off. Warm yellow.
- **Papa**, 63. Moustache, half-sleeve sweater. Two helmets: his is grey, hers is red.
- **Ritu**, flatmate. Oversized T-shirt. Green.
- **Karan**, team lead. Rolled sleeves, laptop always open. Blue.
- **Neel**, someone she likes. Soft purple.
- **Nikhil**, junior colleague. **Meenal**, colleague.

**How it works in this style**
- One cream page. A railway line crosses it with six stops, and each boundary is a stop.
- Finished marks never move. People act by being rubbed out and redrawn in the next pose, one clear pose per beat.
- Other people's colour runs past the pencil into Ananya's outline. When she speaks, a coral line draws and the colour goes back. **Coral is only for boundaries.** Ordinary emphasis is mustard.
- After each boundary the coral line sprouts along the track and that type's flower opens.
- On-screen words: the type name, her key sentence, the five step names. Clocks and calendars are props.
'''
out=HEAD;t=0;W=0;warn=[]
for title,form,rows,q in S:
    a=t;body=""
    for d,act,v,snd in rows:
        w=sum(len(x.split()) for x in re.findall(r'"([^"]*)"',v));W+=w
        turns=len(re.findall(r'"[^"]*"',v))
        # spoken rows: line length plus breathing room; silent rows and the slow last chapters keep their time
        if w:
            need=math.ceil(w/2.6+0.4*(turns-1)+0.9)
            d=-d if d<0 else max(need,3) if not title.startswith(("1.","12.")) and "Over a suitcase" not in v and "Stay. Give" not in v and "I came, beta" not in v else d
        if w and w/2.7+0.4*(turns-1)+0.4>d: warn.append((f(t),d,w))
        body+=f"| {f(t)} | {act} | {v} | {snd} |\n";t+=d
    out+=f"\n---\n\n## {title} ({f(a)}-{f(t)})\n\n"
    if form: out+=f"**Form:** {form}\n\n"
    out+="| Time | Shot and action | Voice | Sound |\n|---|---|---|---|\n"+body
    if q: out+=f"\n**Keeps them watching:** {q}\n"
out+="\n**End card (5s, silent):** Which of the six is hardest for you?\n"
out=out.replace("@LEN@",f(t)).replace("@W@",str(W))
open("04-script-final.md","w").write(out)
print("length",f(t),"words",W);print("tight:",warn)
for l in out.splitlines():
    if l.startswith("## "): print(l)
