# Master of Orion - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/master-of-orion.zip` (GOG v1.3 folder `mastori/`), model `svga-7800`, default sound (Sound
  Blaster config in the ZIP). `@start` = year 2300, turn 1 at Sol (Human, blue, emperor **ryz**, Medium galaxy,
  3 opponents: Alkari, Meklar, Klackon; Simple). `@turn130` = year ~2415, contact with Alkari and Meklar.
- **Macros:** `BOOT` (start menu -> ORION.EXE), `MENU` (intro skipped with Esc -> main menu), `NEWGAME`
  (from the main menu to the galaxy; then `SP*5` closes the five first-turn help pages), `PT:X:Y` /
  `CLICK:X:Y` / `RCLICK:X:Y` (mouse at native pixel X,Y; 2 counts per pixel), `T` (one turn: `n` = Next Turn,
  then Space and a click/Enter that close messages and pick the highlighted research), `T5` = 5x `T`, `CONT`
  (main menu -> `c` Continue Game: loads SAVE7.GAM), `N`/`N10`/`NT`/`SP`/`SETUP` helpers.
- **Checkpoints:** `title` (logo), `menu`, `start`, `turn130`, `audience_alkari` (diplomacy greeting),
  `combat_alert` ("Humans attack Alkaris" notice), `space_combat` (tactical combat screen at Rhilus).
- **Fast mid-game:** `sav:02_turn130,CONT` (committed save, ~1.5 s) or `@turn130`. Money: `ALT-MOOLA` on the
  Planets screen (+100 BC per typing, `alt>m,alt>o,alt>o,alt>l,alt>a`), or `tools/moosave.py --reserve N`
  on a save (reserve offset 0x7414). Empire data is NOT in conventional memory: no RAM pokes (see RAM map).
- **Keys beat clicks:** `n` Next Turn, `c` Continue (menu), `n` New Game (menu), F6 Fleet Deployment, F10
  quick-save, F1 help, F2/F3 colonies. Space/Esc close message boxes; `n` does not.
- **Traps that cost calls:**
  - Clicking empty map space re-centres the galaxy map: every later map coordinate moves. Take star
    coordinates from a frame of the exact route (preview native frame), never from another run.
  - The galaxy is generated from the timing of the whole route: `@menu,NEWGAME` and `MENU,NEWGAME` from
    power-on give different galaxies (both reproducible). Everything here hangs on the `start` checkpoint.
  - Clicks on a research list while the highlighted item is under the pointer were sometimes ignored; `T`
    therefore also presses Enter (Enter picks the highlighted research). On the main screen Enter selects a
    star (harmless).
  - Message boxes ("industry maximum", "Master's Notes") wait for Space/Esc or a click on the box.
  - The game writes a numbered `SAVEnn.GAM` every turn (SAVE8..SAVE117 after 130 turns): `play.py export`
    then carries 6 MB; strip all but SAVE7.GAM/CONFIG.MOO from the ZIP (done for 02_turn130).
  - Sheet tiles have a 14-px label: take click coordinates from `work/preview/.../NAME/<label>.png`.
- **Open:** the ship-identification copy-protection quiz has not appeared in 130 turns (see Open questions);
  ground invasion, spies, High Council, events/monsters, victory/defeat not reached yet.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Master of Orion |
| Platform / model used | DOS, `svga-7800` (see `game.json`) |
| Release (region, year) | North America, 1993; this dump = v1.3 (main menu "PROGRAM VERSION 1.3 (c)1993 SIMTEX SOFTWARE", verified) in a GOG folder `mastori/` (ORION.EXE 2010-01-07, STARMAP.EXE 2010-09-29) |
| Developer / publisher | Simtex / MicroProse (intro logos, verified) |
| Genre | turn-based 4X space strategy |
| Players / save system | 1 player; 6 save slots (SAVE1-6.GAM, Game > Save/Load) + Continue file SAVE7.GAM (F10, and on quit) |

## Boot sequence
- Intake probe: `work/intake/dos/master-of-orion/sheet.png`; vault boot sheet `work/vault/smoke/dos/master-of-orion/sheet.png`.
- DOSBox Pure start menu: INSTALL.EXE, MPSCOPY.EXE, ORION.EXE, RUN.BAT, STARMAP.EXE, Go to Command Line.
  `BOOT` = `w120,down,down,enter` starts ORION.EXE directly (verified). `run.bat` is not needed: it only copies
  a sound config; the root `CONFIG.MOO` (Sound Blaster, same bytes as `SB16/CONFIG.MOO`) works.
- ORION.EXE = intro + main menu; it starts STARMAP.EXE (the game) with the argument `YOMAMA`
  (STARMAP.EXE text: "You must run ORION.EXE." / "ORION.EXE" / "YOMAMA"; not tried directly).
- Intro (frames after `BOOT`): "Loading Master of Orion..." 0-300, MicroProse presents ~560, Simtex ~920,
  **Master of Orion logo ~1220-1400** (`title` = `BOOT,w1280`), then a cutscene: ships attack a planet (~1580+).
  Esc skips to the main menu (verified; Esc at `BOOT,w100` is too early: black screen).
- Main menu: Continue Game / Load Game (grey without saves) / New Game / Quit To Dos; hotkeys `c`, `n`
  (verified), probably `l`, `q`. Enter, keypad Enter, Space and Up+Enter did nothing; one mouse click near
  New Game did nothing either (not surveyed further: use the hotkeys).
- `NEWGAME`: New Game dialog (Galaxy Size / Difficulty / Opponents, each a button that cycles: Huge->Small->
  Medium..., Simple->Easy..., Five->One->Two->Three) -> Ok -> Choose Race (list, Human first) -> Choose Banner
  (Blue first) -> Your Name (default random, e.g. "Alexander"; Backspace x10, `type:ryz`, Enter) -> Home World
  (default "Sol", Enter) -> galaxy generation (~900 frames) -> main screen with 5 help overlay pages (`SP*5`).

## Controls
| Context | Input | Action | Status |
|---|---|---|---|
| Intro | Esc | skip to main menu | verified |
| Main menu | `n` / `c` | New Game / Continue Game | verified |
| Dialogs, lists | mouse left click | buttons, list lines, cycling option buttons | verified |
| Name entry | type, Backspace, Enter | edit default name, confirm | verified |
| Main screen | `n` | Next Turn | verified |
| Main screen | F6 | Fleet Deployment of the next fleet (destination = click a star, ACCEPT) | verified |
| Main screen | F10 | instant save to the Continue file SAVE7.GAM | verified (file written) |
| Main screen | F1 help, F2/F3 next/prev colony, F4/F5 new fleets, F7 prev fleet, F8/F9 threatened colony (needs Advanced Scanner) | README.TXT | source |
| Main screen | Alt-M | 5x5 parsec grid on the map | verified |
| Main screen | Alt-P | change all emperor personalities at random | source |
| Main screen | Alt held + E,V,E,N,T,S | random events off/on ("No Events" message) | verified (off) |
| Main screen | Alt-C centre on planet, Alt-R all RELOC to selected planet, C spies caught, B scrap missile bases | README.TXT | source |
| Main screen | Enter | select a star under the cursor (panel shows it) | verified |
| Messages | Space / Esc / click on box | close | verified (`n` does not) |
| Research choice | Enter or click on a line | choose the next research project of that field | verified |
| Tech screen | `=` | equal research allocations | source |
| Main screen buttons (native px) | click y=188: Game x19, Design x57, Fleet x93, Map x126, Races x159, Planets x206, Tech x238, Next Turn x290 | open screens | verified (Tech, Map, Fleet, Design, Game, Races, Planets) |
| Races screen | AUDIENCE (262,186) then a race portrait (28,30 = first race) | diplomacy | verified |
| Races screen | STATUS (181,186) | Racial Stats graphs | verified |
| Planets screen | OK (270,188) | back | verified |

Input timing: default press (hold 8, wait 40) works everywhere tried. Mouse: `mouse:-2000:-2000` slams to (0,0),
2 mouse counts per pixel on both axes (measured on the New Game dialog: +100/+100 counts -> +50/+50 px).

## Game structure
New game -> main screen (galaxy map + colony panel). Each turn: set production sliders, order fleets/transports,
research, design ships, diplomacy (Races), then Next Turn; between turns: research choices, tech breakthroughs
(with "increase ratio?" prompts), GNN newscast (census rankings etc.), Master's Notes tips, combat notices,
diplomatic proposals. High Council once 2/3 of planets are colonised (v1.3). Win by council vote or conquest;
lose by elimination or exile.
Screens: Game (Save, Load, Quit; Sound: Silent / FX Only / Music), Design (ship designer), Fleet (fleet list),
Map (Galaxy Map: Colonies / Environments / Minerals views, year shown), Races (contacts, treaties, spies,
security, Status/Report/Audience), Planets (colony table, spending, reserve, Transfer), Tech (six fields,
allocation sliders).

## Shot plan
Main set (ids, category; how to reach):
- [ ] `boot_microprose`, `boot_simtex` - boot (`BOOT,w560`, `BOOT,w920`, end `!`)
- [ ] `title_logo` - title (`@title`)
- [ ] `intro_attack` - cutscene (`BOOT,w1700,!` or `--timeline` to pick)
- [ ] `menu_main` - menu (`@menu`)
- [ ] `menu_newgame` - menu (`@menu,SETUP`)
- [ ] `menu_race`, `menu_banner`, `menu_name` - menu (NEWGAME steps)
- [ ] `hud_main` - hud (`@start`)
- [ ] `env_galaxy_start`, `env_galaxy_midgame` - gameplay (`@start`, `@turn130`)
- [ ] `system_help_overlay` - system (`@menu,NEWGAME`)
- [ ] `map_galaxy` - map (`@turn130,CLICK:126:188,w60`)
- [ ] `system_tech`, `system_research_choice`, `system_breakthrough` - system (Tech button; T loop frames)
- [ ] `system_design` - system (`@start,CLICK:57:188,w60`)
- [ ] `inventory_fleet` - inventory (`@turn130,CLICK:93:188,w60`)
- [ ] `system_planets` - system (Planets button)
- [ ] `system_races`, `system_status` - system (Races, Status)
- [ ] `dialogue_audience`, `dialogue_diplomacy_menu` - dialogue (`@audience_alkari`, +click)
- [ ] `cutscene_gnn` - cutscene (GNN newscast during the T loop, ~turn 35)
- [ ] `system_fleet_deploy` - system (`@turn130,f6,w400,CLICK:162:108,w100`)
- [ ] `battle_alert`, `battle_tactical` - battle (`@combat_alert`, `@space_combat`)
- [ ] `options_game_menu` - options (`@start,CLICK:19:188,w60`)
- [ ] to reach by play: colonisation prompt, ground invasion, spy report, random event, monster, High
  Council vote, victory, defeat (see Strategy).
Set `start`: 01 boot, 02 title, 03 menu, 04 new game dialog, 05 race, 06 banner, 07 name ryz, 08 home world,
09 help overlay, 10 first turn, 11-14 first research choice/turns, 15 first save (Game > Save, or F10).

## Strategy and walkthrough notes
- `T5*26` from `start` (no orders) reaches ~2415 with contact to Alkari and Meklar; the AI does not attack in
  that time on Simple. The player stays on one planet: good for UI shots, not for empire shots.
- For an expanding empire: send the colony ship on turn 1 (F6, pick a near yellow/green star, ACCEPT), raise
  money with ALT-MOOLA / `moosave.py --reserve`, then build colony ships (Planets/colony panel SHIPS button).
- Combat: any fleet sent to an AI colony triggers "Space Combat" next to arrival; the tactical screen has
  buttons DONE/WAIT/RETREAT/SPECIAL/MISSILE/SCAN/PLANET/AUTO along the bottom.
- Orion (planet record 29 in the save) is guarded by the Guardian: a fleet sent there gives a monster fight.

## Naming
Emperor name **ryz** (Your Name field: Backspace x10, `type:ryz`, Enter). Home world keeps the default "Sol".

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| +100 BC reserve | Planets screen, `alt>m,alt>o,alt>o,alt>l,alt>a` (Alt held while typing MOOLA) | web cheat lists, STARMAP.EXE text | verified (Reserve 0 -> 100 BC) |
| Reveal galaxy | main screen, `alt>g,alt>a,alt>l,alt>a,alt>x,alt>y` | web cheat lists | verified: the Galaxy Map (Map button) then shows every empire's flags (2300: Alkari, Klackon, Meklar home worlds); main map unchanged |
| Random events off/on | main screen, `alt>e,alt>v,alt>e,alt>n,alt>t,alt>s` | README.TXT | verified ("No Events" top left; typing again presumably turns them back on) |
| Any reserve | `moosave.py SRC.sav OUT --reserve N` then `sav:OUT,CONT` | this scout | verified (4873 BC shown) |
| Mid-game | `sav:02_turn130,CONT` | this scout | verified (loads year 2415) |

### Saves (rom/saves/master-of-orion/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| start_rich | 01_start with reserve 4873 BC (`moosave.py games/dos/master-of-orion/saves/01_start.sav start_rich --reserve 4873`) | made here | rebuild with the tool | verified |
Committed game-made saves: `saves/01_start.sav`, `saves/02_turn130.sav` (`saves/README.md`).

## Save file (SAVE1-7.GAM, 59036 bytes, v1.3)
| Offset | Size | Meaning | How found |
|---|---|---|---|
| 0x0000 | 0xB8 x 108 | planet records; name (12 bytes, NUL-padded) at +0; Orion = record 29 (0x14D8), Sol 14 here | save read, names match the map |
| 0x0014 + n*0xB8 | 1 | per-planet byte that changes every turn/frame (animation?) | save diff |
| 0x7414 | 2 | player's planetary reserve, BC, little-endian | ALT-MOOLA diff (0 -> 100), edit loaded |
No checksum: an edited reserve loads (verified).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 0x645E0 | ~0x9000 | a copy of the first part of SAVE7.GAM (file offset 0 -> 0x645E0) after F10; not the live data: the reserve there did not change with MOOLA | dump vs save |
The live game data (empire records, reserve) are not in conventional memory (`find` range 00500-9FFFF): the
game keeps them in EMS. Use save editing (`moosave.py`) instead of pokes.

## Emulation notes
- Default Sound Blaster config. `cachecheck --flat leaves` (2026-11-30, all 7 checkpoints): frames and written
  files equal everywhere, cold == hit; memory differs from the flat replay only in one byte at 0x1A0D (DOS area,
  not game data), so shots on any checkpoint reproduce. The sheet shows every checkpoint on its intended screen. The game's own Sound
  setting (Game > Silent) was not needed.
- Main menu and map never settle (animated); `do` reports "still changing": normal.
- Galaxy depends on route timing (see Read first).

## Checkpoints
| Name | Route idea |
|---|---|
| title | `BOOT,w1280` logo |
| menu | `@title,w300,esc,w200` |
| start | `@menu,NEWGAME,SP*5` |
| turn130 | `@start,T5*26` (~115 game years; no orders) |
| audience_alkari | Races > Audience > Alkari |
| combat_alert | `@turn130`, F6, fleet to Rhilus (162,108), ACCEPT, 3 turns |
| space_combat | Continue (268,169) on the notice |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| README.TXT (v1.3) | in the dump | keys, cheats-by-design (ALT-EVENTS etc.), v1.3 changes, copy-protection note | 2026-11-30 |
| STARMAP.EXE / ORION.EXE strings | in the dump | MOOLA, GALAXY, EVENTS, YOMAMA, SAVE file names | 2026-11-30 |
| GamesRadar / Game Revolution cheat pages (via search) | https://www.gamesradar.com/master-of-orion/cheats , https://www.gamerevolution.com/?p=29650 | ALT-MOOLA on a planet screen, ALT-GALAXY | 2026-11-30 (search snippets) |
| Steam discussion (search snippet) | https://steamcommunity.com/app/410970/discussions/0/405692758714899692 | copy protection uses the reference card (ReferenceCard.pdf in GOG/Steam) | 2026-11-30 |
| TCRF | https://tcrf.net/Master_of_Orion_(DOS) | - | 403, unavailable |
| GameFAQs cheats | https://gamefaqs.gamespot.com/pc/564692-master-of-orion/cheats | - | 403, unavailable |
| 1oom (save format) | github.com/1oom-fork/1oom, sources.debian.org | - | not reachable from this session |

## Open questions
- **Copy protection:** README.TXT says failing the "ship identification security check" deletes the Continue
  file. Not seen in 130 turns of `T` (every 5th turn looked at; a screen in between could have been answered by
  `T`'s Enter/click). Where it lives (no text in the EXEs/LBX found by grep) and when it fires are open; the
  GOG/Steam reference card (ReferenceCard.pdf) is not in this ZIP.
- Why every turn writes a new `SAVE<n>.GAM` (n = 8, 9, ...): game behaviour or a key in `T`?
- More of the save layout (tech levels, ships, contacts, council) for later shortcuts; 1oom documents it.
- Hotkeys `l`/`q` in the main menu; Next-turn screens that `T` might answer wrongly (diplomatic proposals).
