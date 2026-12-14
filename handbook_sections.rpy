## The four pages of the E-Handbook.
##
## Each page reads the selection from the store (set in handbook.rpy) and the
## content from handbook_data.rpy, so they hold no state of their own.

screen hb_page_students():

    $ st = hb_students[hb_student_index]

    ## Student selector strip.
    hbox:
        xpos 320
        ypos 156
        spacing 4

        for i, s in enumerate(hb_students):

            textbutton s["number"]:
                style "hb_tab"
                xsize 74
                ysize 50

                if i == hb_student_index:
                    background Frame("gui/handbook/tab_on.png", 14, 14)
                else:
                    background Frame("gui/handbook/tab_idle.png", 14, 14)

                hover_background Frame("gui/handbook/tab_hover.png", 14, 14)
                action SetVariable("hb_student_index", i)

    ## Profile card.
    frame:
        style "hb_card"
        xpos 320
        ypos 232
        xsize 1560
        ysize 812

        fixed:
            xsize 1560
            ysize 812

            frame:
                style "hb_portrait"
                xpos 34
                ypos 34
                xsize 500
                ysize 744

                fixed:
                    xsize 500
                    ysize 744
                    clipping True

                    if st["portrait"]:
                        add st["portrait"] xalign 0.5 yalign 1.0
                    else:
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 6

                            text st["initial"] style "hb_monogram_text" xalign 0.5
                            text "No portrait on file.":
                                style "hb_meta"
                                color "#8a0b5c"
                                xalign 0.5

            text st["number"]:
                style "hb_number"
                xpos 1130
                ypos 430

            vbox:
                xpos 580
                ypos 44
                xsize 900
                spacing 10

                text st["name"] style "hb_name"
                text st["talent"] style "hb_talent" xsize 900

                null height 8

                text ("Birthday: " + st["birthday"]) style "hb_meta" xsize 900
                text ("Status: " + st["status"]) style "hb_meta" xsize 900

                null height 22

                for p in st["paragraphs"]:
                    text p style "hb_body" xsize 900


screen hb_page_evidence():

    $ ev = hb_evidence[hb_evidence_index]

    ## Shot of the entry.
    frame:
        style "hb_panel"
        xpos 320
        ypos 156
        xsize 640
        ysize 360

        vbox:
            spacing 10
            xsize 578

            text ev["ref"] style "hb_entry_ref"
            text ev["title"] style "hb_entry_title" xsize 570

            if ev["shot"]:
                fixed:
                    xsize 578
                    ysize 190

                    add ev["shot"] xalign 0.5 yalign 0.5
            else:
                text "No photograph on file." style "hb_meta" xsize 570

    ## Written description.
    frame:
        style "hb_panel"
        xpos 320
        ypos 536
        xsize 640
        ysize 508

        vbox:
            spacing 10
            xsize 570

            text ev["where"] style "hb_meta" xsize 570

            null height 4

            if ev["body"]:
                text ev["body"] style "hb_body" xsize 570
            else:
                text "Entry not written yet." style "hb_meta" xsize 570

    ## The evidence list.
    frame:
        style "hb_panel"
        xpos 990
        ypos 156
        xsize 890
        ysize 888

        viewport:
            mousewheel True
            draggable True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"

            vbox:
                spacing 10

                for i, e in enumerate(hb_evidence):

                    textbutton e["title"]:
                        style "hb_row"
                        xsize 790

                        if i == hb_evidence_index:
                            background Frame("gui/handbook/row_on.png", 22, 22)
                        else:
                            background Frame("gui/handbook/row_idle.png", 22, 22)

                        hover_background Frame("gui/handbook/row_hover.png", 22, 22)
                        action SetVariable("hb_evidence_index", i)


screen hb_page_map():

    $ fl = hb_floors[hb_floor_index]

    ## Floor selector.
    hbox:
        xpos 320
        ypos 156
        spacing 8

        for i, f in enumerate(hb_floors):

            textbutton f["label"]:
                style "hb_floor_tab"
                xsize 148
                ysize 52

                if i == hb_floor_index:
                    background Frame("gui/handbook/tab_on.png", 14, 14)
                else:
                    background Frame("gui/handbook/tab_idle.png", 14, 14)

                hover_background Frame("gui/handbook/tab_hover.png", 14, 14)
                action SetVariable("hb_floor_index", i)

    frame:
        style "hb_panel"
        xpos 320
        ypos 232
        xsize 1560
        ysize 812

        fixed:
            xsize 1500
            ysize 760

            if fl["plan"]:
                fixed:
                    xpos 0
                    ypos 40
                    xsize 650
                    ysize 700

                    add fl["plan"] xalign 0.5 yalign 0.5
            else:
                frame:
                    style "hb_thumb"
                    xpos 10
                    ypos 60
                    xsize 620
                    ysize 620

                    vbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 10

                        text fl["label"] style "hb_entry_title" xalign 0.5
                        text "Floor plan not on file." style "hb_meta" xalign 0.5

            vbox:
                xpos 690
                ypos 40
                xsize 810
                spacing 10

                text fl["label"] style "hb_name"
                text fl["caption"] style "hb_meta" xsize 780

                null height 12

                viewport:
                    ysize 620
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"

                    vbox:
                        xsize 770
                        spacing 16

                        if not fl["rooms"]:
                            text "No rooms recorded on this floor." style "hb_meta" xsize 740

                        for rm in fl["rooms"]:

                            text rm["name"] style "hb_room"
                            if rm["note"]:
                                text rm["note"] style "hb_body" xsize 740

                            null height 4


screen hb_page_rules():

    frame:
        style "hb_panel"
        xpos 320
        ypos 156
        xsize 1560
        ysize 888

        viewport:
            mousewheel True
            draggable True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"

            vbox:
                xsize 1480
                spacing 22

                for r in hb_rules:

                    hbox:
                        spacing 26

                        text r["number"] style "hb_rule_number"

                        vbox:
                            xsize 1330
                            spacing 6

                            text r["text"] style "hb_body" xsize 1300

                            if r.get("amendment"):
                                null height 6
                                text r["amendment"] style "hb_amendment" xsize 1300

                null height 10
                text hb_rules_unposted style "hb_meta" xsize 1300
