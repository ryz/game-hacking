# The Legend of Zelda: A Link to the Past - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki/decompilation,
not yet checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/link-to-the-past.sfc` (USA rev 0, SHA-1 6d4f10a8...). `python3 tools/play.py start link-to-the-past
  --route @mid_out` for a Light World Link with a mid-game kit; `@dw` for the Dark World; `@s_sword` for the honest
  opening (sword just received). Model ntsc. Default press timing (hold 8, wait 40) works everywhere tested.
- **Macros:** `TITLE` (w1100: the title never settles, sparkle), `NAME_RYZ` (types ryz on the Register Your Name
  keyboard and ends with Start), `NEWFILE`, `NEWGAME` (power-on to first control in Link's house), `SAVEQUIT`
  (Select menu -> Save and Quit, ends in the Triforce intro), `CONTINUE` (title -> Player Select -> file 1; with
  progress >= 2 it stops on the start-location menu: `a` = ryz's House, `down,a` = Sanctuary, `down,down,a` = The
  Mountain Cave if the mirror is owned), `KIT_EARLY`, `KIT_MID` (item pokes), `DW` (Dark World flag),
  **`WARP:NN`** (enter dungeon/house entrance NN exactly as through its door; table under "Shortcuts").
- **Checkpoints that matter:** `title`, `filesel`, `s_name`, `start` (first control), `s_rain`, `s_castle_south`,
  `s_sword` (the opening, honest except one warp), `castle_hall`, `sanctuary_priest`, `sanctuary_done`;
  poked states `lw_out` (early kit), `mid_out` (mid kit, a blue soldier walks on the same screen), `dw` (Pyramid);
  every dungeon entrance: `eastern desert hera ag_tower pod swamp skull thieves ice mire turtle gt`.
- **How later states are made:** poke the save-file mirror (`7EF340-7EF3CF`) while playing, Save and Quit, Continue:
  the game rebuilds HUD, menu and graphics from it. Then `WARP:NN` for any interior. Never poke the position on
  the overworld (no redraw): warp instead.
- **Traps that cost calls:** Start/X do nothing during the door-exit walk (wait for Link to stand below the door:
  `lw_out`/`mid_out` already do). Presses during the Triforce intro after Save and Quit are ignored: `CONTINUE`
  starts with w1000. Select (save menu) does nothing while progress (`7EF3C5`) is 0, i.e. before the uncle's sword.
  The game saves only through Save and Quit (and on death): `export` right after `SAVEQUIT`. A bare `poke:7E0010=06`
  dungeon load draws garbage tiles: `WARP` goes through module 0F (the door spotlight) as the game does.
  Entrance 73 (room 80) gives a red screen: not usable. A rupee poke must set both goal (`7EF360`) and shown
  (`7EF362`) or the counter rolls up for seconds.
- **State (2026-12-02, capture):** sets `main` (82) and `start` (28) published and verified; lenses written.
  Open: the honest castle/sewer escape after the garden (start set ends at `27_select_menu`/`28_saved`), bosses
  other than Ganon, Fire/Ice Rod frames, swimming.
- **Capture helpers:** `tools/bot.py ROUTE "go X Y; goc X Y; fight N; until KEY F; t TOKS" [--map]` prints
  honest tokens (closed-loop walking on 7E0022/7E0020, `goc` slashes bushes in the way, `--map` the dungeon
  collision grid 7F2000). `tools/entrances.py` lists all 129 overworld doors and 19 holes with names and positions.
  Y item: poke `7E0202` = menu slot (1 bow ... 20 mirror, same order as 7EF340+), then `start,w60,start,w60`.
  Ganon: `@dw,WARP:7B` (drop into his chamber; he talks, then fights). Game over: `@dw,WARP:2B,up...` (fire bars).

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | The Legend of Zelda: A Link to the Past / ゼルダの伝説 神々のトライフォース (Zelda no Densetsu: Kamigami no Triforce) |
| Platform / model used | SNES, ntsc (see `game.json`) |
| Dump | header "THE LEGEND OF ZELDA", USA version 1.0 (header version 0), LoROM 1 MiB, battery SRAM 8 KiB, CRC32 777aac2f |
| Release (region, year) | Japan 1991-11-21, North America 1992-04-13 (this dump), Europe 1992-09-24 (Wikipedia) |
| Developer / publisher | Nintendo EAD / Nintendo (director Takashi Tezuka, producer Shigeru Miyamoto) |
| Genre | top-down action-adventure |
| Players / save system | 1 player; battery save, 3 files; saved by Select -> Save and Quit (any time once the sword is owned) and on death (verified, decompilation `SaveGameFile`) |

## Boot sequence
- Intake probe: `work/intake/snes/link-to-the-past/sheet.png`: "Nintendo Presents" (f120), copyright, the
  Triforce pieces fly together (f420-720), the logo fades in (f780-900), title with the lake and castle from f960,
  then the attract story (scroll, "Long ago, in the beautiful kingdom of Hyrule...") from f1500. **verified**
- Start is ignored before the title is up (pressed at f900 it did nothing). `TITLE` = `w1100`. **verified**
- Title: Start -> Player Select (files 1-3, Copy Player, Erase Player). A on an empty file -> Register Your Name.
  **verified**
- Name keyboard: a crosshair in the middle, the keyboard scrolls under it. Start position on G. Columns: A-J
  uppercase at 0-9, two blank columns, a-j lowercase at 12-21 (rows k-t and u-z, `-`, `.`, `,` below; further right
  digits and punctuation). B, A and Y all type the letter under the cursor; Start finishes the name. `NAME_RYZ` =
  `down,right*13,b,down,left*3,b,right,b,start,w60`. **verified** (default press timing keeps up with the scroll)
- Player Select -> A on file 1: Zelda's telepathic message at night in Link's house, the uncle wakes and leaves;
  `mash:a:1800,w60` reaches first control (Link beside his bed, room 104). `NEWGAME` does it all. **verified**

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Title | Start | Player Select | verified |
| Player Select | Up/Down, A | pick a file / Copy / Erase | verified (A) |
| Name keyboard | D-pad, B/A/Y, Start | move, type, finish | verified |
| Field | D-pad | walk 8 ways (1.5 px per frame) | verified |
| | B | sword slash; hold B: charge, release: spin attack | verified (`gameplay_sword_slash`, `gameplay_spin_charge`) |
| | Y | use the selected item (bow shot shown) | verified |
| | A | action: open a chest (only from below, facing up), talk, lift, read, pull; hold A with the Pegasus Boots: dash | verified (chest, dash); lift/read/pull source |
| | X | map: Light/Dark World map (mode 7) outdoors, floor map in a dungeon (needs the dungeon map for detail) | verified |
| | Start | item menu (ITEM grid, pendants/crystals, DO abilities, EQUIPMENT); D-pad moves the selection | verified |
| | Select | Continue Game / Save and Quit (only from progress 1 on) | verified |
| | L, R | nothing | verified |
| Text | A (or B) | next page; a press while a page types skips ahead | verified (A) |

Input timing: the defaults (hold 8, wait 40) work in menus, keyboard and play. Text pages: one `a,w150` each, or
`mash:a:N` where nothing can be chosen. Chests open only when Link faces up at their lower edge (a press from
the side does nothing).

## Game structure
- Prologue (rain, night): Link's house -> secret passage under Hyrule Castle (uncle gives sword and shield,
  progress 1) -> castle (soldiers, Ball and Chain trooper with the big key) -> Zelda's cell in the dungeon ->
  sewers back to the Sanctuary (priest; progress 2). Then day and the normal overworld. (source + verified at
  the ends)
- Light World: Eastern Palace, Desert Palace, Tower of Hera (three pendants) -> Master Sword in the Lost Woods ->
  Hyrule Castle tower, Agahnim (progress 3) -> Dark World. (source)
- Dark World: Palace of Darkness, Swamp Palace, Skull Woods, Thieves' Town, Ice Palace, Misery Mire, Turtle Rock
  (seven crystals) -> Ganon's Tower -> Ganon in the Pyramid. (source; every entrance verified by `WARP`)
- Continue offers start points: before progress 2 Link resumes where the game decides (house or passage); with
  progress 2 ryz's House or the Sanctuary; with the mirror also The Mountain Cave; in the Dark World after
  Agahnim always the top of the Pyramid. (verified)

## Shot plan
Captured 2026-12-02: `shots/main/` (82) and `shots/start/` (28); not yet: Armos Knights, Agahnim, Fire/Ice Rod, swimming, lift, fairy fountain, digging game.
- Boot/title/menus: `boot_nintendo`, `cutscene_triforce`, `title_screen`, `cutscene_legend`, `menu_player_select`,
  `menu_register_name`, `menu_start_location`, `menu_save` (save), `menu_items`, `menu_item_select` (inventory).
- Prologue: `cutscene_zelda_telepathy`, `env_rain_house`, `env_rain_castle_moat`, `dialogue_uncle`,
  `gameplay_castle_soldier`, `dialogue_priest`.
- Field: `env_lw_house_day`, `gameplay_sword_slash`, `gameplay_spin_charge`, `gameplay_pegasus_dash`, maps
  `map_lw`, `map_dw`, `map_dungeon_eastern`, `env_dw_pyramid`.
- Dungeons: `env_eastern_entrance`, `env_desert_entrance`, `env_hera_entrance`, `env_pod_entrance`,
  `env_ice_entrance`, `env_turtle_entrance`, `env_gt_entrance` (more in checkpoints: `ag_tower swamp skull
  thieves mire`).
- Targets (how): HUD clean frame (`@mid_out`, walk to grass); a battle with the blue soldier on the `mid_out`
  screen (walk down); items at work (poke the item id into its slot `7EF340+`, Save and Quit + Continue to rebuild
  the menu, or poke and open/close the menu; select it, Y): hookshot, fire rod, ice rod, medallions (Bombos/Ether/
  Quake need a sword), Cane of Somaria, cape; Magic Mirror warp DW -> LW (from `@dw` walk off the pyramid, Y);
  bunny Link (`@dw` variant with `poke:7EF357=00` before `SAVEQUIT`); swimming (flippers in the kit); Lamp in a
  dark room (sewers, `castle_hall` onwards, or a dark cave); Kakariko village, Lost Woods, Death Mountain, Dark
  World village (warp into a house/cave there, walk out: find ids in the entrance table); shop and an NPC talk
  (Kakariko); a boss (Armos Knights: room C8 in Eastern Palace, play from `@eastern`; big key needed); a pendant
  or heart container; minigames (treasure-chest game, digging game: Dark World); game over (poke hp `7EF36D=02`
  and walk into an enemy: the soldier on `mid_out`); fairy fountain.
- Set `start` (honest, ids `NN_...`, checkpoints `s_...`): 01 Nintendo, 02 Triforce, 03 title, 04 Player Select,
  05 empty keyboard, 06 ryz typed, 07 file 1 named, 08 Zelda's message, 09 uncle leaves, 10 first control, 11 the
  Lamp chest ("You got the Lamp!"), 12 rain outside, 13 the walk north, 14 castle moat, 15 the bush hole / passage
  arrival, 16-18 the uncle's lines and the sword, 19 Select menu, then the castle (soldiers, first fight, keys,
  dungeon, Ball and Chain trooper, Zelda's cell and her lines), sewers with the Lamp, the Sanctuary and the
  priest, Save and Quit (first save, progress 2). 01-19 have routes in checkpoints/`shots.txt` lines or the
  `01_sword` save route; from 20 on the castle must be played from `s_sword`.

## Strategy and walkthrough notes
- Link's house to the castle in the rain: out of the door, the yard is closed to the east by bushes; go down and
  west below the bush rows, south, then east along the lower path and north (the exact steps are in
  `s_castle_south`: `tools/walk.py` survey, grid of 16 px). The secret way in is a bush hole by the castle's east
  wall (source); the scout entered with `WARP:7D` (the drop into the passage, room 55) instead, from
  `s_castle_south`.
- In the passage walk up and left: the uncle speaks by himself when Link comes near (6 pages, then progress 1 and
  sword+shield). Castle: from the passage go up the stairs into the castle (source), green and blue soldiers;
  the Ball and Chain trooper in the dungeon holds the big key for Zelda's cell; Zelda leads to the sewers
  (secret wall behind the throne); the sewers need the Lamp (rats, keys). (source)
- Safe pokes: everything in `7EF340-7EF37B` and `7EF3C5/C6/CA/CC`, then Save and Quit + Continue. Values that show
  stay realistic (rupees 287, 7 hearts with 6 full, 22 arrows, 11 bombs in `KIT_MID`). Progress 3 with items from
  later dungeons is not checked by the game.
- Death (source, decompilation): with progress >= 1 the game saves and shows the continue screen; hp after death
  depends on max hearts.

## Naming
Main character **ryz**: `NAME_RYZ` on the Register Your Name keyboard (lowercase is reached by scrolling right
past two blank columns; no shift key). The name shows in dialogue ("Unnh... ryz, I didn't want you involved")
and in the Continue menu ("Start From ryz's House"). **verified**

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Any interior by entrance id | `WARP:NN` = `poke:7E010E=NN00,poke:7E010C=06,poke:7E00B0=00,poke:7E0011=00,poke:7E0010=0F,w240` (what the overworld door check does: entrance id, then module 0F with module 06 queued). Works from the overworld and from inside a dungeon | decompilation `overworld.c` | verified (all dungeons, castle, sanctuary, passage) |
| Items, hearts, progress | poke `7EF3xx` (RAM map) while playing, `SAVEQUIT`, `CONTINUE`: the game reloads the file with the new values | decompilation `variables.h` | verified (`KIT_EARLY`, `KIT_MID`) |
| Dark World | `DW` (`poke:7EF3CA=40`) with progress 3 and the Moon Pearl, Save and Quit, Continue -> top of the Pyramid | decompilation `misc.c` | verified (`dw`) |
| Later starting points | start-location menu after Continue (progress >= 2) | game | verified |
| TCRF debug features | tcrf.net refused automated access (403) | - | not checked |

Entrance ids -> room (ROM table at PC 0x14813, `kEntranceData_rooms` in the decompilation); names where seen:
`00`/`01` 104 Link's house, `02` 12 Sanctuary, `03` 60 castle west door, `04` 61 castle main hall, `05` 62 castle
east door, `06`/`07` F0/F1 Death Mountain caves (old man), `08` C9 Eastern Palace, `09` 84 Desert Palace (main;
`0A` 85, `0B` 83 other doors), `12` E2, `24` E0 Hyrule Castle tower, `25` 28 Swamp Palace, `26` 4A Palace of
Darkness, `27` 98 Misery Mire, `28`-`2B` 56-59 Skull Woods doors, `2C` E1, `2D` 0E Ice Palace, `32` 55 secret
passage (stairs from the castle side), `33` 77 Tower of Hera, `34` DB Thieves' Town, `35` D6 Turtle Rock, `37` 0C
Ganon's Tower, `7D` 55 secret passage (drop through the bush hole), `73` 80 (red screen: do not use). Rooms
100-127 (`3C`-`72`, `83`-`84`) are houses, caves and shops: try them in one `preview.py` batch to name them.

### Saves (rom/saves/link-to-the-past/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| none downloaded | GameFAQs saves page and StrategyWiki refused automated access (403) | https://gamefaqs.gamespot.com/snes/588436-the-legend-of-zelda-a-link-to-the-past/saves | - | not fetched |
Made here: `games/snes/link-to-the-past/saves/01_sword.sav` (sword just received; loads with `sav:01_sword,TITLE,start,w120,a,w180`
back into the passage, verified).

## RAM map (for `game.json` "ram" watches and pokes)
Names from the zelda3 decompilation `src/variables.h` (US ROM); "verified" = seen or poked here.
| Address | Size | Meaning | How found |
|---|---|---|---|
| 7E0010 | 1 | main module: 00 intro, 01 file select, 04 name entry, 05 loading file, 06 dungeon load, 07 dungeon play, 09 overworld play, 0E menus/text (sub 01 item menu, 02 text, 03 dungeon map, 07 world map, 0B save menu), 0F door spotlight, 1B start-location menu | decompilation; verified |
| 7E0011 | 1 | submodule | decompilation; verified |
| 7E00B0 | 1 | sub-submodule | decompilation (used by WARP) |
| 7E001B | 1 | 1 = indoors | verified |
| 7E0020 / 7E0022 | 2 / 2 | Link Y / X (absolute) | verified (walking) |
| 7E002F | 1 | facing | decompilation |
| 7E008A | 2 | overworld area (2C Link's house, 1B castle, +40 Dark World) | verified |
| 7E00A0 | 2 | dungeon room | verified |
| 7E010C | 1 | module to run after the spotlight (06 = dungeon load) | decompilation; verified via WARP |
| 7E010E | 2 | entrance id | decompilation; verified via WARP |
| 7EF340-7EF357 | 1 each | items: 340 bow (1 bow, 2 bow+arrows, 3 silver, 4 silver+arrows), 341 boomerang (1 blue, 2 red), 342 hookshot, 343 bomb count, 344 mushroom (1)/powder (2), 345 fire rod, 346 ice rod, 347 Bombos, 348 Ether, 349 Quake, 34A lamp, 34B hammer, 34C flute/shovel, 34D net, 34E book, 34F selected bottle, 350 Cane of Somaria, 351 Cane of Byrna, 352 cape, 353 mirror (2), 354 gloves (1 power, 2 titan), 355 boots, 356 flippers, 357 Moon Pearl | decompilation; KIT_MID verified in the item menu |
| 7EF359 / 35A / 35B | 1 | sword (1 Fighter's, 2 Master, 3 Tempered, 4 Golden), shield (1-3), armor (0 green, 1 blue, 2 red) | verified (4/3/2 shown in EQUIPMENT) |
| 7EF35C-7EF35F | 4 | bottle contents (2 empty, 3 red potion...) | decompilation; 3 shows a red potion (verified) |
| 7EF360 / 7EF362 | 2 / 2 | rupees goal / shown (the shown value counts towards the goal) | verified |
| 7EF36B | 1 | heart pieces (0-3) | decompilation |
| 7EF36C / 7EF36D | 1 / 1 | max health / health, 8 per heart | verified (0x38 = 7 hearts, 0x1C = 3.5) |
| 7EF36E | 1 | magic (0x80 full) | verified (meter) |
| 7EF36F | 1 | keys in the current dungeon (FF outside) | verified (FF at start) |
| 7EF374 / 7EF37A | 1 / 1 | pendants / crystals (bits) | decompilation |
| 7EF377 | 1 | arrows | verified (22) |
| 7EF354 (menu) | - | DO panel shows LIFT.2 with the Power Glove (`7EF354=01`): lift level = glove + 1 | verified (2x crop) |
| 7EF379 | 1 | DO abilities (F8 at start; +04 dash with boots, +02 swim) | verified (F8), decompilation |
| 7EF3C5 | 1 | progress: 0 start, 1 sword from uncle, 2 Zelda rescued, 3 Agahnim beaten | verified (0 -> 1 at the uncle, -> 2 at the priest) |
| 7EF3C6 | 1 | progress flags: 01 uncle gave sword, 02 priest, 04 Zelda at sanctuary, 10 uncle left the house, 20 Aginah | decompilation; 10 at start verified |
| 7EF3C8 | 1 | starting point | decompilation |
| 7EF3CA | 1 | 40 = Dark World | verified (`dw`) |
| 7EF3CC | 1 | follower (05 Zelda's telepathy at start, 01 Zelda) | verified (01 makes Zelda follow, `sanctuary_priest`) |
| 700000 (SRAM) | 0x500 x 3 | save files (+ copies at +0xF00); checksum word at +0x4FE: 0x5A5A minus the sum of the other words | decompilation `SaveGameFile` |

## Emulation notes
- ntsc (USA cartridge). Deterministic; the title and most outdoor frames never settle (sparkle, rain, waving grass,
  walking soldiers): use fixed waits and `!` where the frame matters.
- `play.py` settles between calls; routes copied from it keep the `settle` steps (s_rain, s_sword).
- `tools/walk.py` grid mode is set up in `game.json` "walk" (moves of 11 frames ~ 16 px, watch ow/indoors); it
  mapped the house yard and found the way north in one call.

## Checkpoints
In `checkpoints.txt`. `s_*` are the honest opening (the start set): `s_sword` arrives by `WARP:7D` instead of the
walk round the moat to the bush; everything up to `s_castle_south` is honest. `sanctuary_priest`/`sanctuary_done`
poke Zelda as follower and warp to the Sanctuary: good for main-set shots, not for the start set. `lw`/`lw_out`
(early kit, progress 2) and `mid`/`mid_out`/`dw` (mid kit, progress 3) are poked; the dungeon entrances are warps
from `mid_out` (Light World) or `dw` (Dark World). All 31 reproduce (`tools/cachecheck.py --flat leaves`, 2026-12-02).

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| zelda3 decompilation (snesrev) | https://github.com/snesrev/zelda3 (`src/variables.h`, `overworld.c`, `dungeon.c`, `messaging.c`, `misc.c`, `other/names.txt`) | RAM map, save layout and checksum, warp recipe, progress flags, entrance table address | 2026-12-02 |
| Wikipedia | https://en.wikipedia.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past | release dates, staff, story outline | 2026-12-02 |
| Data Crystal | https://datacrystal.tcrf.net/wiki/Legend_of_Zelda:_A_Link_to_the_Past | only TBL and notes pages; no RAM map page (404) | 2026-12-02 |
| TCRF | https://tcrf.net/The_Legend_of_Zelda:_A_Link_to_the_Past | refused (403) | 2026-12-02 |
| GameFAQs saves, StrategyWiki controls | see Saves; https://strategywiki.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past/Controls | refused (403) | 2026-12-02 |

## Capture notes (2026-12-02)
- Passage after the uncle: `left:84,down:76,w140,up:8,down:68,w60,down:72,w130` from `@s_sword` walks down the
  stairs and out into the castle garden (area 1B, x 08C8 y 06DB). The garden is closed by a fence: from
  `down:48,down+left:68` stand at x 08B0, then `right:8,down:1,b:4,w20,down:40` cuts the bush and walks through.
- The front door (entrance 04, door tile x 07F0 y 06F0) is behind the hedge of pink flowers and the soldiers;
  `walk.py map` routes past the soldiers get ryz knocked back and killed. A fight-aware route is still open.
- Interiors by `WARP:NN` and walking out (`down:40,w200`): Light World doors 0D, 30, 31, 2C, 38, 11 come out at
  their own door (Kakariko, Death Mountain, Lost Woods, river, south); most others return to Link's house; Dark
  World ones to the Pyramid (design/findings.md).
- Item frames: hookshot/boomerang/bow/cape/somaria/byrna at `y,w6,!`; hammer `y:2,w2,w3,w4,!`; medallions
  `y,w30` (Ether), `y,w30,w60,w60` (Bombos), `y,w30,w60` (Quake). Fire Rod and Ice Rod showed no shot at w1-w45.
- Soldiers: blue soldier blows take 8 points (one heart) (bot fight from `@mid_out`).

## Open questions
- The honest castle and sewer escape from the castle garden to the Sanctuary (start set): needs a fight-aware
  walker (soldiers in the courtyard knocked ryz back and killed him); also the honest way to the bush hole.
- Bosses: no room warp inside dungeons; reach a boss room by play (big key) or find the room-change variables.
- Game-over screen, TCRF debug content and regional differences: not seen.
