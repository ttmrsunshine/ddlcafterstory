# Archive

This is the old version (18) of [ddlc](https://github.com/ttmrsunshine/ddlc), kept as a backup. It isn't developed any further.

---

# DDLC in the browser: a fan-made port

> **This is an unofficial fan project.** *Doki Doki Literature Club!* and everything in it (story, characters,
> art, music) belong to **Team Salvato**. This project doesn't own any of it, isn't made, approved or supported by
> Team Salvato, and has no connection to them. It's non-commercial and was made for learning purposes.
>
> **Please get the official game.** It's free at [ddlc.moe](https://ddlc.moe) and on Steam. You can support its
> creators by buying *Doki Doki Literature Club Plus!*
>
> **Content warning:** the game contains very disturbing scenes. It's not for children (13+) or people who are easily
> upset. See the [content warnings](https://ddlc.moe/warning.html).

**Play:** https://ttmrsunshine.github.io/ddlcarchive/

**Home** shows all games as apps: *Doki Doki Literature Club!* and three mods: *Monika After Story* by the
[Monika After Story team](https://www.monikaafterstory.com), *Doki Doki Encore* by jkroth1987 and the Encore team, and *Doki Doki Fallen Angel* by Noa_AT and the Fallen Angel team.
This project doesn't contain the mods. The browser downloads them from the repositories of their makers
([Monika After Story](https://github.com/Monika-After-Story/MonikaModDev), [Encore](https://github.com/jkroth1987/DDEncore)). *Doki Doki Fallen Angel* isn't part of this site either: the player
chooses the ZIP file of the mod once, and it stays in the storage of the browser. *All games* in the menu of the port (≡) leads back to Home.

## How to play

Tap the game on Home and choose **Mobile** or **PC**. That starts the game.

| | |
| --- | --- |
| **Mobile** | For phones and tablets. Nothing but the game on the screen, with a big textbox. Tap to read on. The little button in the top right corner opens the menu: History, Save, Load, Settings, Skip and Auto. On Android, the back button does that, too. |
| **PC** | Like the original: mouse and keyboard, click, Enter or Space to read on, hold Ctrl to skip, Esc for the menu, right click to hide the text, F for full screen. |

| Graphics | |
| --- | --- |
| **Low** | 1280×720 (the size the game was made for), 30 fps, saves battery and memory |
| **Medium** | 1920×1080, 60 fps |
| **High (Original)** | every pixel your screen has, 60 fps |

### Without internet

The page saves the whole game on your device (about 235 MB, once). When it says **✓ Saved on this device**, the game
starts and works without internet.

It's best as an app on your Home Screen:

* **iPhone, iPad:** tap *Share → Add to Home Screen* in Safari. Open the app once while you're online, and wait for the
  ✓. The app has its own storage, so do this before you start playing.
* **Android:** tap *Add to Home screen* on the page, or in the menu of the browser.

### Saving

It works like in the original: use *Save* in the game. The save files are kept in your browser, on your device.
They're gone if you delete the browser's data for this site.

### The menu of the port (≡)

On phones and tablets, it's next to the game when its menu is open. On PCs, it's there when you move the mouse.

* Start at the beginning of Act 1, 2, 3 or 4, or skip to the next choice
* **Game folder**: the character files you would find in the folder of the PC version. *(Spoiler: this is where you
  delete one when the story asks for it.)* Deleted files stay deleted.
* Change to Mobile or PC, change the graphics, show the frame rate, erase everything

The game closes itself a few times. That's part of the story. Tap to open it again.

## What's different from the port it's based on

Based on [ddlc-web](https://github.com/allclientry/ddlc-web) by allclientry (Ren'Py 8.1 web build).

* A mobile version: big text, big buttons, and a menu that's out of the way
* Starts about twice as fast (Safari) or three times as fast (Chrome)
* 60 frames per second: the engine used to lose more than half of the time waiting for timers of the browser
* No more slowdown in long sessions: Safari never released music that had been prepared but not played, up to 140 MB
  with every change of the music
* No blurry pictures: instead of a tiny preview, the game shows a picture when it's completely there. The next ones are
  downloaded and unpacked while you read
* Fixed crashes: the end of Act 1, Monika's room, the ending
* Fixed effects: torn and inverted screens, the sky behind Monika's windows
* The files in the game folder are remembered, so the story also works over several sessions
* Saves itself on the device, and works without internet

## Files

| File | |
| --- | --- |
| `index.html`, `port.css`, `port.js` | the page around the game |
| `renpy-pre.js`, `renpy-12.js`, `renpy.wasm`, `renpy.data` | the Ren'Py engine for the web |
| `game-12.zip` | scripts, fonts, user interface, and the Python part of the engine |
| `afterstory/` | the player for *Monika After Story*. Its source is in [ddlcafterstory](https://github.com/ttmrsunshine/ddlcafterstory). |
| `encore/` | the player for *Doki Doki Encore*. Its source is in `src/encore/`. |
| `fallenangel/` | the player for *Doki Doki Fallen Angel*. The mod isn't included: the player chooses its ZIP file. Its source is in `src/fallenangel/`. |
| `src/` | the source of what was changed in the engine and added to the game (`web_mobile.rpy`), and `build.py`, which puts it into the archive |
| `game/` | pictures and music, loaded while playing |
| `service-worker.js`, `pwa_catalog.json` | storage on the device, playing without internet |
| `icons/`, `manifest.json` | the app on the Home Screen. The icon is the game's own one. |

Ren'Py is made by Tom Rothamel and others, see [renpy.org](https://www.renpy.org) for its licenses.
