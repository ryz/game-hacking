# Amberstar - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/amberstar.zip` (or `python3 tools/vault.py pull dos/amberstar`), model `vga-7800`.
  `python3 tools/play.py start dos/amberstar --route @twinlake` (city, first-person view) or `@start`
  (graveyard, top-down view, first control). Continue from the exported save without the character maker:
  `sav:01_twinlake,w120,enter,w2500,esc,w600` (arrives in Twinlake).
- **Boot:** `MAKECHAR` runs MAKECHAR.EXE from the DOSBox Pure start menu (entry 8), rolls the dice 4 times,
  names the hero **ryz**, confirms and goes back to the menu; `BOOT` then starts AMBER.EXE (intro);
  `NEWGAME` skips the credits with Esc and stands on the story text; `start` = `NEWGAME,space,w60`.
  Without MAKECHAR the hero is the ZIP's default "THALION".
- **Keys:** everything is on the numeric keypad (`kp1`-`kp9` = the 3x3 icon panel, laid out like the keypad).
  2D: arrows or keypad move one square. 3D: `up` forward, `down` back, `left`/`right` turn; `kp4`/`kp6` strafe,
  `kp1`/`kp3` turn round. `f1` = the hero's equipment/inventory screen (F1-F6 = party slots).
  The action panel needs a **right click over the panel**: macro `ACTIONS` (pointer moved there first).
  Then `kp1` map, `kp2` formation, `kp3` disc options, `kp4` horse, `kp5` magic, `kp6` camp, `kp7` look,
  `kp8` listen, `kp9` speak. Popups and shops close with `kp9` (EXIT).
- **Save:** macro `SAVE` (ACTIONS, disc, save icon `kp1`, click the thumbs-up, EXIT). `LOAD` likewise (`kp2`).
  **Enter on the Yes/No prompt answers No** (nothing is written); only the click on the thumb says Yes.
- **Traps:** the action panel cannot be opened from the keyboard; mouse moves are ~4 counts per pixel but
  the absolute `PT` macro is not exact on dialog screens (use relative moves measured on that screen).
  Shops have opening hours (a "sleepy man" sends you back). Graveyard messages ("becoming colder...") pop up
  by time and eat the next key. 21938 is the facing in 3D (0 N, 1 E, 2 S, 3 W), not a map number.
  Leaving the town backwards (`down` from the arrival square) loads the graveyard again.
- **Map walker:** `python3 games/dos/amberstar/tools/walk.py @CHECKPOINT [STEPS] [--3d]` maps the squares
  reachable from a checkpoint and lists doors/exits and popups (with pictures in `work/scout/amberstar/`).
- **Warp (any map):** `@gy2,WARP:4A` = walk through the tomb door and poke the map byte `1F98E` 2 frames
  after the step: the game loads that map at the door's target square 11,13 (maps: playbook "Map list").
  Map numbers = MAP_DATA.ALL entry number + 1 (64 Graveyard is RAM 0x41).
- **First fight:** `@battle` (warp to the Old Villa entrance, map 0x4A; four goblins arrive after ~600
  frames: "Do you want to attack or flee?", click the sword). Battle keys: `kp1` attack -> "ATTACK WHOM?" ->
  click the monster cell (pointer moves: x 4 counts/px, y 2 counts/px); `kp9` OK runs the round; each
  message waits for `mouse1`. Melee only against adjacent monsters. Hit/damage cheat: `poke:4AD64=5A`
  (ATT 90%), `poke:4ADF4=63` (weapon damage). Monster LP: record +0x84 (records 0x8F1 apart from 0x64528).
- **Game over:** walk into deep water on the world map (`@lyr25` + the route of `gameover` in shots.txt):
  swimming drains LP, the death text "Warmth surrounds your body..." follows.
- **State:** captured 2026-11-30: main and start sets. Open: a won fight (a killed goblin stays on the
  grid, see Open questions), recruiting, shops open.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Amberstar (same title in the German original) |
| Platform / model used | DOS, `vga-7800` (VGA 320x200 256 colours, 386DX-33 speed) |
| Release (region, year) | Europe, 1992 (Amiga, Atari ST and DOS; source: Wikipedia). The ZIP's files are dated 1996-12-24 (re-release or repack); CHARDATA.VGA and AUTOMAPS.DAT 2018 (the uploader's) |
| Developer / publisher | Thalion Software (both). DOS programming Frank Ulner, Gino Fehr - ARTS - (credits, verified) |
| Genre | party RPG, top-down 2D outdoors/interiors, first-person 3D towns and dungeons |
| Players / save system | 1; one save game (PARTYDAT.SAV, CHARDATA.VGA, AUTOMAPS.VGA) through the Disc icon, anywhere (verified) |
| Dump | Home of the Underdogs ZIP, folder `ambrstar/`, SHA-1 in `game.json` |

## Boot sequence
- Power-on shows DOSBox Pure's start menu: AMBER.EXE, AMBERSTA.EXE, CHOICE.EXE, ENDGAME.EXE, GAME.EXE,
  INSTALL.EXE, INTRO.EXE, MAKECHAR.EXE, RUN.BAT, "Go to Command Line" (verified).
- AMBER.EXE = AMBERSTA.EXE (same size): runs INTRO.EXE, then GAME.EXE (and ENDGAME.EXE at the end; strings).
  GAME.EXE alone prints `You must start AMBERSTA.EXE !!!` (verified). No sound or graphics setup question,
  no copy protection question was seen (verified to first control).
- Intro (after `enter` on AMBER.EXE): Thalion Fantasy logo (~f0-450), painting (~f600-1000), the AMBERSTAR
  title stone scrolls in (~f1200-1500), then a credits loop that never ends (verified up to f12000). Any key
  during the credits (Esc, space, Enter, F1; tested at w2500) starts the game; a mouse click does not.
  A key during the logo or painting does not skip them.
- Game start: the story text (ryz at his mother's grave) -> `space` -> Graveyard of Twinlake, x8 y11.
- Macros (`game.json`): `MAKECHAR`, `BOOT` = `MAKECHAR,enter`, `TITLE` = `BOOT,w1700`, `NEWGAME` =
  `BOOT,w2500,esc,w600`; `PT:DX:DY` (pointer to the top-left corner, then DX/DY counts), `CLICK:DX:DY`,
  `ACTIONS`, `SAVE`, `LOAD`.
- The character maker writes CHARDATA.VGA; launching a second program needs a full route from power-on
  (`play.py` cannot hold a state at the DOSBox menu: "no savestate here").

## Character maker (MAKECHAR.EXE)
Verified 2026-11-30. Panel keys (keypad layout): `kp7` next portrait, `kp9` OK (saves and quits to
`Type "AMBERSTA" and [RETURN]`), `kp4` NAME (edit field: typing overwrites from the left, `delete` removes
the rest; `backspace` does nothing), `kp1` dice (new attributes, abilities, gold and rations), `kp3` male,
`kp2` female (no visible change in one test: unverified). The dice are deterministic per route: 4 rolls give
STR 57, DEX 60, LP 4 (route in `MAKECHAR`); one roll gave STR 5. Default hero: THALION, male, 18.

## Controls
| Context | Key | Action | Status |
|---|---|---|---|
| Intro credits | any key | start the game | verified |
| 2D map | arrows, keypad 1-9 | move (8 directions), `kp5` wait (Zzz) | verified (arrows, kp8, kp6) |
| 3D map | `up`/`kp8`, `down`/`kp2` | forward / back | verified |
| 3D map | `left`/`kp7`, `right`/`kp9` | turn 90 degrees | verified (`left`, `right`, `kp7`; `kp9` source) |
| 3D map | `kp4`/`kp6` | strafe left/right | verified |
| 3D map | `kp1`/`kp3` | turn 180 degrees | verified (`kp1`) |
| Any map | right click over the icon panel | swap movement / action icons | verified (`ACTIONS`) |
| Action icons | `kp1` map, `kp3` disc, `kp2` figures, `kp4` horse, `kp5` stars (magic), `kp6` tent (camp), `kp7` eye, `kp8` ear, `kp9` mouth | | `kp1`, `kp3` verified; rest source (manual) |
| Disc options | `kp7` QUIT, `kp9` EXIT, `kp4` music, `kp1` save, `kp2` load | | `kp9`, `kp1`, `kp2` verified |
| Yes/No prompt | click the thumb | Yes; Enter = No | verified |
| Any screen | `f1`-`f6` | party member's equipment/inventory page | `f1` verified, F2-F6 source |
| Popups (doors, signs) | `kp9` EXIT | close | verified by the walker |
| Battle | keypad / mouse icons: flee, move, attack, parry, magic, OK; slow/fast mode | | source (manual) |

Input timing: default press (hold 8, wait 40) works on every screen tried. A step in 3D takes about 60
frames: `kp8,w20` per square is safe in routes.

## Game structure
- Start: Graveyard of Twinlake (2D) -> its exit at x8 y24 going south -> City of Twinlake (3D), arrival x7 y15
  facing south (verified).
- Twinlake (3D, verified by the walker; coordinates x,y, y grows to the south): Tavern "The Dancing Dragon"
  door at 18,26 (step south), Horse merchant of Twinlake at 14,29 (south), the house of ryz's parents at 22,11
  (east; message only), a shop at 21,16 (west) and 21,19 (south) closed ("a sleepy man... opening hours"),
  a building at 10,25 (south, loads), the graveyard gate back at 13,15 north / the arrival square backwards.
- Quest (source: Wikipedia, manual prelude): collect the 13 pieces of the Amberstar to stop Tarbos.
- Further places (source: manual/maps, unverified): wilderness of Lyramion with horse and boat travel,
  labyrinths in 3D, the automap (needs light).

## Shot plan
Routes for the verified ones are in `shots.txt`. Categories after `docs/capture-guide.md`.
- [ ] `boot_thalion` - boot: Thalion Fantasy logo (`@logo`)
- [ ] `cutscene_painting` - cutscene: intro painting (`@painting`)
- [ ] `title_screen` - title: AMBERSTAR stone (`@title`)
- [ ] `menu_makechar` / `menu_makechar_ryz` - menu: character maker, default and after rolling/naming
- [ ] `cutscene_story` - cutscene: story text at the grave (`@intro`)
- [ ] `gameplay_graveyard` - first control (`@start`); `env_graveyard_path` (a step or two on)
- [ ] `dialogue_mist` - graveyard event message ("becoming colder")
- [ ] `env_twinlake_street`, `env_twinlake_gate`, `env_twinlake_door` - 3D town views (`@twinlake` + moves)
- [ ] `system_loading` - Loading screen (door step, `!` mid-load)
- [ ] `gameplay_tavern` - Dancing Dragon interior (`@tavern`); talk to a guest (`dialogue_tavern`)
- [ ] `shop_horse` - horse merchant (`@horse`); buy a horse if gold allows; `gameplay_horse` riding
- [ ] `dialogue_parents_house`, `dialogue_closed_shop` - message popups
- [ ] `inventory_equipment` (`f1`), `inventory_stats` (second page, `f1` again or right click portrait)
- [ ] `hud_panels` - action icon panel (`ACTIONS`), `map_automap` (`ACTIONS,kp1`)
- [ ] `save_disc_options`, `save_prompt` - disc options and the save question
- [ ] `system_camp`, `system_magic`, `system_formation`, `system_look`, `system_listen` - each action icon
- [ ] battle: `battle_menu`, `battle_attack`, `battle_magic`, `battle_result` - first fight (not found yet)
- [ ] `gameplay_wilderness` (2D overworld), `gameplay_dungeon` (3D labyrinth), `gameplay_boat` - later areas
- [ ] party: a recruited member (tavern guests are the likely candidates), `menu_party_join`
- [ ] `gameover` - party dead (LP 4 makes this easy in the first fight)

## Strategy and walkthrough notes
- The hero starts with 4 LP, 76 gold, 4 rations, a key, a weapon and armour (verified, `f1`): fights are
  deadly at first; recruit companions in Twinlake (tavern) before leaving town (source: guides, unverified).
- Buy a horse in Twinlake and torches before dungeons: the automap only records lit squares; a compass or
  the Staff of Direction is needed to know the direction outdoors (source: Brian Burke's guide via search
  snippet, unverified).
- Saving is possible anywhere: save before every door into an unknown place.

## Naming
Main character **ryz**, made in MAKECHAR.EXE (`MAKECHAR` macro: `kp4,w30,type:ryz,delete*5,enter`). Names show
in capitals (RYZ). Companions join with their own names.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Edit the hero | MAKECHAR.EXE: dice reroll until good attributes (deterministic per route) | ZIP read1st.txt | verified |
| Saved game | `sav:01_twinlake` + `w120,enter,w2500,esc,w600` | own export | verified |
| Debug menus, cheats | none found (no TCRF/GameFAQs page reachable) | - | - |

### Saves (rom/saves/amberstar/, never committed)
None downloaded. Committed own exports: `saves/README.md`.

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 21934 | 2 | x of the party on the current map | find + walking, verified in 2D and 3D |
| 21936 | 2 | y (grows to the south) | same |
| 21938 | 2 | 3D: facing 0 N, 1 E, 2 S, 3 W (2D: other value, 1F32 in the graveyard) | preview --peek after turns |

Gold, LP, map number: not found yet (gold 76 and LP 4 are good `find` targets at the start).

## Emulation notes
- Model `vga-7800`: VGA game from 1992; 7800 cycles (386DX-33) runs intro, maker and game at a sane speed;
  cachecheck: every checkpoint reproduces (2026-11-30). The first boot check ran on `svga-7800` too.
- No sound setup screen; DOSBox Pure reports no MIDI device (harmless).
- `play.py` cannot checkpoint while the DOSBox start menu or the DOS prompt is shown (between MAKECHAR and
  AMBER): routes from power-on run through it.
- Screens that wait for a key settle normally; the credits loop never stops (TITLE uses a fixed wait).
- Mouse: about 4 counts per pixel; `PT` slams to the corner with three big moves. On the save prompt the
  absolute move landed far from the target, while the relative `mouse:-556:0` from the pointer's position
  after `ACTIONS,kp3,w60,kp1,w60` lands on the thumbs-up (used in `SAVE`/`LOAD`).

## Checkpoints
`makechar`, `logo`, `painting`, `title`, `intro` (story text), `start` (graveyard), `twinlake` (arrival),
`horse` (horse merchant), `tavern` (Dancing Dragon interior). `python3 tools/cachecheck.py dos/amberstar
--flat leaves`: 11/11 reproduce (with two scratch checkpoints), 2026-11-30.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Amberstar manual, OCR text (archive.org item vgmuseum_miscgame_amberstar-manual, `_djvu.txt`) | https://archive.org/stream/vgmuseum_miscgame_amberstar-manual/amberstar-manual_djvu.txt | icons and keypad, battle, camp, spells, races and classes, saving | 2026-11-30 |
| Wikipedia: Amberstar | https://en.wikipedia.org/wiki/Amberstar | release year, credits, plot (13 pieces, Tarbos, Lyramion) | 2026-11-30 |
| Web search snippets of Brian Burke's playguide (rpggamers.com, the-spoiler.com) | https://the-spoiler.com/RPG/Thalion/amberstar.1.html | start in the graveyard, horse, torches, compass (pages not reachable: hosts not allowed here) | 2026-11-30 |
| GameFAQs | https://gamefaqs.gamespot.com/ | unavailable (403) | 2026-11-30 |
| ZIP `read1st.txt`, `run.bat` | - | MAKECHAR purpose, launch | 2026-11-30 |
| archive.org also lists the reference card (vgmuseum_miscgame_amberstar-refcard) | https://archive.org/details/vgmuseum_miscgame_amberstar-refcard | not read | - |

## Open questions
- First fight: where is the first reachable monster (the white figure in the south-east of the graveyard,
  about x20 y19, did not move or attack)? Battle screen keys.
- Recruiting: who joins in Twinlake (tavern guests?), and how the "ask to join" dialogue works.
- Opening hours: the clock at the start and how to wait (camp is not allowed in towns; `kp5` waits 5 minutes).
- Gold, LP, map-number addresses; the map files (MAP_DATA.ALL) for a full town/world map.
- `kp2` (female) in MAKECHAR, and the second character page.
- The rest of Twinlake (the walker stopped after 133 squares: rerun from `@tavern`'s street or with more steps).
