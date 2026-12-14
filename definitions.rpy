init:
    # basics
    $ config.window_title = 'DR27'
    $ renpy.add_layer("foreground", above="master")

    #characters
    $ n = Character ('Lythan', what_color="#00ffff", textbox_background="gui/textbox.png")
    $ d = Character(None, what_color="#00ff00", textbox_background="gui/textbox.png")
    $ n01 = Character('Kirsten')
    $ n02 = Character('Aster')
    $ n03 = Character('Zoe')
    $ n04 = Character('Ezra')
    $ n05 = Character('Lythan')
    $ n06 = Character('Yuri')
    $ n07 = Character('Chloe')
    $ n08 = Character('Lukas')
    $ n09 = Character('Max')
    $ n10 = Character('Ranip')
    $ n11 = Character('Zach')
    $ n12 = Character('Drix')
    $ n13 = Character('Shubhum')
    $ n14 = Character('Param')
    $ n15 = Character('Benjamin')
    $ n16 = Character('Diyon')
    $ n17 = Character('Sean')
    $ mc = Character('Monochang')
    $ ms = Character('Monosean')

image box n02 inform = "images/box/box_02_inform.png" 
image box n02 observe = "images/box/box_02_observe.png" 
image box n02 smile = "images/box/box_02_smile.png" 
image box n06 = "images/box/box_06_default.png" 
image box n06 pout = "images/box/box_06_pout.png" 
image box n06 shock = "images/box/box_06_shock.png" 
image box n06 whine= "images/box/box_06_whine.png" 
image box n06 scream= "images/box/box_06_scream.png"
image box n08 concern= "images/box/box_08_concern.png" 
image box n08 = "images/box/box_08_default.png" 
image box n08 suggest= "images/box/box_08_suggest.png" 
image box n08 think= "images/box/box_08_think.png" 
image box n09 = "images/box/box_09_default.png"
image box n09 cat = "images/box/box_09_cat.png"
image box n13 = "images/box/box_13_default.png"
image box n13 power= "images/box/box_13_power.png"
image box n13 shock= "images/box/box_13_shock.png"

image n05 box = "images/05/05_default_box.png"
image n05 concern box = "images/05/05_concern_box.png"
image n05 depressed box = "images/05/05_depressed_box.png"
image n05 pensive box = "images/05/05_pensive_box.png"
image n05 srs box = "images/05/05_srs_box.png"

image n01 = "images/01/01_default.png"
image n01 smile = "images/01/01_smile.png"
image n01 challenge = "images/01/01_challenge.png"
image n01 cookie = "images/01/01_cookie.png"
image n01 distress = "images/01/01_distressed.png"
image n01 smug = "images/01/01_smug.png"
image n01 stress = "images/01/01_stressed.png"
image n01 full = "images/01/01_full.png"

image n02 inform = "images/02/02_inform.png"
image n02 observe = "images/02/02_observe.png"
image n02 sewing = "images/02/02_sewing.png"
image n02 full = "images/02/02_full.png"
image n02 smile = "images/02/02_smile.png"


image n03 = "images/03/03_default.png"
image n03 greet = "images/03/03_greet.png"
image n03 pity = "images/03/03_pity.png"
image n03 sweat= "images/03/03_sweat.png"
image n03 judge = "images/03/03_judge.png"
image n03 pout = "images/03/03_pout.png"
image n03 cry = "images/03/03_cry.png"
image n03 full = "images/03/03_full.png"

image n04 = "images/04/04_away.png"
image n04 question= "images/04/04_question.png"
image n04 smile = "images/04/04_smile.png"
image n04 arm away = "images/04/04_arm_away.png"
image n04 arm doubt = "images/04/04_arm_doubt.png"
image n04 arm smile = "images/04/04_arm_smile.png"
image n04 full = "images/04/04_full.png"

image n05 = "images/05/05_default.png"
image n05 srs = "images/05/05_srs.png"
image n05 depressed = "images/05/05_depressed.png"
image n05 nerv = "images/05/05_nerv.png"
image n05 pensive = "images/05/05_pensive.png"
image n05 awk = "images/05/05_awk.png"
image n05 withered = "images/05/05_withered.png"
image n05 full = "images/05/05_full.png"

image n06 = "images/06/06_flhr.png"
image n06 shock = "images/06/06_shock.png"
image n06 observe= "images/06/06_observe.png"
image n06 scream = "images/06/06_scream.png"
image n06 egg = "images/06/06_egg.png"
image n06 whine = "images/06/06_whine.png"
image n06 full = "images/06/06_full.png"

image n07 = "images/07/07_rbf.png"
image n07 disgust= "images/07/07_disgust.png"
image n07 smile= "images/07/07_smile.png"
image n07 away = "images/07/07_away.png"
image n07 egg = "images/07/07_egg.png"
image n07 distress = "images/07/07_distress.png"
image n07 shock = "images/07/07_shock.png"
image n07 puke = "images/07/07_puke.png"
image n07 full = "images/07/07_full.png"

image n08 = "images/08/08_chill.png"
image n08 wave = "images/08/08_wave.png"
image n08 defense= "images/08/08_defense.png"
image n08 concern = "images/08/08_concern.png"
image n08 pity = "images/08/08_pity.png"
image n08 suggest= "images/08/08_suggest.png"
image n08 think= "images/08/08_think.png"
image n08 full = "images/08/08_full.png"

image n09 = "images/09/09_default.png"
image n09 nerd = "images/09/09_nerd.png"
image n09 full = "images/09/09_full.png"
image n09 smile= "images/09/09_smile.png"
image n09 cat = "images/09/09_cat.png"
image n09 egg = "images/09/09_egg.png"

image n10 = "images/10/10_default.png"
image n10 chunni= "images/10/10_chuunibyou.png"
image n10 omnious= "images/10/10_omnious.png"
image n10 point= "images/10/10_point.png"
image n10 point glasses= "images/10/10_point_glasses.png"
image n10 full = "images/10/10_full.png"

image n11 = "images/11/11_default.png"
image n11 away= "images/11/11_away.png"
image n11 glasses= "images/11/11_glasses.png"
image n11 tilt= "images/11/11_tilt.png"
image n11 smug = "images/11/11_smug.png"
image n11 full = "images/11/11_full.png"

image n12 = "images/12/12_default.png"
image n12 hungry = "images/12/12_hungry.png"
image n12 yes= "images/12/12_yes.png"
image n12 power= "images/12/12_power.png"
image n12 pensive = "images/12/12_pensive.png"
image n12 question = "images/12/12_question.png"
image n12 full = "images/12/12_full.png"

image n13 = "images/13/13_default.png"
image n13 power= "images/13/13_power.png"
image n13 shock = "images/13/13_shock.png"
image n13 full = "images/13/13_full.png"

image n14 = "images/14/14_default.png"
image n14 question = "images/14/14_question.png"
image n14 proud = "images/14/14_proud.png"
image n14 smug = "images/14/14_smug.png"
image n14 blood = "images/14/14_blood.png"
image n14 blood2 = "images/14/14_blood2.png"
image n14 full = "images/14/14_full.png"
image n14 shirt = "images/14/14_shirt.png"
image n14 shirt crash= "images/14/14_crash.png"
image n14 shirt blood = "images/14/14_shirt_blood.png"
image n14 shirt blood2 = "images/14/14_shirt_blood2.png"

image n15 = "images/15/15_default.png"
image n15 smile = "images/15/15_smile.png"
image n15 yell = "images/15/15_yell.png"
image n15 stress = "images/15/15_stress.png"
image n15 full = "images/15/15_full.png"

image n16 = "images/16/16_default.png"
image n16 eyes = "images/16/16_eyes.png"
image n16 full = "images/16/16_full.png"

image n17 = "images/mc/n17.png"
image ms = "images/mc/ms.png"

image mc = "images/mc/mc_default.png"
image mc angry = "images/mc/mc_angry.png"
image mc proud = "images/mc/mc_proud.png"
image mc smart= "images/mc/mc_smart.png"
image mc up = "images/mc/mc_up.png"
image mc og = "images/mc/mc_og.png"

image bllack = Solid("#000000")
## transforms
define flash = Fade(0.1, 0.0, 0.5, color="#fff")
define wflash = Fade(0.1, 0.0, 0.1, color="#fff")
define bflash = Fade(0.1, 0.0, 0.1, color="#000000")

transform item:
    on show:
        xalign 1.5 alpha 0.0 yalign 0.5
        easein_cubic 0.3 xalign 1.0 alpha 1.0
    on hide:
        easeout 0.3 xalign 1.5 alpha 0.0

transform sprite_entrance:
    on show:
        yzoom 0.25 yanchor 1.0
        easein_bounce 0.75 yzoom 1.0
    on hide:
        easeout 0.3 alpha 0.0 yoffset 40

transform player:
    on show:
        xalign 1.5 alpha 0.0 yalign 1.0 zoom 0.8
        easein_cubic 0.3 xalign 1.02 alpha 1.0
    on hide:
        easeout 0.3 alpha 0.0

transform jumpy:
    yoffset 0.0
    easeout_cubic 0.3 yoffset -12
    easein_cubic 0.3 yoffset 0.0


transform sprite_show:
    on show:
        alpha 0.0 yoffset 80
        easein_cubic 0.4 alpha 1.0 yoffset 0
    on hide: 
        linear 0.2 alpha 0.0

transform bullet:
    on show:
        xpos -0.3 xanchor 0.5
        easein_elastic 0.8 xpos 0.5
        pause 0.3
        easeout_cubic 0.4 xpos 1.25

# imagebuttons
screen classroom():
    modal True
    imagebutton:
        xpos 1381
        ypos 960
        focus_mask True
        idle Transform("images/04/04_full.png",zoom= 0.3)
        hover Transform("images/04/04_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("ezra_1")

screen prehall():
    modal True
    imagebutton:
        xpos 1381
        ypos 960
        focus_mask True
        idle Transform("images/01/01_full.png",zoom= 0.3)
        hover Transform("images/01/01_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("kirsten_1")

screen hall_interaction():
    imagebutton:
        focus_mask True
        idle "images/1013.png"
        hover "images/1013.png"
        action Jump("ranip_shubhum_1")
    imagebutton:
        focus_mask True
        idle Transform("images/141516.png")
        hover Transform("images/141516.png")
        action Jump("param_ben_diyon_1")
    imagebutton:
        focus_mask True
        idle Transform("images/0809.png")
        hover Transform("images/0809.png")
        action Jump("lukas_max_1")
    imagebutton:
        focus_mask True
        idle Transform("images/0607.png")
        hover Transform("images/0607.png")
        action Jump("yuri_chloe_1")    
    imagebutton:
        focus_mask True
        idle Transform("images/0312.png")
        hover Transform("images/0312.png")
        action Jump("zoe_drix_1")
    imagebutton:
        focus_mask True
        idle Transform("images/0111.png")
        hover Transform("images/0111.png")
        action Jump("kirsten_zach_1")
    imagebutton:
        focus_mask True
        idle Transform("images/0204.png")
        hover Transform("images/0204.png")
        action Jump("aster_ezra_1")
    imagebutton:
        focus_mask True
        idle "images/skip.png"
        hover "images/skip.png"
        action Jump("hall_cont")

screen chemistry_lab_2():
    imagebutton:
        focus_mask True
        idle Transform("images/bg/chemlab_cupboard.png")
        hover Transform("images/bg/chemlab_cupboard_hover.png")
        action Jump("cupboard")
    imagebutton:
        xpos 1381
        ypos 1000
        focus_mask True
        idle Transform("images/15/15_full.png",zoom= 0.3)
        hover Transform("images/15/15_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("ben_1")
    imagebutton:
        xpos 1100
        ypos 980
        focus_mask True
        idle Transform("images/16/16_full.png",zoom= 0.3)
        hover Transform("images/16/16_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("diyon_1")
    imagebutton:
        focus_mask True
        idle Transform("images/bg/chemlab_table.png")
        hover Transform("images/bg/chemlab_table_hover.png")
        action Jump("table")
    imagebutton:
        focus_mask True
        idle "images/skip.png"
        hover "images/skip.png"
        action Jump("kir_cont")

screen hall_investigation():
    imagebutton:
        focus_mask True
        idle Transform("images/bg/rubble.png")
        hover Transform("images/bg/rubble.png")
        action Jump("rubble")
    imagebutton:
        focus_mask True
        idle Transform("images/bg/stage.png")
        hover Transform("images/bg/stage.png")
        action Jump("stage")

screen cookery_room_1():
    imagebutton:
        focus_mask True
        idle Transform("images/bg/counter.png")
        hover Transform("images/bg/counter_hover.png")
        action Jump("counter")
    imagebutton:
        xpos 1381
        ypos 960
        focus_mask True
        idle Transform("images/01/01_full.png",zoom= 0.3)
        hover Transform("images/01/01_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("kirsten_body")

screen counter_1():
    imagebutton:
        focus_mask True
        idle "images/bg/tray.png"
        hover "images/bg/tray_hover.png"
        action Jump("cookie_tray")
    imagebutton:
        focus_mask True
        idle "images/bg/pan.png"
        hover "images/bg/pan_hover.png"
        action Jump("pan")
    imagebutton:
        focus_mask True
        idle "images/bg/saucer.png"
        hover "images/bg/saucer_hover.png"
        action Jump("saucer")

screen body_investigation_1():
    imagebutton:
        xpos 100
        focus_mask True
        idle Transform("images/ev/blade.png")
        hover Transform("images/ev/blade.png")
        action Jump("knife")
    imagebutton:
        xpos 1000
        focus_mask True
        idle Transform("images/ev/bloody_handbook.png")
        hover Transform("images/ev/bloody_handbook.png")
        action Jump("ehandbook")

screen chemistry_lab_3():
    imagebutton:
        xpos 1381
        ypos 1000
        focus_mask True
        idle Transform("images/16/16_full.png",zoom= 0.3)
        hover Transform("images/16/16_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("lukas_diyon_1")   
    imagebutton:
        xpos 1100
        ypos 980
        focus_mask True
        idle Transform("images/08/08_full.png",zoom= 0.3)
        hover Transform("images/08/08_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("lukas_diyon_1")  
    imagebutton:
        xpos 450
        ypos 980
        focus_mask True
        idle Transform("images/10/10_full.png",zoom= 0.3)
        hover Transform("images/10/10_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("ranip_1") 
    imagebutton:
        focus_mask True
        idle Transform("images/bg/chemlab_cupboard.png")
        hover Transform("images/bg/chemlab_cupboard_hover.png")
        action Jump("cupboard_2")
    imagebutton:
        focus_mask True
        idle "images/skip.png"
        hover "images/skip.png"
        action Jump("chemistrylab_cont")

screen room_investigation():
    imagebutton:
        xpos 381
        ypos 1000
        focus_mask True
        idle Transform("images/02/02_full.png",zoom= 0.3)
        hover Transform("images/02/02_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("aster_1")   
    imagebutton:
        xpos 1100
        ypos 980
        focus_mask True
        idle Transform("images/13/13_full.png",zoom= 0.3)
        hover Transform("images/13/13_full.png",zoom= 0.3)
        at sprite_entrance
        action Jump("param_body")  
    imagebutton:
        xpos 450
        ypos 980
        focus_mask True
        idle Transform("images/14/14_full.png",zoom= 0.3, rotate=90)
        hover Transform("images/14/14_full.png",zoom= 0.3,rotate=90)
        at sprite_entrance
        action Jump("param_body") 
    imagebutton:
        focus_mask True
        idle Transform("images/bg/bag.png")
        hover Transform("images/bg/bag_hover.png")
        action Jump("bag")
    imagebutton:
        focus_mask True
        idle "images/skip.png"
        hover "images/skip.png"
        action Jump("room_cont")
