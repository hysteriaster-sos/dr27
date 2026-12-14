## The E-Handbook (Monopad).
##
## A case file the school writes, not a tool the player owns. Read-only by
## design: no notes, no counters, no editing. The story fills it.
##
## Opens on H at any point in the story, or from the Monopad button in the
## quick menu. Closes on H, Escape, the right mouse button, or Close.
##
## Where things live:
##   handbook_data.rpy     the contents, one dict per student, entry, rule, floor
##   handbook_sections.rpy the four pages
##   handbook_styles.rpy   type, colour and spacing
##
## Add a dict to the data file and the pages pick it up.

define handbook_hotkey_key = "K_h"

define hb_font_display = "fonts/elegant_typewriter/ELEGANT TYPEWRITER Bold.ttf"

define hb_font_body = "fonts/elegant_typewriter/ELEGANT TYPEWRITER Regular.ttf"

define hb_sections = [
    ("students", "Student Profiles", "Profiles"),
    ("evidence", "Evidence", "Evidence"),
    ("map", "Map System", "Map"),
    ("rules", "School Rules", "Rules"),
]

default hb_section = "students"
default hb_student_index = 0
default hb_evidence_index = 0
default hb_floor_index = 0


init python:
    if "handbook_hotkey" not in config.overlay_screens:
        config.overlay_screens.append("handbook_hotkey")

    def hb_section_title(sid):
        for i, title, short in hb_sections:
            if i == sid:
                return title
        return "Handbook"


screen handbook_hotkey():
    key handbook_hotkey_key action If(renpy.get_screen("handbook") is None, Show("handbook"), Hide("handbook"))


screen handbook():

    modal True
    zorder 150

    key "game_menu" action Hide("handbook")

    add Solid("#000000")

    ## Header band.
    frame:
        style "hb_header"
        xpos 280
        ypos 0
        xsize 1640
        ysize 120

    text ("E-Handbook: " + hb_section_title(hb_section)):
        style "hb_header_title"
        xpos 330
        ypos 28

    hbox:
        style_prefix "hb_close"
        xpos 1770
        ypos 34

        textbutton "Close" action Hide("handbook")

    ## Dashed pink rule under the header.
    fixed:
        xpos 296
        ypos 120
        xsize 1600
        ysize 6

        add Tile("gui/handbook/dash.png")

    ## Left rail with one circle per section.
    frame:
        style "hb_rail"
        xpos 0
        ypos 0
        xsize 280
        ysize 1080

        vbox:
            xpos 55
            ypos 34
            spacing 2

            text "ROSARY HILL" style "hb_rail_kicker"
            text "E-HANDBOOK" style "hb_rail_kicker" color "#ffffff"

        vbox:
            xpos 65
            ypos 154

            for i, (sid, title, short) in enumerate(hb_sections):

                vbox:
                    spacing 2

                    button:
                        style "hb_circle_button"
                        xsize 150
                        ysize 150
                        action SetVariable("hb_section", sid)

                        fixed:
                            xsize 150
                            ysize 150

                            if hb_section == sid:
                                add "gui/handbook/nav_on.png" zoom 0.882
                            else:
                                add "gui/handbook/nav_ring.png" zoom 0.882

                            text ("%02d" % (i + 1)):
                                style "hb_circle_number"
                                xalign 0.5
                                yalign 0.5

                    text short style "hb_circle_label" xalign 0.5

                null height 18

        text "H closes this file.":
            style "hb_rail_footnote"
            xpos 55
            ypos 1020

    ## The page.
    if hb_section == "students":
        use hb_page_students
    elif hb_section == "evidence":
        use hb_page_evidence
    elif hb_section == "map":
        use hb_page_map
    else:
        use hb_page_rules
