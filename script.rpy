init python:
    def dismiss_callback():
        renpy.play("text.mp3")
        return True
    config.say_allow_dismiss = dismiss_callback


label splashscreen:
    scene black
    show text "merry christmas everyone :3" with fade
    $ renpy.pause(1.0)
    hide text with fade
    return



label start:

    $ save_name = "Prologue"
    
    scene school_cool with fade

    n "Rosaryhill School, also known as 'RHS', has been standing proud for hundreds of years."

    n "The school has seen the rise of countless {color=#bf9000}{b}'ultimate'{/b}{/color} students, each one seemingly just as-if not more successful than the last."

    n "Students from all over the world gather right here, in front of the school's gates. I'm sure they all have hope in their eyes for a bright future as they look up at such a school."

    n "I stand there for a while, before taking a long breath to settle myself. I don't know what this school has in store for me. But it never hurts to be prepared for the worst-case scenarios." 

    n "Of course, I don't think I could've ever fully prepared myself for what came next."

    n05 "My name is {color=#bf9000}{b}Lythan{/b}{/color}. I'm a pretty average student for someone standing in front of such a prestigious school."

    n05 "I don't think there's anything overly memorable about me. I just like to write stories, and hope to publish a book of my own one day."

    n05 "Back to the topic at hand though .." 

    d "One tentative step, another follows suit."
    
    show school_corrupted with dissolve

    d "You barely make it past the gates when your vision begins to swim."

    n05 "Ugh.. my head.."

    scene black with fade 

    n05 "..."

    n ".. ow.. "

    scene classroom with dissolve

    n "ow, ow, ow. My head is killing me.."

    n05 ".. What- what the..?"

    play music "dr27(mastered).mp3"
    d "You wake up somewhere dark and unfamiliar. It almost looks like a classroom. But, it's not one that you recognise."

    n05 "How.. did I..? When did I..?"

    n "Get a grip. I can't just stutter my way through this. "
    d "You look around the room for anything that might tell you definitively where you are, or how you got there. "

    n "Huh? Is that.. a person..? Maybe I should approach them.. they might know something. "

    call screen classroom

    return


label ezra_1:
    play sound transition
    pause 0.3
    show n04 at sprite_show

    n ".. Isn't this how the first victims usually die in horror movies?"

    n "Whatever. It's not like I'm actually in a horror movie."

    show n05 nerv at player

    n05 "Hey. Do you know where we are?" 


    n04 "..." 
    show n05 awk
    n05 "..."
    hide n05

    n04 "..."

    n05 "I'll take that as a 'no'. I'm Lythan."

    n "Introducing myself is probably the best course of action. Maybe it'll help her trust me more." 

    show n04 question

    n04 ".. Ezra." 

    n05 "... Sorry?"

    show n04 arm away 
    n04 "My name is Ezra."

    n05 "Oh. Well, I'd say 'nice to meet you' but that's not exactly true. I mean- it's nice to meet you. But this place is kind of... not it."
    
    show n04 arm smile

    d "She chuckles. She seems to be a little less on edge."

    n05 "So.. uhm.. do RHS students usually hang around empty-and-possibly-abandoned classrooms?"

    show n04 question
    d "She shakes her head slowly. She opens her mouth to say something but quickly closes it again"
    show n04

    n05 "Something on your mind?"

    n04 ".. The classroom door is unlocked"

    show n05 pensive at player  
    play sound sfx_dull
    n "Ah. Now I feel like an idiot for not trying that first."

    show n05 nerv at player  
    n05 "Great! Let's get out of here then! No point in moping around in a place like this, right?"
    hide n05 nerv
    
    d "You turn to look at Ezra as you make your way to the door. But, she's still standing there."

    n05 "Ezra? You coming?"

    d "She's silent for a long while. She looks like she just wants to go home."

    d "She doesn't say anything as she walks closer, ducking her head down and staring at the floor in front of her as she walks."

    show playground with fade

    show n04 arm away with dissolve
    d "The two of you spend some time wandering around the school. You've tried to start conversation, but Ezra seems less willing to speak now that you're out of the classroom."

    n05 ".. Wasn't there.. some kind of thing in the hall?" 

    n04 ".. Was there?" 

    d "You exchange a glance. You don't even know what time it is." 

    n05 "Hmm.. my memory is still kind of hazy. I can't really remember things."

    n04 ".. My memory isn't the best either.. sorry.." 

    n05 "It's okay! That just means that we'll figure things out together! Nothing wrong with that." 

    n05 "Let's just try to find the hall for now, maybe we'll bump into some more people along the way." 


    scene schoolhall_entrance with fade

    n05 "Damn, this school is big. I feel like we've been looping this area for-"
    play sound sfx_point
    d "You notice a flicker of something in the distance."

    n "Is that another student? Come to think of it, this school is pretty empty for such a prestigious institution. " 

    n "Maybe I should approach her? Or... I don't even know if she's a threat to me or not. "

    call screen prehall

label kirsten_1:
    pause 0.3
    show n01 smile at sprite_show:
        xpos 0.25
    play sound sfx_charm

    n01 "Oh! More students! Are you two the last?" 

    n05 "I think so? I didn't really see anyone else walking around." 

    show n01 cookie
    n01 "Hmm.. It's whatever, come on." 

    n05 "Uh.. where, exactly?" 

    show n01 -cookie
    n01 "The hall, of course! It was everywhere on those posters." 

    n "Posters? Did I read one? I remember something about the hall.. but, not entirely. "

    n01 "I'm Kirsten. The Ultimate Baker."

    n05 "Oh! Right! I'm the Ultimate Author. I think that's what my letter said." 

    show n01 smug
    n01 "You think?" 

    n05 "My memory is a bit off at the moment." 

    show n01 cookie
    n01 "Oh. You could talk to Lukas about it." 

    n05 ".. Lucas..?" 

    n01 "Yeah. He's like a nurse or something."

    show n01:
        xpos 0.25
        ease_cubic 0.5 xpos 0
    show n04 at right with dissolve 
    n01 "So, what about your friend? What's her Ultimate Talent?" 
    d "You stay silent as you glance over at Ezra, giving her the opportunity to speak up. But she doesn't say anything. "

    hide n04 with dissolve

    n05 "Honestly, I don't know either. She doesn't like speaking much." 

    d "As the two of you talk with Ezra following close behind, you find yourself in the hall, surrounded by students who appear just as confused as you. "

    scene schoolhall with fade

    camera:
        perspective True 
        zoom 1.7 xpos 1344 ypos 726
    show n01 smile at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1150 ypos 1080
    n01 "Zoe!! I found two others!"

    show n03 greet at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1600 ypos 1080
    n03 "Aww, you're so cute! I'm Zoe!" 

    n "Wow. Weirdly cheerful. Maybe it's because she's with a friend? "

    show n03 -greet
    show n01 -smile
    n05 "Lythan. Ezra." 

    d "Ezra doesn't say anything in acknowledgment, and it quickly becomes awkward. "

    n05 "So.. what's the deal?" 

    n01 "I don't know. Zoe and I got here first, and everyone else just came after." 

    n "Maybe I should get to know everyone. After all, I- "

    play sound sfx_loud1
    n15 "SILENCE!!" with ComposeTransition(vpunch,after=flash)

    camera:  
        perspective True
        zoom 1.7 xpos 1344 ypos 726
        easein_cubic 0.5 pos (2508, 1298) zoom 4
    
    show n15 yell at sprite_show:
        zoom 0.19 anchor(0.5,1.0) xpos 840 ypos 604
    show n14 proud at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(950, 604)

    hide n03
    hide n01

    d "The sounds of chatter die."
    
    show n14 smug
    n14 "Thanks, Ben."

    show n14 proud
    show n15 -yell
    n14 "Okay. I know we're all confused, and don't really know what's going on. But we need to set things straight, alright?" 

    camera:  
        perspective True
        pos (2508, 1298) zoom 4
        easein_cubic 0.5 zoom 1.7 xpos 1344 ypos 726
    
    hide n14
    hide n15

    show n01 challenge at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1340 ypos 1080

    n01 "And.. who are you?" 

    camera:  
        perspective True
        zoom 1.7 pos(1344,726)
        easein_cubic 0.5 pos (2832, 1298) zoom 4
    hide n01

    show n14 proud at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(950, 604)
    n14 "Param. The Ultimate Entrepreneur." 

    camera:  
        perspective True
        pos (2832, 1298) zoom 4
        easein_cubic 0.5 zoom 1.7 xpos 1344 ypos 726
    hide n14

    show n01 challenge at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1340 ypos 1080
    d "Kirsten scoffs." 

    camera:  
        easein_cubic 0.5 pos (2832, 1298) zoom 4 
    hide n01

    show n14 at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(950, 604)
    n14 "Let's start with some introductions, you want to go first?"

    camera:  
        easein_cubic 0.5 zoom 1.7 xpos 1344 ypos 726
    hide n14

    show n01 at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1340 ypos 1080
    n01 "Fine. I'm Kirsten. The Ultimate Baker." 

    camera:  
        easein_cubic 0.5 pos (21, 745) zoom 2.14 
    hide n01

    show n02 sewing at sprite_show:
        zoom 0.5 anchor(0.5,1.0) pos (411, 900)
    n02 "Aster. Ultimate Designer." 
    n "Designer- Wait. Is he sewing? Where did he even get that?"


    camera:
        easein_cubic 0.5 zoom 1.7 pos (1344,726)
    hide n02

    show n03 at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1600 ypos 1080
    n03 "Hi! I'm Zoe. Ultimate Makeup Artist."
    hide n03

    show n04 at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1740 ypos 1080
    
    d "Everyone turns to look at Ezra. But, she doesn't acknowledge that fact. She just keeps staring at the ground. "

    camera:  
        zoom 1.7 xpos 1344 ypos 726
        easein_cubic 0.5 pos (2832, 1298) zoom 4

    show n14 question at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(950, 604)
    n14 "I think.. you should probably introduce yourself."

    camera:  
        easein_cubic 0.5 zoom 1.7 xpos 1344 ypos 726
    hide n14

    n04 "..."

    n "I should say something. "

    show n05 nerv onlayer foreground at player
    n05 "Hi, I'm Lythan. The Ultimate Author, and this is Ezra. She's my friend."
    show n05 awk
    d "Some people already seem wary of you. But no one says anything."
    hide n05

    camera:
        easein_cubic 0.5 pos (1728, 756) zoom 2.5
    hide n04

    show n06 shock at sprite_show:
        zoom 0.35 anchor(0.5,1.0) pos(1099, 742)
    n06 "Huh? Oh. I'm Yuri. Ultimate Pilot."
    show n06 observe
    n "He looks like he has a lot on his mind at the moment. I can't blame him. This is a weird situation. "


    camera:
        easein_cubic 0.5 pos (981, 774) zoom 2.4 
    hide n06

    show n07 at sprite_show:
        zoom 0.4 anchor(0.5,1.0) pos (795, 776)
    n07 "Chloe."

    camera:  
        easein_cubic 0.5 pos (2832, 1298) zoom 4
    hide n07

    show n14 question at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(950, 604)
    n14 "And your Ultimate Talent?"

    camera:
        easein_cubic 0.5 pos (981, 774) zoom 2.4 
    hide n14

    show n07 away at sprite_show:
        zoom 0.4 anchor(0.5,1.0) pos (795, 776)
    n07 "It's..."

    d "She trails off for a second. "
    
    play sound sfx_point
    show n07 -away
    n07 "{color=#bf9000}Ultimate Charity Volunteer.{/color}"
  

    d "You get the feeling there's more to her than meets the eye."

    camera:
        easein_cubic 0.5 pos (2475, 765) zoom 2.8 
    hide n07

    show n08 wave at sprite_show:
        zoom 0.3 anchor(0.5,1.0) pos (1226, 662)
    n08 "Hi guys. I'm Lukas. Ultimate Nurse."

    n "It's the guy Kirsten was talking about. He looks.. nice. "

    camera:
        easein_cubic 0.5 pos (3069, 819) zoom 3.0 
    hide n08

    show n09 at sprite_show:
        zoom 0.28 anchor(0.5,1.0) pos (1350, 637)
    n09 "Uh, my name is......{w} Max, and....{w} I'm the.......{w} Ultimate Shooter." 

    play sound sfx_point
    n "{color=#bf9000}Ultimate shooter{/color}..?"

    camera:
        easein_cubic 0.5 pos (630, 666) zoom 2.8
    hide n09 

    show n10 omnious at sprite_show:
        zoom 0.3 anchor(0.5,1.0) pos (580, 624)
    n10 "Heh. Have you ever made a deal with the devil? I bet you haven't."

    play sound sfx_dull
    show n05 pensive onlayer foreground at player
    n "..."
    hide n05

    play sound sfx_point
    show n10 chunni
    n10 "The name's Ranip. Also known as, {color=#bf9000}Astravore{/color}. Ultimate Conspiracy Theorist. But I believe I'm just a speaker of the truth." with flash

    camera:
        easein_cubic 0.5 pos (0, 549) zoom 2.4 
    hide n10

    show n11 at sprite_show:
        zoom 0.4 anchor(0.5,1.0) pos (193, 689)
    n11 "I'm Leila. The Ultimate Artist."

    n "Oh, I should get to know them better. Maybe they can give me some tips, then I can save up some money without needing to hire an illustrator for my book. "

    camera:
        easein_cubic 0.5 pos (3096, 756) zoom 2.8 
    hide n11

    show n12 at sprite_show:
        zoom 0.3 anchor(0.5,1.0) pos (1461, 664)
    n12 "Hi. I'm Drix. Ultimate Speed Eater."

    n "He looks approachable. He doesn't seem like the type to rot in a place like this. "

    camera:
        easein_cubic 0.5 pos (630, 666) zoom 2.8
    hide n12

    show n13 at sprite_show:
        zoom 0.3 anchor(0.5,1.0) pos (440, 624)
    n13 "Hi guys... uh.. I'm Shubhum... Ultimate Cyborg."

    n "Cyborg? I didn't even know those existed in real life. That's pretty cool. I wonder if I can get him to do some kind of brain scan? "

    camera:  
        easein_cubic 0.5 pos (2832, 1298) zoom 4
    hide n13

    show n14 proud at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(950, 604)
    n14 "I already introduced myself, but I'm Param. Ultimate Entrepreneur. It's great meeting everyone here."

    n "Out of all of us here, he probably has the best chance at succeeding in life. As the current 'leader', I should get on his good side."
    
    camera:  
        easein_cubic 0.5 pos (2508, 1298)
    hide n14

    show n15 at sprite_show:
        zoom 0.19 anchor(0.5,1.0) pos (840, 604)
    n15 "Hi everyone. I'm Benjamin. Ultimate Musician."

    n "I guess the pink highlights kind of speak for themselves. "

    camera:  
        easein_cubic 0.5 pos (1995, 1298)
    hide n15

    show n16 at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos (738, 604)
    n16 "I'm Diyon. Uh, Ultimate Doctor."

    n "Maybe I should ask him about the memory loss. He looks kind of scary though.. I'll talk to someone else first, then I'll ask him about it later. "

    camera:
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79
    show n17 at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos (1080 , 604)
    n17 "Uh... Sean. Ultimate-"

    "Before Sean can finish speaking, the floor underneath the students begins to shake. "
    play sound crumble

    scene sean_1 with fade
    camera:
        pos (-462, -565) zoom 0.5 
    #fade black scene cg kaboom boom boom

    n01 "What is that!?"

    n17 "..."

    n14 "Yo. Sean. Don't move, okay?"

    play sound crumble

    d "Most of the students are already beginning to step away, noticing the large cracks appearing on the walls and ceiling. The entire hall seems bound to collapse. "

    n17 "I'm not-"

    n13 "Uhhh... I think he should move though."

    d "Shubhum uses his eyes to track movement coming from somewhere above them. "

    show sean_2 with dissolve

    n14 "It's fine. Take my hand. We'll move slowly."

    play sound crumble
    n17 "Param-"

    d "Lukas moves to protect you, shielding your gaze." 

    show sean_3 with vpunch
    play sound crunch
    
    "CRASH!"

    d "The students watch helplessly as a chunk of the ceiling breaks off and crushes Sean right where he's standing. "

    d "For a moment. Everyone is dead silent. "

    play sound sfx_loud1
    n06 "AAAHHHHHHHH" with hpunch

    n "Why is he screaming? "

    d "Param and Shubhum are splattered with blood. Both of them are frozen in place, staring at where Sean was standing just seconds ago. "

    show mc og:
        xanchor(0.5) yanchor(1.0) ypos -1.0 xpos 0.5
        linear 0.5 ypos 0.25

    d "There's barely any time to comprehend what just happened as a teddy bear suddenly falls from where the ceiling had just given away, landing right on top of the rubble."

    n "This is it. I'm going insane. "

    scene schoolhall_rubble
    camera:
        pos (4128, 1793) zoom 4.79 

    play sound monochang
    show mc at sprite_show:
        pos (0.52, 423) zoom 0.13 
    mc "Good morning, students! I am Monochang, your teacher for this school semester!"

    mc "Oh. It appears we've already lost a student. That can't be right."

    camera:
        easein_cubic 0.5 pos (4722, 1865) 

    show ms at sprite_show:
        pos (0.59, 459)  zoom 0.13 
    d "There's a puff of smoke, and another teddy bear slowly emerges, standing beside Monochang. He has a strangely realistic face with black and white coloring pasted on. "

    n "... Wait isn't that-"
    camera:
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79 
    mc "This is my teaching assistant for the year, Monosean."
    camera:
        easein_cubic 0.5 pos (4722, 1865) 
    ms "..."
    camera:
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79 
    show mc smart
    play sound sfx_point
    mc "For this {color=#bf9000}killing school life{/color}, we will be the people in charge of you."

    camera:  
        easein_cubic 0.5 zoom 1.7 pos (1344,726)

    show n03 sweat at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1600 ypos 1080
    n03 "Uhm. What do you mean by killing school life?"
    hide n03

    camera:  
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79 
    mc "You are all placed here in this academy to participate in a killing game. If you take a look around, you might realize that you can't leave. "
    "The only way you can leave is to kill someone and get away with it. You have to stay here until you get away with murder, and everyone else dies or if only 2 people are left."


    d "You glance around, trying to get a read on everyone's expressions. Most of them just look shocked or confused." 

    camera:  
        easein_cubic 0.5 pos (2769, 1577) zoom 4.46 

    play sound sfx_loud1
    show n14 blood2 at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(833, 604)    
    n14 "This is absurd! There's no way we'd participate in a killing game."with vpunch

    camera:
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79 
    hide n14 

    play sound sfx_loud2
    show mc angry with vpunch:
        pos (0.52, 423) zoom 0.13 

    mc "You must. Or else, you'll spend your whole lives stuck in this school!"

    camera:  
        easein_cubic 0.5 zoom 1.7 xpos 1344 ypos 726

    show n01 distress at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1340 ypos 1080

    d "Your eyes land on Kirsten, who already looks horrified at the thought of spending her entire life at school. "

    n "Okay.. well.. I just hope I'm not the first victim."

    camera:
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79 
    hide n01

    show mc smart
    d "Monochang drones on about some school regulations, e-handbook, and student ID cards."
    hide mc with Dissolve(0.5)
    d "You're not really listening.  "

    camera:
        easein_cubic 0.5 pos (2475, 765) zoom 2.8 

    show n08 think at sprite_show:
        zoom 0.5 anchor(0.5,1.0) pos (1226, 662)    
    n "Why did Lukas jump to protect me? He doesn't even know who I am-"

    show n08 -think
    d "Lukas notices your staring and turns to face you. "

    d "You quickly look away. "
    hide n08

    n "He's weird. "

    camera:
        easein_cubic 0.5 zoom 1.7 pos (1344,726)

    show n04 at sprite_show:
        zoom 0.55 anchor(0.5,1.0) xpos 1740 ypos 1080
    d "You glance at Ezra. It's hard to read her expression. "
    hide n04

    camera:
        easein_cubic 0.5 pos (4128, 1793) zoom 4.79 
    d "When you look back at Monochang, you find that she's already left. "

    d "Now that everything's calmed down, you can feel the weight of the silence in the room. Everyone is looking at the other with either suspicion or fear. "
    
    camera:  
        easein_cubic 0.5 pos (2508, 1298) zoom 4

    show n15 stress at sprite_show:
        zoom 0.19 anchor(0.5,1.0) pos (840, 604)
    n15 "Alright, guys. Uhm. Let's just- let's just look around first, okay? Clear our heads and everything."
    hide n15

    d "You glance at the students standing around in the hall." 

    d "It appears they've all already settled into their own groups while you weren't paying attention."

    camera:
        zoom 1.0 pos(0,0)

    call screen hall_interaction()

label ranip_shubhum_1:
    play sound transition
    pause 0.3
    show n10 at sprite_show:
        xpos 0.45 
    show n13 at sprite_show:
        xpos 0.0 ypos -90

    n10 "You're the Ultimate Cyborg, right?"

    n13 "Uhhh.. yeah- yeah I am."

    play sound sfx_point
    show n10 point
    n10 "I know what you are."

    show n13 shock
    n13 "What do you mean you know what I am?"

    n10 "You're AI, like the bear thing."

    n13 "I- Yeah.. I guess I-"

    play sound sfx_loud1
    show n10 point glasses with ComposeTransition(hpunch,after=flash)
    n10 "An Actual Indian."

    n13 "... What?"

    n10 "Haven't you heard? There was an AI database that was revealed to just be run by Indians. I know you're one of them."

    n13 "I mean.. I did hear about that but-"

    play sound sfx_loud3
    show n10 point -glasses with hpunch
    n10 "Shut up, Indian! I don't listen to AI."

    hide n10
    hide n13
    show n05 pensive at player
    n "... He's weird. Honestly, they're both weird. "

    n "I hope I never have to talk to either of them again. "
    hide n05
    
    call screen hall_interaction


label yuri_chloe_1:
    play sound transition
    pause 0.3
    show n06 at sprite_show

    show n07 distress at sprite_show:
        xpos 0.45

    play sound sfx_charm
    n06 "Don't worry guys, the alpha's gonna protect you, cause I lead the pack."

    play sound sfx_loud2
    show n07 puke with hpunch

    d "Chloe throws up."

    show n06 scream
    n06 "Oh shit! Are you okay??"

    play sound fall
    show n07 puke:
        linear 0.1 yoffset 1000
    with vpunch


    show n06 shock:
        linear 0.3 xpos 0.25
    n06 "Just- just like sit down first. I think there's a sick room somewhere."

    n06 "Uh, Lythan? Can you stay with her for a second?"

    show n05 awk at player
    n05 "..." 
    hide n05

    show n06 scream
    n06 "Wait- Where are you going-?"
    hide n06
    n "He's got it. I'm not dealing with that right now. "

    call screen hall_interaction

label param_ben_diyon_1:
    play sound transition
    pause 0.3

    show n16 at sprite_show
    show n14 shirt blood at sprite_show:
        xpos 0.55

    show n15 at sprite_show:
        anchor(0.5,0) pos (0.5,54) zoom 0.95

    d "Param looks upset." 
    
    n15 "Hey, dude.. uhm.. Are you okay?"

    n14 "I'm.. not sure. I feel like I'm the reason Sean died."

    n15 "It's not your fault, you didn't know that was going to happen."

    n14 "... I guess. I need to get myself together."

    n15 "Yeah. I'm here if you need anything."

    d "There's a beat of silence." 

    show n05 awk at player
    n "This is awkward. "
    hide n05

    show n14 shirt blood2

    n14 ".. Do you guys remember anything? Like, outside of this school?"

    n15 "Uhh.. no. Not really."

    n16 "I don't remember a lot either."

    n14 "Isn't that a little suspicious? Where did our memories go?" 

    n15 "Monochang probably had something to do with it. She isn't like a normal teddybear."

    n14 "Diyon. Do you think you could look into that?"

    n16 "Yeah. Sure. I'll see what I can do."

    n15 "We should ask the others, maybe they've lost their memories too."

    show n14 shirt blood
    n14 "Good idea." 

    hide n14
    hide n15
    hide n16

    n "They seem to be getting along. Maybe I should check on Diyon later, I don't like having missing memories. "

    call screen hall_interaction

label lukas_max_1:
    play sound transition
    pause 0.3

    show n09 at sprite_show:
        xpos 0.5

    show n08 think at sprite_show
    n09 "Why were you protecting Lythan earlier?"

    show n08 suggest
    n08 ".. I don't know. He just happened to be the closest to me."

    n08 "I would've done the same for anyone."

    n09 "Wasn't Yuri close to you as well?" 

    n08 "Like I said, I don't know. I just moved."

    d "Max seems suspicious of Lukas." 

    n09 "Okay."

    hide n09
    hide n08

    n "That's the ultimate shooter, right? I wonder why he cares. "

    n "He's right though. I don't buy Lukas's reason. "

    call screen hall_interaction

label zoe_drix_1:
    play sound transition
    pause 0.3

    show n12 question at sprite_show
    n12 "So.. uh.. how we feeling?" 

    d "Most people don't seem to realise Drix said anything. "

    show n03 judge at sprite_show:
        xpos 0.5
    n03 "Disgusted. That was messed up. Sean didn't even do anything." 

    n12 "Yeah.. poor guy." 

    n03 "Honestly, why did that even have to happen? Monochang probably knew that was going to endanger a student and she just did it anyway. That's not what a ‘teacher' does." 

    show n12 pensive
    n12 "Yeah. I don't like Monochang either. I don't even think she's a teacher, bro. She's like a teddy bear." 

    n03 "Right? Does she even count as a registered teacher? Like, did she ever go to university and get an academic degree or anything?" 

    hide n12
    hide n03
    d "You're not particularly interested in the rest of their conversation."

    n "Those are some good questions. I haven't even considered Monochang's background yet. Why is she a bear? Was she a human once?"

    call screen hall_interaction 

label kirsten_zach_1:
    play sound transition
    pause 0.3

    show n01 distress at sprite_show:
        xpos 0.5

    n01 "Oh.. my god... I- I can't believe it. He- He's dead." 

    n01 "He was just right there! Now he's- he's some kind of bear? How- how does that work? What is happening?" 

    show n11 at sprite_show
    show n01 stress:
        xzoom -1
    d "Kirsten notices Leila standing alone. "

    show n01 stress:
        linear 0.5 xpos 0.25
    n01 "H-hey.. uhm.. how are you feeling?" 

    show n11 tilt
    n11 "About what?" 

    n01 "About what just happened." 

    n11 "What happened?" 

    show n01 distress 
    n01 "..." 

    n01 "Are- are you serious? Sean just died!" 

    show n11 away
    n11 "Oh. I'm... I wasn't really looking." 

    n01 "What? How were you not looking?" 

    n11 "I was drawing." 

    show n01 stress
    n01 "So you didn't- you didn't see him..." 

    n11 "I heard it. But I didn't see anything." 

    n01 "Oh.. well.. w-what are you drawing?" 

    d "Leila looks mildly uncomfortable as Kirsten tries to look at their drawings.  "

    n "I should probably check on Kirsten later. She seems to be taking the death the hardest." 
    hide n01
    hide n11

    camera:  
        easein_cubic 0.5 pos (2769, 1577) zoom 4.46 

    show n14 shirt blood2 at sprite_show:
        zoom 0.2 anchor(0.5,1.0) pos(833, 604)    

    n "..."
    hide n14

    camera:
        easein_cubic 0.5 zoom 1.0 pos(0,0)
    n "She's the most obvious about it at least. "

    call screen hall_interaction


label aster_ezra_1:
    play sound transition
    pause 0.3

    show n02 observe at sprite_show:
        xzoom -1

    show n04 at sprite_show:
        xpos 0.5

    d "Aster stares at Ezra. "

    d "Ezra looks nervous. "

    d "It's completely silent. "

    n05 "... What are you doing?"

    n02 "Observing."

    n05 "Who? Ezra?"
    
    hide n04 with dissolve
    show n02 inform
    n02 "{cps=*2}Yes. She's quite interesting. She refused to speak up in the hall when everyone else did, you had to speak up for her, and as a result, we don't even know what her ultimate talent is. It could be anything, her appearance doesn't hint at any obvious ultimates, but she can't have come from the reserve classes either, so she has to have an ultimate like the rest of us. There are some ones I can immediately discard but-{/cps}" 


    n05 "You know she's gone, right?" 

    show n02 observe
    d "Aster turns to look at where Ezra was just standing. "

    show n02 smile
    n02 "Oh. You scared her off." 

    play sound sfx_dull
    show n05 pensive at player
    d "You glare at Aster. "

    d "Aster seems unbothered. "
    hide n05
    hide n02

    n "Sure. I was the one who scared her off. Definitely not the person who was just speculating about her right in front of her face. "

    call screen hall_interaction

label hall_cont:
    play sound transition
    pause 0.3
    
    n "... I don't really want to talk to anyone. "

    show n08 at sprite_show:
        xpos 0.25
    n08 "Hey. Lythan, right?" 

    n05 "?"

    n08 "I just wanted to see how you were doing. You were quite close to Sean when he.. uh.." 

    n05 "I'm fine." 

    show n08 concern
    n08 "Are you sure? I-" 

    n "Who does this guy think he is?"

    n08 "-you looked kinda scared. So I-" 

    n "Me? Scared? "

    n05 "I said I'm fine." 

    show n08 think
    n08 "..."

    n08 "Yeah. Right. Sorry." 

    d "Judging from his sudden shift in demeanour, you get the feeling that you should apologise."

    n05 "... Sorry." 

    show n08 -think
    n08 "No, it's fine. Really." 

    n "He looks like the protagonist type, insufferable. "

    hide n08

    d "You abruptly turn away without another word as your eyes land on the other students, silently observing each of them. "

    show n05 depressed at player
    n05 "(sigh)"
    hide n05

    d "Reluctantly, you approach one of the students. "

    show n01 stress at sprite_show:
        xpos 0.25

    n05 "Hey, Kirsten."

    show n01 distress at jumpy
    n01 "Oh! Uhm, hi."
    show n01 stress

    d "Kirsten appears more jumpy, and fidgety. "

    n05 "Are you feeling okay?"

    n01 ".. No, not really." 

    n01 "I tried to distract myself with Zach's drawings, but I don't think it really worked.." 

    show n01 distress

    n01 "Sean was there.. a-and- and then he was just-..."

    d "Kirsten doesn't appear to be able to pull herself together. "

    n05 ".. Let's not focus on that for now. We should-" 

    play sound sfx_loud1
    show n01 distress with hpunch
    n01 "How are you so calm about this!? This is insane!! Someone just died!!" 

    show n05 depressed at player
    n "Ugh. "
    hide n05

    n05 "It's just the shock. I haven't.. fully comprehended it yet." 

    n01 "Still! Isn't this crazy!? We're stuck in a killing game! I never should've come here!!" 

    n05 "Okay. Kirsten. I know it's hard. But you have to calm down. Panicking isn't going to do anything right now." 

    n01 "I know that! But I can't just- How am I supposed to calm down in a place like this??" 

    n05 "Would it make you feel better if we stuck together? At least for today. We can just.. act like everything's alright." 

    n01 "I- I don't know." 

    d "Kirsten is wary of you. "

    n05 "I promise I won't hurt you. I just want to look around with someone. I think it'll be safer, since we can protect each other." 

    show n01 stress
    d "Kirsten appears to still be on edge, but she nods her head."

    n01 "O-okay. We'll stick together."

    d "You give her a small smile. What you hope is reassuring. "
    

    $ cookery_room = False
    $ chemistry_lab = False
    menu: 
        n05 "where should we goo"

        "Cookery room": 
            n01 "What about the cookery room?"

            n05 "There's a cookery room?"
            n01 "Yeah. You can check the e-handbook. It has a map."

            n05 "... What handbook?"


            n01 "The one Monochang was just talking about."

            n05 "Oh. Yeah. I forgot. Sorry."

            show n01 -stress
            n01 "You're so silly."

            n "Silly? I'm going to-"

            n05 "Let's just go."

            jump cookery_room_1

        "Chemistry lab":

            n01 "Wait, let me check my e-handbook first."

            n05 "... What handbook?"


            n01 "The one Monochang was just talking about. It has a map, remember?" 

            n05 "Oh. Yeah. I forgot. Sorry."

            show n01 -stress
            n01 "You're so silly."

            n "Silly? I'm going to-"

            n05 "The chemistry lab looks pretty interesting."

            n01 "Really? I hate science."

            n05 "Let's go check it out first then, just to get it over with."

            jump chemistry_lab_1

label cookery_room_1:
    play sound transition
    scene cookeryroom with fade
    pause 0.3

    play music "beautiful_day(mastered).mp3"
    $ cookery_room = True

    play sound sfx_charm
    show n01 at sprite_show
    n01 "Woah. It's way nicer than I expected."
    hide n01

    show cookeryroom_stove with dissolve
    d "You look around the cookery room, and your eyes land on the stove."

    "Kirsten appears to have wandered off. "

    "You approach the stove, and turn it on. "

    "The fire ignites, flickering to life. " 

    show n01 smug at sprite_show:
        xpos 0.5
    n01 "Uhm.. Lythan? What are you doing?"

    n05 "Nothing."

    d "Your gaze lingers on the bright red flames, before reluctantly turning it off. "

    n05 "Just.. surprised it works is all."

    show n01 cookie
    n01 "Yeah, I guess."

    n05 "..."

    show n01 -cookie
    n01 "..."

    n05 "Well.. at least you don't seem as nervous anymore."

    show n01 smile at jumpy
    n01 "Yeah! I was feeling scared before, but I feel better now."

    d "Something about Kirsten seems to have changed. "

    n01 "We should bake something together. It's my favourite way to calm down."

    n05 "I'd rather continue looking around the school first."

    n01 "That's fair."

    if chemistry_lab == False:

        show n01 -smile 

        n01 "Where else do you want to go?"

        n05 "The chemistry lab. I noticed it was open earlier."

        n01 "Really? Why?"

        n05 "I just want to check it out."

        n01 "Oh. Curious?"

        n05 "Something like that."

        jump chemistry_lab_1
        
    else:
        jump free_time

label chemistry_lab_1:
    play sound transition
    pause 0.3
    play music "beautiful_day(mastered).mp3"
    scene chemlab with fade

    $ chemistry_lab = True

    d "Ben and Diyon briefly look up from the table."

    show n15 smile at sprite_show:
        anchor(0.5,0) pos (0.83,54) zoom 0.95
    n15 "Hi, Lythan. Hi, Kirsten."

    show n16 at sprite_show:
        xpos 0.33
    n16 "Oh. Hi."

    show n01 at sprite_show
    n01 "What are you two doing in here?"

    n16 "Param told me to look into his memories, he says they're missing." 

    show n01 cookie
    n01 "Now that you mention it, I can't seem to remember much either." 

    d "You nod your head to signal that you're missing some memories too. "

    n16 "From what I've gathered, it's happening to all of us. I don't know if I'll find anything but I can try." 

    n05 "Thanks for your efforts anyway." 

    n05 "Where's Lukas? He's not helping you guys?"

    show n15 -smile
    n15 "I'm not sure. I think he went off with Max."

    n "Max.. that's the ultimate shooter. "

    n "I shouldn't have approached Kirsten. I need to keep an eye on them. "

    n05 "Is it okay if we look around? I don't want to disturb you or anything." 

    n16 "It's fine. Just don't be too loud." 

    n05 "Got it. Thanks." 

    hide n15
    hide n16
    hide n01

    call screen chemistry_lab_2

label table:
    play sound transition
    pause 0.3

    show chemlab:
        pos (-0.31, 1.84) zoom 3 
    d "You stare at the bunsen burners sitting on the desks. "

    "Before you know it, you've already walked up to one of them. "

    "You try to turn it on. But nothing happens. "

    show n05 depressed at player
    n05 "..."
    d "You try to turn it on again. But it doesn't work. "
    hide n05 

    n "That's stupid. What's the point of having it if it doesn't even work?" 

    show chemlab:
        pos (0.5, 1.0) zoom 1

    call screen chemistry_lab_2

label cupboard:
    play sound transition
    pause 0.3
    show cupboard with dissolve
    d "You look through the cupboards. "

    d "Most of them are labelled with words you don't understand. "

    d "There are so many labels on these things. Poisons, corrosives, explosives, even.. "

    play sound sfx_point
    n05 "Flammables." 

    n01 "What?" 

    n05 "Why are you so close to me?" 

    n01 "Why not?" 

    d "You resist the urge to roll your eyes. "

    n01 "What do these symbols mean?" 

    n05 "They're just like poisons and stuff. This one's corrosive. This one is just 'harmful'. I'm not sure what that's supposed to mean." 

    n01 "Ohh and there's flammable stuff too?" 

    n05 "Yeah." 

    d "Kirsten nods her head in understanding. "

    hide cupboard

    call screen chemistry_lab_2

label diyon_1:
    play sound transition
    pause 0.3
    
    show n16 at sprite_show:
        xpos 0.25
    n16 "... What?" 

    n05 "Nothing." 
    hide n16

    call screen chemistry_lab_2

label ben_1:
    play sound transition
    pause 0.3
    show n15 at sprite_show:
        xpos 0.5
    n15 "What are you doing?"

    show n01 at sprite_show
    n05 "We're just looking around."

    if cookery_room == True:
        n01 "We just went to the cookery room!"

        n15 "How was it?"

        n01 "It's really nice there." 

        n15 "Cool. Maybe I'll go check it out myself later."

    if cookery_room == False:
        n15 "I saw that the cookery room was open. Have you guys already gone there?"

        n01 "Not yet. But we'll check it out after this."

        n05 "Not even a 'maybe'?"

        show n01 cookie

        n01 "Hey, it's only fair we go somewhere I want to go after this."

    hide n01
    hide n15
    call screen chemistry_lab_2

label kir_cont:
    play sound transition
    pause 0.3
    if cookery_room == False:

        show n01 at sprite_show:
            xpos 0.25
        n01 "Are you done looking around?"

        n05 "Yeah."

        show n01 smile at jumpy

        n01 "Oh, yay! Let's go to the cookery room then."

        n "I was hoping she would forget about that.." 

        n05 "Sure."  

        jump cookery_room_1

    else:
        jump free_time

label free_time: 
    play sound transition
    pause 0.3

    scene corridor with fade

    show n01 cookie at sprite_show:
        xpos 0.25
    n01 "Hmm. Now what?"

    n05 "There's a couple of hours before it gets dark, and the school is quite big. I'm sure there are still a couple of things that we missed."

    n01 "Ugh. I don't really feel like walking around anymore."

    n05 "I still want to look around, will you be fine on your own?"

    show n01 -challenge
    n01 "Yeah. I already told you I feel a lot better now, silly."

    n05 "Yeah.. just making sure. Where will you go?"

    n01 "I'll probably just stay in one of the empty classrooms for now and rest, or maybe I'll get something to eat from the tuck shop." 

    n05 "Alright, see you later. Stay safe."

    n01 "Thanks, you too. Bye!" 

    hide n01 

    d "You watch Kirsten as she walks off, before heading off on your own."

    d "You don't make it very far before you hear some familiar voices coming from somewhere down the hall. "

    play sound transition
    show n13 shock at sprite_show:
        xpos -162 ypos -90
    n13 "I don't understand why you're still here if you think I'm AI."

    show n10 at sprite_show:
        xpos 0.25
    n10 "Because I'm not gullible. I don't trust you." 

    n13 "But why though?" 

    play sound sfx_loud1
    show n10 point with hpunch
    n10 "Because I don't trust you! You're probably recording us to use as data, aren't you? I know what your kind are."

    n13 "Uhm.. no? I- I don't even know how to do that."

    n10 "Hey! Writer, right? Do you trust this AIslop bot?"

    n05 "I.. don't think I know him well enough to decide."

    show n10 -point
    n10 "(sigh) This is why RAM is worth $10,000 by the way."

    n13 "What? Where did you get that?"

    play sound sfx_charm
    show n10 omnious
    n10 "My genius intellect, obviously." 

    n05 "He made them up." 

    play sound sfx_loud3
    show n10 point with hpunch
    n10 "Man, shut up. You're probably AI too."

    n05 "Is everyone AI to you or something?"

    show n02 inform with dissolve:
        xpos 0.62
    d "Aster suddenly materializes behind you. "

    n02 "Well.. our Ultimate Conspiracy Theorist here could be right. How are we to know who's really 'real', and who isn't?"

    n05 "I thought you were the Ultimate Designer, not the Ultimate Philosopher."

    show n02 smile
    n02 "Yeah. But I'm multitalented."

    d "You roll your eyes."
        
    show n10 omnious
    n10 "See? At least someone gets me!" 

    show n02 observe
    n02 "Yeah. Anyway, I found some empty dorms on the second floor. Me thinks that's where Monochang wants us to sleep."

    play sound sfx_charm
    show mc at sprite_show:
        xpos 0.36
    show n10:
        easein_cubic 0.5 xpos 0.16
    d "Before any of you can say anything, there's a puff of smoke and Monochang appears before you."

    mc "Yes. That is where your dorms are. Each of you have your own dorms, matching your class number." 

    mc "Your curfew is at 10PM every night. Please be aware that you are not allowed into other people's dorms, even if you are the same gender."

    show n10 -omnious
    n10 "Oh, what? Really?"

    show mc smart
    mc "Yes-ah, Ranip. It states quite clearly in the school regulations. Am I correct?"

    show n13 -shock
    n13 "{cps=*0.5}Uhh.. yeah. I think it says- {/cps}{nw}"

    n05 "So, how do we get in our dorms?"

    mc "You may unlock it with your e-handbook. So, keep your e-handbook with you at all times." 

    d "The other students give a small nod of their heads, and Monochang takes it as her sign to leave, disappearing into a puff of smoke."
    hide mc
    show n10:
        easein_cubic 0.5 xpos 0.25

    d "You cough, accidentally inhaling some of the smoke."

    n05 "Does she always have to do that?"

    n10 "Yeah. That's how you know she's the main villian."

    n05 "What 'main villain'? What are you talking about?"

    show n10 chunni
    n10 "Those who know."

    n13 "She is kinda evil."

    n05 "There aren't any villains. You are aware this isn't actually a game right?"

    n10 "Oh yeah? How do you know this isn't a game? Doesn't this setup feel like a game to you?"

    n05 "Well.. yeah. But that's literally because we're trapped in a sadistic game for some bear." 

    n10 "Yeah, she has like- superpowers. Like a supervillain!" 

    show n02 smile at jumpy
    d "You glance over at Aster, who seems thoroughly entertained with the conversation."

    n05 "Whatever." 

    hide n02
    hide n10
    hide n13




    d "You walk off with a scoff. Luckily, the three of them are too engrossed in their conversation to care about your departure. "

    n "At least those guys are the weirdest ones. "

    d "The rest of the corridor is empty, and you take some time to enjoy the silence you have. "

    d "You get the feeling that these moments of peace are going to be few and far between."

    n "... Something about Sean's death feels strange... "

    n" Maybe there's a detail I missed, or maybe I'm just overthinking it. "

    n "Either way, I should check out the hall. There's no harm in taking a look, right? "
    
    show corridor_boards
    d "Before you leave, you notice the little drawings plastered on the board next to you."

    scene stairs with fade

    pause 0.3
    d "You begin to make your way down the stairs, and nearly ram straight into two students on their way up. " with hpunch

    show n06 shock at sprite_show
    show n07 at sprite_show:
        xpos 0.5
    n06 "Oh. Sorry."

    n07 "..."

    n05 "It's fine. I'm sorry too." 

    n05 "And.. uh, Chloe? I'm sorry for not really helping earlier when you threw up. I probably should've." 

    show n07 away
    n07 "It's fine."

    n05 "How are you feeling now?" 

    d "Chloe shrugs her shoulders. She seems to prefer staying silent for now. "

    n "That makes sense.. she did throw up not too long ago. She probably doesn't want to strain herself. "

    show n07 -away
    n05 "So.. did you ever manage to find that sick room?"

    show n06 observe
    n06 "Yeah. It's on the ground floor." 

    n05 "Good to know. Take care, guys."

    n06 "Thanks. You too."

    hide n06
    hide n07

    n "Socialising is such a pain. I hope at least one of them trips over something."

    d "Thankfully, the two of them continue to make their way upstairs and leave you alone once again."

    n "I hope someone gets away with murder soon. I'd rather be dead than stuck here. "

    d "You return back to your thoughts as you continue down the stairs, thinking back to Sean, and his death in the school hall. You try to recall what you can, but your memories are mostly filled with suspicion towards Lukas. "

    n "I shouldn't have gotten so caught up in suspecting him. "

    n "Wait, isn't that- "

    show n04 at sprite_show:
        xpos 0.25
    play sound sfx_point
    n05 "Ezra?" with flash

    show n04 arm doubt at jumpy
    n04 "!"

    n05 "I haven't really seen you since we left the hall. How are you holding up?" 

    show n04 arm away
    n04 "Uhm.. I think I'm okay." 

    n05 "Where have you been?" 

    n04 "I've just been wandering around." 

    n05 "Awesome. Have you found anything interesting?" 

    n04 "Not really.." 

    n05 "Oh. That's a shame. Well, I'm going to visit the hall if you want to come?" 

    show n04 -arm
    n04 "I'm okay. I just came up." 

    n05 "Oh, right. Sorry. I'll just go then, stay safe." 

    d "Ezra gives a small nod of her head before walking off. "
    hide n04 with dissolve

    d "You feel a little silly for inviting her to go down to the hall with you. "

    n "... Maybe Kirsten was right.."

    d "As you finally reach the ground floor, you hear some loud noises. "

    n "What is that? "

    n "I should check it out. "

    scene cafeteria with dissolve

    d "The noises lead you to the cafeteria, where you find Lukas and Max laughing together." 

    scene steamtable with dissolve

    show n08 wave at sprite_show
    n08 "I can't believe that worked." 

    show n09 smile at sprite_show:
        xpos 0.5
    n09 "Right?" 

    n05 "?" 

    show n08 -wave
    n08 "Oh. Hi." 

    d "Lukas' smile doesn't waver, even as he looks at you. "

    show n09 -smile
    d "Max appears to be a little more on guard. "

    n05 "What are you guys doing in here?" 

    show n08 suggest
    n08 "Uh, don't worry about it" 

    n09 "You can get free food if you climb over." 

    n05 "What? Really?" 

    n08 "Yeah. Wanna try?" 

    n "..."

    n "I probably shouldn't. "

    n05 "How do I do it?" 

    n08 "You just go like this." 
    hide n08
    hide n09

    pause 1.0
    show n08 full:
        rotate 90 zoom 0.6 pos(-135,-300)
        linear 0.5 xzoom -1 pos(-135,-828)
    pause 0.5
    hide n08 with dissolve

    n "That looks a little awkward. "

    show n09 smile at sprite_show:
        xpos 0.5
    n09 "You messed it up, bro." 

    show n08 suggest at sprite_show
    n08 "Oh, did I?" 

    n09 "Yeah. It's like this." 
    hide n09
    hide n08

    show n09 full:
        rotate 90 zoom 0.6 pos(-135,-300)
        linear 0.5 xzoom -1 pos(-135,-828)
        linear 0.3 rotate 180
    d "Max proceeds to try and demonstrate how they climbed over, only to somehow mess it up even more than Lukas. "
    hide n09 with dissolve

    d "The two of them briefly look at each other and immediately burst out laughing again. "

    show n08 wave at jumpy
    n08 "You suck." 
    show n09 cat at sprite_show:
        xpos 0.5
    n09 "It was better." 

    n08 "No, it was not!" 

    show n05 awk at player
    n "... I feel like I'm intruding on something. "

    n "Maybe I should just go- "
    hide n05

    show n08 suggest
    n08 "Do you still wanna try?" 

    n05 "Will you help me if I mess it up?" 

    play sound sfx_point
    n08 "Of course. {color=#bf9000}Trust me.{/color}" 

    n "You freeze at his words."

    n "{color=#bf9000}Trust{/color}..? "

    n "Can I really trust anyone here? "

    n05 "I barely even know you." 

    show n08 concern
    n08 "Oh, right. Un-trust me." 

    n05 ".. 'don't trust me'?" 

    show n08 -concern
    n08 "Oh, yeah." 

    show n09 -cat
    d "Max lets out an exaggerated sigh, earning a playful glare from Lukas. "

    show n08 defense
    n08 "Yo, I don't wanna hear you sighing, you literally messed up-" 

    show n09 smile
    n09 "I didn't mess it up!" 

    n "How did these two even get so close? "

    n "Wasn't Max just suspicious of him earlier? "

    d "You watch the two of them bicker for a moment before they finally seem to remember that you exist too. "

    n09 "Hey Lukas, aren't you going to help him?" 

    n05 "It's fine. I got it." 

    d "Before Lukas can get another word in, you take a couple of steps back. "
    hide n09
    hide n08 with dissolve

    show n05 full:
        rotate 90 zoom 0.6 pos(-135,-300)
        linear 0.5 xzoom -1 pos(-135,-828)
    d "With a running start, you just barely manage to cross over and get past the steam table. "
    hide n05 with dissolve

    show n08 suggest at sprite_show
    n08 "Hey! That was pretty good." 

    show n09 nerd at sprite_show:
        xpos 0.5
    n09 "Hmm.. I've seen better." 

    n05 "Shut up." 

    d "You look around, but don't find anything that strikes you as odd. It's just a normal cafeteria. "

    n05 "Why don't you guys just use the door."

    n08 "It's locked."

    n05 "But there's still food here?"

    n08 "Yeah. I'm not sure why."

    n05 "Maybe it was supposed to be some kind of test?"

    show n09 smile
    n09 "Bro, what kind of test is that?"

    n05 "I don't know. Maybe we were supposed to find the key or starve."

    show n08 wave
    n08 "It's fine."

    n05 "I guess if it works, it works."

    hide n08
    hide n09
    d "You decide to get some food anyway, since you're already here. "

    d "You listen to Lukas and Max interact with minimal input. Max's initial suspicion seems to have already faded away by now. The two look more like close friends than strangers who met just hours ago. "

    d "You're not sure how long you spend in the cafeteria, but you eventually glance over at the clock, and decide to leave."

    n05 "So.. how do I get back out?"

    show n08 suggest at sprite_show
    n08 "You can probably climb onto the... uhh.. table thing."

    n05 "The steam table."

    n08 "That's what it's called?"

    n05 "Yeah."
    hide n08

    d "You look around, trying to figure out how to climb over."

    play sound sfx_point
    show n05 depressed at player
    n05 "...?"
    hide n05

    show n09 at sprite_show:
        xpos 0.25
    n09 "What?"

    play sound sfx_gross
    show max_foot at item
    n05 "Why did you take your shoes off?"
    hide max_foot

    n09 "Why not?"

    n05 "Did you always have them off?"

    show n09 cat
    n09 "Maybe."

    show n08 defense at sprite_show
    show n09 cat:
        easein_cubic 0.3 xpos 0.5
    n08 "Why are your shoes off?"

    show n09 -cat
    n09 "Did you not realise? I had them off the entire time."

    n05 "But why?"

    n09 "Because it's freeing."

    show n08 wave at jumpy 
    n08 "ahahahaha."

    hide n08 with dissolve
    hide n09
    d "You slowly back away from the two of them. "

    d "After hesitating for a second, you move to climb over the steam table, and manage to get back to the other side. "

    play sound monochang
    show mc angry at sprite_show:
        xpos 0.25
    d "Just as you're about to leave, Monochang suddenly appears looking rather furious." with vpunch
        
    mc "You know that this is very improper behaviour, right?" 

    d "The three of you fall silent as you look at the bear in front of you. "

    show mc smart at jumpy
    mc "You should find the key, not just jump over. This is so dangerous." 

    d "She stands there, lecturing the three of you about breaking the rules of her game, emphasising how you should've found the key. "

    d "She's still lecturing the two of them when you sneak out of the cafeteria. You're not sure whether she didn't notice or just didn't care. "
    hide mc

    scene playground with dissolve
    d "You walk around the playground, glancing over at the benches as you attempt to find your way back to the hall. "

    d "You spot someone sitting alone, in the corner."

    show n11 at sprite_show:
        xpos 0.25

    n05 "Hey.. you're that Ultimate Artist, right?"

    show n11 glasses with vpunch
    play sound sfx_loud1
    d "They immediately slam their notebook shut before you can see what's inside, keeping it on their lap."

    show n11 away
    n11 "Uhm.. yeah?"

    n05 "What are you doing here alone?"

    n11 "... Drawing."

    n05 "Oh. Can I see?"

    show n11 -away at jumpy
    n11 "Uh.. No. You can't."

    n05 "Okay..?" 

    d "Leila moves to stand up, but in their haste, they accidentally drop the notebook face-up. "


    show n11 glasses
    play sound sfx_dull
    show yaoi at item
    d "You stare blankly at the page where you see an illustration of two unfamiliar fictional men kissing. "
    hide yaoi

    n05 "Oh."

    play sound sfx_loud2
    n11 "You didn't see that!" with vpunch

    d "They quickly pick up the notebook and close it, obviously embarrassed. "

    n05 "It's okay, I have yaoi in my book too."

    show n11 smug
    n11 "You write yaoi?"

    n05 "You draw it."

    show n11 -smug
    n11 "Okay. Fair."

    n05 "You should draw yaoi for my book."

    n11 "Uhh.. I'll think about it. I usually just draw the characters I like."

    n05 "That's fair. My characters are based on ships I like."

    n11 "Oh. So true."

    n05 "I'm going to check out the hall."

    n11 "Oh, okay. Have fun."
    hide n11 with dissolve

    scene schoolhall_entrance
    d "You wave goodbye to Leila, and finally end up at the hall."

    n "I have to figure out what happened to Sean."

    show n14 shirt at sprite_show:
        xpos 0.25
    play sound sfx_point
    n "Just before you can step inside, Param exits the hall."

    d "Param looks like he might've been crying. "

    n14 "Oh. Do you need something?" 

    n05 "No. I just wanted to look around the hall." 

    n14 "I don't think you should." 

    n05 "Why? We all know what happened." 

    n14 "I know. But it could still be unstable in there." 

    n05 "It's fine. I'll get out at the first sign of danger." 

    n14 "Are you sure?" 

    n05 "Yeah. I'll be careful." 

    d "Param gives a nod of understanding, and he steps aside to let you into the hall. "

    scene schoolhall_rubble with dissolve
    d "You walk into the hall. Finally alone again. "

    n "How do I keep bumping into people when this school is so big? "

    n "Whatever. I'm here to investigate what actually happened. "

    $ rubble = False
    call screen hall_investigation


label stage:
    play sound transition
    pause 0.3
    show schoolhall_stage

    if rubble == False:
        d "It's a stage." 

        d "It doesn't look very interesting. "

        d "You look up."

        d "The spotlight is so perfectly placed. "

        n "Did Monochang originally want to come through here? "

        scene schoolhall_rubble with dissolve
        call screen hall_investigation
    else:
        jump hall_investigation_cont
label rubble:
    $ rubble = True
    pause 0.3
    play sound transition
    show schoolhall_rubble with dissolve:
        pos (0.37, 1.67) zoom 2.41 


        
    n "He's probably buried under here. "

    n "What is that? "

    d "You pick up something from the ground, near where the rubble is lying."

    show note1 at item
    play sound sfx_point


    n "What-!? "
    hide note1
    n "Is Monochang here too?"

    d "You look around. But you don't see anything. "

    play sound sfx_point
    n "There's something on the stage.. (but I didn't see anything there before.) "
    scene schoolhall_rubble with dissolve:
        zoom 1 pos(0, 0)
    call screen hall_investigation
label hall_investigation_cont:
    pause 0.3
    scene schoolhall_stage

    n "It's another note.. under the spotlight.."

    n "How did I not notice that before? "

    show note2 at item
    play sound transition

    n05 "What-?"
    hide note2

    play sound monochang
    show mc up at sprite_show:
        xpos 0.25 ypos 12
        linear 0.5 ypos 1
    d "Monochang suddenly drops down directly in front of you, and you instinctively take a step back." with vpunch

    n05 "How did you-?"

    show mc proud
    mc "I know everything that happens in the school. I am always watching." 

    n05 "Creepy, but okay."

    n05 "So, you know why I'm here?"

    show mc -proud
    mc "Yes, of course. Didn't you read my note?"

    n05 "I mean- I did. But I thought-"

    show mc smart
    mc "Then I must know, of course! You want to know why. Why did Sean die so soon?"

    n05 "Will you answer my question?"

    mc "I will share with you a story." 

    n05 "What? Why? Why can't you just-" 

    mc "One day, there was a kind teacher who just wanted to play a game with her students." 

    n05 "You literally killed someone." 

    mc "But her students didn't want to play. They wanted to leave." 

    play sound sfx_dull
    show n05 pensive at player
    n "Shocker. "
    hide n05

    mc "So, the teacher took matters into her own hands. She found out that scaring the students was the fastest way to get them to play with her." 

    n05 "So.. you did that, just to guarantee that someone would kill? That doesn't sound like it has a 100 percent success rate." 

    mc "Not immediately. But eventually, it pushes them to be scared, and scared students do reckless things." 

    n05 "You're sick." 

    n05 "Sean didn't have to die. You just killed him so that you could start your game." 

    mc "Yes. But there were too many players with him anyway. It was more convenient with one of you dead." 

    mc "The game is more interesting this way, isn't it?" 

    n "How can she say that? Sean was just the unfortunate victim. He didn't deserve to die for this twisted game. "

    show mc -smart
    play sound sfx_point
    mc "You look so angry." 

    n05 "..."

    mc "I'll leave you for now. Your classmates are looking for you." 

    play sound monochang
    d "Monochang disappears into a puff of smoke, as she always does. "
    hide mc with dissolve

    play sound transition
    scene schoolhall with dissolve
    d "Just then, the doors to the hall suddenly open, and Drix peers his head in. "

    show n12 at sprite_show:
        xpos 0.5
    n12 "I told you someone would be in here." 

    show n03 pout at sprite_show
    n03 "Whatever! I don't even care!"

    n12 "Ben said we should meet in the playground." 

    n05 "Okay." 

    show n12 question
    n12 "..." 

    n05 "Right now?" 

    show n03 -pout
    n03 "Yeah. Like, immediately." 

    n03 "He just wants like, everyone to meet. It's getting late too." 

    n05 "Give me a minute." 

    hide n03
    hide n12
    d "The two close the hall doors as they leave. "

    show n05 depressed at player
    n "I'm going to strangle that bear. She's going to regret trapping all of us in here. "
    hide n05

    scene schoolhall_entrance with dissolve
    d "You leave the hall, and find the two of them still standing there. "

    play sound sfx_point
    n05 "!"

    show n03 judge at sprite_show
    n03 "Took you long enough. Let's go." 

    n05 "You guys waited?" 

    n03 "Obviously." 

    show n12 at sprite_show:
        xpos 0.5
    n12 "She insisted." 

    show n03 sweat
    n03 "What? No, I didn't." 

    n "I don't really care. "

    n03 "Let's just go." 
    hide n03
    hide n12

    scene playground with dissolve

    stop music fadeout 0.8
    d "The three of you make your way over to the playground. "

    d "The rest of the students seem to have already gathered. You're not sure how Ben informed everyone so quickly. "

    camera:
        perspective True
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    show n15 at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "Is everyone here?" 

    camera:
        easein_cubic 0.5 pos (1557, 936)      
    hide n15

    show n12 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1303,508)
    n12 "I think so?" 

    n "There's sixteen of us.. so probably. "

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n12

    show n15 at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "I think we're all here. Okay. We should gather everyone's thoughts." 

    n15 "Did any of us find anything interesting?" 

    camera:
        easein_cubic 0.5 pos (54, 477)
    hide n15

    show n01 cookie at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(476, 263)
    n01 "The tuck shop is open." 

    camera:
        easein_cubic 0.5 pos (225, 270)
    hide n01

    show n08 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(606,186)
    n08 "Oh, what? The cafeteria is open too." 

    camera:
        easein_cubic 0.5 pos (54, 477)
    hide n08

    show n01 cookie at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(476, 263)
    n01 "Did it also have food?" 

    camera:
        easein_cubic 0.5 pos (225, 270)
    hide n01

    show n08 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(606,186)
    n08 "Yeah. A lot." 

    camera:
        easein_cubic 0.5 pos (54, 477)
    hide n08

    show n01 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(476, 263)
    n01 "Okay, good. I don't think the tuck shop has enough." 

    camera:
        easein_cubic 0.5 pos (1827, 342)
    hide n01

    show n06 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1446,195)
    n06 "The sick room's on the ground floor." 

    camera:
        easein_cubic 0.5 pos (639, 981)
    hide n06

    show n02 sewing at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(818,520)
    n02 "I found the dorms. They're on the second floor." 

    camera:
        easein_cubic 0.5 pos(0,0) zoom 1
    hide n02

    n "... Should I tell everyone about the truth of Sean's death? "
    $ pain = False

    menu:
        "Yes":
            $ pain = False
            n05 "I.. I didn't find anything. But I learned something new." 

            n05 "In the morning, any one of us could have died." 

            d "The playground feels weirdly cold. Like something is warning you to stop. "

            n "They deserve to know the truth. "

            n05 "Monochang orchestrated Sean's death but she wasn't specifically targeting him. If we refuse to kill each other, she'll take matters into her own hands." 

            d "The temperature around you seems to plummet drastically as you explain all of your findings, not keeping a single secret from the rest of your peers. "

            n05 "Sean was just the victim. But at any time, she could come for any of us unless we get out of here." 

            d "You can feel that bear's eyes on you. Somewhere you can't see, she's watching you. "
            camera:
                perspective True
                easein_cubic 0.5 pos (873, 198) zoom 1.96 
            show n15 stress at sprite_show:
                zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
            n15 "But Monochang said there can only be two survivors at most." 

            n05 "I know. We either find a way out, or we accept our fate." 

            d "The mood has shifted. It's quieter now as everyone comes to terms with the gravity of the situation floating over their heads. "
            
            camera:
                easein_cubic 0.5 pos (1098, 198)
            hide n15
            
            show n14 shirt at sprite_show:
                zoom 0.5 xanchor 0.5 yanchor 0 pos(1071,125)
            n14 "We can't just stand around like this." 

            jump playground_pre

        "No":
            camera:
                perspective True
                easein_cubic 0.5 pos (873, 198) zoom 1.96 
            show n15 at sprite_show:
                zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
            n15 "Lythan? You look like you have something on your mind." 

            n "Am I sure I don't want to say anything? "

            menu:
                "Say something":

                    $pain = False
                    n05 "I.. I didn't find anything. But I learned something new." 

                    n05 "In the morning, any one of us could have died." 

                    d "The playground feels weirdly cold. Like something is warning you to stop. "

                    n "They deserve to know the truth. "

                    n05 "Monochang orchestrated Sean's death but she wasn't specifically targeting him. If we refuse to kill each other, she'll take matters into her own hands." 

                    d "The temperature around you seems to plummet drastically as you explain all of your findings, not keeping a single secret from the rest of your peers. "

                    n05 "Sean was just the victim. But at any time, she could come for any of us unless we get out of here." 

                    d "You can feel that bear's eyes on you. Somewhere you can't see, she's watching you. "
                    camera:
                        easein_cubic 0.5 pos (873, 198) zoom 1.96 
                    show n15 stress at sprite_show:
                        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
                    n15 "But Monochang said there can only be two survivors at most." 

                    n05 "I know. We either find a way out, or we accept our fate." 

                    d "The mood has shifted. It's quieter now as everyone comes to terms with the gravity of the situation floating over their heads. "
                    
                    camera:
                        easein_cubic 0.5 pos (1098, 198)
                    hide n15
                    
                    show n14 shirt at sprite_show:
                        zoom 0.5 xanchor 0.5 yanchor 0 pos(1071,125)
                    n14 "We can't just stand around like this." 
                    hide n14

                    jump playground_pre

                "Say nothing":
                    $ pain = True
                    n05 "I don't have anything I want to say." 

                    show n15 stress 
                    n15 "Okay. Sorry for assuming." 

                    n05 "It's fine." 

                    camera:
                        easein_cubic 0.5 pos (1773, 882)
                    hide n15

                    show n03 pity at sprite_show:
                        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
                    show n12 question at sprite_show:
                        zoom 0.5 xanchor 0.5 yanchor 0 pos(1303,508)
                    d "Zoe and Drix share a glance. They both know you were definitely up to something in the hall. "
                    hide n03
                    hide n12
                    d "Everyone seems to be feeling more suspicious towards you. "

                    jump playground_pre

label playground_pre():

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n14

    show n15 stress at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "Okay.. So, I think the plan now is to try and find a way to escape." 

    n15 "I think the basement should be open. If we can get over the gate, we'll get out of here." 

    n "It can't be that easy.. "
    camera:
        easein_cubic 0.5 pos (1098, 198)
    hide n15
                    
    show n14 shirt at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1071,125)
    n14 "It's worth a try." 

    n05 "We should probably split up. We can check different places and save time." 

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n14

    show n15 stress at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "Yeah. I'll head downstairs with Param.. uh.. anyone else?" 

    d "It's silent for a moment. "
        
    camera:
        easein_cubic 0.5 pos (1809, 864)
    hide n15

    show n03 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
    n03 "I'll check the windows with Drix." 

    camera:
        easein_cubic 0.5 pos (1557, 936)      
    hide n03

    show n12 pensive at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1303,508)
    n12 "What? Me? Ay, who- who said that-" 

    camera:
        easein_cubic 0.5 pos (1809, 864)
    hide n12

    show n03 judge at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
    n03 "Boy. Do you want to get out of here or not?" 

    d "Drix sighs, but he doesn't actually look that reluctant to check the windows. "

    camera:
        easein_cubic 0.5 pos (225, 270)
    hide n03

    show n08 suggest at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(606,186)
    n08 "The rest of us can try to look for other people. We went to the cafeteria today, and it seemed oddly empty." 
    
    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n08

    show n15 at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "Okay. We'll meet back here in.. fifteen minutes, and tell each other what we found." 

    n05 "Everyone should stay in groups. We don't know when or if Monochang will come after us again." 

    n15 "Good idea. We don't have to be close, just stay within our line of sight." 
    
    camera:
        easein_cubic 0.5 pos(0,0) zoom 1
    hide n15
    d "With that, everyone dispersed into their own groups. You try not to wander alone, and find yourself following... "

    $ windows = False
    $ basement = False

    menu:
        "Windows":
            jump windows
        "Basement":
            jump basement

label windows():
    $windows == True

    scene stairs with dissolve

    show n03 greet at sprite_show:
        xpos 0.5    
    n03 "Let's just check the first floor windows. They would be the same everywhere, right?" 

    show n12 at sprite_show
    n12 "Yeah. Probably." 

    n05 "Shouldn't we check them all just to be safe?" 

    n12 "You right." 

    show n03 -greet
    n03 "It should be fine. We can just check to see if they're all the same." 

    n12 "You right." 

    n05 "Everyone can't be right." 

    n12 "You right." 
    hide n03
    hide n12
    scene classroom2 with fade

    d "You sigh to yourself just as you make it up the stairs to the first floor, entering the closest classroom. "

    d "You stare at the seemingly normal glassed windows."

    n05 "Yeah. Those look unbreakable." 

    show n03 at sprite_show
    n03 "Don't be so pessimistic. Let's try." 

    n05 "Try what-" 

    show classroom2:
        pos (0.84, 1.82) zoom 2.0 
    hide n03 

    n05 "Wait- what are you doing-?" 

    show desk:
        pos(0,0)
        linear 0.2 rotate 180 pos(0,0)
        linear 0.2 rotate 270 pos(0,0)

    d "Zoe picks up a nearby desk and throws it straight at the window. "
    hide desk
    show n12 yes at sprite_show:
        xpos 0.5
    n12 "Ooh! Yes, girl!" 

    n "What the- "

    show n03 greet at sprite_show
    d "Zoe looks rather encouraged by Drix's words as she laughs. "

    n03 "Wait- That was bad- that was bad. Let me try again." 
    hide n03
    hide n12

    show desk:
        pos(0,0)
        linear 0.2 rotate 180 pos(0,0)
        linear 0.2 rotate 270 pos(0,0)
    d "She picks up another desk and throws it at the window. "
    hide desk

    n ".. I should be sure to stay on Zoe's good side."

    n05 "That's crazy. You make it look so easy." 

    show n03 at sprite_show
    n03 "Yup." 

    n05 "I didn't realise how strong you were." 

    n03 "Feel that? That's muscle." 

    d "She offers her arm for you to feel, but you decline with a small shake of your head. "

    if basement == False:
        n05 "I think you guys got it up here. I'll go check on Ben and Param." 

        n03 "Okay." 
        hide n03

        show n11 at sprite_show:
            xpos 0.25
        d "Leila goes down to the basement with you, ensuring that you aren't wandering around the school alone. "
        hide n11

        jump basement

    else:
        jump playground_cont

label basement:
    $ basement == True

    scene stairs with dissolve

    show n15 smile at sprite_show:
        pos (531, 63) zoom 0.95 anchor(0.5,0)


    n15 "Why's it called the basement anyway? Aren't those underground." 

    show n14 shirt at sprite_show:
        xpos 0.5
    d "You can tell that's Ben's little effort at trying to cheer Param up, or to at least get him to talk. "

    d "Param doesn't seem too interested in responding to Ben, still likely thinking about what happened that morning. "

    hide n14

    show n15 -smile
    n "It is a little weird how quickly we all seem to be moving on from that. "

    n "At least I didn't see it."

    n ".. I guess Lukas isn't so bad. "

    n05 "Well, you can't call it the ground-ground level." 

    n15 "Yes, you can." 

    n05 "I guess." 
    hide n15

    scene basement with dissolve

    d "You all stop at the sight of the basement. Everything that escapes the school's campus is completely blocked off with some kind of black wall. "

    n05 "What.. is that..?" 

    show n14 shirt at sprite_show:
        xpos 0.5

    n14 "It looks like a wall." 

    n05 "How- Does the general public not see that? How is this school still in operation?" 

    show n15 at sprite_show:
        pos (531, 63) zoom 0.95 anchor(0.5,0)
    n15 "We should probably stop thinking of this as a normal school. Monochang is a literal talking bear." 

    n05 "What do we do?" 

    d "Ben looks out over at the small group of students who came with them. "

    show n15 stress:
        easein_cubic 0.5 xpos 1000
    show n11 away at sprite_show
    n15 "Hey.. can I borrow a hairclip?" 

    d "Leila looks reluctant. But understanding the situation, they slowly remove one of their hairclips, and hands it to Ben. "

    n15 "Thanks." 

    n05 "Sorry in advance if anything goes wrong." 

    hide n15
    hide n14
    hide n11

    d "Ben throws it at the black wall, it ricochets off the wall and lands back on the ground. "

    d "Nothing else happens. "

    n05 "So, we can likely touch it. But if it is a big box, there's nothing we can do about it anyway." 

    show n15 at sprite_show:
        pos (531, 63) zoom 0.95 anchor(0.5,0)
    n15 "Does anyone want to touch it?" 

    show n14 shirt at sprite_show:
        xpos 0.5
    d "Param doesn't say anything. He just walks up to the wall and tries to either knock it down, or find a secret place in the wall. "
    hide n14
    hide n15
    d "When nothing happens to Param, Ben and some other students make their moves too. "

    d "You stay behind, mildly worried that there'll be some slow-acting effects to touching the wall. "

    show n11 away at sprite_show
    d "You pick up the hairclip and hand it back to Leila, who still looks annoyed at having their hairclip thrown. "

    if windows == False:
        n05 "I think you guys got it down here. I'll go check on Zoe and Drix." 

        show n15 stress at sprite_show:
            xpos 0.5
        n15 "I don't think we got it. But, okay." 

        hide n15
        hide n11

        d "Leila goes up to the first floor with you after a short detour to wash their hairclip, ensuring that you aren't wandering around the school alone. "

    else:
        jump playground_cont

label playground_cont():
    scene playground_night with fade
    d "After about fifteen minutes, everyone slowly makes their way back to the playground. "

    d "The last people to arrive are Ben and Param's group. "

    camera:
        perspective True
        easein_cubic 0.5 pos (1809, 864) zoom 1.96

    show n03 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
    n03 "That took a while." 

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n03

    show n15 stress at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "Yeah, because we're not sure what we found down there." 

    camera:
        easein_cubic 0.5 pos (1557, 936)      
    hide n15

    show n12 question at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1303,508)
    n12 "What do you mean?" 

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n12

    show n15 stress at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "It's blocked off. Everything outside the school's campus is covered by this.. black wall. It's kinda weird." 

    n "He's obviously trying to downplay the situation. I'm not exactly sure what we saw down there either, but it doesn't look harmful yet. "

    camera:
        easein_cubic 0.5 pos (1557, 936)      
    hide n15

    show n12 question at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1303,508)
    n12 "What?" 

    camera:
        easein_cubic 0.5 pos (1809, 864)
    hide n12

    show n03 sweat at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
    n03 "What do you mean blocked off? Like- were trapped in some kind of box?" 

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n03

    show n15 at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "I think so. Are the windows unlocked at least?" 

    camera:
        easein_cubic 0.5 pos (1809, 864)
    hide n15

    show n03 sweat at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
    n03 "No. They're all locked and I think they're made out of some kind of reinforced glass or something." 

    n03 "We tried to break the locks, and threw desks at the windows, but nothing worked." 

    camera:
        easein_cubic 0.5 pos (225, 270)
    hide n03

    show n08 think at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(606,186)
    n08 "It doesn't look like there's any other staff at school besides Monochang. Max and I looked around a little, we think we're the only ones in here." 

    camera:
        easein_cubic 0.5 pos (207, 864)
    hide n08

    show n10 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(591,490)
    n10 "Aster and I learned that you can jump off the railing." 

    d "The students go silent for a moment as they look at Ranip. "

    n10 "What? Someone had to test it." 

    camera:
        easein_cubic 0.5 pos (873, 198) zoom 1.96 
    hide n10

    show n15 at sprite_show:
        zoom 0.47 xanchor 0.5 yanchor 0 pos(938,115)
    n15 "It doesn't look like we learned anything helpful." 

    n "The morale is low, but I'm definitely feeling it too. It doesn't feel like there's anything we can do. "

    camera:
        easein_cubic 0.3 pos (54, 477)
    hide n15

    show n01 distress at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(476, 263)
    n01 "Should we just try to.. sleep it off? Maybe this is all just a bad dream." 

    camera:
        easein_cubic 0.5 pos (207, 864)
    hide n01

    show n10 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(591,490)
    n10 "But it obviously isn't a dream." 

    camera:
        easein_cubic 0.3 pos (54, 477)
    hide n10

    show n01 distress at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(476, 263)
    n01 "It's not like there's anything else we can do." with hpunch

    n05 "I don't think we should give up so fast." 

    camera:
        easein_cubic 0.3 pos (1098, 198)
    hide n01

    play sound sfx_point
    show n14 shirt at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1071,125)
    n14 "Come on, you were the only one who didn't see Sean's death first-hand. You don't understand how it felt for the rest of us." 

    if pain == False:
        camera:
            easein_cubic 0.5 pos (0, 666)
        hide n14

        show n11 at sprite_show:
            zoom 0.5 xanchor 0.5 yanchor 0 pos(296,355)

        n11 "I didn't see Sean die either."

        camera:
            easein_cubic 0.3 pos (1098, 198)
        hide n11

        show n14 shirt at sprite_show:
            zoom 0.5 xanchor 0.5 yanchor 0 pos(1071,125)
        n14 "Shut up."

        camera:
            easein_cubic 0.5 pos (0, 666)
        hide n14
        
        show n11 tilt at sprite_show:
            zoom 0.5 xanchor 0.5 yanchor 0 pos(296,355)
        d "Leila rolls their eyes."

        n11 "Then why does it matter to you if Lythan didn't see it?" 


    n05 "I don't understand what that has to do with-" 

    camera:
        easein_cubic 0.3 pos (1098, 198)
    hide n11

    show n14 shirt crash at jumpy:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1071,125)
    play sound sfx_loud1
    n14 "It has to do with the fact that he died! Is that so hard for you to comprehend? He's never coming back!" with vpunch

    n14 "How are any of us supposed to stay positive or- or motivated or whatever it is!" 
    
    camera:
        easein_cubic 0.3 pos (1809, 864)
    hide n14

    show n03 sweat at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(1615,485)
    n03 "Hey! You don't have to blame Lythan for that. If anything, blame Lukas for shielding him." 
    
    camera:
        easein_cubic 0.3 pos (225, 270)
    hide n03

    play sound sfx_loud2
    show n08 defense at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(606,186)
    n08 "Wait- what did I do?" 

    camera:
        easein_cubic 0.3 pos (423, 198)
    hide n08

    show n09:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(738,168)
    n09 "Why are you blaming Lukas? Are you stupid? He didn't do anything wrong." 

    camera:
        easein_cubic 0.3 pos (54, 477)
    hide n09

    show n01 challenge at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(476, 263)
    n01 "Lythan didn't do anything wrong either." 

    camera:
        easein_cubic 0.3 pos (423, 198)
    hide n01

    show n09:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(738,168)
    n09 "Yeah, but like-" 
    hide n09

    n "They're obviously scared. The situation is hard on everyone. "

    n "They don't have to defend me. I definitely did get lucky not having to see it. "
    camera:
        easein_cubic 0.5 pos (639, 981)

    show n02 inform at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(818,520)
    n02 "This isn't very friendship is magic." 

    camera:
        easein_cubic 0.5 pos (207, 864)
    hide n02

    show n10 at sprite_show:
        zoom 0.5 xanchor 0.5 yanchor 0 pos(591,490)
    n10 "Bro, what are you saying?" 

    hide n10

    camera:
        easein_cubic 0.5 pos(0,0) zoom 1
        
    play sound dingdongbingbong
    d "Before anyone else can get another word in, the sound of a bell ringing fills the school. "

    play sound monitor_on
    d "The speakers crackle to life as Monochang's voice echoes, loud and clear. "
    show changscreen with dissolve
    mc "Students please be aware that it is now 10PM. This means that everyone should go to their dorms on the second floor." 

    n "Oh right.. we forgot to explain some of that to the others. "

    d "Monochang explains the regulations. No one seems particularly interested until she brings up punishment. "

    mc "Students who stay out past 10PM are breaking school rules and will be punished. There is no excuse." 

    hide changscreen
    d "Some students glance at others, and as soon as the announcement is over, everyone silently heads to their own dorms. "

    d "There's no attempt to cheer anyone up. "

    n "I think we all just need to process this.. "

    pause 0.5

    scene dorm with fade

    d "Your dorm isn't anything fancy. It's just a place that allows for some privacy and rest. "

    n ".. I wonder what the others are thinking right now. "

    if pain == True:
        n "I should've told them about Sean."  

    d "You sigh to yourself. It's been a long, confusing day. "

    d "You reach for the lighter you've periodically been fiddling with in your pocket. "

    d "You're not sure when the habit developed. But it's become a small source of comfort for you, and you find yourself subconsciously doing it whenever you get nervous. "

    n "I should be going to sleep.. "

    n "No. I need to do this first. "

    d "You reach for the little notebook you've been carrying around, and tear out a piece of paper from the last pages. "

    d "You sit down at the desk and begin to write with the spare pen you always keep on you. "

    show letter1 with dissolve

    d "You place your pen down with a finality that seals your promise. "

    n "I hope this letter will reach you.. wherever you are. "

    play sound flick
    d "*Flick*"

    hide letter1 with dissolve
    show letter1_burn with dissolve
    play sound fire
    d "You watch the letter burn to ashes in your hands, knowing that the flames will help the spirit find your words. "

    d "You stand up, and dust yourself off. But the scent of smoke clings onto you. "

    hide letter1_burn with dissolve
    stop sound fadeout 1.5
    n "I should go to sleep now.. I'm sure this nightmare is far from over. "


    jump day1
#Point 1: 1340, 1025
#Point 3: 1740, 1012
#Point 2: 411, 819
#Point 11: 193, 649
#Point 13: 440, 595
#Point 10: 554, 604
#Point 16: 738, 554
#Point 14: 830, 604
#Point 15: 934, 611
#Point 7: 795, 756
#Point 6: 1099, 702
#Point 8: 1226, 642
#Point 9: 1350, 617
#Point 12: 1461, 664
#Point 17: 1093, 554