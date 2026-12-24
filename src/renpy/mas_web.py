# This file is part of the web player for Monika After Story. It is not part
# of Ren'Py, and not part of Monika After Story.
#
# Monika After Story is made for desktop computers. This module provides what's
# missing in a browser, so that its scripts can run unchanged.

from __future__ import division, absolute_import, with_statement, print_function, unicode_literals

import os
import sys
import threading
import time
import traceback
import types

import renpy

################################################################################
# Threads.
#
# There are none in a browser. What the game does in the background is short, so
# it can just as well be done at once.
################################################################################


def thread_start(self):

    self._started.set()

    try:
        self.run()
    except Exception:
        traceback.print_exc()
    finally:
        self._is_stopped = True


def thread_join(self, timeout=None):
    return


def thread_is_alive(self):
    return False


def fix_threads():
    threading.Thread.start = thread_start
    threading.Thread.join = thread_join
    threading.Thread.is_alive = thread_is_alive


if renpy.emscripten:
    fix_threads()


################################################################################
# ctypes.
#
# The game only uses it for structures made of small bit fields.
################################################################################


class c_ubyte(object):
    size = 8


class BigEndianStructure(object):

    _fields_ = [ ]

    def __init_subclass__(cls, **kwargs):
        super(BigEndianStructure, cls).__init_subclass__(**kwargs)

        # name -> (byte, shift, bits), or (byte, structure)
        layout = { }
        byte = 0
        used = 0

        for field in cls._fields_:
            name, kind = field[0], field[1]

            if kind is c_ubyte:
                bits = field[2] if len(field) > 2 else 8

                if used + bits > 8:
                    byte += 1
                    used = 0

                used += bits
                layout[name] = (byte, 8 - used, bits)

            else:
                if used:
                    byte += 1
                    used = 0

                layout[name] = (byte, kind)
                byte += kind._size

        cls._layout = layout
        cls._size = byte + (1 if used else 0)

    def __init__(self, *args):
        object.__setattr__(self, "_data", bytearray(self._size))

        for field, value in zip(self._fields_, args):
            setattr(self, field[0], value)

    @classmethod
    def from_buffer(cls, data, offset=0):
        rv = cls()
        rv._data[:] = bytearray(data)[offset:offset + cls._size]
        return rv

    from_buffer_copy = from_buffer

    def __bytes__(self):
        return bytes(self._data)

    def __getattr__(self, name):

        try:
            place = type(self)._layout[name]
        except KeyError:
            raise AttributeError(name)

        if len(place) == 2:
            byte, kind = place
            return kind.from_buffer(self._data, byte)

        byte, shift, bits = place
        return (self._data[byte] >> shift) & ((1 << bits) - 1)

    def __setattr__(self, name, value):
        place = type(self)._layout[name]

        if len(place) == 2:
            byte, kind = place
            self._data[byte:byte + kind._size] = value._data
            return

        byte, shift, bits = place
        mask = ((1 << bits) - 1) << shift
        self._data[byte] = (self._data[byte] & ~mask) | ((int(value) << shift) & mask)


def fix_ctypes():
    module = types.ModuleType(str("ctypes"))
    module.c_ubyte = c_ubyte
    module.BigEndianStructure = BigEndianStructure
    module.sizeof = lambda s : s._size
    sys.modules["ctypes"] = module


if renpy.emscripten:
    fix_ctypes()


################################################################################
# Files.
#
# Most pictures are only downloaded when they're needed. The game sometimes looks
# into its folders to find out what's there, so it has to be told about them.
################################################################################

real_listdir = os.listdir


def listdir(path="."):

    base = os.path.abspath(renpy.config.gamedir or "/game")
    folder = os.path.abspath(path)

    if not (folder + "/").startswith(base + "/"):
        return real_listdir(path)

    prefix = (folder + "/")[len(base) + 1:]

    names = { i[len(prefix):].partition("/")[0] for i in renpy.loader.remote_files if i.startswith(prefix) }

    if not names:
        return real_listdir(path)

    try:
        names.update(real_listdir(path))
    except OSError:
        pass

    return sorted(names)


if renpy.emscripten:
    os.listdir = listdir


################################################################################
# No network.
#
# The game looks for updates and certificates on the internet. A browser doesn't
# offer the connections it needs for that. Say so at once, so it goes on like on
# a computer that's offline.
################################################################################


def fix_network():

    import socket

    def no_network(*args, **kwargs):
        raise OSError("There are no network connections in a browser.")

    socket.create_connection = no_network
    socket.getaddrinfo = no_network
    socket.gethostbyname = no_network


if renpy.emscripten:
    try:
        fix_network()
    except Exception:
        traceback.print_exc()


################################################################################
# The keyboard, and the page.
################################################################################


def buttons():

    keymap = renpy.config.keymap

    # These are for developers, or done by the page.
    for name in ("reload_game", "accessibility", "bubble_editor", "choose_renderer", "launch_editor", "toggle_fullscreen"):
        keymap[name] = [ ]

    keymap["mas_web_tap"] = [ "mouseup_1" ]

    renpy.display.behavior.clear_keymap_cache()

    if not isinstance(renpy.config.underlay, list):
        renpy.config.underlay = list(renpy.config.underlay)

    # This is behind everything else, so it only gets the touches that nothing
    # else wants.
    renpy.config.underlay.append(renpy.display.behavior.Keymap(mas_web_tap=mobile.tap))


def button(name):
    """
    Called by the page. "dismiss" is the only one.
    """

    renpy.display.behavior.queue_event(name)

    return True


def press_key(key):

    import pygame_sdl2 as pygame

    for kind in (pygame.KEYDOWN, pygame.KEYUP):
        pygame.event.post(pygame.event.Event(kind, key=ord(key), mod=0, unicode=key, scancode=0, repeat=False))


def back():
    """
    The back button of Android opens the menu, or closes what's open.
    """

    if mobile.in_extras():
        press_key("e")
    elif renpy.ddlc_web.device == "mobile" and mobile.is_shown() and not renpy.ddlc_web.in_menu():
        mobile.open = not mobile.open
        renpy.exports.restart_interaction()
    else:
        renpy.display.behavior.queue_event("game_menu")

    return True


################################################################################
# The menu for phones and tablets.
#
# Its screen is in web_mobile.rpy.
################################################################################


LISTS = [ "talk_choice", "twopane_scrollable_menu", "scrollable_menu", "mas_gen_scrollable_menu", "mas_check_scrollable_menu",
    "mas_calendar_events_scrollable_list", "mas_selector_sidebar", "music_menu" ]


def in_list():
    return any(renpy.exports.get_screen(i) for i in LISTS)


class MobileMenu(renpy.ddlc_web.MobileMenu):

    # From the names of the buttons to what they do. These are the same functions
    # that the buttons and the menus of the game use.
    TABS = [
        ("Talk", "talk"),
        ("Extra", "extra"),
        ("Music", "music"),
        ("Play", "play"),
        ("History", "history"),
        ("Settings", "settings"),
    ]

    # When there was something to use the menu for.
    seen_at = 0

    # Was it shown the last time?
    was_shown = False

    def is_shown(self):

        self.was_shown = self.check_shown()

        if not self.was_shown:
            self.open = False

        return self.was_shown

    def check_shown(self):
        store = renpy.store

        get_screen = renpy.exports.get_screen

        if store.main_menu or not (store.quick_menu or get_screen("hkb_overlay")):
            self.seen_at = 0
            return False

        if get_screen("hkb_overlay") or get_screen("say") or get_screen("choice") or get_screen("talk_choice"):
            self.seen_at = time.time()

        # These need the space.
        if in_list():
            return False

        # Don't come and go between two lines.
        return time.time() - self.seen_at < 4

    def in_extras(self):
        return bool(renpy.exports.get_screen("mas_extramenu_area"))

    def is_talking(self):
        return bool(renpy.exports.get_screen("say"))

    def at_home(self):
        """
        Is Monika waiting for something to do?
        """

        buttons = renpy.store.hkb_button

        return bool(
            renpy.exports.get_screen("hkb_overlay")
            and (buttons.talk_enabled or buttons.extra_enabled or buttons.music_enabled or buttons.play_enabled)
            and not self.is_talking())

    def tabs(self):

        # Sometimes the game doesn't want its menus to be opened.
        rv = self.TABS if renpy.store.quick_menu else self.TABS[:4]

        if renpy.exports.get_screen("hkb_overlay"):
            return rv

        return rv[4:]

    def is_enabled(self, name):

        if name in ("talk", "extra", "music", "play"):
            return getattr(renpy.store.hkb_button, name + "_enabled")

        return True

    def press(self, name):

        self.open = False
        renpy.exports.restart_interaction()

        store = renpy.store

        if name == "talk":
            store.show_dialogue_box()
        elif name == "extra":
            store.mas_open_extra_menu()
        elif name == "music":
            store.select_music()
        elif name == "play":
            store.pick_game()
        elif name == "history":
            store._mas_quick_menu_cb("history")
        elif name == "settings":
            store._mas_quick_menu_cb("preferences")

    def tap(self):
        """
        Called when the screen is touched where nothing is. While Monika is
        waiting, that opens the menu.
        """

        if renpy.ddlc_web.device != "mobile" or renpy.ddlc_web.in_menu():
            return

        if not self.check_shown() or self.in_extras() or not self.at_home():
            return

        self.open = not self.open
        renpy.exports.restart_interaction()


mobile = MobileMenu()


################################################################################
# State.
################################################################################

last_state = None
next_state = 0


def periodic():
    """
    Called all the time. Tells the page what the game is doing.
    """

    global last_state
    global next_state

    now = time.time()

    if now < next_state:
        return

    next_state = now + 0.05
    store = renpy.store

    try:
        state = 0

        if store.main_menu:
            state |= 1

        if renpy.ddlc_web.in_menu():
            state |= 2

        elif mobile.check_shown():
            state |= 4

            if mobile.open:
                state |= 64

            if not mobile.was_shown and renpy.ddlc_web.device == "mobile":
                renpy.exports.restart_interaction()

        elif mobile.was_shown and renpy.ddlc_web.device == "mobile":
            renpy.exports.restart_interaction()

        # The list of topics, which can be searched.
        if renpy.exports.get_screen("twopane_scrollable_menu"):
            state |= 128

        if renpy.config.skipping:
            mobile.skipped_at = now

    except Exception:
        return

    if state != last_state:
        last_state = state
        renpy.ddlc_web.js("window.ddlcState && window.ddlcState(%d)" % state)


################################################################################
# Lists.
#
# With a mouse, there's a wheel. Without one, move them with a finger.
################################################################################


def fix_viewports():

    Viewport = renpy.display.viewport.Viewport
    real_init = Viewport.__init__

    def __init__(self, *args, **kwargs):

        if renpy.ddlc_web.device == "mobile" and len(args) < 8 and not kwargs.get("draggable", False):
            kwargs["draggable"] = True

        real_init(self, *args, **kwargs)

    Viewport.__init__ = __init__


################################################################################
# Leaving.
#
# When somebody closes the game on a computer without saying goodbye, Monika is
# upset. On a phone, all apps are left like that. So when the page disappears,
# save everything the game would save when it's quit, and remember it as a normal
# goodbye. If the page comes back, nothing has happened.
################################################################################

started_at = None


def attempt(function, *args):
    try:
        function(*args)
    except Exception:
        traceback.print_exc()


def set_hidden(hidden):

    import datetime

    store = renpy.store
    persistent = store.persistent

    # Not before the game has really begun.
    if last_state is None or (last_state & 1) or not getattr(persistent, "sessions", None):
        return False

    if not persistent._mas_game_crashed:
        return False

    persistent.closed_self = bool(hidden)

    if not hidden:
        return True

    sessions = persistent.sessions
    now = datetime.datetime.now()

    if sessions.get("current_session_start") is not None:
        sessions["last_session_end"] = now

    attempt(store.mas_calendar.saveCalendarDatabase, store.CustomEncoder)
    attempt(store.mas_selspr.save_selectables)
    attempt(store.monika_chr.save)
    attempt(store.mas_weather.saveMWData)
    attempt(store.mas_background.saveMBGData)
    attempt(store.mas_delact.saveDelayedActionMap)
    attempt(store._mas_AffSave)

    renpy.persistent.update(True)

    return True


################################################################################
# Setup.
################################################################################


def after_init():
    """
    Called when everything has been loaded, and the save data is there.
    """

    # The view out of the window is a video, in a format that browsers can't
    # play. The game has still pictures as well.
    renpy.store.persistent._mas_disable_animations = True


def fix_port():
    """
    This player shares most of its code with the web port of Doki Doki
    Literature Club. Replace the parts that are different.
    """

    port = renpy.ddlc_web

    old_after_init = port.after_init

    def both():
        after_init()
        old_after_init()

    port.buttons = buttons
    port.periodic = periodic
    port.after_init = both
    port.mobile = mobile

    fix_viewports()


if renpy.emscripten:
    fix_port()
