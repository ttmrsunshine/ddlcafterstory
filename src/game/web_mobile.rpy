# This file is part of the web player for Monika After Story. It isn't part of
# the mod.
#
# The game on phones and tablets: a textbox that's one and a half times as big,
# and all buttons behind a little one in the corner. The rest of it is in
# renpy/mas_web.py.

init -999 python:
    import renpy.mas_web as web_port

# This comes after the values in gui.rpy, and before the styles that use them.
init -2 python:
    if renpy.variant("mobile"):

        # The textbox.
        gui.name_text_size = 34
        gui.textbox_height = 273
        gui.namebox_width = 236
        gui.namebox_height = 55
        gui.name_xpos = 196
        gui.name_ypos = -1
        gui.text_xpos = 82
        gui.text_ypos = 91
        gui.text_width = 1116

        # The menus: the same, with more room for fingers.
        gui.navigation_xpos = 54
        gui.navigation_spacing = 4
        gui.navigation_button_height = 46
        gui.navigation_button_text_size = 32
        gui.pref_button_spacing = 6

init 50:

    style say_dialogue:
        variant "mobile"
        size 36

    style normal:
        variant "mobile"
        size 36

    style edited:
        variant "mobile"
        size 36

    style edited_dark:
        variant "mobile"
        size 36

    style window:
        variant "mobile"
        background Transform("gui/textbox.png", zoom=1.5, xalign=0.5, yalign=1.0)

    style window_dark:
        variant "mobile"
        background Transform("gui/textbox_d.png", zoom=1.5, xalign=0.5, yalign=1.0)

    style window_monika:
        variant "mobile"
        background Transform("gui/textbox_monika.png", zoom=1.5, xalign=0.5, yalign=1.0)

    style window_monika_dark:
        variant "mobile"
        background Transform("gui/textbox_monika_d.png", zoom=1.5, xalign=0.5, yalign=1.0)

    # Choices.
    style choice_vbox:
        variant "mobile"
        spacing 14

    style choice_button:
        variant "mobile"
        xysize (600, None)
        padding (40, 11, 40, 11)

    style choice_button_dark:
        variant "mobile"
        xysize (600, None)
        padding (40, 11, 40, 11)

    style choice_button_text:
        variant "mobile"
        size 31

    style choice_button_text_dark:
        variant "mobile"
        size 31

    style talk_choice_vbox:
        variant "mobile"
        xcenter 930
        ypos 250
        spacing 6

    style talk_choice_button:
        variant "mobile"
        padding (30, 6, 30, 6)

    style talk_choice_button_dark:
        variant "mobile"
        padding (30, 6, 30, 6)

    style talk_choice_button_text:
        variant "mobile"
        size 30

    style talk_choice_button_text_dark:
        variant "mobile"
        size 30

    # Lists.
    style scrollable_menu_button:
        variant "mobile"
        padding (25, 11, 25, 11)

    style scrollable_menu_button_dark:
        variant "mobile"
        padding (25, 11, 25, 11)

    style scrollable_menu_button_text:
        variant "mobile"
        size 28

    style scrollable_menu_button_text_dark:
        variant "mobile"
        size 28

    style check_scrollable_menu_button:
        variant "mobile"
        padding (33, 11, 25, 11)

    style check_scrollable_menu_button_dark:
        variant "mobile"
        padding (33, 11, 25, 11)

    style twopane_scrollable_menu_button:
        variant "mobile"
        padding (18, 11, 12, 11)

    style twopane_scrollable_menu_button_dark:
        variant "mobile"
        padding (18, 11, 12, 11)

    style twopane_scrollable_menu_button_text:
        variant "mobile"
        size 25

    style twopane_scrollable_menu_button_text_dark:
        variant "mobile"
        size 25

    style music_menu_button:
        variant "mobile"
        ysize 39

    style music_menu_button_text:
        variant "mobile"
        size 28

    style music_menu_button_text_dark:
        variant "mobile"
        size 28

    # Settings.
    style slider:
        variant "mobile"
        ysize 36
        base_bar Frame("gui/mobile/slider.png", tile=False)
        thumb Transform("gui/slider/horizontal_hover_thumb.png", zoom=2.0)

    style slider_dark:
        variant "mobile"
        ysize 36
        thumb Transform("gui/slider/horizontal_hover_thumb.png", zoom=2.0)

init 50 python:
    if renpy.variant("mobile"):
        config.overlay_screens.append("web_mobile_menu")

# These are in the menu in the corner.
screen quick_menu():
    variant "mobile"

screen hkb_overlay():
    variant "mobile"

screen web_mobile_menu():
    zorder 101

    $ menu = web_port.mobile
    $ look = "_d" if mas_globals.dark_mode else ""

    if menu.is_shown():

        if menu.in_extras():

            button:
                style "web_mobile_button"
                xpos 1132 ypos 0
                xysize (148, 136)
                action Jump("mas_extra_menu_close")
                add "gui/mobile/close{}@2.png".format(look) xpos 33 ypos 32

        elif not menu.open:

            button:
                style "web_mobile_button"
                xpos 1132 ypos 0
                xysize (148, 136)
                action SetField(menu, "open", True)
                add "gui/mobile/open{}@2.png".format(look) xpos 43 ypos 42

        else:

            button:
                style "web_mobile_button"
                xpos 1132 ypos 0
                xysize (148, 136)
                action SetField(menu, "open", False)
                add "gui/mobile/close{}@2.png".format(look) xpos 33 ypos 32

            hbox:
                xalign 0.5
                spacing 10

                for label, name in menu.tabs():
                    button:
                        style "web_mobile_tab"
                        background "gui/mobile/tab{}@2.png".format(look)
                        activate_background "gui/mobile/tab_on{}@2.png".format(look)
                        action (Function(menu.press, name) if menu.is_enabled(name) else None)

                        text label:
                            style "web_mobile_tab_text"
                            color ("#ffdeea" if look else "#522")
                            insensitive_color ("#ffdeea66" if look else "#52222266")

            if menu.is_talking():

                button:
                    style "web_mobile_button"
                    xpos 1157 ypos 232
                    xysize (100, 100)
                    action Function(menu.skip)
                    add "gui/mobile/skip{}{}@2.png".format("_on" if menu.is_skipping() else "", look)

                button:
                    style "web_mobile_button"
                    xpos 1157 ypos 347
                    xysize (100, 100)
                    action Preference("auto-forward", "toggle")
                    add "gui/mobile/auto{}{}@2.png".format("_on" if preferences.afm_enable else "", look)

style web_mobile_button is empty:
    activate_sound gui.activate_sound

style web_mobile_tab is web_mobile_button:
    xysize (150, 78)

style web_mobile_tab_text is default:
    font "gui/font/Aller_Rg.ttf"
    size 31
    activate_color "#fff"
    outlines []
    xalign 0.5
    ypos 21
