# The Legend of Zelda (NES, NA, PRG1) - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/legend-of-zelda.nes` (SHA-1 4671517d..., NA Rev 1 / PRG1), model ntsc. `python3 tools/play.py
  start legend-of-zelda --route @start` (overworld, no sword) or `@kit` (start screen with a mid-game inventory).
- **Macros:** `TITLE` (w90: title up, waterfall never settles: end title routes with `!`), `REGISTER` (from the
  title: Select screen -> Register -> types RYZ -> back to Select), `NEWGAME` (Select screen -> start screen),
  `ZELDA` (types ZELDA on the register screen: Second Quest), `MENU`/`UNMENU` (Start: inventory subscreen),
  `KIT` (pokes a realistic mid-game inventory: 6 hearts, 87 rupees, 2 keys, 5 bombs, boomerang, bow+arrow,
  blue candle, recorder, potion, blue ring, bracelet, 1 Triforce piece).
- **Warps (verified):** `WARP:LL:RR` loads level LL through the game's own load/unfurl modes.
  Dungeons: `WARP:01:FF` .. `WARP:09:FF` -> the Level's first room, Link hidden in the south door: add
  `up:30,w30` so he walks in. Overworld: `WARP:00:RR` -> room RR (hex, row*16+col; start 77), Link placed at the
  room's cave/stair spot. `ROOM:LL:RR` -> any dungeon room (holds the start-room byte while the level loads);
  boss rooms below. **Warp from the overworld in play** (`@start`, `@kit`): warping from inside a cave (`@sword`)
  leaves Link frozen in the dungeon.
- **Checkpoints:** honest chain `title` -> `fileselect` -> `start` -> `cave_sword` -> `sword` -> `s_east` ->
  `s_lake` -> `s_dying` -> `s_gameover` -> `s_saved` (start set, first save); warped `kit`, `ow_l1`, `l1`,
  `l1_boss` (Aquamentus), `gameover`, `q2_file`, `q2_start`, `q2_l1`, `q2_zelda`. All 19 pass cachecheck.
- **Plans:** `shots.txt` (main, 35 routes previewed) and `shots-start.txt` (start, 16 routes previewed).
- **Save:** only on CONTINUE / SAVE / RETRY after a death (Select moves the heart, Start confirms); the
  controller-2 Up+A save is not available (one controller only). Export `01_start` exists and loads.
- **Traps that cost calls:**
  - The CONTINUE screen and the Select screen move the heart with **Select** (on the CONTINUE screen `down` did
    nothing and Start then picked CONTINUE); Start picks. On the register screen the D-pad moves the letter cursor, A types, Select moves the heart
    (file 1, 2, 3, REGISTER/END), Start confirms.
  - After leaving a cave the first walking input is lost (Link walks out by himself): wait `w60` first.
  - Link walks on an 8-pixel grid: a turn only happens when aligned; a blocked walk stops dead. Read x/y.
  - Hearts are not a plain count (see RAM map); death screens need `!`/`--timeline` (red flashing frames).
  - The ring poke does not recolour Link (source; seen: Link stays green with KIT).
- **State:** scouted 2026-12-02, nothing captured. Open: shops, caves with people, items in use (candle fire,
  arrows, recorder), Level 9 / Ganon, ending, Second Quest dungeon differences.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | The Legend of Zelda / Zelda no Densetsu (FDS 1986) |
| Platform / model used | NES, ntsc (see `game.json`) |
| Release (region, year) | North America, 22 August 1987 (source: Wikipedia); this dump is Rev 1 (PRG1): the title has the TM sign and the CONTINUE screen has the CAUTION box, both verified on screen (PRG1 differences: source, search result) |
| Developer / publisher | Nintendo R&D4 / Nintendo (source) |
| Genre | top-down action-adventure |
| Players / save system | 1 player; battery save, 3 files (verified) |

## Boot sequence
- Intake probe: `work/intake/nes/legend-of-zelda/sheet.png`: title from frame 60, fades at about 600, story
  crawl from 1100 (fully on screen at 1350-1440), then the treasure list scrolls (attract mode).
- `TITLE` = `w90` (title, PUSH START BUTTON). Start -> Select screen (three files, REGISTER YOUR NAME,
  ELIMINATION MODE; the heart starts on REGISTER when no file exists). Start again -> register screen.
- `REGISTER` = `start,w60,start,w60,down,right*6,a,down,left*4,a,right,a,w20,select*3,w20,start,w60`
  (verified as one route from power-on: checkpoint `fileselect`).
- `NEWGAME` = `start,w120` from the Select screen with the heart on file 1 -> start screen, room 77, mode 05.

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Title | Start | Select screen | verified |
| Select screen | Select / Start | move the heart / pick (file, register, elimination) | verified |
| Register screen | D-pad, A, Select, Start | move letter cursor, type letter, next file / END, confirm | verified |
| Field | D-pad | walk (4 directions, 8-px grid, about 1.5 px per frame) | verified |
| | A | sword (needs the sword); beam from the sword with full hearts | verified (swing); beam source |
| | B | item in the B box (boomerang, bombs, arrow, candle...) | verified (boomerang, bomb) |
| | Start | inventory subscreen; D-pad there picks the B item | verified (open); pick source |
| | Select | pause (no text on screen) | verified (nothing changes) |
| CONTINUE screen | Select / Start | move heart / pick CONTINUE, SAVE, RETRY | verified |
| Controller 2 | Up+A | save menu at any time | source; **not available** (no 2nd controller) |

Input timing: the default press (hold 8, wait 40) works everywhere tried. `play.py`'s settle between calls
hides the first-input loss after leaving a cave; in routes put `w60` there.

## Game structure
- Modes (RAM 0012, from the disassembly, verified where named): 00 demo/title, 01 Select screen, 02 load level,
  03 unfurl (curtain opens), 04/06 enter/leave, 05 play, 07 scroll between screens, 08 CONTINUE/SAVE/RETRY,
  09-0C play variants (0B = in a cave, verified), 0D save, 0E register (verified), 0F elimination,
  10 stairs, 11 death (verified), 12 end of level (Triforce), 13 win game.
- Overworld: 16x8 screens, room id = row*16 + column (hex). Start 77; sword cave on the start screen (verified).
  Level entrances (verified by warp; numbers source): L1 37, L2 3C, L3 74, L4 45, L5 0B, L6 22, L7 42 (lake:
  the recorder drains it), L8 6D (forest: burn a bush), L9 05 (Death Mountain). Room 0F also shows a dungeon-
  style entrance: unidentified (open).
- Levels 1-9 (names source: The Eagle, Moon, Manji, Snake, Lizard, Dragon, Demon, Lion, Death Mountain), first
  room and boss room (verified, level info in RAM 6BAD/6BBC after the load):
  | Level | first room | Triforce room | boss room | boss seen there |
  |---|---|---|---|---|
  | 1 | 73 | 36 | 35 | Aquamentus |
  | 2 | 7D | 0D | 0E | Dodongo |
  | 3 | 7C | 3D | 4D | Manhandla |
  | 4 | 71 | 03 | 13 | Gleeok, two heads |
  | 5 | 76 | 14 | 24 | Digdogger |
  | 6 | 79 | 0C | 1C | Gohma |
  | 7 | 79 | 2B | 2A | Aquamentus (second meeting) |
  | 8 | 7E | 2C | 3C | Gleeok, four heads |
  | 9 | 76 | 32 | 42 | no boss in 42 (statues); Ganon's room open |
- Second Quest: quest byte per file (RAM 062D-062F, SRAM 651B-651D); a sword is drawn beside the file's Link on
  the Select screen (verified). Registering the name ZELDA starts it (verified: `q2_zelda` -> file shows the sword).

## Shot plan
Routes for every line are in `shots.txt` (main) and `shots-start.txt` (start); all previewed 2026-12-02.
- Main, planned with routes (35): title, story crawl, Select empty/filled, register (RYZ), sword cave, sword held
  up, HUD, inventory (overworld, Level 1 with map/compass), Level 1 entrance and first room, Aquamentus, CONTINUE
  screen, ZELDA register + Second Quest file, 9 overworld environments (L2/L3/L4 entrances, graveyard, Death
  Mountain, desert, lake, coast, forest), Level 2 and Level 9 rooms, bosses Dodongo, Manhandla, Gleeok,
  Digdogger, Gohma, bomb and boomerang in use.
- Main, still to route (capture agent): treasure-list attract screen (`TITLE` then wait about 2000 frames),
  a shop cave (enter a cave from a warped room: Link stands on the cave square, step `up`), a "money making
  game" or old woman cave, a dungeon old man hint, keys and locked doors, a dungeon item (Bow in Level 1) held up,
  the Triforce piece collected (mode 12), heart container, candle fire, arrows, recorder whirlwind, raft, ladder,
  Level 9 and Ganon, the ending (mode 13 poke?), sword beam, more enemies (Moblins, Darknuts, Wizzrobes, Like
  Like), Second Quest Level 1 difference.
- Start (16 with routes, honest): title, story, Select, register, RYZ, first control, cave, sword, room 78,
  lake (48), death in room 38, CONTINUE screen, SAVE chosen, saved Select screen. Room 68 (Octoroks) and 58 lie
  between `s_east` and `s_lake`: cut the route there. 30+ shots: add frames of fights along the route.

## Strategy and walkthrough notes
- Honest way to Level 1 (source, verified up to room 38): start (77) -> east (78) -> north 68, 58, 48 (lake),
  38 -> west over the bridge (y=141) to 37: the tree on the island is the entrance. In 58 the exit north is the
  gap at x=112-144; in 48 walk the sand column x=120 north. Octoroks' rocks killed Link (3 hearts) on the way:
  for the start set this is the first save point; a Continue run should use `a` at Octoroks in 68/48.
- Fights: the sword swing is `a`; fireballs and rocks are what kill. For boss shots, fights are not needed: the
  `ROOM` warp shows the boss with Link at the south door; use `!` and pick frames (bosses animate).
- Pokes are safe for items, hearts, rupees, keys, maps (RAM map). Poke maps/compass before `WARP` so the HUD
  map is drawn (the subscreen map shows visited rooms only).

## Naming
Main character: **ryz** (typed in capitals, RYZ). Register screen: cursor starts on A; letter grid rows
`A-K`, `L-V`, `W X Y Z - . , ! ' & .`, `0-9`; the cursor stays on the last letter typed. `REGISTER` types RYZ;
`ZELDA` types ZELDA (Second Quest; keep RYZ for the main files and poke the quest instead, `q2_file`).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Any Level, first room | `WARP:0L:FF,up:30,w30` from `@start`/`@kit` | disassembly (mode 02 load) | verified L1-L9 |
| Any overworld room | `WARP:00:RR,w30` | disassembly (CaveSourceRoomId 0526) | verified (16 rooms) |
| Any dungeon room | `ROOM:0L:RR,up:24,w40` | disassembly (LevelInfo_StartRoomId 6BAD) | verified (boss rooms) |
| Inventory | `KIT` (or single pokes, RAM map) | Data Crystal | verified on the subscreen |
| Second Quest | name ZELDA, or `poke:062D=01,poke:651B=01` on the Select screen | manual / disassembly | verified |
| Death / CONTINUE screen | `poke:0011=00,poke:0013=00,poke:0012=11,w600` | disassembly | verified |
| Level select / debug menu | none known | TCRF (403 from here) | - |

### Saves (rom/saves/legend-of-zelda/, never committed)
none downloaded (GameFAQs not tried: the warps make late saves unnecessary). Made here:
`games/nes/legend-of-zelda/saves/01_start.sav` (RYZ, sword, 1 death; loads: `sav:01_start,TITLE,start,w60`
shows RYZ 1 on the Select screen, verified).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 0010 | 1 | current level, 0 = overworld (watch `level`) | Data Crystal, verified |
| 0011 / 0013 | 1 | mode initialising flag / submode (zero both when forcing a mode) | disassembly |
| 0012 | 1 | game mode (watch `mode`, list in Game structure) | disassembly, verified |
| 0016 | 1 | current file 0-2 | Data Crystal |
| 0070 / 0084 | 1 | Link x / y (watches `x`, `y`; y includes the 64-px HUD) | Data Crystal, verified |
| 0098 | 1 | Link facing | Data Crystal |
| 00EB | 1 | room id (watch `room`) | Data Crystal, verified |
| 0526 | 1 | room to return to from a cave (FF none): the overworld warp target | disassembly, verified |
| 062D-062F | 1 | quest per file (1 = Second Quest); SRAM 651B-651D | disassembly, verified |
| 0630-0632 | 1 | deaths per file | Data Crystal |
| 0638 | 8x3 | file names | Data Crystal |
| 0656 | 1 | B item slot: 0 boomerang, 1 bombs, 2 arrow (verified); 3 showed the bow (candle not reached) | verified |
| 0657 | 1 | sword 0-3 (wooden, white, magical) (watch `sword`) | Data Crystal, verified |
| 0658 / 067C | 1 | bombs / bomb capacity | Data Crystal, verified (5 shown) |
| 0659 / 065A | 1 | arrows 0-2 / bow | Data Crystal, verified on subscreen |
| 065B..0666 | 1 each | candle, recorder, food, potion, rod, raft, book, ring, ladder, magic key, bracelet, letter | Data Crystal |
| 0667 / 0668 | 1 | compass / map bits, bit 0 = Level 1 | Data Crystal, verified |
| 066D | 1 | rupees (binary) (watch `rupees`) | verified (57 -> 87 shown) |
| 066E | 1 | keys | verified |
| 066F | 1 | hearts: high nibble = containers - 1, low nibble = index of the last filled heart (watch `hearts`, hex) | verified: 22 at start, 20 at death |
| 0670 | 1 | fill of the heart at that index (FF full, 00 empty; 80 drew as part-filled) | verified |
| 0671 | 1 | Triforce pieces, one bit each | verified (01 = one piece) |
| 0674 / 0675 / 0676 | 1 | boomerang / magic boomerang / magic shield | Data Crystal, verified (0674) |
| 6BAD / 6BAE / 6BBC | 1 | after a level load: first room, Triforce room, boss room | disassembly, verified |

## Emulation notes
- ntsc, no lag issues seen. Title and overworld never settle (waterfall, enemies): end routes with `!` or a
  fixed wait. The death sequence flashes red/normal: pick frames with `--timeline` (`@s_dying,w12*2,!` is red).
- Deterministic: the honest chain reproduces (cachecheck 19/19), including the Octorok hits that kill Link.

## Checkpoints
| Name | Purpose |
|---|---|
| `title`, `fileselect`, `start`, `cave_sword`, `sword` | boot chain; `fileselect` has RYZ in file 1 |
| `s_east`, `s_lake`, `s_dying`, `s_gameover`, `s_saved` | start set, honest: rooms 78 and 48, death in 38, CONTINUE screen, saved |
| `kit` | start screen + `KIT`: base for overworld warps |
| `ow_l1`, `l1`, `l1_boss` | Level 1 entrance, first room (map/compass), Aquamentus |
| `gameover` | CONTINUE screen by forced death (Level 1) |
| `q2_file`, `q2_start`, `q2_l1`, `q2_zelda` | Second Quest by poke (RYZ), and the ZELDA register screen |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Data Crystal RAM map | https://datacrystal.tcrf.net/wiki/The_Legend_of_Zelda/RAM_map | RAM addresses | 2026-12-02 |
| aldonunez/zelda1-disassembly (GitHub) | https://github.com/aldonunez/zelda1-disassembly | game modes, level info, warp variables (Variables.inc, Z_07.asm) | 2026-12-02 |
| Zelda Dungeon wiki, Level 1 | https://www.zeldadungeon.net/wiki/Eagle_Labyrinth | route to Level 1 (via search result) | 2026-12-02 |
| Zelda Universe walkthrough | https://zeldauniverse.net/guides/the-legend-of-zelda/walkthrough/level-1-eagle/ | route to Level 1 (via search result) | 2026-12-02 |
| Wikipedia | https://en.wikipedia.org/wiki/The_Legend_of_Zelda_(video_game) | release facts, developer | 2026-12-02 |
| TASVideos / ROM listing (search) | https://tasvideos.org/Games/12/Versions/View/3822 | CRC32 e47960e0 = Rev 1 (PRG1) | 2026-12-02 |
| StrategyWiki, TCRF | strategywiki.org, tcrf.net | unavailable (HTTP 403 to automated access) | 2026-12-02 |

## Open questions
- Room 0F's dungeon-like entrance: which Level or what it is (First Quest has nine Levels).
- Ganon's room in Level 9 (42 is a statue room); ending reachable by forcing mode 13?
- 0656 slots above 2 (candle, recorder, food/letter/potion, rod): pick them in the subscreen instead.
- Whether the shops and NPC caves can be reached by `WARP:00:RR` + one step (Link is placed on the cave square).
- Second Quest: dungeon layouts differ (source); `q2_l1`'s first room looks like the First Quest's.
