label day1:

    scene black
    show text "Day 1" with fade
    $ renpy.pause(1.0)
    hide text with fade

    $ save_name = "Day 1"

    scene dorm with fade

    d "You wake up, tossing and turning. "

    n "Ugh.. What was that dream?"

    d "You sit up, rubbing your head with your hands."

    d "You no longer remember what you just dreamed about." 

    n "Huh.. I guess it wasn't a nightmare. I really am trapped here. " 

    d "You briefly recall Sean's death, and what happened the previous day.  "

    n "What time is it? I should get up. "

    show mirror_1 with dissolve
    d "You spend some time getting ready, looking at yourself in the mirror. " 

    n ".. Something about me looks weird. But I'm not sure what it is. "
    hide mirror_1 with dissolve

    n "It's probably nothing. "

    scene corridor with fade

    n "It's so bright today.. Like nothing bad has happened. "

    n "I should get something to eat first. "

    scene playground with dissolve

    d "You head down to the tuck shop, and find the door on the side unlocked. "

    n "Huh. I wonder if Monochang decided to unlock the cafeteria and tuck shop for us. "

    n "It's not like we were playing by her rules anyway. "

    d "You grab a sandwich to eat, and find a seat on an empty bench nearby. "

    n "I wonder if anyone else is awake yet.. It's only 8:00AM after all. "

    n "..." 

    n05 "(sigh)"

    n "Why do I wake up so early? "

    n "There's nothing for me to do right now. I basically explored the entire campus- "

    show n01 at sprite_show:
        xpos 0.25
    n01 "Hello." 

    n "Oh. "

    n05 "Hi." 

    n05 "I'm surprised you're awake right now. It's really early." 

    n01 "I don't normally wake up this early, but I couldn't really sleep after what happened." 

    n05 "That's fair. I struggled with sleeping too." 

    n01 "I had an idea for today." 

    n05 "What?" 

    play sound sfx_charm
    show n01 smile at jumpy
    n01 "Why don't we all do like a group baking session? It might help us all calm down and get closer." 

    n "I didn't expect her to be so considerate. "

    n05 "Sure. We should tell the others though." 

    show n01 -smile
    d "Kirsten nods her head. "
    hide n01 with dissolve
    d "You accompany Kirsten as the two of you go around telling some of the other students about Kirsten's idea for a group baking session. "


    scene cookeryroom with fade

    play music "beautiful_day(mastered).mp3"
    d "By noon, quite a few of you have already gathered inside the cookery room."

    n "I can count the missing people on one hand. "

    show n12 question at sprite_show

    n12 "So.. how are we doing this?"

    show n01 at sprite_show:
        xpos 0.5
    n01 "Everyone can just pair together and use the materials in the room. I found flour, eggs, milk..." 
    hide n12
    hide n01

    d "You glance over at the stove, and then the ovens."

    n "It would be unfortunate if something happened."

    show cookeryroom_stove with dissolve
    d "You take a small step in the direction of the stove." 

    n "It worked yesterday. It probably still works now, right?"

    n "I could reach over and turn it on.."

    hide cookeryroom_stove with dissolve 

    d "Just as you're about to reach for the stove. The sound of music cuts through your thoughts. "

    show n02 observe at sprite_show
    show radio at item
    n02 "Why do you have a radio?"

    show n15 smile at sprite_show:
        xpos 0.5
    n15 "Cause I'm the music guy." 
    hide radio
    hide n02
    hide n15

    show n01 at sprite_show:
        xpos 0.25
    n01 "Come on, Lythan! Let's bake something together." 

    n01 "What do you want to bake?"

    camera:
        subpixel True
        linear .5 blur 5

    d "Your vision flickers. "
    camera:
        linear .5 blur 1
    show n01 smug at jumpy 
    n01 "What? Haha, you can't bake that." 

    n05 "I was kidding, obviously. I wanna make cookies, what else?"

    hide n01
    n01 "Okay, but what kind of cookies?"

    camera:
        subpixel True
        blur 10
    d "Everything spins.{nw}"
    show n05 withered
    pause 0.1
    hide n05
    n05 "...."

    show n01 cookie
    n01 "Okay, but I wanna make something with red velvet." 

    n "Fine. Then we'll ... ..."
    camera:
        subpixel True
        linear .5 blur 0
    show n01 smile at jumpy
    n01 "Okay, yay!"

    show cookeryroom_alt with dissolve
    show n01 -smile
    d "Kirsten grabs your hand and drags you over to an empty table."

    d "She begins to take out the bowls, and scales. "

    d "You stand around, uncertain what you should do. "

    n01 "Can you help with the flour and butter? I'll get the eggs and milk."
    hide n01 with dissolve

    d "You nod your head and make your way over to the ingredients, which is in the big center table. "

    d "Someone bumps into you. " with hpunch

    n05 "Ow, what the-"

    show n10 at sprite_show:
        xpos 0.25

    n10 "Oh, sorry. I didn't see you."

    n05 "It's fi-"

    n10 "Were you always this short?"

    n05 "What? I mean, I guess..?"

    n10 "You think you could be like a dwarf or something?" 

    play sound sfx_dull
    n05 "I'm not talking to you anymore." 

    show n10 point
    n10 "Okay, but like- think about it for a second."

    hide n10
    d "You ignore Ranip and his ramblings about whatever theory he's come up about you. "

    n "I know he's the Ultimate Conspiracy Theorist, but is that all he does?"

    d "You try to make your way back to the table with the flour, only to get blocked by a group of guys. "

    show n06 at sprite_show
    n06 "Hey guys, watch this!" 

    show n09 egg at sprite_show:
        xpos 0.5
    n09 "Haha! Wait, look at this.!" 

    n05 "Can you guys please move?" 

    d "They don't seem to be able to hear you. "

    show n08 at sprite_show:
        xpos 0.25
    n08 "Wait, let me try." 

    d "You sigh to yourself, loud enough for Lukas to turn around."

    show n08 suggest
    n08 "What?"

    n05 "Move. You're in my way." 

    n08 "Oh, sorry." 

    show baking with dissolve:
        pos (-1395, 9) zoom 1.0 

    d "You glance over at what the guys are doing, just in time to see Max hit Yuri with an eggshell. "

    hide n06
    hide n08
    hide n09
    n06 "Hey! Why are you aiming at me?" 

    d "Yuri flinches as Max throws another eggshell at him. "

    n06 "Aah! Stop hitting me!"

    mc "Hey! Stop throwing eggshells!" 

    n06 "Throw it at her instead!" 

    hide cookeryroom_alt
    d "You walk past them, dodging an eggshell which nearly hits you.  "

    hide baking with dissolve

    show n01 challenge at sprite_show:
        xpos 0.25
    n01 "What are those guys doing?" 

    n05 "I don't even know, bro." 

    n05 "Just leave them." 

    n01 "I'm not cleaning up after them if they make a huge mess." 

    n "I doubt anyone is expecting you to."

    show n11 at sprite_show:
        xpos 0.5
    d "As the two of you begin baking, Leila walks up to the two of you. "

    show n01 -challenge at jumpy
    n01 "Hi!" 

    d "Leila waves. "

    n11 "Hello. I was just wondering if you guys had some extra butter I could use." 

    n01 "Lythan? How much did you get?"

    d "You shrug, focusing on the ingredients you're mixing. "
    camera:
        linear .5 blur 5
    n "Ugh. My head feels heavy. "

    d "You look up and see Leila and Kirsten talking about something. "

    n01 "{cps=*0.5}... be back.. help..{/cps}" 
    hide n01

    n "What? Is she helping Leila? "

    show n11 tilt 
    d "Leila glances at you. But they don't say anything."
    hide n11

    d "You look back down at the bowl."

    camera:
        linear .5 blur 10
    n "Didn't they say something about butter? "
    camera:
        linear .5 blur 6
    n "Did I get too little? I thought I got the right amount. "
    camera:
        linear .5 blur 2
    show cookeryroom_alt
    d "You grab the bowl and walk over to the big centre table again. "
    camera:
        linear .5 blur 5
    n "Wait.. why am I here again? "

    n "Oh, right. Butter. "
    camera:
        linear .5 blur 0

    play sound sfx_point
    show n02 sewing at sprite_show:
        xpos 0.25
    n02 "Move, fag." 

    n "I literally just got here-! "

    show n02 smile
    n02 "Oh. Okay!!!!! :3333" 

    show n05 pensive at player
    d "You glare at Aster again. "
    hide n05

    show n02 inform 
    d "You feel mildly uncomfortable as he watches you put more butter in your bowl."

    n02 "That looks like a lot of butter."

    n05 "Yeah, well. Kirsten told me to add more butter." 

    n02 "Did she tell you, or did you mishear her?"

    play sound sfx_point
    show n02 observe
    d "Before you can say anything in response, you hear someone scream, causing both you and Aster to look up."
    hide n02

    show n07 egg at sprite_show
    d "Yuri or Max has accidentally hit Chloe with a stray eggshell. "

    show n09 at sprite_show:
        xpos 0.5
    n09 "Uh oh." 

    show n06 shock at sprite_show:
        xpos 0.25
    n06 "Whoops." 

    play sound sfx_loud1
    n07 "Yuri! How could you!" with hpunch

    show n06 egg at jumpy
    n06 "I'm sorry! It was an accident!" 

    n07 "..." 
    hide n07 
    n09 "Sorry, Chloe." 

    show n08 concern at sprite_show
    n08 "Yeah, sorry." 
    hide n08
    hide n09
    hide n06
    show n02 observe at sprite_show:
        xpos 0.25
    d "She doesn't look at any of them as she walks off to clean herself up. You glance back at Aster. "
    n "Aster seems distracted. "
    hide n02

    d "You quickly walk off before they can trap you into another conversation. "

    hide cookeryroom_alt
    camera:
        linear .5 blur 6
    d "You try to walk back to your table and accidentally walk right into a table, nearly dropping your bowl. "
    camera:
        linear .5 blur 10
    n "I don't feel.. so good.."

    show baking with dissolve:
        zoom 0.5
    camera:
        linear .5 blur 5
    d "You try to focus back on your surroundings. "

    n "I'm in the cookery room. I'm surrounded by my classmates. The view outside the windows is nice. Smoke is coming from one of the stoves. Something is baking in an oven. I'm fine. "
    camera:
        linear .5 blur 3
    d "You can feel the cool glass of the bowl combat the heat in the room. "

    n "I'm fine. Everything is okay. I'm holding a bowl. My hair is sticking to my skin. I can feel my clothes. There's residue flour and butter on my hands. "
    camera:
        linear .5 blur 0
    
    show baking:
        easein_cubic 0.8 pos (-0.96, -0.03) zoom 1.0 

    n06 "I said stop hitting me."

    n06 "When I show emotion, hide. That's not me, that's the beast." 

    show baking:
        ease 0.8 pos (-0.63, -0.17) zoom 1.0 
    d "Lukas laughs at his words, encouraging Yuri further. "

    n "My classmates are laughing. An oven alarm is going off. The radio is playing some jazz song I've never heard. "

    show baking:
        easein_cubic 0.8 zoom 0.5 pos(0,0)

    n14 "Oh! That looks really good, Ben." 

    n15 "I know right? Thanks." 

    n "There's smoke in the air. But also something that smells like bananas. "


    show baking:
        easein_cubic 0.8 pos (0.0, -0.18)  zoom 1.31 


    d "You glance over curiously, and find yourself approaching the group. "

    n12 "Ooh! Ay, let me have a bite of that." 

    n15 "Wait, bro. It just came out of the oven."

    n14 "Oh, come on. It's not even that-" 

    play sound sfx_loud3
    d "Param flinches as he touches the hot bread tray. "
    play sound sfx_dull
    n15 "Dude, what did I just say?" 

    n05 "Can I have a bite?" 

    n15 "Wai-" 

    n13 "Yo. Are you okay, bro? You uhh.. you don't look so good if I'm being honest."

    n05 "I'm fine." 

    n13 "Are you sure? Because like- your vital-"

    hide baking

    show cookeryroom:
        pos (0.79, 1.59) zoom 2.34 


    play sound sfx_charm
    show n03 greet at sprite_show:
        xpos 0.5
    n03 "Ooh! Is that banana bread? That smells so good." with hpunch

    show n15 yell at sprite_show
    n15 "Okay, fine. Just- just eat it then, man. I don't care. Just eat it." 

    d "After a bit of waiting, you finally get a bite of Ben's banana bread."

    n "I taste really good banana bread. "

    play sound sfx_charm
    n03 "Ooh! This is so good!" 
    hide n03
    hide n15
    d "Some of the others walk over, drawn in by the scent of banana bread. "

    show n02 observe at sprite_show
    d "Aster swipes a small piece while most people are distracted. "

    show n06 at sprite_show:
        xpos 0.1    
    n06 "Guys. Make way for the alpha." 

    show n03 judge at sprite_show:
        xpos 0.5
    n03 "You literally came here last." 

    n06 "When my eye turns red, run." 

    show n09 at sprite_show:
        xpos 0.6
    n09 "Did you know I'm gay?"

    show n15 smile at sprite_show:
        xpos 0.03
    n15 "Okay, bro." 

    show mc up at sprite_show:
        xpos 0.25
    mc "Woah! This is really good!" 

    show n08 wave at sprite_show:
        xpos 0.55
    n08 " Noodles! Yesterday is history, tomorrow is a mystery. That's why today is called the present." 

    show n10 at sprite_show:
        xpos -0.15
    n10 "Ooh. That's lowkey tuff though." 

    show ms at sprite_show:
        xpos 0.75
    ms "... What?" 

    show n10 point
    n10 "Tsk. You just don't get it, man." 

    show n09 at sprite_show:
        xpos 0.5
    n07 "This is really good, Ben! It's delicious!"

    d "You take a moment to watch everyone interact with each other. "

    hide n02
    hide n03
    hide n06
    hide n09
    hide n08
    hide n09
    hide n10
    hide n15
    hide mc
    hide ms

    play sound sfx_point
    n "Someone is missing. "
    show cookeryroom:
        easein_cubic 0.5 pos (0.5, 1080) zoom 1
    show n11 at sprite_show:
        xpos 0.5
    d "You notice Leila standing off to the side. "

    show n02 smile at sprite_show
    d "Aster swipes another piece of banana bread, and they make a 'shushing' motion to tell you to not say anything. "
    hide n02

    show n01 at sprite_show
    d "You stare at them blankly before noticing movement from the corner of your eye. "

    n "There she is. "

    n "How long has she been gone?  "

    show n01 smile at jumpy
    n01 "Lythan! Let's finish our cookies." 

    scene baking with dissolve:
        pos (-0.45, -0.44) zoom 0.7 



    d "You follow after Kirsten as you both make your way back to your table. "

    n01 "That's a lot of butter."

    n05 "You said to add more butter." 

    n01 "No, I didn't. I said I was going to help Zach with his butter." 

    n05 "Ohh. That's what you said." 

    n01 "Yes, silly. That's what I said." 

    n05 "Oh. My bad." 

    n01 "It's okay. We'll just take out the extra butter." 

    show baking with dissolve:
        zoom 0.5 pos (0, 0)
    d "The two of you work together to bake some red velvet cookies. "

    n15 "Wow, guys. That looks really good." 

    d "Aster suddenly pops up beside him, interested in what you've baked. "

    d "Your classmates gather again as they eagerly eat the cookies that you and Kirsten baked together. "

    scene cookeryroom_alt with dissolve

    show mc up at sprite_show:
        xpos 0.25
    mc "May I have a cookie as well?" 

    show n06 at sprite_show
    n06 "Drix ate all the cookies!"

    show n12 pensive at sprite_show:
        xpos 0.5
    n12 "What!? What are you talking about, bro? You- you literally-"
    hide n06 
    show mc angry:
        easein_cubic 0.5 xpos 0
    mc "What? Is this true?"

    play sound sfx_dull

    d "Everyone nods their heads. "

    n "Poor Drix. Everyone's just throwing him under the bus. "

    show mc smart
    mc "Drips! Do you know that you should share the cookies with everyone fairly?"


    show n12 power
    n12 "But-! They ate them all too!"

    show n15 smile at sprite_show:
        zoom 0.5 pos (0.75, 549) 

    n15 "No, we didn't."
    hide n15

    show n10 at sprite_show:
        zoom 0.5 pos (0.75, 549) 
    n10 "This is why he's the Ultimate Speed Eater, bro." 
    hide n10

    mc "This is so selfish. You should know better."

    show n12 pensive
    n12 "Selfish? Yo- They literally-"

    show n14 smug at sprite_show:
        zoom 0.5 pos (0.75, 549) 
    n14 "Ay, Drix. Stop making excuses." 
    hide n14

    play sound sfx_loud2
    mc "Yes-ah, Drips. Okay. You will bake cookies for all of us."

    play sound sfx_loud3
    show n12 power
    n12 "What!? How is that fair?" with hpunch

    mc "Because you ate all the cookies!"

    show n12 power at jumpy
    n12 "No, I didn't!"

    d "Monochang proceeds to lecture Drix about his behaviour for some time. "

    scene cookeryroom
    d "It's only about the early hours in the afternoon when everyone helps clean up the cookery room. "

    d "I can't believe they actually helped clean up. "

    show mc at sprite_show:
        xpos 0.25

    mc "The trash is so full now." 

    show n12 hungry at sprite_show
    n12 "Food?"  

    show n09 at sprite_show:
        xpos 0.5
    n09 "You're going to find him in there one day." 
    hide mc
    hide n12
    hide n09
    d "You roll your eyes at them, and look around. "

    d "Some people have already left."

    show n14 proud at sprite_show:
        xpos 0.5
    n14 "The cookies are done." 

    show n12 yes at sprite_show:
        xpos 0.25
    n12 "See? I did bake cookies for everyone." 

    show n01 smug at sprite_show
    n01 "Hey. I helped you bake them." 

    show n12 -yes
    n12 "Uh, no."

    hide n01 
    show mc up at sprite_show
    mc "Wow! These are really good too!" 
    hide mc
    show n12 hungry
    show n14 smug

    d "Param and Drix both eat a cookie. But you swear you saw them both eat two. "

    show n06 at sprite_show:
        xpos 0.5
    n06 "Fat."  
    hide n06
    hide n12

    show n01 cookie at sprite_show:
        xpos 0.25
    n01 "I'll just keep the rest of these in here, anyone can take them if they want." 

    d "You decide to eat a cookie as well, as a reward for your hard work. "

    n05 "Kirsten, are you going to stay here?" 

    show n01 -cookie
    n01 "Yeah, probably. You can go if you want." 

    d "You nod your head, and leave the cookery room. "

    scene playground with fade

    d "You decide to take another look around the school, purposely avoiding conversation with everyone you bump into. "

    d "You notice other people walking around, talking to each other. "

    show n05 depressed at player
    n "They look more like faceless shadows passing by."
    hide n05

    show stairs with fade
    play sound sfx_loud1
    d "You accidentally bump into someone, and glare at them like it's their fault. " with hpunch

    show n08 concern at sprite_show:
        xpos 0.25
    n08 "Why are you so mad?" 

    n05 "Shut up."

    show n08 think
    n08 "..."

    show n08 pity
    n08 "Are you okay? You didn't look that well earlier when we were all baking.. and you don't seem to be feeling much better." 

    n05 "Your presence sickens me." 

    play sound sfx_charm
    show n08 suggest
    n08 "You're the one still standing here, talking to me."

    n05 "Yeah. Because you're in my way." 

    show n08 concern
    n08 "Where are you going?" 

    n05 "Does it matter?" 

    show n08 -concern
    n08 "I'm curious." 

    d "You sigh audibly. But Lukas doesn't seem to get the hint. "

    n05 "I don't know. Maybe I'll just go back to my dorm." 

    n08 "Let me walk you there." 

    n05 "Why?" 

    play sound sfx_point
    n08 "You look like you might pass out." 

    d "You feel like denying. But you reluctantly agree. "

    scene corridor with dissolve
    show n08:
        xpos 0.25    
    n05 "How did you get Max to stop suspecting you?" 

    n08 "He was suspecting me?" 

    n05 "Please never become a nurse." 

    show n08 defense
    n08 "Hey. I'd be a great nurse." 

    n05 "A great nurse of malpractice." 

    n08 "Shut up." 

    n05 "That's what I said." 

    show n08 think
    n "Why is he even still here? "

    show n08 suggest
    n08 "Seriously, are you okay?" 

    d "You get the feeling that he won't leave you alone until you admit the truth. "

    n05 "I guess? My head hurts a little, but it isn't anything strange." 

    n08 "You get headaches often?" 

    n05 "Yeah. But I'm used to them by now." 

    show n08 pity
    n08 "That sounds kind of worrying." 

    n05 "It's fine." 

    scene dorm with fade
    d "The two of you make it back to your dorm. "

    show n08 at sprite_show:
        xpos 0.25
    n08 "You should rest." 

    n05 "Why do you think I'm going back to my dorm so soon?" 

    n08 "Okay. Just saying." 

    n05 ".. Thanks. For worrying or whatever."

    n08 "It's nothing." 

    show n08 wave 
    d "He gives you an easy smile. "

    n "Annoying. "

    hide n08
    d "You enter your dorm as Lukas leaves, and breathe a huge sigh of relief."

    n05 "Finally. I thought he'd never leave." 

    d "You debate wondering around outside, but fear having to deal with more conservation. "

    n "I think I'm fine just staying in here. "

    show mirror_2 with dissolve
    d "You look over at yourself in the mirror. "
    hide mirror_2 with dissolve
    n "Whatever. "

    n "I should focus on resting for now. "

    n "Hopefully, tomorrow will be a better day.   "

    jump day2
    return