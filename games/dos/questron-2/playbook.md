# Questron II (DOS) - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/questron-2.zip` (`vault.py pull questron-2`), model `ega`. Begin from `@start` (ryz on the
  overworld, first control), `@folman`, `@ontaga` (the shop town) or `@menu`.
- **The dump has no roster file.** `BOOT` runs `if not exist names copy nul names` at the DOS prompt before
  `start` (never `type nul > names`: it truncates the roster on every reload).
- **Macros:** `BOOT`, `TITLE`, `MENU`, `CONTINUE` (with `sav:NAME`), **`WARP:X:Y`** = poke x/y then open and
  close the inventory, which redraws the map (a poke alone leaves a stale picture; a step after a poke only
  scrolls the old one). Then step onto a place's symbol and `y,w200` to enter (works in towns too).
- **Maps are plain files:** `tN.map` = 12-byte header (byte 0 = width) + one byte per square. Landor `t0.map`
  90x90 (towns, cathedrals, castle: see Game structure), towns 30 or 40 wide, Redstone Castle 60x50. The
  current map sits at 15C9C in RAM; people at 20040 (10-byte records x, y, kind, 0, ground, picture).
  `games/dos/questron-2/tools/q2path.py MAP X0 Y0 X1 Y1 [--width 90]` prints a walk as route tokens
  (towns default, `--width 90` Landor, `--pass` adds tiles: castle floors
  `64,65,67,69,6a,6b,6e,70,72,73,74,76,8e,95,79,a0,a4,91,77,7a`). Extract the maps with
  `unzip rom/questron-2.zip 'questrn2/t*.map' -d DIR`.
- **Checkpoints:** `title`, `menu`, `create`, `start`, `folman`, `ontaga`, `fight_boar`, `fight_won`,
  `s_folman` (start set: back in Folman after the first fight).
- **Shops:** Speak from the square in front of the counter (routes in `shots.txt`). Folman: Country Grocer
  (26,7), Leather and More (26,12). Ontaga (entry 28,16): Ham Hall (4,3), Silver Spider (6,18), Friendly Card
  (26,8), Baying Wolf Inn (7,23), Might & Mace (27,26).
- **Redstone Castle:** `WARP:17:75,up,w60,y,w200`, then `WARP:40:33,s,w120` = Hall of Visions (Mesron, rank
  Adventurer, Strength/Agility +5); `WARP:7:20,s,w90` = Hall of Maps (1000 gold).
- **Fights:** which creature comes follows the step count, not the place or waits (Sovan Priest at step 37,
  Slasher Boar 44, Grub Snuffler 110 pacing right/left from `WARP:43:48`). Change the number of steps to
  meet another creature. Death: "Mesron resurrects you", hero by a lake with 200/200/200.
- **Traps:** an idle turn passes after ~480 frames; end in-play routes with fixed waits. Re-entering a town
  can ask a manual question (answer for "Who wrote the letter on the Evil Book of Magic?": `1`, Morle).
  After Exit the hero stands on the town symbol and the enter prompt shows: answer `n`.
- **Open:** the second continent (Realm of the Sorcerers; Bay View and Santor are marked as ports in the place
  table at 287C0), tombs, 3-D dungeons, transport, the Gold Key door, monster HP and the encounter table.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Questron II |
| Platform / model used | DOS (IBM PC), see `game.json` (`ega`, 256K EGA/VGA option at the START.EXE prompt) |
| Release (region, year) | US, January 1988 (Wikipedia); this dump: START.EXE "Questron II (C) 1988 S.S.I. Version 1.2" (verified, setup screen) |
| Developer / publisher | Quest Software (John and Charles Dougherty, design), Westwood Associates (programming, art) / Strategic Simulations, Inc. (source: Wikipedia) |
| Genre | single-character role-playing game: top-down overworld and towns, 3-D dungeons |
| Players / save system | 1 player; up to 8 characters in a roster (`NAMES`), each saved to a file `G<n>` by End Game (verified) |

The ZIP (dated 1996-12-24, `questrn2/`) holds both original disks in one folder plus `qt2.txt`, a typed-in
copy of the history booklet and the command card ("Typed in by THE SOUTHERN STAR"), read for this playbook.
`infomsgs.txt`, `newmsg.txt`, `winmsg.txt` and `c3`-`c5.txt` are game text; `infomsgs.txt` (rumours) and `c4.txt` (Hall of Visions, Hall of Maps) are mostly readable with `strings` (verified 2026-11-30).

## Boot sequence
- Intake probe: `work/intake/dos/questron-2/sheet.png` (DOSBox Pure start menu, no key pressed).
- Start menu: `QUESTRN2\COMMAND.COM`, `QUESTRN2\START.EXE`, "Go to Command Line". `BOOT` picks the
  command line (`w120,down,down,enter`), types `cd questrn2`, `if not exist names copy nul names`, `start`;
  START.EXE asks the graphics adapter (`3` = 256K EGA/VGA; 1 CGA/MCGA or 64K EGA, 2 Tandy 1000) and the
  disk drives (`3` = hard disk C:, "All files ... in the current directory"), then any key (verified, read as
  text with `preview.py --text`). Then the book title in 320x200 16 colours (verified).
- `TITLE` = `BOOT,w120`; title -> main menu: any key (`space,w60`) (verified).
- Main menu (letters): **D**emo, **I**nstructions, **R**estart a character, **C**reate a character,
  **P**urge a character, **V**iew a character (verified; Demo, Instructions, Purge, View not opened beyond
  the first screen). Idle on the title starts credits and an attract demo (dispatch; not checked).
- New game (`start` route): `c` -> "Do you want to make a new save game disk? >No Yes" -> `enter` (No; with
  a hard disk there is no disk to make, Yes goes the same way) -> "What will you name this character?"
  `type:ryz,w20,enter` -> "Is this OK? >No Yes" `right,enter` -> "Make sure your Questron II character disk is
  in the drive and press any key" `space` -> intro pages (Mesron's voice in the void; "You are traveling to
  the planet Landor ...") advanced with `space` -> overworld. No attributes are rolled: every new character
  starts with Charisma, Strength, Agility, Stamina and Intelligence 15, H.P./Food/Gold 200, Dagger (armed),
  Rawhide, Gold Key, Book of Magic, rank Plebe, Time 0 (verified, inventory pages).
- A page "ryz, in Questron I with the aid of the great and kind wizard Mesron ..." was seen once (scratch
  route of the old boot); the route that shows it in the current boot is not pinned (open).

## Controls
| Context | Key | Action | Status |
|---|---|---|---|
| Overworld / town | arrows | move one square (North/South/East/West in the log); the map scrolls, ryz stays centred | verified |
| | `a` Arm | menu "Arm with...": Nothing / weapons (armed one in red) | verified |
| | `b` Board | board transport (also by walking onto it); "Command: Board" with nothing near | verified (nothing to board) |
| | `c` Climb | dungeons only; outdoors "What?" | verified (outdoors) |
| | `d` Dismount | leave transport | source |
| | `e` End Game (outdoors) | "Are you sure? >No Yes"; Yes saves the character to disk, play goes on | verified |
| | `e` Exit (towns) | leave the town without walking out: "Are you sure?" | verified (prompt) |
| | `f` Fight | strike the adjacent creature with the armed weapon, one round per press; "Nothing to fight" | verified |
| | `g` Game Speed | menu Fastest / Faster / Normal / Slower / Slowest (how long messages stay) | verified (menu) |
| | `i` Inventory | three pages (Weapons, Armor, Items) with name, rank, time, attributes, magic; `space` pages, closes after the third | verified |
| | `l` Load Game (outdoors) | "Are you sure?" (reload the saved character) | verified (prompt) |
| | `l` Loot (towns) | "Stand near a person or counter" | verified (prompt) |
| | `m` Magic | "Cast...": the spells bought (Nothing at the start) | verified |
| | `o` On sound / Off sound | toggles sound; the entry's label changes | verified |
| | `s` Speak | talk to a person or counter next to ryz; "Stand near a person or counter" | verified (prompt) |
| | `u` Use Item | "Use...": Nothing / Gold Key / Book of Magic | verified (menu) |
| | `w` Wear | "Wear...": Nothing / Rawhide | verified (menu) |
| | `x` Xamine | name of the terrain under ryz ("Field"); in dungeons: search for traps | verified (outdoors) |
| Prompts | `y` / `n`, or arrows + `enter` | No/Yes (cursor starts on No) | verified |
| Menus | arrows + `enter`, `esc` back | | verified |
| Dungeon | up = forward, left/right = turn, down = turn around | 3-D view | source (command card) |

Input timing: the default press (hold 8, wait 40) works everywhere tried. After a key that opens a page,
`w60` is enough. No mouse ("Questron II does not support a mouse interface", START.EXE).

## Game structure
(source: command card and booklet in `qt2.txt`, unless marked)
- Story: after Questron, the wizard Mesron sends the hero back in time to Landor, where Mantor and six Mad
  Sorcerers are making the Evil Book of Magic. Early step: find the **Hall of Visions** to talk to Mesron.
- Two continents: **Landor** and **The Realm of the Sorcerers** (King Kelfar's realm, harder monsters).
- Places: **towns** (rest, gamble, buy goods, rob stores, rumours), **cathedrals** (traps and rewards,
  secrets needed), **castles** (government, important people and items), **tombs** (secret labyrinths),
  **dungeons** (3-D first-person; deeper = harder; a scroll maps them). Overworld symbols are entered by
  walking onto them: "Folman. Will you enter? >No Yes" (verified).
- Character: H.P., Food (days; bought in towns; starve at 0; drops about one per step outdoors, verified),
  Gold (plus a bank); rank (starts Plebe), Time (enemies grow stronger and politics change as it rises);
  Charisma (prices), Strength (damage), Agility (hit and dodge), Stamina, Intelligence (spell reliability).
  Advancement comes at plot points, not by experience (MobyGames user review, unverified).
- Magic: four bought spells, paid per cast: Magic Missile, Fireball, Sonic Whine (all adjacent), Time Sap.
- Combat: on the map, against creatures next to ryz; Fight per round: "Hit with Dagger for 7" / "Missed with
  Dagger", then the creature's "Hits: N Damage: N"; walking away is a flee roll ("You escaped!" / "You don't
  get away") (verified). Over 60 creature types; some should not be fought (Sovan Priest, Beggar, Gypsy Imp).
- Map files (ZIP): `t0.map`/`t1.map` 8192 bytes each (probably the two continents; `t0.map` is loaded raw
  at 15C90 on the overworld), `t2`-`t31.map` towns, castles and other places (Folman is `t4.map`, loaded at
  the same address when entered; not packed: 12-byte header, byte 0 = width (30), one byte per square; `t2`-`t31` follow START.EXE's place list: t2 Hidden Rock, t3 Bay View, t4 Folman, t5 Ontaga, t6 Crooked Pine, t7 Santor, t8 Long View, t9 Lyton, t10 Seacrest, t11 Octapoint, t12 Cramford, t13-t15 Sanctuary/Rivercrest/Great Plains Cathedral, t16 Redstone Castle, t17-t24 the second continent's towns, t25 Twilight Cathedral, t26-t27 dungeons, t28 fortress, t29-t30 tombs, t31 Conclave (verified for t4, t5, t16), `*.icn` tile sets (castle,
  church, conclave, fortress, isle, tomb), `cardgame.cmp` (the gambling game), `q2win.cmp` + `winmsg.txt`
  (the ending) (inferred from names and memory search).

## Shot plan
`shots.txt` holds the routes. Previewed 2026-11-30 (`work/preview/dos/questron-2/q2main.png`):
- [x] `title_book`, `menu_main`, `menu_new_disk`, `system_name`, `cutscene_intro_1`, `cutscene_intro_2`
- [x] `gameplay_start`, `hud_overworld`, `inventory_weapons`, `inventory_armor`, `inventory_items`
- [x] `menu_arm`, `menu_wear`, `menu_cast`, `menu_use`, `options_speed`, `system_examine`
- [x] `dialogue_enter_folman`, `env_folman_green`, `battle_boar`, `battle_hit`, `battle_won`, `save_end_game`, `menu_roster`
- [x] Folman and Ontaga shops, townsfolk, Loot, gambling, inn (captured 2026-11-30); [ ] a bank, a successful robbery and the guards
- [x] Hall of Visions, Hall of Maps, three cathedrals, Redstone Castle, terrains; [ ] a tomb, a 3-D dungeon, the second
      continent; a ship or other transport (Board/Dismount); `env_*` for each terrain (field, forest, swamp,
      mountains with rope and hooks, coast)
- [x] Sovan Priest, Grub Snuffler, Ramdart, death; [ ] more creatures: Vipod, Sovan Priest ("stands before you"), Mavin were met within 30 steps of the start
      (pace west/east from `fight_boar`'s route); spells cast in a fight; a rank-up; death (`gameover`)
- [x] Demo / Instructions / View, Load Game; [ ] Purge screens of the main menu; Load Game; the ending (`q2win.cmp`) only
      with a shortcut
Start set (outline as comments in `shots.txt`): book, menu, new disk, name, intro pages, first control,
inventory, Folman, a purchase, the first fight and its reward, back to town, End Game save.

## Strategy and walkthrough notes
- The first fight is slow with the Dagger: the Slasher Boar took 32 rounds (ryz 200 -> 173 H.P.) and paid
  11 gold. Buy a better weapon in Folman first, or poke H.P. (realistic values).
- Encounters on the grass south of Folman: pacing west/east from (72,49) met a Vipod, a Sovan Priest, a
  Slasher Boar and a Mavin within 45 steps (verified, `preview` runs). The exact creature depends on the
  route's timing: preview the line before shooting.
- Food falls about one per step outdoors (200 -> 185 in about 40 steps): set it with a poke for long walks.

## Naming
Main character: **ryz** (only one character per game). Name entry is free typing: `type:ryz,w20,enter`, then
`right,enter` for Yes (verified).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| H.P. / Food / Gold | `set:28270=N:2`, `set:28272=N:2`, `set:28274=N:2`; the panel redraws after the next step | find + poke | verified |
| Position | `WARP:X:Y` (poke `1FE0E`/`1FE16`, then inventory open/close redraws the map) | find | verified |
| Current map | `282BE` = map number (0 Landor, 4 Folman, 5 Ontaga ...); poking it and Exit still returns to Landor | dump compare | verified |
| Place table | `287C0`-`2888F`: records x, y, map, kind (2 place, 4 port?) of 16-bit words, Landor then the second continent | memory search | verified (read) |
| Character file | `G0` (255 bytes) starts with the same bytes as memory 28270 (H.P., Food, Gold, rank?, five attributes): a save editor is possible | disk compare | verified (first 12 bytes) |
| Cheats, codes, debug menu | none found | web search (Wikipedia, MobyGames); GameFAQs refused (403); no TCRF or Data Crystal page | - |

### Saves (rom/saves/questron-2/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| none | no downloadable saves found | - | - | - |
Own save, committed: `games/dos/questron-2/saves/01_start.sav` (see its README), loaded with
`sav:01_start,CONTINUE` (verified: roster shows "Load... / Nothing / ryz / empty x7", ryz back at the start).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 28270 | 2 | H.P. | food search neighbour, poke 187 shown (verified) |
| 28272 | 2 | Food | `find "new == old - 1"` after steps, poke 163 shown (verified) |
| 28274 | 2 | Gold | poke 241 shown (verified); +11 after the boar (verified) |
| 28276 | 1 | 3 at the start: rank (Plebe)? | inferred |
| 28277-2827B | 5 x 1 | 15 each: Charisma, Strength, Agility, Stamina, Intelligence (order assumed) | inferred |
| 1FE0E | 2 | x on the current map (start 72; Folman entry 2) | moves +-1 east/west (verified) |
| 1FE16 | 2 | y on the current map (start 43; Folman entry 19) | moves +-1 south/north (verified) |
| 15C90 | 8192 | current map grid (overworld `t0.map` raw; a town's map overwrites its start) | memory search for file bytes (inferred) |

## Emulation notes
- Model `ega` at 7800 cycles: the game is turn-based; messages and the idle "Pass" run on timers, which
  look normal at this speed. No reason found to change the cycles; Game Speed (in game) only sets how long
  messages stay (manual), left at Normal.
- EGA colours are kept after a state load (cachecheck sheet, `goto`, preview: verified).
- The first moves after closing the inventory once produced "You need rope and hooks" three times without
  moving (seen once in a `play.py` session, not reproduced): look at the frame after the first move.
- Text screens of START.EXE are 640x350 text mode (read with `preview.py --text`); the game itself is
  320x200 graphics.

## Checkpoints
| Name | What |
|---|---|
| `title`, `menu` | book title; main menu |
| `create` | name prompt of Create a character |
| `start` | first control: ryz south of Folman (72,43), 200/200/200 |
| `folman` | inside Folman at (2,19) |
| `fight_boar` | from `start`: 6 south to (72,49), 20 x west/east: a Slasher Boar attacks, drawn west of ryz |
| `fight_won` | 32 Fight rounds later: "Killed it! You find 11 gold pieces" |
| `ontaga` | inside Ontaga at (28,16), walked from `start` (16 steps) |
| `s_folman` | start set: from `fight_won` 7 steps north into Folman |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| History booklet and command card, typed in (`questrn2/qt2.txt` in the ZIP) | - | story, monsters, commands, attributes, magic, places | 2026-11-30 |
| Wikipedia: Questron II | https://en.wikipedia.org/wiki/Questron_II | release, developers, platforms | 2026-11-30 |
| MobyGames user review (search result only) | https://www.mobygames.com/game/11336/questron-ii/ | advancement at plot points (unverified) | 2026-11-30 |
| GameFAQs Questron II | https://gamefaqs.gamespot.com/pc/564589-questron-ii/faqs | refused (403): unavailable | 2026-11-30 |
| QuestBusters / hint books at mocagh.org (walkthrough by Randy Sluganski in a hint-book compilation) | https://mocagh.org/ | host not on the allowed list: for the owner | 2026-11-30 |
| START.EXE strings (ROM text) | - | `NAMES` roster file, disk prompts, file list | 2026-11-30 |

## Open questions
- ~~Folman's layout~~: solved, see Read first (2026-11-30).
- ~~Overworld map width~~: 90 wide after a 12-byte header (byte 0 of every map file is its width) (verified 2026-11-30).
- ~~The start pocket is closed~~: forest is walkable; Ontaga is 16 steps south-west (verified 2026-11-30).
- Monster H.P. and the encounter table in RAM (to shorten fights and choose creatures).
- ~~Where the Hall of Visions is~~: Redstone Castle (40,33); the player's way in (Gold Key door?) is still open.
- The intro page "ryz, in Questron I ..." route; Demo and credits screens.
