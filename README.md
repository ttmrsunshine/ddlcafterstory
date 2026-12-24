# Monika After Story in the browser: a fan-made player

> **This is an unofficial fan project, and it doesn't contain the mod.** *Monika After Story* is made by the
> **Monika After Story team**: [monikaafterstory.com](https://www.monikaafterstory.com). Your browser downloads it from
> their [official repository](https://github.com/Monika-After-Story/MonikaModDev) and keeps it on your device. They have
> nothing to do with this player, so please don't report its problems to them.
>
> *Doki Doki Literature Club!* belongs to **Team Salvato**. Monika After Story isn't affiliated with Team Salvato, and
> neither is this player. Please finish the official game first. It's free at [ddlc.moe](https://ddlc.moe).
>
> **Content warning:** not for children (13+) or people who are easily upset. See the
> [content warnings](https://ddlc.moe/warning.html).

**Play:** https://ttmrsunshine.github.io/ddlcafterstory/

## How to play

Open the page and choose **Mobile** or **PC**.

* **Mobile:** nothing but Monika on the screen. Tap the little button in the top right corner, or anywhere while she's
  waiting, to open the menu: Talk, Extra, Music, Play, History and Settings.
* **PC:** like the original, with mouse and keyboard.

The first start takes a minute or so, because the game is set up on your device. After that, it takes a few seconds.

**Without internet:** everything (about 190 MB) is saved on your device, once. When the page says **✓ Saved on this
device**, you don't need internet any more. It's best as an app: *Share → Add to Home Screen* on iPhone and iPad (open it
there once while you're online), or *Add to Home screen* on Android.

**Presents:** open the menu, tap ≡ next to the game, and then *Give her a present*. That's the folder "characters".

**Leaving:** say goodbye with *Talk → Goodbye*, or just close the app. She doesn't mind, unlike on a computer.

Monika remembers you in this browser, on this device. Everything is gone if you delete the browser's data for this site.

## What's missing

* Version 0.13.0 of the mod is used, which is still in development
* Chess, the islands, moving pictures behind the windows, some Halloween pictures, own music, and everything that needs
  a connection, like updates

## Files

| File | |
| --- | --- |
| `index.html`, `player.css`, `player.js`, `service-worker.js` | the page |
| `files.json` | where the files of the mod are, and how big |
| `engine-1.js`, `engine-pre.js`, `renpy.wasm`, `renpy.data` | the Ren'Py engine for the web |
| `player-1.zip` | the Python part of the engine, fonts and user interface of DDLC |
| `src/` | what was changed in the engine for this player, on top of [the DDLC web port](https://github.com/ttmrsunshine/ddlc) |

Ren'Py is made by Tom Rothamel and others, see [renpy.org](https://www.renpy.org) for its licenses.
