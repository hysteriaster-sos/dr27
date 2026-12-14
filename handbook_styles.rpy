## Type, colour and spacing for the E-Handbook.
##
## The palette is the one in the mock-up: hot magenta rail and selection,
## darker magenta header, near-black page, maroon panels, pink rules.

define hb_pink = "#c0127e"
define hb_pink_hi = "#ff37ac"
define hb_header_bg = "#8a0b5c"
define hb_card_bg = "#3a0a29"
define hb_panel_bg = "#4e0a38"
define hb_ink = "#ffffff"
define hb_soft = "#e6d3df"
define hb_dim = "#c9a9bc"
define hb_number = "#7a0b54"


style hb_rail is frame:
    background Solid(hb_pink)
    padding (0, 0)


style hb_header is frame:
    background Solid(hb_header_bg)
    padding (0, 0)


style hb_header_title is gui_text:
    font hb_font_display
    size 50
    color hb_ink


style hb_rail_kicker is gui_text:
    font hb_font_display
    size 20
    color "#ffd7ee"


style hb_rail_footnote is gui_text:
    font hb_font_body
    size 18
    color "#ffd7ee"


style hb_circle_button is button:
    background None
    padding (0, 0)


style hb_circle_label is gui_text:
    font hb_font_body
    size 20
    color hb_ink


style hb_circle_number is gui_text:
    font hb_font_body
    size 40
    color hb_ink


style hb_card is frame:
    background Frame("gui/handbook/card.png", 8, 8, 8, 8)
    padding (0, 0)


style hb_panel is frame:
    background Frame("gui/handbook/panel.png", 8, 8, 8, 8)
    padding (26, 20)


style hb_portrait is frame:
    background Solid("#f6f0f4")
    padding (0, 0)


style hb_thumb is frame:
    background Frame("gui/handbook/thumb.png", 6, 6, 6, 6)
    padding (0, 0)


style hb_name is gui_text:
    font hb_font_display
    size 74
    color hb_ink


style hb_talent is gui_text:
    font hb_font_body
    size 34
    color "#ffd7ee"


style hb_meta is gui_text:
    font hb_font_body
    size 28
    color hb_soft


style hb_body is gui_text:
    font hb_font_body
    size 27
    color hb_ink


style hb_number is gui_text:
    font hb_font_display
    size 300
    color "#7a0b5499"


style hb_monogram_text is gui_text:
    font hb_font_display
    size 150
    color hb_number


style hb_room is gui_text:
    font hb_font_display
    size 32
    color hb_pink_hi


style hb_tab is button:
    padding (0, 0)


style hb_tab_text is button_text:
    font hb_font_body
    size 22
    color hb_ink
    xalign 0.5
    yalign 0.5


style hb_row is button:
    padding (28, 16)


style hb_row_text is button_text:
    font hb_font_body
    size 30
    idle_color hb_ink
    hover_color hb_ink
    selected_color hb_ink


style hb_entry_title is gui_text:
    font hb_font_display
    size 38
    color hb_ink


style hb_entry_ref is gui_text:
    font hb_font_display
    size 26
    color "#ffd7ee"


style hb_floor_tab is button:
    padding (0, 0)


style hb_floor_tab_text is button_text:
    font hb_font_body
    size 24
    color hb_ink
    xalign 0.5
    yalign 0.5


style hb_rule_number is gui_text:
    font hb_font_display
    size 40
    color hb_pink_hi


style hb_amendment is gui_text:
    font hb_font_body
    size 24
    color hb_pink_hi


style hb_close_button is button:
    background None
    padding (10, 4)


style hb_close_button_text is button_text:
    font hb_font_body
    size 26
    idle_color "#ffd7ee"
    hover_color "#ffffff"
