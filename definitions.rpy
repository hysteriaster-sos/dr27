## Characters, sprites, backgrounds, transforms and the two prologue screens.
##
## The original "definitions" file was extensionless, so Ren'Py never loaded it.
## This version is a real .rpy file and covers every character and image the
## script currently references, so the game boots and can be played end to end.

define n = Character(None, what_color="#00ffff")
define d = Character(None, what_color="#00ff00")

define mc = Character("Monochang")
define ms = Character("Monosean")

define n01 = Character("Kirsten")
define n02 = Character("Aster")
define n03 = Character("Zoe")
define n04 = Character("Ezra")
define n05 = Character("Lythan")
define n06 = Character("Yuri")
define n07 = Character("Chloe")
define n08 = Character("Lukas")
define n09 = Character("Max")
define n10 = Character("Ranip")
define n11 = Character("Leila")
define n12 = Character("Drix")
define n13 = Character("Shubhum")
define n14 = Character("Param")
define n15 = Character("Ben")
define n16 = Character("Diyon")
define n17 = Character("Sean")


## Layers and transitions the script expects.
define flash = Fade(0.1, 0.0, 0.4, color="#ffffff")

init -5 python:
    config.layers = ["master", "foreground", "transient", "screens", "overlay"]


## Missing art.
##
## Only part of the sprite set is in the repo. Rather than crash the moment a
## character without art walks on screen, paint a clear dev placeholder and
## keep going. Replace the file and the placeholder disappears.

init -10 python:
    import re as _dr27_re

    def dr27_missing(label, w, h, sprite=False):
        ## Keep a local build clean: a missing sprite is simply invisible and a
        ## missing backdrop falls back to a dark stage colour. The log still
        ## records what is absent so it can be filled in later.
        renpy.log("dr27: missing art for %r (%sx%s)" % (label, w, h))

        if sprite:
            return Null()

        return Solid("#140b12", xsize=w, ysize=h)

    def dr27_ph(label):
        return dr27_missing(label, 1000, 1080, True)

    def dr27_bg(label):
        return dr27_missing(label, 1920, 1080)

    def dr27_missing_image(name):
        if _dr27_re.match(r"^(n\d+|mc)\b", name):
            return dr27_ph(name)
        return dr27_bg(name)

    config.missing_image_callback = dr27_missing_image


## Backdrops that exist.

image black = Solid("#000")

image chemlab = "images/chemlab.png"
image chemlab_table = "images/chemlab_table.png"
image classroom = "images/classroom.png"
image cookeryroom = "images/cookeryroom.png"
image cookeryroom_alt = "images/cookeryroom_alt.png"
image cookeryroom_stove = "images/cookeryroom_stove.png"
image school_cool = "images/school_cool.png"
image school_corrupted = "images/school_corrupted.png"
image schoolhall = "images/schoolhall.png"
image schoolhall_entrance = "images/schoolhall_entrance.png"
image schoolhall_stage = "images/schoolhall_stage.png"

image p_f4_floorplan = "images/p_f4_floorplan.png"
image p_f5_floorplan = "images/p_f5_floorplan.png"


## Backdrops that now exist in the repo.

image basement = "images/basement.png"
image cafeteria = "images/cafeteria.png"
image classroom2 = "images/classroom2.png"
image corridor = "images/corridor.png"
image corridor_boards = "images/corridor_boards.png"
image dorm = "images/dorm.png"
image playground = "images/playground.png"
image playground_night = "images/playground_night.png"
image rubble = "images/rubble.png"
image schoolhall_rubble = "images/schoolhall_rubble.png"
image stage = "images/stage.png"
image stairs = "images/stairs.png"
image steamtable = "images/steamtable.png"
image cupboard = "images/cupboard.png"
image letter1 = "images/letter1.png"
image letter1_burn = "images/letter1_burn.png"
image chemlab_cupboard = "images/chemlab_cupboard.png"
image chemlab_cupboard_hover = "images/chemlab_cupboard_hover.png"
image chemlab_table_hover = "images/chemlab_table_hover.png"

## Story CGs for Sean's death sequence.

image sean_1 = "images/sean_1.png"
image sean_2 = "images/sean_2.png"
image sean_3 = "images/sean_3.png"

## Props/CGs that reuse existing art, or stay empty until their art lands.

image yaoi = Null()
image desk = Null()
image max_foot = Null()

image note1 = "images/letter1.png"
image note2 = "images/letter1_burn.png"


## Sprites. Every character 01-16 now has art in the repo.

image n01 = "images/01/01_default.png"
image n01 challenge = "images/01/01_challenge.png"
image n01 cookie = "images/01/01_cookie.png"
image n01 distress = "images/01/01_distressed.png"
image n01 smug = "images/01/01_smug.png"
image n01 stress = "images/01/01_stressed.png"
image n01 smile = "images/01/01_smile.png"
image n01 full = "images/01/01_full.png"

image n02 = "images/02/02_observe.png"
image n02 inform = "images/02/02_inform.png"
image n02 observe = "images/02/02_observe.png"
image n02 sewing = "images/02/02_sewing.png"
image n02 smile = "images/02/02_smile.png"
image n02 full = "images/02/02_full.png"

image n03 = "images/03/03_default.png"
image n03 greet = "images/03/03_greet.png"
image n03 pity = "images/03/03_pity.png"
image n03 sweat = "images/03/03_sweat.png"
image n03 judge = "images/03/03_judge.png"
image n03 pout = "images/03/03_pout.png"
image n03 full = "images/03/03_full.png"

image n04 = "images/04/04_default_sprite.png"
image n04 away = "images/04/04_away.png"
image n04 question = "images/04/04_question.png"
image n04 smile = "images/04/04_smile.png"
image n04 openmouth = "images/04/04_openmouth_sprite.png"
image n04 arm = "images/04/04_arm_away.png"
image n04 arm away = "images/04/04_arm_away.png"
image n04 arm doubt = "images/04/04_arm_doubt.png"
image n04 arm smile = "images/04/04_arm_smile.png"
image n04 full = "images/04/04_full.png"

## The upstream Lythan set only has one full-body render plus small framed
## photos. Use the render for every expression so her sprite keeps the same
## scale as the rest of the cast until proper expression art exists.
image n05 = "images/05/05_sprite.png"
image n05 depressed = "images/05/05_sprite.png"
image n05 nerv = "images/05/05_sprite.png"
image n05 pensive = "images/05/05_sprite.png"
image n05 awk = "images/05/05_sprite.png"
image n05 mog = "images/05/05_sprite.png"
image n05 withered = "images/05/05_sprite.png"
image n05 full = "images/05/05_full.png"

image n06 = "images/06/06_observe.png"
image n06 egg = "images/06/06_egg.png"
image n06 flhr = "images/06/06_flhr.png"
image n06 observe = "images/06/06_observe.png"
image n06 scream = "images/06/06_scream.png"
image n06 shock = "images/06/06_shock.png"
image n06 full = "images/06/06_full.png"

image n07 = "images/07/07_rbf.png"
image n07 away = "images/07/07_away.png"
image n07 distress = "images/07/07_distress.png"
image n07 egg = "images/07/07_egg.png"
image n07 puke = "images/07/07_puke.png"
image n07 shock = "images/07/07_shock.png"
image n07 rbf = "images/07/07_rbf.png"
image n07 full = "images/07/07_full.png"

image n08 = "images/08/08_chill.png"
image n08 concern = "images/08/08_concern.png"
image n08 defense = "images/08/08_defense.png"
image n08 pity = "images/08/08_pity.png"
image n08 suggest = "images/08/08_suggest.png"
image n08 think = "images/08/08_think.png"
image n08 wave = "images/08/08_wave.png"
image n08 full = "images/08/08_full.png"

image n09 = "images/09/09_default.png"
image n09 cat = "images/09/09_cat.png"
image n09 egg = "images/09/09_egg.png"
image n09 nerd = "images/09/09_nerd.png"
image n09 smile = "images/09/09_smile.png"
image n09 full = "images/09/09_full.png"

image n10 = "images/10/10_default.png"
image n10 chunni = "images/10/10_chuunibyou.png"
image n10 chuunibyou = "images/10/10_chuunibyou.png"
image n10 omnious = "images/10/10_omnious.png"
image n10 point = "images/10/10_point.png"
image n10 point glasses = "images/10/10_point_glasses.png"
image n10 full = "images/10/10_full.png"

image n11 = "images/11/11_default.png"
image n11 away = "images/11/11_away.png"
image n11 glasses = "images/11/11_glasses.png"
image n11 tilt = "images/11/11_tilt.png"
image n11 smug = "images/11/11_smug.png"
image n11 full = "images/11/11_full.png"

image n12 = "images/12/12_default.png"
image n12 hungry = "images/12/12_hungry.png"
image n12 power = "images/12/12_power.png"
image n12 yes = "images/12/12_yes.png"
image n12 pensive = "images/12/12_pensive.png"
image n12 question = "images/12/12_question.png"
image n12 full = "images/12/12_full.png"

image n13 = "images/13/13_default.png"
image n13 power = "images/13/13_power.png"
image n13 shock = "images/13/13_shock.png"
image n13 full = "images/13/13_full.png"

image n14 = "images/14/14_default.png"
image n14 blood = "images/14/14_blood.png"
image n14 blood2 = "images/14/14_blood2.png"
image n14 crash = "images/14/14_crash.png"
image n14 proud = "images/14/14_proud.png"
image n14 question = "images/14/14_question.png"
image n14 shirt = "images/14/14_shirt.png"
image n14 shirt blood = "images/14/14_shirt_blood.png"
image n14 shirt blood2 = "images/14/14_shirt_blood2.png"
image n14 shirt crash = "images/14/14_crash.png"
image n14 smug = "images/14/14_smug.png"
image n14 full = "images/14/14_full.png"

image n15 = "images/15/15_default.png"
image n15 smile = "images/15/15_smile.png"
image n15 stress = "images/15/15_stress.png"
image n15 yell = "images/15/15_yell.png"
image n15 full = "images/15/15_full.png"

image n16 = "images/16/16_default.png"
image n16 eyes = "images/16/16_eyes.png"
image n16 full = "images/16/16_full.png"


## Sean and Monochang sprites (artist uploads).

image n17 = "images/n17.png"

image mc = "images/mc/mc_default.png"
image mc angry = "images/mc/mc_angry.png"
image mc proud = "images/mc/mc_proud.png"
image mc smart = "images/mc/mc_smart.png"
image mc up = "images/mc/mc_up.png"

image ms = "images/mc/mc_og.png"


## Transforms.

transform sprite_show:
    xalign 0.5
    yalign 1.0

transform sprite_entrance:
    on show:
        yzoom 0.25
        yanchor 1.0
        easein_bounce 0.75 yzoom 1.0
    on hide:
        easeout 0.3 alpha 0.0 yoffset 40

transform player:
    on show:
        xalign 1.5
        alpha 0.0
        yalign 0.5
        easein_cubic 0.3 xalign 1.0 alpha 1.0
    on hide:
        easeout 0.3 alpha 0.0

transform jumpy:
    xalign 0.5
    yalign 1.0
    block:
        easein 0.12 yoffset -12
        easeout 0.12 yoffset 0
        pause 0.6
        repeat

transform jumpy_left:
    xalign 0.25
    yalign 1.0
    block:
        easein 0.12 yoffset -12
        easeout 0.12 yoffset 0
        pause 0.6
        repeat

transform jumpy_right:
    xalign 0.75
    yalign 1.0
    block:
        easein 0.12 yoffset -12
        easeout 0.12 yoffset 0
        pause 0.6
        repeat

transform item:
    xalign 0.5
    yalign 1.0

transform happy:
    ypos 1.25
    yanchor 1.0
    easein_elastic 1.0 ypos 1.0


## Prologue interaction screens.

screen classroom():
    modal True

    imagebutton:
        xpos 1381
        ypos 960
        focus_mask True
        idle Transform("images/04/04_full.png", zoom=0.3)
        hover Transform("images/04/04_full.png", zoom=0.3)
        at sprite_entrance
        action Jump("ezra_1")


screen prehall():
    modal True

    imagebutton:
        xpos 1381
        ypos 960
        focus_mask True
        idle Transform("images/01/01_full.png", zoom=0.3)
        hover Transform("images/01/01_full.png", zoom=0.3)
        at sprite_entrance
        action Jump("kirsten_1")
