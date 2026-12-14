label day2:

    scene black
    show text "Day 2" with fade
    $ renpy.pause(1.0)
    hide text with fade

    $ save_name = "Day 2"

    scene dorm with fade

    play sound dingdongbingbong

    d "You wake up to the sound of a loud alarm blaring into your dorm from the speaker installed onto the wall. "

    n05 "Huh? What is that?"

    mc "Good morning students. Please remember that this is a school. Therefore, your punctuality and attendance still matters." 

    n "She has to be kidding, right?"

    mc "There must be more interesting things to do at school, is it correct? This is the end of my announcement."

    n "Is she implying that she wants one of us to kill someone?"

    n "What a weird announcement. "

    d "You brush it off as you prepare for the day. Your head feels a lot clearer now. "

    scene corridor with fade

    n "Another day in this terrible place. "

    d "It seems like the announcement actually woke everyone up.  "

    n "Maybe I should go looking for Kirsten. "

    d "You notice some guys mumbling about something, and try to eavesdrop on their conversation. "

    show n12 question at sprite_show:
        xpos 0.25
    n12 "Dude, Max and I went to the cookery room last night-" 

    show n08 suggest at sprite_show
    n08 "What? Why?" 

    show n09 at sprite_show:
        xpos 0.5
    n09 "Because we were hungry, bro." 

    hide n08
    show n12:
        easein_cubic 0.5 xpos 0
    show n09:
        easein_cubic 0.5 xpos 0.25
    show n06 at sprite_show:
        xpos 0.5
    n06 "Fat." 
    hide n06

    n "You get hit by a wave of deja vu. "

    show n12 pensive
    n12 "The point is: We saw something near the cookies." 

    n09 "It looked like some kind of white powder." 

    show n15 at sprite_show:
        xpos 0.5
    n15 "Like.. salt or sugar?" 
    hide n15
    d "Max shrugs. "

    n12 "It could've been.. But I'm not eating some mystery powder." 

    show n06 at sprite_show:
        xpos 0.5
    n06 "Don't worry, guys. I got this." 

    hide n12
    hide n09
    hide n06

    n "What. "

    d "You watch as the group of guys begin to head towards the cookery room. "

    n "I don't want to be around if Yuri's high on something. "

    show n04 at sprite_show
    n "Wait, isn't that Ezra? I didn't see her at the group baking session yesterday. "

    show n04 arm doubt at jumpy:
        easein_cubic 0.8 xpos 0.25
    n05 "Ezra!" 

    n04 "?" 

    n05 "Where were you yesterday? We were all baking together in the cookery room." 

    show n04 arm smile
    n04 "Oh. That sounds fun." 

    n05 "It was. I thought you'd be there." 

    show n04 -smile
    n04 "I don't really like social gatherings.."

    n05 "That's fair. You should come next time. We're all 'classmates' anyway." 

    n05 "We might as well spend time while we're all stuck here." 

    show n04 smile
    n04 "That's true. I do like you guys." 

    n05 "Really? I thought you would've found us annoying, especially with how loud some people are." 

    n04 "Yeah. But I don't mind it." 

    n05 "How can you just.. not mind it?" 

    n04 "Because-" 

    play sound dingdongdingdong

    d "The speaker next to you suddenly crackles to life in the same way it did a day ago. "

    n "This school has got to get some new equipment. "
    play sound monitor_on
    scene changscreen with dissolve
    mc "A body has been discovered." 

    mc "After some time has passed, the class trial to determine the killer will begin."

    n "What? "

    n "Someone died? Where? "

    play sound run
    d "Without thinking, you turn and leave Ezra behind." 

    scene black with dissolve
    play sound run
    n "I have to make sure Kirsten is okay. "

    scene cookeryroom_dark with dissolve

    n "..."

    d "You hear Zoe crying, and Ben trying to take control of the situation in Param's place. "

    n "Param..."

    show n03 sweat at sprite_show:
        xpos 0.25
    n03 "Kirsten's dead.. She's actually dead.." 

    n "Her voice is shaky. "

    show n15 stress at sprite_show
    n15 "Is.. is everyone else okay?"

    show n12 at sprite_show:
        xpos 0.5
    n12 "We.. uh, we should probably gather everyone together." 

    n15 "Right.. let's- let's just get out of here for now."

    hide n03
    hide n12
    hide n15

    d "You watch the group leave, with Drix attempting to comfort Zoe. "

    d "There's a puff of smoke. "

    play sound monochang
    show mc at sprite_show:
        xpos 0.25
    n "It's that bear again. "

    mc "How unfortunate. It is only your second day, and someone already died." 

    d "Wasn't it you who was so sure no one would kill? "

    n "I never said that. "

    n05 "Why are you here? Did you do this?"

    show mc up at jumpy
    mc "No! I would never kill a student. You may ask your classmates who did this, of course." 

    show files at item
    show mc smart
    mc "I want to give you this. To help with your investigation."
    hide files
    n05 "I'm not investigating. This is none of my business. I don't care."

    d "Monochang hands you the file. "

    d "Despite your words, you reach out and take it. "

    mc "I know you will."

    mc "Help me pass them out to the rest of our classmates."

    n05 "What? Why should-"

    hide mc with dissolve

    d "You glare at the bear as she disappears from your sight. "

    d "Suddenly, the file in your hands grows in weight, and fourteen more stack on top of the one you're already holding. "

    n "I'm not investigating. "

    n "I don't care. "

    show monokuma_file_1 with dissolve
    d "You open the file at the top, and read the contents inside."
    show monokuma_file_2 with dissolve
    hide monokuma_file_1
    n "So, Param is dead. "
    hide monokuma_file_2
    n "Why am I even reading this? I should give it to-"

    play sound sfx_point
    show n08 at sprite_show:
        xpos 0.25
    n08 "Lythan?" 

    d "The two of you stare at each other. "

    d "It's hard to tell what he's thinking. "

    n "Does he suspect me? "

    n05 "You're still here." 

    n08 "Ben wanted me to do an autopsy." 

    show n08 suggest
    n08 "Are you feeling okay?" 

    n05 "I'm fine." 

    d "You know he can tell you're lying. But he doesn't push. "

    n05 "Aren't you going to start?"

    show n08 think
    n08 "Yeah.. but I'm not really looking forward to doing this."

    n08 "You can leave. This will probably be uncomfortable to watch."

    n05 "I can handle it. Ben's got control over the situation anyway." 

    n08 ".. Yeah."

    show n08 suggest
    n08 "Where did you get those files?"

    n05 "Monochang gave them to me. She said they would help. I think everyone gets one."

    d "You hand one of the files over to Lukas. "

    n08 "Are you going to investigate?"

    n05 "No. I don't care." 

    n "He won't believe me. "

    n05 "I'll just write down what you found, so that you don't have to worry about writing it down and completing the autopsy at the same time." 

    n08 "Oh. Thanks. It will probably take a while though."

    n05 "I can wait. Maybe I'll look around, so that we don't have to waste time by having someone else come up here later."

    n08 "Sounds like you're investigating."

    n05 "Only to save time."

    n08 "I think you care." 

    n05 "Just do your thing before I decide to make you the next one on the autopsy table." 

    hide n08

    d "Lukas backs off and begins his work as you take a look around the cookery room. "
    
    d "Before you can get to work, you hear a knock at the door. "

    play sound sfx_point
    n "?"

    n05 "What are you doing here?" 

    show n02 sewing at sprite_show
    n02 "I want to investigate what happened." 

    n05 "Did Ben and Drix gather everyone?" 

    n02 "Yeah. They told us that the body was found here. Poor Kirsten." 

    show n08 at sprite_show:
        xpos 0.5
    n08 "I'm surprised Ben can yell loud enough for everyone to hear." 
    show n02 smile

    n02 "{cps=*2}Yeah! It's because the building is structured like a vertical tunnel. When sound is travelled from one end it bounces off of the walls of the school down to the ground floor. That's how everyone can hear that he wants to meet in front of the cookery room.{/cps}" 

    d "You nod your head in understanding, but don't entirely get it. "

    n08 "Lythan's investigating. You guys can work together."

    n05 "I'm not investigating." 

    show n02 observe

    n02 "Then I'll investigate, and you can help record things down." 

    n05 "Why don't you do it yourself?" 

    n02 "You're the Ultimate Writer."  

    n05 "Ultimate Author." 

    n02 "Same thing."

    d "You roll your eyes at them, but reluctantly agree. "

    d "You hand them a Monochang file. "

    show n02 inform
    n02 "What's this?" 

    n05 "Monochang wanted me to pass them out for the investigation. I can still record the things down though." 

    d "Aster takes the file, and nods their head."
    show n02 observe

    n02 "Yes. You do that Ultimate Writer." 

    n05 "It's still 'Ultimate Author'." 
    hide n02
    hide n08

    $body1 = 0
    $counter1 = 0
    call screen cookery_room_1

label kirsten_body:
    play sound transition
    $body1 += 1

    show n05 box 
    show box n08
    n05 "How's your progress so far?"

    
    n08 "It's alright. I've learned quite a bit."

    show box n02 inform
    n02 "Anything important?"

    show box n08 think 
    n08 "Uh, no."

    show n05 pensive box   
    d "Liar. "

    d "You glare at Lukas, and he glances over at you."

    show box n08 concern 
    n08 ".. Actually.. Yeah."

    show lukas_autopsy
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Lukas' autopsy{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide n05
    hide box
    hide lukas_autopsy
    call screen body_investigation_1

label knife:
    play sound transition
    $ body1 += 1
    show n05 box
    show box n08 think 
    n05 "What about the knife? Did you learn anything about it?"

    n08 "No. I was mainly focused on the body."

    show n05 srs box
    d "You frown, and Lukas quickly tries to assure you. "

    n08 "Diyon and I will analyse it in the chem lab."

    n05 "Yeah. You guys should get to that."  

    show blade
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Blade{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide blade with dissolve
    show box n02 smile 
    n02 "You guys are so gay."
    if body1 >= 3 and counter1 >= 3:

        hide box
        d "Aster quickly walks off before you can say anything. "

        d "Ugh. This is why I hate people. "

        show box n08 suggest
        n08 "Damn. I thought you guys were friends."
        
        show n05 srs box
        n05 "Don't be stupid. Aster's not my friend." 

        n08 "What about-" 

        n05 "And you aren't either." 
        hide box
        hide n05

        d "You storm off in an attempt to follow after Aster."
        jump cookeryroom_cont

    else:
        hide box
        hide n05
        call screen body_investigation_1

label ehandbook:
    play sound transition
    $ body1 += 1
    show n05 box
    show box n02 inform
    n05 "What are you looking at, Aster?" 

    n02 "Kirsten's e-handbook. I have an idea." 

    show bloody_handbook
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Bloody e-handbook{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide bloody_handbook with dissolve


    if body1 >= 3 and counter1 >= 3:

        hide box
        d "Aster quickly walks off before you can say anything. "

        d "Ugh. This is why I hate people. "

        show box n08 suggest
        n08 "Damn. I thought you guys were friends."
        
        show n05 srs box
        n05 "Don't be stupid. Aster's not my friend." 

        n08 "What about-" 

        n05 "And you aren't either." 
        hide box
        hide n05

        d "You storm off in an attempt to follow after Aster."
        jump cookeryroom_cont

    elif body1 > 3:
        show n05 pensive box
        n05 "An idea? You're not about to leave already, are you?"

        n02 "Why wouldn't I?" 

        n05 "You're the one doing the investigating, remember? You can't leave right now." 

        show box n02 smile
        n02 "You got it." 

        n05 "Absolutely not." 

        hide box
        hide n05
        d "You grab his sleeve so he can't run away. "
        call screen body_investigation_1
    else:
        show n05 srs box
        n05 "An idea? You're not about to leave already, are you?"

        n02 "Why wouldn't I?" 

        n05 "You're the one doing the investigating, remember? You can't leave right now." 

        show box n02 smile
        n02 "You got it." 

        n05 "Absolutely not." 

        hide box
        hide n05
        d "You grab his sleeve and drag him to the counter. "
        jump counter



label counter:
    show cookeryroom_stove2
    call screen counter_1

label pan:
    play sound transition
    $ counter1 += 1
    show box n02 inform
    show n05 box
    n02 "Whoever was messing around with the counter definitely didn't have time to clean up after themselves"

    n05 "Wow really?"
    show bloody_handbook
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d " '{color=#bf9000}{b}Messy cookery room{/b}{/color}' was added to the Evidence section of your handbook"
    hide evidence
    hide bloody_handbook with dissolve
    if body1 == 3 and counter1 == 3:
    
        n02 "You can handle everything else here, right?"

        n05 "Oh, yeah. Your idea, right?"

        d "Aster nods his head, causing you to sigh. "

        n02 "Okay, bye."  
        hide box
        hide n05
        d "Aster quickly walks off before you can say anything. "

        n "Ugh. This is why I hate people. "
        jump cookeryroom_cont
    elif counter1 < 3:
        hide box
        hide n05
        call screen counter_1
    else:
        d "We should probably look at the body."
        hide box
        hide n05
        jump kirsten_body

label saucer:
    play sound transition
    $ counter1 += 1
    show box n02 inform
    show n05 box
    n05 "Drix said something about seeing white powder near the cookies."

    n02 "Well this plate was definitely used for something."

    d "It doesn't look that remarkable to you, but you write down Aster's thoughts about the saucer plate. "

    show empty_saucer
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Empty Saucer Plate{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide empty_saucer with dissolve
    if body1 == 3 and counter1 == 3:
    
        n02 "You can handle everything else here, right?"

        n05 "Oh, yeah. Your idea, right?"

        d "Aster nods his head, causing you to sigh. "

        n02 "Okay, bye."  
        hide box
        hide n05
        d "Aster quickly walks off before you can say anything. "

        n "Ugh. This is why I hate people. "
        jump cookeryroom_cont
    elif counter1 < 3:
        hide box
        hide n05
        call screen counter_1
    else:
        d "We should probably look at the body."
        hide box
        hide n05
        jump kirsten_body

label cookie_tray:
    play sound transition
    $ counter1 += 1
    show box n02 inform
    show n05 box
    n05 "I'm surprised Kirsten left the cookies out."

    show box n02 observe 
    n02 "She probably didn't know she was going to die." 

    show n05 srs box
    n05 "Yeah.. I wonder what it must've been like."

    show box n02 inform
    n02 "To die?"

    show n05 box
    n05 "Do you think she laced the cookies?"

    n02 "Looks like it."
    show tray_of_cookies
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Tray of Cookies{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide tray_of_cookies with dissolve

    if body1 == 3 and counter1 == 3:
    
        n02 "You can handle everything else here, right?"

        n05 "Oh, yeah. Your idea, right?"

        d "Aster nods his head, causing you to sigh. "

        n02 "Okay, bye."  
        hide box
        hide n05
        d "Aster quickly walks off before you can say anything. "

        n "Ugh. This is why I hate people. "
        jump cookeryroom_cont
    elif counter1 < 3:
        hide box
        hide n05
        call screen counter_1
    else:
        d "We should probably look at the body."
        hide box
        hide n05
        jump kirsten_body

label cookeryroom_cont:
    play sound transition
    scene f5_corridor with fade
    
    show n09 at sprite_show:
        xpos 0.5
    show n06 at sprite_show
    d "What are these guys still doing here? "

    n09 "Is Lukas inside?" 

    n05 "Yeah, he's-" 

    show n08 at sprite_show
    show n06:
        easein_cubic 0.5 xpos 0.25
    n08 "You guys are looking for me?" 

    play sound sfx_loud1
    d "You jump at the sound of Lukas' voice coming from right behind you. " with vpunch

    n08 "Did you just-" 

    n05 "Shut up." 

    show n06 whine at jumpy
    n06 "Aaah! I'm so scared, Lukas, protect me!!" 

    n05 "Are you mocking me?" 

    n06 "No! I would never!" 

    show n06 at jumpy:
        easein_cubic 0.5 xpos 0.15
    n06 "Lukasss!! He's bullying me!!" 

    n08 "Sure." 

    n05 "Why are you guys looking for Lukas?"

    n09 "Diyon was looking for him." 

    n06 "He misses him." 

    n05 "Okay..?"

    show n08 suggest
    n08 "Why are you holding a fire extinguisher?" 

    hide n08
    hide n09
    hide n06
    
    show extinguisher with dissolve
    
    show box n09 
    show n05 box

    n09 "Oh. I was going to throw it at Yuri." 

    n05 "What?" 

    play sound sfx_loud1
    show box n06 scream 
    n06 "WHATT!!??" with vpunch

    n06 "You were going to throw it at me??" 

    play sound sfx_charm
    show box n09 cat  
    n09 "Yeah. You would've caught it." 

    show box n06 pout
    d "Yuri pouts at Max. "

    play sound sfx_point
    show n05 pensive box
    d "You catch a glimpse of something on the fire extinguisher. " with flash

    show box n06 
    n06 "Okay, okay. Throw it." 

    show box n09 cat 
    n09 "Nah." 

    show box n06 
    n06 "Throw it." 

    d "Max shakes his head. "

    n "What is that? "

    show box n06 whine 
    n06 "Throw ittt!!" 

    show n05 concern box
    n05 "Wait- is that?" 

    show box n06 shock
    n06 "What?" 

    n05 "Can you turn it around?" 

    show box n09 
    n09 "Why?" 

    show n05 srs box 
    n05 "Just do it." 

    d "Max hesitates, but turns the fire extinguisher around. "

    show extinguisher_hand with dissolve
    hide extinguisher
    d "The back of the fire extinguisher is bloody. "

    d "By extension, Max's hands are bloody now too."  

    n09 "..."
    show fire_extinguisher
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Fire extinguisher{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide fire_extinguisher with dissolve

    d "The four of you go silent. "

    d "Max lifts one of his hands up. "

    show n05 concern box
    n "What if he tries to taste the dried blood? I should-"

    d "He sniffs the partly dried liquid. "

    n09 "It's blood." 

    show n05 pensive box
    play sound sfx_dull
    n05 "We can see that." 

    show box n08 concern 
    n08 "You should probably put it back." 
    hide box
    hide n05
    hide extinguisher_hand with dissolve


    d "As Max moves to put the fire extinguisher away, you hand Yuri two of the files. "

    n05 "Let's go." 

    show n08 at sprite_show:
        xpos 0.25
    n08 "So, we're partners now?" 

    n05 "Nevermind. I'm leaving you here." 

    show n08 defense
    n08 "Hey, wait!"

    n08 "Where are we going?" 

    n05 "We are not going anywhere. I am going to the chem lab." 

    n08 "You know I have to go to the chem lab too, right?"

    n05 "Oh, yeah. Diyon is looking for you."  

    show n08 -defense
    n08 "Looks like you're stuck with me." 

    n05 "This is hell."

    n08 "You're so mean." 

    d "You don't even bother rolling your eyes at him."

    scene chemlab with fade
    play sound transition

    show n16 at sprite_show:
        xpos 0.5
    n16 "Oh, Lukas. Can you come here?" 

    show n08 at sprite_show
    n08 "Sure, what is it?" 

    hide n16
    hide n08

    d "The two of them quickly get caught up in a long discussion about chemicals that you don't understand. "
    show n10 at sprite_show:
        xpos 0.25
    n05 "Damn, your friend just abandoned you." 

    
    n10 "No, he didn't, bro. Lukas abandoned you too." 

    n05 "He means nothing to me." 

    n10 "Yeah. That's why you're following him around like a dog, right?" 

    n05 "I'm not following him around. He just won't leave me alone." 

    n10 "Sure, buddy." 
    
    hide n10

    d "You dismiss him with a wave of your hand." 

    $ ranip1 = False
    call screen chemistry_lab_3


label ranip_1:
    play sound transition
    $ ranip1 = True
    show n10 at sprite_show:
        xpos 0.25
    n10 "You know he's gonna die, right?" 

    n05 "Who? Lukas?"

    show n10 omnious

    n10 "Yeah. We're stuck in a killing game after all." 

    n05 "You're still on about this being a game?" 

    n10 "'Cause it is. We're living in a video game. How can you not tell?"

    n05 "If this is just a game then why are you standing here, talking to me? You could like.. I don't know, unlock some superpowers or something." 

    play sound sfx_charm
    show n10 chunni
    n10 "I'm just getting my screentime in." 

    n05 "You're implying I'm the main character?" 

    n10 "I know you are." 

    n "Why would I be the main character? I'd probably be some forgettable background character if I were in a game. "

    n05 "I'm not talking to you anymore." 

    show n10 omnious
    n10 "The main character's closest companion is never who they seem to be." 

    n05 "Dude, we're not even close."

    play sound sfx_loud2
    show gay:
        alpha 0.5
        linear 0.3 alpha 0.0
    hide gay
    show n10 -omnious
    n10 "Sure, buddy. I know what you are."  

    d "You momentarily freeze at his words. "

    hide n10

    "2 16 11 5 ?{nw}" 

    "16 9 2{nw}" 

    "13 9 3 12{nw}" 

    "16 3{nw}" 

    "18 25 9 2 ?{nw}" 

    call screen chemistry_lab_3

label lukas_diyon_1:
    play sound transition
    if ranip1 == True:
        show box n08 concern 
        show n05 depressed box
        show n16 at sprite_show:
            xpos 0.25
        n16 "What?" 

        n05 "..." 
        
        n08 "You okay? You look like you've seen a ghost." 

        n05 "."

        n05 "." 

        n05 "." 

        show n16 eyes       
        n16 "Uhh.. okay.." 

        d "The two of them seem a little creeped out by you. "

        n "Shut up. "

        show n16 -eyes
        n16 "I heard what happened in the cookery room." 

        n16 "I should've known. I caught her snooping around the chem lab yesterday." 

        show box n08 think 
        n08 "Really? When?" 

        n16 "It was in the morning. I think when everyone was still baking together." 

        n08 "Huh. I didn't even notice that she left." 

        n16 "I don't think she saw me. But I probably should've done something to stop her." 

        hide box
        hide n05
        hide n16
        show diyon_account
        pause 0.3
        play sound truth_bullet
        show evidence at bullet
        d "'{color=#bf9000}{b}Diyon's account{/b}{/color}' has been added to the Evidence section of your handbook"
        hide evidence
        hide diyon_account with dissolve

        call screen chemistry_lab_3

    else:

        show n05 box
        show box n08 

        show n16 at sprite_show:
            xpos 0.25
        n05 "What are you guys talking about?" 

        n08 "I was just telling Diyon about what happened in the cookery room."  


        n16 "I should've known. I caught her snooping around the chem lab yesterday." 

        n05 "Really? When?" 

        n16 "It was in the morning. I think when everyone was still baking together." 

        show n05 srs box 
        n05 "Huh. I noticed she left, but I didn't think she came here." 

        n16 "I don't think she saw me. But I probably should've done something to stop her." 

        n05 "Yeah.."

        hide box
        hide n05
        hide n16
        show diyon_account
        pause 0.3
        play sound truth_bullet
        show evidence at bullet
        d "'{color=#bf9000}{b}Diyon's account{/b}{/color}' has been added to the Evidence section of your handbook"
        hide evidence
        hide diyon_account with dissolve

        call screen chemistry_lab_3

label cupboard_2:
    play sound transition
    if ranip1 == True:

        n "I need some time alone. "

        show cupboard2 with dissolve 
        show n05 srs box
        d "You glance over at the cabinets, which are rather far from three. "

        d "You walk towards them. "

        d "..."

        show n05 depressed box
        n "What did Ranip mean when he said that?"

        n "He knows what I am?"

        n "How? "

        d "You look through the cabinets. "

        show n05 concern box
        play sound sfx_point
        d "Pause. "

        show cupboard2 with dissolve:
            zoom 1.5 pos (0.55, 1.33) 
        n "Why is this empty? "

        d "There's a gap between the bottles, where it looks like something used to be. "

        n "This is close to where I told Kirsten about the symbols on the bottles. "

        n "Kirsten.. What did you do? "
        hide cupboard2
        hide n05

        show empty_slot_in_hazardous_cabinet
        pause 0.3
        play sound truth_bullet
        show evidence at bullet
        d "'{color=#bf9000}{b}Empty slot in the hazardous cabinet{/b}{/color}' has been added to the Evidence section of your handbook"
        hide evidence
        hide empty_slot_in_hazardous_cabinet with dissolve


    else:

        d "You can't help but think back to when you were here with Kirsten on your first day. "

        n "It's only been a day or two since we were last here. "

        n "And she's already dead. "

        show cupboard2 with dissolve 
        show n05 srs box
        d "You walk over to where you had told Kirsten about the symbols on the bottles. "

        show n05 concern box
        play sound sfx_point
        n "What? "

        show cupboard2 with dissolve:
            zoom 1.5 pos (0.55, 1.33) 
        n "Why does it look like there's a gap here between the bottles? "

        n "Did Kirsten do this? "

        n "..."

        n "Kirsten.. What did you do? "
        hide cupboard2
        hide n05

        show empty_slot_in_hazardous_cabinet
        pause 0.3
        play sound truth_bullet
        show evidence at bullet
        d "'{color=#bf9000}{b}Empty slot in the hazardous cabinet{/b}{/color}' has been added to the Evidence section of your handbook"
        hide evidence
        hide empty_slot_in_hazardous_cabinet with dissolve

    call screen chemistry_lab_3

label chemistrylab_cont:
    play sound transition
    n05 "Are you okay, Lukas?" 

    show n08 think at sprite_show:
        xpos 0.25
    n08 "Yeah.. I'm fine." 

    n05 "I don't believe you." 

    d "You leave behind two files on one of the tables. "

    n "Diyon will probably know what it is when he sees it. "

    n05 "Let's go." 
    scene stairs with fade

    show n08 at sprite_show:
        xpos 0.25
    n08 "Where are we going now?" 

    n05 "I'm not sure. But I would like to talk to Drix." 

    n08 "You'll probably find him in the canteen." 

    n05 "Are you just saying that because he's the Ultimate Speed Eater?" 

    show n08 defense
    n08 "No! It's just around lunch time. He's probably hungry." 

    n05 "Are you?" 

    show n08 -defense
    n08 "I'm fine." 

    n "All this guy does is lie. "

    scene cafeteria with dissolve 

    d "You hear sobbing as soon as you walk in. "

    show n12 question at sprite_show:
        xpos 0.5
    n12 "Oh. Hey, guys."

    show n03 pity at sprite_show:
        xpos 0.25
    n03 "..."

    show n05 nerv at player
    n05 "Uhm.. are you okay?"
    hide n05


    show n03 cry at jumpy
    n03 "No!! This is terrible!!" 

    show n12 pensive
    n12 "I just got her to calm down.."

    show n03 cry at jumpy
    n03 "Kirsten is dead. I'm having a terrible headache. It feels like everyone is suspecting me for some reason so they won't talk to me. Why is everyone avoiding me? I didn't do anything!" 

    play sound sfx_point
    show n08 suggest at sprite_show
    n08 "Your head hurts?" 

    show n03 cry at jumpy
    n03 "And no one cares! Look, I just complained about everything and all he cares about is that I have a headache! There are bigger things to worry about!!" 

    show n12 question
    n12 "It's fine, Zoe. You're just overthinking things." 

    show n03 sweat
    n03 "If you say that one more time, I'm going to scream." 

    show n12 pensive
    n12 "Okay.."

    show n03 cry at jumpy
    n03 "I didn't do anything. I- I swear. I didn't do anything!! Stop looking at me!!" 

    n12 "..." 

    show n08 think
    n08 "..." 

    show n05 awk at player
    n05 "..." 
    hide n05

    d "It's silent for a while as Zoe tries to calm herself down. "

    show n08 suggest
    n08 "Uhm.. how about I go to the sickroom with you? At least we can try to do something about the headache. I kind of have one too." 

    show n03 pity
    d "Zoe hesitates for a second before she sighs to herself. "

    n03 "Okay, fine. Fine. Let's go." 

    d "You can tell that she's still upset, but she reluctantly goes with Lukas to the sick room. "
    hide n03 with dissolve
    hide n08

    show n12:
        easein_cubic 0.5 xpos 0.25
    d "You watch the two of them leave before glancing awkwardly at Drix. "

    show n05 box
    n05 "So.. I heard you talking about something happening in the cookery room." 

    show n12 question at jumpy
    n12 "You heard that?" 

    n05 "Yep. It was last night, right? You went with Max?"

    n12 "Yeah. Yeah, we did." 

    n05 "Do you remember anything else that happened? Anything of note?"

    play sound sfx_point
    show n12 pensive
    n12 "Uhm.. I just remember seeing some {color=#bf9000}white powder near the cookies{/color}. Then, you know.. we were kinda scared and left."

    n12 "It wasn't really 'powder'. It was kinda.. what's the word.."

    n05 "Grainy?" 

    show n12 -pensive
    n12 "Yeah! {color=#bf9000}Like.. sugar. It was on the.. the saucer plate{/color}, yeah." 

    show n05 srs box
    n "He's hiding something. "

    n05 "It was smart of you to leave." 

    show n12 question
    n12 "Yeah.."

    d "You hand him two Monochang files, and briefly explain what it is as well as asking that he passes one to Zoe.  "

    show n12 -question
    n12 "Oh, thanks." 

    n05 "It's nothing." 

    hide n12 with Dissolve(0.2)
    play sound alarm
    camera:
        perspective True
        easein_cubic 0.4 pos (306, 153) zoom 1.82 
    d "You hear what sounds like an alarm go off coming from somewhere deeper inside the canteen. "
    camera:
        easein_cubic 0.4 zoom 1 pos(0,0)

    show n12 question at sprite_show:
        xpos 0.25
    show n05 concern box
    n05 "What is that?" 

    n12 "I think it's Chloe? I'm not sure though." 

    d "You nod your head, and turn around to walk off. "

    show n12 question
    n12 "Actually.." 

    d "You stop. "
    show n12 pensive 
    n12 "After Max and I left the cookery room, we bumped into Param."

    show n05 srs box
    n05 "And?" 

    n12 "We told Param what we found inside the cookery room, and he said {color=#bf9000}he was going to go confront Kirsten.{/color}" 

    show drix_account
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Drix's account{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide drix_account with dissolve

    show n12 -pensive
    n "That was likely the last time the two were ever seen alive. "

    n05 "Thanks for telling me. I'll write it all down in the file." 

    d "Drix nods his head, and you make your way to the kitchen. "

    hide n05
    hide n12

    d "I wonder if Chloe knows anything. It might be worth asking, even if she doesn't. "

    scene steamtable with dissolve
    n05 "Chloe?" 

    show n07 at sprite_show:
        xpos 0.25
    n07 "Oh, Lythan. Hi!" 

    n05 "What are you doing?" 

    show n07 smile
    n07 "Cooking. Do you want some? I love to make things, especially for others." 

    n05 "I'm okay."

    show n07 away:
        easein_cubic 0.5 xpos 0
    d "Chloe shrugs her shoulders as she puts the pan down and begins to mix something together in a bowl. "

    d "You glance around the kitchen, where there are more dishes lying around. "

    n05 "It's really tidy in here, despite all your cooking." 

    n07 "Oh, yeah. I have anxiety." 

    n05 "Really? Are you like, professionally diagnosed?" 

    n07 "Yeah, my mom took me when I was younger." 

    n "Okay. I don't know how much I believe that then. "

    show n07 smile
    d "You feel forced to listen to Chloe talk as she continues to cook. "

    n "I'm running out of time. "

    n "She's taking forever to finish her stories. I don't have the time for this. "

    d "You make up your mind as you set a Monochang file down on a nearby counter." 

    show n07 -smile:
        easein_cubic 0.5 xpos 0.25
    n "I need to know what happened. But I can't do anything by just standing here. "

    n07 "Lythan?" 

    n05 "Yeah?" 

    n07 "You're standing in my way." 

    d "Instead of moving, you look her dead in the eye. "

    n05 "Do you know anything about the murder?" 

    show n07 disgust at jumpy
    d "Chloe freezes. "

    show n07 away
    n07 "No. No I don't." 

    n "Not lying. "

    n05 "Okay, have fun with your cooking then." 

    show n07 -away
    n07 "You're leaving?" 

    n05 "Yeah. I just remembered I have something I need to do." 

    n07 "Oh, okay." 
    hide n07 with dissolve
    d "You leave without another word, mildly annoyed. "

    scene cafeteria with dissolve
    n "She is so suffocating. "

    n "She didn't even know anything. That was a huge waste of time. "

    n "Whatever. I have to keep moving if I want to solve this. "

    n "I wonder if Aster found anything in Kirsten's room. "

    d "You glance up at the nearby clock."

    n "I should head over there before the class trial starts."

    scene corridor with fade
    d "You make your way over to the dorms, and stop in front of the very first one. "

    n "The door is open. "

    d "You make your way inside and find Aster and Shubhum standing there. "

    n ".. Wait.. is that?"

    #wowwo video death

    scene dorm with fade
    call screen room_investigation

label aster_1:
    show n02 sewing
    n02 "I thought you weren't investigating." 

    n05 "I'm in too deep now." 

    n05 "Have you discovered anything of note?" 

    show n02 observe
    n02 "Well um okay uh okay damn... uhh..... Body under bed in duffle bag. Someone put body in I think. This is bad. Uh oh. Okay." 

    n05 "Wow you suck at this." 

    show n02 smile
    n02 "Yeah :(" 
    hide n02
    call screen room_investigation

label param_body:
    show n05 box
    show box n13
    n05 "What are you doing?" 

    n13 "I'm.. uh.. I'm investigating the body." 

    n05 "You mean you're doing an autopsy?" 

    n13 "Yeah.. uh.. that thing."

    show n05 srs box
    n05 "How? You're not a doctor or anything, are you?" 

    show box n13 power
    n13 "I have like uh.. an AI chip in my brain." 

    n05 "Oh. Right. Cyborg." 

    n13 "Yeah.. uh.. that's- that's why I tried to warn Param in the hall."   

    show n05 box
    n05 "In the hall?" 

    n13 "Yeah. Remember on the first day here when.. uh.. what's his name again?" 

    n05 "Sean?" 

    n13 "Yeah. Sean. I tried to warn Param that Sean should move." 

    n13 "That was because I... like.. I could see that something was going to happen." 

    n "He knew it was the ceiling. But, no one listened. "

    hide n05

    d """
    You nod your head, recalling the memory. 

    ...

    You don't actually remember, do you? 

    You're only saying you can recall it, because you don't want to acknowledge me. 

    You think I'm only a voice.  

    Perhaps you don't even hear me at all. 

    Am I just the words floating around in your head? 

    Is that all I am to you? 
    """
    show box n13 shock
    "11 25 12 2 3 4 {nw}"

    "26 3 {nw} "

    "17 6 5 16 11 25 {nw} "

    n13 "Uh.. are you okay, bro?" 

    n05 "Perfectly." 

    d "Aster is watching you. "

    "5 16 3 6 {nw} "

    "22 11 25 25 9 5 {nw} "

    "18 25 9 2 {nw} "

    n "I need to focus. "

    show n05 box
    n05 "That's Param.. Isn't it?" 

    show box n13 power
    n13 "Yeah." 

    show box n02 inform
    n02 "I found him under Kirsten's bed. In that dufflebag." 

    show drix_account
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Param's corpse{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide drix_account with dissolve

    show n05 box
    n05 "How does a dead woman hide a body?" 

    show box n02 observe
    n02 "Someone else could've done it." 

    n05 "You're implying someone killed both Kirsten and Param?" 

    n02 "I'm not sure. We'll need the autopsy." 

    n05 "Shubhum. What did you discover about the body?" 

    show box n13
    n13 "Oh. Let me tell you."

    show shubhum_autopsy
    hide n05
    hide box
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Shubhum's autopsy{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide shubhum_autopsy with dissolve

    call screen room_investigation

label bag: 

    d "You look around the room, trying to find anything of note. "

    d "Your eyes land on the table, where a bag of cookies sits. "

    d "You can't help but think back to what Drix said. "

    show bag_of_cookies
    pause 0.3
    play sound truth_bullet
    show evidence at bullet
    d "'{color=#bf9000}{b}Bag of cookies{/b}{/color}' has been added to the Evidence section of your handbook"
    hide evidence
    hide bag_of_cookies with dissolve

    n """
    She definitely planned on doing something with those cookies. 

    Is it possible that someone else laced them and tried to frame her? 

    Or did she do that herself? 

    Did Kirsten kill Param? 

    Someone might've killed her for revenge. 

    But who? 

    At the same time, maybe Param and Kirsten killed each other. 

    Kirsten could've taken a more direct approach, while Param chose to play the waiting game. 

    There are so many ways this case could go.

    Maybe Aster's in on it. How did they know Param's body would be here? 

    Did they see something and not tell me? 

    I haven't even talked to everyone yet. What if I missed some vital pieces of information? 

    I just need more time to piece everything together. 
    """
    call screen room_investigation
label room_cont:
    play sound dingdongdingdong
    play sound monitor_on
    scene changscreen with dissolve
    mc "Students, please gather in the school hall."

    n "Damn it.  "

    mc "The class trial is about to begin." 

    n02 "hi guys aster here investigation start now ok?"
    scene black with fade

    return