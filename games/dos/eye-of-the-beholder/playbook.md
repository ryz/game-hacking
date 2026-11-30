# Eye of the Beholder (DOS) - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/eye-of-the-beholder.zip` (`python3 tools/vault.py pull dos/eye-of-the-beholder`), model
  `svga-7800`, no sound device. `@title` = title menu, `@start` = new party in the sewers, `@saved` = after the
  first camp (spells memorized, rested, saved; = `saves/01_start.sav`). Pictures are 320x200 (no aspect issue).
- **Boot:** START.EXE (the launcher; EOB.EXE alone quits) asks graphics 4 (VGA), sound 4 (none), mouse y; the intro
  then plays; **Esc skips it** to the title menu (`TITLE`). Intro frames: `BOOT,w100,w240*N,!` (table in Boot).
- **Mouse = clicks at screen pixels:** `CLICK:X:Y` (left), `RCLICK:X:Y` (right), `PT:X:Y` (move only). They slam
  the pointer to (0,0) and move there: DOSBox Pure gives 2 mouse counts per 320x200 pixel, linear, no
  acceleration (verified), so `PT` moves X,Y twice. X,Y are frame pixels (careful: preview sheets add a 14-pixel
  label above each tile). Coordinates of every button: "Screen coordinates" below.
- **Keyboard (verified):** keypad 7/8/9 turn left / forward / turn right, 4/5/6 step left / back / right; cursor
  up = forward too. `c` camp, `i` inventory of the selected character, `p` inventory <-> character info, F1-F4
  select a character, `g` pick up from the floor, Enter/cursor keys in menus and character generation. Attacks,
  spells and wall switches need the mouse (right-click a hand; click the switch).
- **Real time:** monsters move and hit while you wait (the first kobold hits RYZ while the party walks east).
  End in-game shot lines with `!` or an exact wait; `do!` while exploring near monsters.
- **Checkpoints that matter:** `title`, `chargen`, `party`, `start`, `saved`, `door1` (first door opened),
  `kobold1` (first kobold, fighting), `kobold1_won`, `gameover`, `premade` (the game's own party), `l2`/`l3` (levels 2 and 3,
  needs a warp save made by `tools/mksave.py`, see Shortcuts). cachecheck: all reproduce, memory included.
- **Warps:** `WARP:PPPP:F` pokes the square (y*32+x as 4 hex digits, low byte first: (15,15) = 01EF -> `EF01`) and
  facing (00 N, 01 E, 02 S, 03 W) and turns left+right to redraw: same level only. Other levels: `mksave.py`
  writes a save with another level, then `sav:NAME,TITLE,enter,w400`. Maps: `tools/maze.py LEVEL`.
- **Traps:** a lever's click zone is its upper part (`CLICK:88:48` worked, 88:55 and 88:62 did not); the save
  has one slot (EOBDATA.SAV) and no "saved" message; poking HP to 0 does not kill (only damage does); the
  rear rank cannot be hit in melee while the front rank lives (game over took 12000 frames with HP poked to 1).
- **State / Captured:** 2026-11-29: `start` 41 shots and `main` 85 shots published, both verified cold
  (lenses clean). Monster spots (WARP from `@saved`/`@l2`/`@l3`, then `w600,!`): leech l1 (6,27)N `WARP:6603:00`
  (`w200,w400,!`), zombie l2 (28,13)S `WARP:BC01:02`, two zombies l2 (6,16)W `WARP:0602:03`, skeletons behind
  the button door l2 (4,20)E (`CLICK:135:37`), kuo-toa l3 (20,26)E `WARP:5403:01` and (11,22)E `WARP:CB02:01`.
  Open: the level-1 ladder ((1,5), seen from (1,4) S) does not take a warped party down; flinds, rations,
  scrolls, plates, NPCs not reached.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Eye of the Beholder ("Eye of the Beholder Version 1.7" on the launcher screen, verified; title screen "Eye of the Beholder - A Legend Series - Fantasy Role-Playing Saga, Vol. 1", verified) |
| Platform / model used | IBM PC (MS-DOS), VGA; `game.json` model `svga-7800`, no sound |
| Release (region, year) | 1991, MS-DOS and Amiga (Wikipedia); this dump: version 1.7, files dated 1996-12-24 (`eob1/`, 19 files) |
| Developer / publisher | Westwood Associates / Strategic Simulations, Inc. (SSI) (Wikipedia; intro logos "Westwood Associates" and "SSI ... present", verified) |
| Genre | First-person real-time dungeon crawler with a party of four (up to six with NPCs), AD&D 2nd edition rules, 12 levels below Waterdeep |
| Players / save system | 1 player; one save slot `EOB1/EOBDATA.SAV` written by Camp > Game Options > Save Game (verified); the ZIP ships it holding the game's pre-generated party (source: reference card; verified) |
| Dump | `rom/eye-of-the-beholder.zip`, SHA-1 in `game.json`; programs START.EXE (launcher), EOB.EXE (game, exits when run alone), INTRO.EXE |

## Boot sequence
- **verified** Power-on shows DOSBox Pure's start menu (EOB1\EOB.EXE, EOB1\INTRO.EXE, EOB1\START.EXE): `w120,down*2,enter`
  starts START.EXE, a text screen: "Eye of the Beholder Version 1.7 / Which graphics mode do you wish to use?
  *1. CGA 2. Tandy 16 color *3. EGA *4. VGA 5. Exit" -> `4`; "What type of sound ... 1. Adlib or Sound Blaster
  2. Built in speaker 3. Tandy speaker 4. No sound" -> `4`; "A mouse has been detected on your system. Do you
  wish to use your mouse?" -> `y` (`play.py text` reads these screens). `BOOT` = `w120,down*2,enter,w200,4,w100,4,w100,y`.
- **verified** The intro then plays (frames from `BOOT,w100`, every 240 frames, `preview.py --timeline 20:240`):
  +0 "Westwood Associates", +480 "and", +720 SSI logo, +1200 "present", +1440 "Advanced Dungeons & Dragons
  computer product", +1920 title "Eye of the Beholder / A Legend Series / Fantasy Role-Playing Saga, Vol. 1",
  +2640 "We, the Lords of Waterdeep, have gathered to purge our city of an ancient evil.", +2880 "Give call to the
  heroes of the land, and let us choose our champions.", +3120 crystal ball "Master....", +3600 the city in the
  ball "They think they have found a solution.", +3840 crowd in the square, +4560/+4800 the throne room; later
  (vault sheet) "We commission you to find the nature of this evil...", the hands and the ring "Prepare for the
  dangerous journey.", the city wall and sewer gate "Begin your search below the city.", the cave-in, "We have
  them." and the title menu (about frame 4500 after the mouse answer).
- **verified** `esc` during the intro skips to the title menu (space, enter and a click do not).
  `TITLE` = `BOOT,w400,esc,w300` (checkpoint `title`).
- **verified** Title menu "Load game in progress / Start a new party / Exit to DOS": `enter` = Load (the save
  in EOBDATA.SAV), `down,enter` = Character Generation (checkpoint `chargen`). Letter keys do nothing.
- **verified** `PARTY` (macro, from `@chargen`) creates the party (below); `p` = PLAY; `@start` is the first
  control, facing the cave-in rubble at level 1 (10,15).

## Controls
| Context | Key / mouse | Action | Status |
|---|---|---|---|
| Launcher (START.EXE) | digits, `y`/`n` | graphics, sound, mouse | verified |
| Intro | `esc` | skip to the title menu | verified (space/enter/click: no) |
| Title, lists | cursor keys + `enter`, or click | choose | verified |
| Character Generation | click a box; cursor + `enter` for race, class, alignment; click a face; click Reroll / Modify / Faces / Keep; type the name + `enter`; `p` or PLAY | create a character | verified (Modify not tried) |
| Adventure screen | keypad 8 / cursor up | forward | verified |
| | keypad 7 / 9 | turn left / right | verified |
| | keypad 4 / 6 / 5 | step left / right / back | 5 and 4 verified, 6 verified (`door1` route) |
| | keypad 2 | back | source |
| | click the arrow buttons (bottom left) | move/turn | source |
| | right-click a hand (weapon) | attack with it (front rank) | verified (RYZ hits the kobold for 3) |
| | right-click a spell book / holy symbol | spell menu (1ST-5TH tabs, the memorized spells, ABORT SPELL); click a spell | verified (Magic Missile, Cure Light Wounds then "Cast spell on which character?" click a portrait) |
| | click a portrait / `i` | inventory (equipment screen) of that / the selected character | verified |
| | `p` (in the inventory) or the blue arrows | character info page / next and previous character | `p` verified |
| | F1-F6 | select a character | verified (F4 then `i` = CUBI's inventory) |
| | shift+F1-F6 twice | swap two characters | source |
| | click a name bar, then another | swap two characters | source |
| | `g` / `d` / `t` | get from the floor / drop / throw the item on the pointer | `g` verified (the rock at the start) |
| | `m` | manipulate (button, lever) | did nothing at the first lever (clicking it worked) |
| | `u` | use the in-hand item | did nothing after F4 (not understood) |
| | click a lever / button in the view | use it | verified (lever at (13,13): `CLICK:88:48` from (13,14) facing N) |
| | `c` or click CAMP (305,188) | Camp menu | verified |
| Spell menu | 1-5, `<` `>`, space | level, cursor, cast | source |
| Camp | cursor keys + `enter`, or click | menus | verified |

Input timing: the default press (hold 8, wait 40) works everywhere tried; mouse buttons are pressed 8 frames.
Clicks right after a pointer move work (`PT` ends with `w4`).

## Screen coordinates (320x200 frame pixels, for `CLICK`/`RCLICK`; all verified)
- **Character Generation:** boxes (35,85) (95,85) (35,150) (95,150); faces (192,78) (224,78) (256,78) (288,78)
  (arrows at about 160 scroll more faces); Reroll (243,162), Modify (281,162), Faces (243,180), Keep (281,180).
- **Adventure screen:** portraits/hands: RYZ (slot 1) portrait (213,22), hand 1 (238,16), hand 2 (238,38);
  CONDI (slot 2) hand 1 (300,16); EBO (slot 3) hand 1 (238,70), hand 2 (238,85); CUBI (slot 4) hand 1 (300,62),
  hand 2 (300,85). Slot 1/2 = front rank, 3/4 rear. CAMP (305,188). Spell menu: tabs at y 125 (x about 80, 97,
  113, 130, 147), spells at (110,133), (110,140), ..., ABORT SPELL (110,183).
- **Camp menu:** Rest Party (60,24), Memorize Spells (60,41), Pray for Spells (60,58), Scribe Scrolls (60,76),
  Preferences (60,93), Game Options (60,110), Exit (150,127).
- **Memorize / Pray:** level buttons 1-5 at y 24 (x about 21 ...), spell lines (60,53), (60,61), (60,69), (60,77),
  (60,85); Clear (25,131), Exit (150,131). Pray asks "Select a character from your party who would like to pray
  for spells" first: click the portrait (EBO (200,75)).
- **Game Options:** Load Game (60,24), Save Game (60,41), Drop Character (60,58), Quit Game (60,76), Exit (150,127);
  "Are you sure you wish to SAVE the game?" Yes (30,63), No (about 145,63).

## Game structure
- Waterdeep's lords send the party into the sewers under the city to find the evil behind the troubles; a
  cave-in closes the way back (intro, verified). 12 levels (cluebook, source): 1 Upper Sewer Level, 2 Middle
  Sewer Level, 3 Lower Sewer Level, 4 Upper Level Dwarven Ruins, 5 Dwarven Ruins and Camp, 6 Bottom Level of
  Dwarven Ruins, 7 Upper Reaches of the Drow, 8 Drow Outcasts, 9 Lower Reaches of the Drow, 10 Xanathar's Outer
  Sanctum, Mantis Hive, 11 Xanathar's Outer Sanctum, Lower Reaches, 12 Xanathar's Inner Sanctum. Each level is
  32x32 squares (LEVELn.MAZ, verified with `tools/maze.py`).
- Screens: Adventure screen (3-D view top left, four portraits with two hands each and an HP bar, movement
  arrows and compass bottom left, message area, CAMP button); equipment screen (replaces the portraits:
  backpack, body slots, HP/food bars), character info page; Camp menu (Rest Party, Memorize Spells, Pray for
  Spells, Scribe Scrolls, Preferences (Tunes, Sounds, Bar Graphs, Mouse), Game Options (Load Game, Save Game,
  Drop Character, Quit Game), Exit); spell menu in the bottom left. All verified.
- **No automap** (rulebook: map with the compass; the box had a sewer map poster for levels 1-3; nothing in
  the game's menus, verified).
- New characters start at 5000 EXP (fighter level 3, mage level 3; multi-class split), verified on the
  character info page. Starting spells: mage book Detect Magic, Magic Missile, Shield, Shocking Grasp (2 slots);
  cleric Bless, Cure Light Wnds, Cause Light Wnds, Detect Magic, Protect-Evil (2 slots) (verified).
- Game over: "All of your party has been defeated. The minions of evil will be able to carry out their plans
  unhindered!" (verified, `gameover`).

## Shot plan
Two sets. Routes are written and were previewed where marked (p); the capture agent previews the rest first.

### Set `start` (play order, honest new party, ends with the first save; ids `NN_step`)
Copy into `work/shots/dos/eye-of-the-beholder/start/shots.txt`, preview, fix, shoot. Steps inside party creation:
`@chargen,` + the first N tokens of the `PARTY` macro text (game.json), cut after a `settle` or a wait; never
retype them differently (the rolls follow the frames). The main-set lines in `shots.txt` (all previewed) give
the routes for the shared screens.
```
01_launcher_graphics | boot | START.EXE: Eye of the Beholder Version 1.7, which graphics mode? | w120,down*2,enter,w200
02_launcher_mouse | boot | Graphics 4 (VGA), no sound; "A mouse has been detected... use your mouse?" | w120,down*2,enter,w200,4,w100,4,w100
03_intro_westwood | boot | Westwood Associates | BOOT,w100,!
04_intro_ssi | boot | SSI logo | BOOT,w100,w240*3,!
05_intro_add | boot | An Official Advanced Dungeons & Dragons computer product | BOOT,w100,w240*6,!
06_intro_title | title | Eye of the Beholder, A Legend Series, Fantasy Role-Playing Saga, Vol. 1 | BOOT,w100,w240*8,!
07_intro_lords | cutscene | "We, the Lords of Waterdeep, have gathered to purge our city of an ancient evil." | BOOT,w100,w240*11,!
08_intro_champions | cutscene | "Give call to the heroes of the land, and let us choose our champions." | BOOT,w100,w240*12,!
09_intro_master | cutscene | The crystal ball: "Master...." | BOOT,w100,w240*13,!
10_intro_solution | cutscene | The city in the ball: "They think they have found a solution." | BOOT,w100,w240*15,!
11_intro_throne | cutscene | The throne room of Waterdeep | BOOT,w100,w240*20,!
(12-15: later intro frames: the commission, the ring, "Begin your search below the city.", the cave-in, "We have them." -
 find them with preview.py -r "x | BOOT,w100,w240*20,!" --timeline 20:240)
16_title_menu | menu | Title menu: Load game in progress / Start a new party / Exit to DOS | @title
17_chargen | menu | Character Generation: four empty boxes | @chargen
18_race | system | Select race: human, elf, half-elf, dwarf, gnome, halfling, male and female | @chargen,CLICK:35:85,w60
19_class | system | Select class for a human male | @chargen,CLICK:35:85,w60,enter,w60
20_alignment | system | Select alignment | @chargen,CLICK:35:85,w60,enter,w60,enter,w60
21_faces | system | Faces and the rolled abilities | @chargen,CLICK:35:85,w60,enter,w60,enter,w60,enter,w60
22_reroll | system | Face chosen: Reroll / Modify / Faces / Keep | (route: the first part of PARTY up to the 4th Reroll)
23_name | system | Name: RYZ typed | (PARTY up to type:ryz)
24_ryz_done ... 27_party_done | system | each character added; "Your party is complete" + PLAY | @party
28_first_view | gameplay | First control: the cave-in behind the party | @start
29_camp | menu | Camp menu | @start,c,w60
30_memorize | system | Memorize Spells: CUBI chooses Magic Missile twice | (saved route up to the 2nd Magic Missile click)
31_pray | system | Pray for Spells: EBO, Bless and Cure Light Wounds | (saved route up to Exit)
32_rest | system | Resting party; messages "CUBI memorized Magic Missile ..." | (saved route up to Rest Party, w60)
33_save_prompt | save | "Are you sure you wish to SAVE the game?" | (saved route up to Save Game)
34_saved | gameplay | Back in the sewers after saving | @saved
```
If the set should go further than the first save (30-60 shots wanted), continue in play order: the rock picked
up (`g`), `door1` (lever), `kobold1` (the first kobold), the attack, Magic Missile, `kobold1_won`, then a second
save; then the `start` set ends there.

### Set `main` (written to `shots.txt` with routes; p = previewed)
- boot/title/cutscene: launcher (p), Westwood, SSI, AD&D, intro title (p), lords, crystal ball, throne, the
  commission, the ring, the sewer gate, "We have them." (later frames), title menu (p).
- menu: title menu, Character Generation (p), race/class/alignment lists (p), faces (p), stats with
  Reroll/Modify/Faces/Keep (p), Modify screen (not seen), name entry (p), party complete (p).
- gameplay/env: first view (p), start corridor east (p), the corridor west of the lever (p), the door with
  Tod Uphill's bones (p), the open door (p), a drain grate (p), level 2 corridor and door (p, `l2`), more env
  views on level 1 and 2 (walk with `WARP`, nothing in view).
- hud: the Adventure screen with all elements (`@saved`).
- inventory: equipment screen RYZ (p), CUBI (F4,i), character info page (p).
- system/camp: Camp menu (p), Memorize Spells (p), Pray for Spells (p), Scribe Scrolls "You don't have any
  scrolls to be scribed." (p), Preferences (p), Game Options (p), rest (p), save prompt (p), Drop Character
  prompt, Quit prompt.
- battle: kobold in view (p), RYZ's hit "3" on his hand (p), the kobold attacking (p), the spell menu (p),
  Magic Missile in flight (p), Cure Light Wounds "Cast spell on which character?" (p), the cleric spell menu (p),
  characters knocked out (grey portraits) and dead (skulls) (p).
- gameover: the defeat text (p, `gameover`).
- extra: the game's own pre-generated party (`premade`, p).
- Still to find (capture agent): leeches on level 1, skeletons and zombies on level 2 (use `l2` and walk, or
  more `mksave.py` squares), items on the floor and picked up (rations, darts, scrolls), throwing, a pressure
  plate, a button, the ladder down, food/hunger, level-up, an NPC (Tod Uphill's bones: Raise Dead later).

## Capture recipes (2026-11-29)
- Items: floor items are taken by clicking them in the view (`CLICK:45:114` takes the start rock after `kp9`;
  "Rock taken."); with an item on the pointer, a click into the upper view throws it (`CLICK:88:30`). `g` at the
  start square did not take the rock in a route. Drop: with an item on the pointer, click the floor at the
  bottom edge of the view, left or right half (`CLICK:45:114`, `CLICK:130:114`); a click higher (y 95-106) keeps
  it on the pointer. Click it there again to take it back. Backpack slot of RYZ's iron rations: `CLICK:205:44`
  on the equipment screen (`i`). Empty hallway for inventory shots: `@saved,WARP:A702:01` (2026-11-30).
- Buttons beside doors: click the button (`CLICK:135:37` at level 2 (4,20) facing E); the door rises in about
  30 frames (`preview.py --timeline 8:15`).
- Level-up: `@kobold1,set:32307=7998:4,RCLICK:300:85,w20,CLICK:110:133,w120` ("RYZ has gained a level").
- Preferences toggle by clicking a line (Tunes at (60,24)). Drop Character with four characters only refuses.
- Chargen Modify (281,162) shows + - OK; Faces (243,180) returns to the portrait row.
- Survey: `WARP` lines from a generator, `w600 ?,w600,!`, `--crop 0,0,176,120`, 16-20 per sheet found the monsters.

## Strategy and walkthrough notes
- First steps (verified): camp, memorize (CUBI: Magic Missile x2), pray (EBO), rest; then east along row 15,
  north at (14,14): the door with the bones; the lever is on the wall west of it ((13,14) facing N, click the
  top of the switch); through the door north to (14,12), east: a kobold comes down the corridor from the east
  and hits at once. One Magic Missile kills it (`kobold1_won`).
- Level 1 (cluebook, source): two rocks at the start; locs 4-9 kobold rooms with plates and buttons; rations at
  locs 5 and 7, a Detect Magic scroll at 7; plate at 12 holds the south door; a +2 dart at 14; secret bricks at
  16 and 18; at 19 put an item on the plate before the door and press the east button: the ladder to level 2;
  Armor and Bless scrolls at 21, a shield at 20. Monsters: kobolds and giant leeches.
- Level 2 (source): skeletons and zombies (turn them with the holy symbol; skeletons take half damage from
  piercing and slashing); silver keys, pit puzzle, illusory walls, teleporters, a stone dagger (portal key).
  Level 3: kuo-toa (lightning bolts) and flinds; Anya's bones (fighter).
- Fights are real time: right-click both front hands, then the mage's book; step back (kp5) between swings.

## Naming
Character names are typed after Keep (`type:ryz,w20,enter`; shown in capitals). Party: RYZ, CONDI, EBO, CUBI
(owner's standard names; verified).

## Party creation (macro `PARTY`, verified)
| Slot | Name | Race / class | Alignment | Abilities (STR INT WIS DEX CON CHA) | HP | Rolls |
|---|---|---|---|---|---|---|
| 1 | RYZ | Human male Fighter | Lawful Good | 15 9 12 11 9 9 | 21 | 5 |
| 2 | CONDI | Human female Paladin | Lawful Good (only choice) | 13 14 13 9 17 18 | 25 | 1 |
| 3 | EBO | Dwarf male Fighter/Cleric | Lawful Good | 13 12 11 12 15 15 | 9 | 2 |
| 4 | CUBI | Elf male Mage | Lawful Good | 16 18 5 12 13 15 | 7 | 8 |
Rerolls are honest: the abilities depend on the frame of each Reroll click, so the macro is fixed and must not
be edited (published routes would change). Class lists seen: human male Fighter, Ranger, Paladin, Mage, Cleric,
Thief; dwarf Fighter, Cleric, Thief, Fighter/Cleric, Fighter/Thief; elf Fighter, Ranger, Mage, Cleric, Thief,
Fighter/Thief, Fighter/Mage, Fighter/Mage/Thief, Thief/Mage. Paladins can only be Lawful Good.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Skip the intro | `esc` | tried | verified |
| Pre-generated party | title, `enter` (Load game in progress): ALLABAR (fighter), ARIEL, VALANAW (mage), TENMIYANA (cleric) at the level 1 start | reference card | verified (`premade`) |
| Warp on a level | `WARP:PPPP:F` | RAM | verified ((15,15) facing E) |
| Warp to another level | `python3 games/dos/eye-of-the-beholder/tools/mksave.py NAME LEVEL X,Y N|E|S|W` then route `sav:NAME,TITLE,enter,w400` | save file | verified (level 2 at (3,3)) |
| HP | `poke:322FB=NN` (RYZ), +0xF3 per character: 323EE, 324E1, 325D4 | RAM | verified (pokes to 1 led to knock-outs) |
| Debug menu, cheats | none found (TCRF and GameFAQs refused automated access) | - | - |

### Saves (rom/saves/eye-of-the-beholder/, never committed)
| Name | Contents | Made by | Status |
|---|---|---|---|
| l2_warp | 01_start party on level 2 at (3,3) facing E | `tools/mksave.py l2_warp 2 3,3 E` | verified |
| l3_warp | 01_start party on level 3 at (12,17) facing E | `tools/mksave.py l3_warp 3 12,17 E` | verified (kuo-toa shots) |
The ZIP's own EOBDATA.SAV is the game's pre-generated party (part of the release, not a downloaded save).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 32928 | 2 | current level (1-12) | next to the position; 2 after loading the level-2 warp save |
| 3292A | 2 | party square = y*32 + x (LE) | find while walking; poke verified |
| 3292C | 2 | facing 0 N, 1 E, 2 S, 3 W | find while turning (29FF6 also follows it) |
| 32307 | 4 | RYZ's experience (record +0x27; three longs +0x27/+0x2B/+0x2F, one per class); `set:32307=7998:4` then a kill = level up | save file compared, set verified (`system_levelup`) |
| 322E0 | 0xF3 x 6 | character records: +2 name (11 bytes), +13/+14 STR cur/max, +15/+16 STR %, +17/+18 INT, +19/+20 WIS, +21/+22 DEX, +23/+24 CON, +25/+26 CHA, +27 HP, +28 HP max | name search, values checked on all four records |
| save file 0x5B2 | 3 x 2 | level, square, facing in EOBDATA.SAV | compared with RAM |

## Emulation notes
- 320x200 VGA, square enough: no `aspect` needed (no 640x200 frame seen).
- Deterministic: `cachecheck` reproduces every checkpoint, memory included (2026-11-29), despite real time.
- The mouse pointer is part of the picture: park it where it hides nothing before a shot (`PT:316:196`
  is over the CAMP corner; or move it off the 3-D view).
- Text screens of START.EXE are text mode (`play.py text`); the game itself is graphics (no `text`).

## Checkpoints
| Name | What |
|---|---|
| title | title menu (intro skipped) |
| chargen | Character Generation, empty |
| party | four characters made, "Your party is complete" |
| start | first control on level 1 (10,15) facing N (cave-in) |
| saved | after camp: memorized, prayed, rested, saved (= `saves/01_start.sav`) |
| door1 | (14,14) facing N, the first door open (lever) |
| kobold1 | (15,12) facing E, the first kobold in view, fight on |
| kobold1_won | the same, the kobold killed by Magic Missile |
| gameover | the defeat text |
| premade | the pre-generated party loaded |
| l2 | level 2 (3,3) facing E (needs `l2_warp.sav`) |
| l3 | level 3 (12,17) facing E (needs `l3_warp.sav`: `tools/mksave.py l3_warp 3 12,17 E`) |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Rulebook (archive.org text) | https://archive.org/stream/Eye_of_the_Beholder_Rulebook/Eye_of_the_Beholder_Rulebook_djvu.txt | screens, camp menu, character generation, spells, no automap, pre-built party | 2026-11-29 |
| Reference card (archive.org text) | https://archive.org/stream/eyeofthebeholdercluebook/EyeOfTheBeholder-ReferenceCard_djvu.txt | IBM PC keys and mouse buttons, pre-generated party | 2026-11-29 |
| Clue book (archive.org text) | https://archive.org/stream/eyeofthebeholdercluebook/EyeOfTheBeholder-ClueBook_djvu.txt | level names, level 1-3 walkthrough, monsters | 2026-11-29 |
| Wikipedia | https://en.wikipedia.org/wiki/Eye_of_the_Beholder_(video_game) | release facts | 2026-11-29 |
| TCRF, GameFAQs, StrategyWiki | tcrf.net/Eye_of_the_Beholder, gamefaqs.gamespot.com, strategywiki.org | - | 403 (unavailable) |
| mocagh.org, gamebanshee.com | - | - | not reachable from the container |

## Open questions
- Where exactly the ladder to level 2 is (cluebook loc 19); which wall/face codes are ladders, plates, buttons
  (the map reader marks them `?`/`D` only; the wall mapping lives in LEVELn.INF, not decoded).
- Why the pointer at (88,55) did not pull the lever while (88,48) and a 20-frame hold at (90,54) did.
- `m` and `u` did nothing where tried.
- Whether the level-1 ladder ((1,5), all faces wall type 0x18) works only after the cluebook puzzle (item on
  a plate + button) or fails because of the position warp (2026-11-29: kp8 onto it and a click: still level 1).
- Modify (stats editing), Faces, Drop Character, Quit Game, Scribe Scrolls with a scroll: not tried.
- Whether resting is interrupted by wandering monsters (rulebook: yes).
