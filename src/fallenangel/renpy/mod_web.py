# This file is part of the web player for mods of DDLC. It is not part of
# Ren'Py, and not part of any mod.
#
# The mods were written for Python 2 and for desktop computers. Most of what they
# need is in ddlc_web.py, this is the rest.

from __future__ import division, absolute_import, with_statement, print_function, unicode_literals

import io
import json
import os
import re

import renpy


def fix_files():
    """
    In Python 2, a line of a text file is a string. The mods read their lists of
    words like that.
    """

    open_file = renpy.exports.open_file

    def file(fn, encoding=None): # @ReservedAssignment

        if encoding is None and fn.endswith(".txt"):
            encoding = "utf-8"

        return open_file(fn, encoding=encoding)

    renpy.exports.file = file


def movie_cutscene(filename, delay=None, loops=0, stop_music=True):
    """
    The engine can't play videos in a browser, but the browser can. The page
    shows it on top of the game (see "Videos" in player.js), and the game waits.
    """

    port = renpy.ddlc_web

    if renpy.config.skipping:
        return True

    if stop_music:
        renpy.audio.audio.set_force_stop("music", True)

    port.js("window.ddlcMovie(%s)" % json.dumps(filename))

    try:
        while not port.js_string("window.ddlcMovieDone ? '1' : ''"):
            renpy.ui.pausebehavior(0.1, False)
            renpy.ui.interact(suppress_overlay=True, roll_forward=None)
    finally:
        port.js("window.ddlcMovieEnd()")

        if stop_music:
            renpy.audio.audio.set_force_stop("music", False)

    return False


def fix_menu():
    """
    The mod only shows its gallery in the menu of computers. It works on phones
    just as well, so the button is moved out of that part of the menu.
    """

    port = renpy.ddlc_web
    old_start = port.start

    def start():

        old_start()
        path = os.path.join("/game", "screens.rpy")

        if os.path.exists(path):

            with io.open(path, encoding="utf-8", newline="") as f:
                old = f.read()

            new = re.sub(
                r'^( +)if renpy\.variant\("pc"\):\s*?\n(?:[ \t]*\r?\n)* +(textbutton _\("Gallery"\)[^\r\n]*)',
                r'\1\2\n\n\1if renpy.variant("pc"):\n', old, count=1, flags=re.M)

            if new != old:
                with io.open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(new)

    port.start = start


if renpy.emscripten:
    fix_menu()
    fix_files()
    renpy.exports.movie_cutscene = movie_cutscene
