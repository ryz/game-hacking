# Master of Orion - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/master-of-orion.zip` (GOG v1.3 folder `mastori/`), model `svga-7800`, default sound (Sound
  Blaster config in the ZIP). `@start` = year 2300, turn 1 at Sol (Human, blue, emperor **ryz**, Medium galaxy,
  3 opponents: Alkari, Meklar, Klackon; Simple). `@turn130` = year 2415, contact with Alkari and Meklar.
  `@s_colony` = 2303, Rhilus colonised honestly (set `start`).
- **Captured 2026-11-30:** `main` 86 shots, `start` 31 shots, lenses written. What is still open: end of this block.
- **Macros:** `BOOT`, `MENU`, `NEWGAME` (then `SP*5`), `PT:X:Y` / `CLICK:X:Y` / `RCLICK:X:Y` (native pixels,
  2 counts per pixel), `T`/`T5` (turns), `CONT` (main menu -> `c` Continue Game: loads SAVE7.GAM),
  `N`/`N10`/`NT`/`SP`/`SETUP`.
- **Save editing is the shortcut to everything late** (live data is in EMS, no RAM pokes): `tools/moosave.py`
  knows the v1.3 layout (from 1oom `src/game/game_save_moo13.c`): `--owner P=PL --pop P=N --orbit PL:P:D=N
  --poke OFF:SIZE=VAL --reserve N --info`. `tools/mksaves.py` (recipe copied into "Edited saves" below)
  builds every `t130_*` save from the committed `saves/02_turn130.sav`; routes load them as
  `sav:t130_X,CONT`. They live in `rom/saves/master-of-orion/` (vault, not committed).
- **One turn after loading:** Guardian combat (`t130_guardian`), invasion (`t130_invasion`, `_invasion2` wins),
  council (`t130_council`; `_council_win3` elects ryz), defeat (`t130_defeat`), conquest victory
  (`t130_conquest2`), breakthrough (`t130_research2`); the ship quiz on `t130_spies2` after two turns.
- **Click map (native px):** bottom bar y=188: Game 19, Design 57, Fleet 93, Map 126, Races 159, Planets 206,
  Tech 238, Next Turn 290. Star panel: SHIPS (269,159), TRANS (269,182), planet picture (275,45) = close-up.
  Tech tabs: Computers (29,4) Construction (80,4) Force Fields (135,4), Planetology (29,20) Propulsion (80,20)
  Weapons (135,21). Races: STATUS (181,186) REPORT (222,186)+portrait (28,30) AUDIENCE (262,186)+portrait
  (28,30 Alkari, 28,94 Meklar). Audience: options (160,170), Propose Treaty (80,149), Trade (80,157).
  Combat bar y=196: AUTO 108, SCAN 148. Combat notice CONTINUE: (254,182) then (268,169). Council: click
  (160,100) to advance; choice lines y=171 / 181 / 191 (Yourself or Yes / rival or No / Abstain).
  Game menu: Save (148,64), Load (148,88); Save dialog slot 1 lamp (138,37), Ok (228,153).
- **Traps that cost calls:**
  - Clicking empty map space re-centres the galaxy map; take coordinates from a frame of the exact route.
  - The galaxy is generated from the timing of the whole route: everything hangs on the `start` checkpoint.
  - Editing the OWNER of an AI colony in a save freezes Next Turn (nothing happens); empty AI colonies
    (owner -1, pop 0) or lower their population instead.
  - A breakthrough needs investment well past the cost (cost-1 did nothing; 2x cost finished at once).
  - Save slot names: typing into a slot showed nothing; select the lamp and click Ok (saves unnamed).
  - Message boxes wait for Space/Esc or a click; the council and ground combat wait for clicks or time.
  - `play.py export` packs every per-turn SAVEnn.GAM: trim to SAVE7.GAM + CONFIG.MOO for long games.
- **Open:** spy reports (25 spies on espionage, 4 turns, nothing); Map ENVIRONMENTS/MINERALS views (clicks
  showed no change); what a wrong ship-quiz answer does later; slot names; Game > Quit screen; amoeba and
  crystal monsters and the other random events.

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
Done 2026-11-30: every target of the scout's plan is in `main` (86 shots; `shots/main/index.md`), plus
colonisation, ground invasion (lost and won), Guardian, High Council (all outcomes), victory, exile, final war,
defeat, random events (comet, donation), research breakthrough and choice, spies screen, copy-protection quiz.
Set `start` (31 shots): boot, intro, New Game set-up, help pages, first turn, colony ship to Rhilus, colonise,
name, Game > Save (slot 1), Load list. Not captured: see Read first, Open.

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
Layout from 1oom `src/game/game_save_moo13.c` (fetched 2026-11-30 from raw.githubusercontent.com; copy in
`work/1oom/`); offsets checked here where marked. All little-endian, no checksum (verified).
| Offset | Size | Meaning | How found |
|---|---|---|---|
| 0x0000 + p*0xB8 | 0xB8 | planet p: name +0 (12), x +0xC, y +0xE, star type +0x10, environment +0x20 (13 terran ... 1 radiated, 0 none), owner +0x36 (0xFFFF none), pop +0x3A, factories +0x3E, ratio sliders +0x50 (5 words), missile bases +0x5E | 1oom; names/owners/pops match the screens (verified) |
| 0x4DA0 + i*0x1C | | fleets en route (owner, x, y, dest, speed, ships[6]); count 0xE1B6 | 1oom |
| 0x6A10 + i*0x12 | | transports (owner +0, x +2, y +4, dest +6, pop +8, speed +0x10 byte); count 0xE1B8 | 1oom; a poked transport landed next turn (verified) |
| 0x7118 + e*0xDD4 | | empire e (0 = player): race +0, banner +2, contact +0xC, treaty +0xD8 (per empire, 0 none 1 pact 2 alliance 3 war), spying +0x2A4, spy funds +0x2B0, spy mode +0x2C8 (0 hide 1 espionage 2 sabotage), security +0x2D4, spies +0x2D6, reserve +0x2FC (32-bit), research +0x332 (percent, slider +0xC, investment +0x18 dwords, project +0x30, cost +0x3C dwords, completed +0x54), designs count +0x3A0, orbit fleets +0x3A2 + p*0x18 (ships per design at +0xC) | 1oom; reserve, spies, orbit, investment verified |
| 0xC410 + e*0x468 | | ship designs (0x44 each) and research lists | 1oom |
| 0xDE80 | | events: year, plague/nova/comet/pirates state, amoeba +0x7C, crystal +0x6E, Orion planet +0x9C, Guardian +0x9E, home planet per empire +0xA0 | 1oom |
| 0xE232 / 0xE2D2 / 0xE2D6 | 2 | year (2415 = 116 at turn130), players, stars | 1oom; verified |
| 0xE2E2 / 0xE3BA | 2 per planet | what the player has seen: owner, population (moosave writes both) | 1oom |
| 0xE686 / 0xE688 / 0xE68C | 2 | game end, winner, election held | 1oom |

### Edited saves (rom/saves/master-of-orion/, vault; built by `tools/mksaves.py` from `saves/02_turn130.sav`)
Recipe (moosave flags) per save; rebuild them in a fresh container before shooting the end-game shots.
| Save | Edit | What the next turn shows |
|---|---|---|
| t130_spies | 8 spies espionage on Alkari, 6 sabotage on Meklar | nothing in 3 turns |
| t130_spies2 | spies on Alkari (empire 0 +0x2D6+2) 25, mode +0x2C8+2 = 1, next mode +0xFC+2 = 1, spy funds +0x2B0+2 = 40, spying +0x2A4+2 = 40 | Races screen "25 SPIES"; ship quiz on the 2nd Next Turn |
| t130_council | stars 40,0,3,38,4,25,46,7,43,9,17,39,16,31 owner 0 with pops 43,27,61,35,52,19,38,47,24,56,31,44,29,50, factories 80,34,117,52,96,20,61,88,30,105,45,72,39,90, sliders copied from Sol (0,0,0,33,67); reserve 1873 | GNN "Human empire spans 15 systems", then the High Council (Alkari elected 16/19 if you vote for them) |
| t130_council_win3 | as council with pops 4x-9 and factories 2x; every AI colony's pop divided by 7 (min 2); reserve 2417 | council elects ryz 10/13 -> Yes -> victory |
| t130_conquest2 | every AI colony (6,10,11,12,15,18,19,21,22,23,26,28,32,33,34,36,37,44) owner -1, pop 0 | victory sequence at once (same as council victory) |
| t130_conquest, t130_council_win | AI colonies given to the Humans | Next Turn does nothing (freeze): do not use |
| t130_defeat | `--owner 14=1` (Sol to the Alkari) | GNN genocide, funeral |
| t130_guardian | `--orbit 0:29:2=14 --orbit 0:29:1=22` (destroyers, fighters at Orion) | "Guardian attacks Humans" |
| t130_invasion / _invasion2 | transport count 0xE1B8 = 2; record 1 at 0x6A22: owner 0, x 209, y 52, dest 6 (Rhilus), pop 60 / 190, speed 1 | ground combat, lost / won |
| t130_research2 | empire 0 investment (+0x332+0x18) of fields 0, 2, 5 = 2x cost + 37*field | Computer breakthrough, then the choice list |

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
| s_colony | `@start`, F6, Rhilus (160,104), ACCEPT, 3x `n`, YES (289,169), name kept: 2303, start set |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| README.TXT (v1.3) | in the dump | keys, cheats-by-design (ALT-EVENTS etc.), v1.3 changes, copy-protection note | 2026-11-30 |
| STARMAP.EXE / ORION.EXE strings | in the dump | MOOLA, GALAXY, EVENTS, YOMAMA, SAVE file names | 2026-11-30 |
| GamesRadar / Game Revolution cheat pages (via search) | https://www.gamesradar.com/master-of-orion/cheats , https://www.gamerevolution.com/?p=29650 | ALT-MOOLA on a planet screen, ALT-GALAXY | 2026-11-30 (search snippets) |
| Steam discussion (search snippet) | https://steamcommunity.com/app/410970/discussions/0/405692758714899692 | copy protection uses the reference card (ReferenceCard.pdf in GOG/Steam) | 2026-11-30 |
| TCRF | https://tcrf.net/Master_of_Orion_(DOS) | - | 403, unavailable |
| GameFAQs cheats | https://gamefaqs.gamespot.com/pc/564692-master-of-orion/cheats | - | 403, unavailable |
| 1oom (save format) | https://raw.githubusercontent.com/1oom-fork/1oom/master/src/game/game_save_moo13.c | full v1.3 save layout, end and election rules (game_turn.c) | 2026-11-30 (raw files reachable; the GitHub API is not) |

## Open questions
- **Copy protection:** seen 2026-11-30 ("Identify this class of ship", pages 59-64, eight names: Piranha,
  Black Widow, Manta, Corvette, Cheetah, Hydra, Sun Fire, Scorpian) on `sav:t130_spies2,CONT,n,w400,space,w200,
  n,w400`; not on the other edited saves within 2-4 turns, so it is probably random. Every answer was
  accepted and play went on for two more turns; whether a wrong one deletes the Continue file later (README)
  and which answer is right (reference card) are open. The scout's `T` macro clicks (230,64), near the
  Black Widow button (225,69): probably why 130 turns of `T` never showed it.
- Spy reports; Map ENVIRONMENTS / MINERALS; save-slot names; Game > Quit; other monsters and events.
- Why every turn writes a new `SAVE<n>.GAM` (n = 8, 9, ...).
