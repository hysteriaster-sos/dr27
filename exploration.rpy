## Point-and-click exploration screens.
##
## The script calls these three screens but the screens themselves were never
## committed. Every button jumps to the matching label in script.rpy, so the
## story can be played straight through.

default cookery_room = False
default chemistry_lab = False
default basement = False
default windows = False
default rubble = False
default pain = False


style explore_panel is frame:
    background Solid("#1b0010e6")
    padding (34, 28)

style explore_title is gui_text:
    font "fonts/elegant_typewriter/ELEGANT TYPEWRITER Bold.ttf"
    size 32
    color "#bf9000"

style explore_choice is button:
    background None
    padding (0, 8)

style explore_choice_text is button_text:
    font gui.text_font
    size 28
    idle_color "#e8e0e6"
    hover_color "#e066a3"


screen hall_interaction():

    modal True
    zorder 50

    frame:
        style "explore_panel"
        xpos 70
        ypos 220
        xsize 560

        vbox:
            spacing 6

            text "Who do you approach?" style "explore_title"
            null height 12

            textbutton "Ranip and Shubhum" action Jump("ranip_shubhum_1")
            textbutton "Yuri and Chloe" action Jump("yuri_chloe_1")
            textbutton "Param, Ben and Diyon" action Jump("param_ben_diyon_1")
            textbutton "Lukas and Max" action Jump("lukas_max_1")
            textbutton "Zoe and Drix" action Jump("zoe_drix_1")
            textbutton "Kirsten and Zach" action Jump("kirsten_zach_1")
            textbutton "Aster and Ezra" action Jump("aster_ezra_1")

            null height 12

            textbutton "Leave them to it" action Jump("hall_cont")


screen chemistry_lab_2():

    modal True
    zorder 50

    frame:
        style "explore_panel"
        xpos 70
        ypos 220
        xsize 560

        vbox:
            spacing 6

            text "What do you look at?" style "explore_title"
            null height 12

            textbutton "The bench with the burners" action Jump("table")
            textbutton "The chemical cupboard" action Jump("cupboard")
            textbutton "Diyon" action Jump("diyon_1")
            textbutton "Ben" action Jump("ben_1")

            null height 12

            textbutton "Finish looking around" action Jump("kir_cont")


screen hall_investigation():

    modal True
    zorder 50

    frame:
        style "explore_panel"
        xpos 70
        ypos 220
        xsize 560

        vbox:
            spacing 6

            text "Where do you look?" style "explore_title"
            null height 12

            textbutton "The stage" action Jump("stage")
            textbutton "The rubble" action Jump("rubble")

            null height 12

            textbutton "Leave the hall" action Jump("hall_investigation_cont")
