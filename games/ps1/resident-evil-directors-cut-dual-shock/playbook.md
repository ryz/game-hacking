# Resident Evil: Director's Cut - Dual Shock Ver. - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `python3 tools/play.py start resident-evil-directors-cut-dual-shock --name re --route @start` (Jill,
  Original, dining room, first control). Needs the CHD and `rom/bios/scph5501.bin` (`vault.py pull`). ~400
  frames/s. **Memory:** one PS1 worker grows to 1.5-3 GB: run `preview.py`/`shoot.py` with `--jobs 2` and never
  two of them at once (two OOM kills on 16 GB; a killed worker leaves `.lock` files in work/cache and the next run
  hangs idle: delete the cache).
- **Checkpoints:** `title`, `start`, `start_chris`, `start_arrange`; the honest start chain `s_corridor`,
  `s_after_barry`, `s_hall_alone`, `s_hall_2f`, `s_hall_searched`, `s_saved` (first save made).
- **Save:** `saves/01_first_save.sav` (Jill, main hall typewriter, slot 1 "Jill /01/M.Hall 1F"); `sav:01_first_save`
  loads it (LOAD GAME: `sav:01_first_save,TITLE,down,w30,cross,w660,cross,w1200`).
- **Warp (clean, verified for 98 rooms):** macro `WARP:<32 hex>` from `@start` rewrites the dining room's hall-door
  record (RAM 8014AC2E, 16 bytes) and walks through it: `@start,WARP:000000040000ac0d0000280a000c0081` = save
  room. Every room with its argument and what it shows: `tools/warps.txt`; rooms from the disc files with
  `tools/rdt_extract.py` + `tools/rdt_scan.py` (section "Room data"). Arrival is at the door's real coordinates;
  rooms place their default creatures (and partners) whatever the story state.
- **Items with pictures:** never poke slots (800C8784) for a shot: the status screen keeps its own list and shows
  nothing. Poke the item box (800C8724, 48 pairs id,count) before `WARP` to the save room and take the item out
  (route in `main` shot `system_item_box_take`). Text-only uses (a lockpick at a door) work with a slot poke.
- **Macros:** `TITLE`, `NEWGAME` (+ `_CHRIS`, `_BEGINNER`, `_ARRANGE`), `EQUIP_BERETTA`, `WARP`.
- **Controls (verified):** tank controls; square+up run; R1 aim with an equipped weapon, `r1:40,r1+cross:8`
  fires; cross action; start status screen; triangle cancel.
- **Navigation:** `tools/nav.py SESSION X Z [run]` prints the turn and walk tokens toward a point (forward =
  (cos a, -sin a), a = angle*2pi/4096; right turns add ~48 a frame). Door and item trigger boxes from `rdt_scan.py`.
- **RAM (verified):** HP 800C51AC; inventory 800C8784; item box 800C8724; room 800C8660 (stage, room, camera,
  previous room); X/Z/angle 800C5190/94/98 (real position, valid while walking).
- **Traps that cost calls:**
  - Never `settle` on PRESS ANY BUTTON (demo). Fades are black frames: wait `w300`+ after doors.
  - Jill's opening: after Barry's rescue all 1F hall doors say "I've got to search this hall first!": go up the
    stairs (they work) and back down; the search scene plays and the hall opens (route in `s_hall_searched`).
    The 2F landing is closed off at that point.
  - Kenneth's zombie bites if Jill waits: run back to the dining room and Barry shoots it (`s_after_barry`).
  - Status screen and PRESS ANY BUTTON never settle: end routes with `!` or a fixed wait.
- **Action (round 2):** fire = `r1:40,r1+cross:8`; the muzzle flash is the frame 12 after the press
  (`r1+cross:6,r1:1*6,!`); pick blood and death frames with `?` marks every 2-6 frames (section "Creatures and
  action"). Hold HP with `gs:800C51AC 0060`. Shotgun without the box: `poke:800C8784=0307,WARP:...` then EQUIP slot 1
  (`start,w60,cross,w30,cross,w30,triangle,w60`) after the door. Dog window scene: `@start,WARP:010000010008a8610000d46200040081,square+up:80,square+up:40` + `w8*N`.
- **Creatures:** `tools/rdt_creatures.py` (type bytes per room) and `tools/rdt_doorwarp.py` (warp into any room).
  Crows, Yawn, wasps, adders, sharks, Neptune stay away after a warp (story flags; flag array not found).
- **State:** `start` set 35 shots, `main` 119 shots published and verified 2026-11-29; open: crows, Yawn,
  wasps, adders, sharks, Neptune, the ending; RADIO; Chris's and Arrange's own events.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Resident Evil: Director's Cut - Dual Shock Ver. / Biohazard Director's Cut Dual Shock Ver. (JP) |
| Platform / model used | PlayStation, `ntsc-u` (see `game.json`); disc SLUS-00747, volume SLUS_00747, 2 tracks |
| Release (region, year) | North America, 1998-09 (Wikipedia: NA 14 Sep 1998, JP 6 Aug 1998) |
| Developer / publisher | Capcom / Capcom (director Shinji Mikami) |
| Genre | survival horror, third person with fixed (pre-rendered) camera angles, tank controls |
| Players / save system | 1 player; saves on memory card 1 at typewriters, one Ink Ribbon per save |

On-screen identity (verified): title "DIRECTOR'S CUT / RESIDENT EVIL / DUAL SHOCK Ver.", "(c) CAPCOM CO., LTD.
1996, 1998 (c) CAPCOM U.S.A., INC. 1996, 1998". Version differences (Wikipedia, source): Director's Cut adds the
Arrange mode (items, enemies and camera angles moved, alternate costumes, an upgraded handgun) and a Beginner
mode (weaker enemies, double ammunition); Dual Shock Ver. adds analog and vibration support and a new
orchestral score. The Resident Evil 2 demo disc of the 1997 Director's Cut is not part of this release.

## Boot sequence
Verified with `preview.py --timeline` (frames from power-on):
- 0-1000 BIOS: grey screen, Sony Computer Entertainment logo, PlayStation logo (640x480).
- ~1500 warning "This game contains scenes of explicit violence and gore." over the main hall; ~1800 glowing
  cube logo; ~2100 Capcom logo; 2300-3000 intro film (corridor, a victim's face), then the title logo zooms in
  over an eye; PRESS ANY BUTTON from about frame 3150.
- PRESS ANY BUTTON left alone falls into the attract demo (seen after `w3200,settle` = about frame 3500); the
  title menu itself waited 600 frames without falling into a demo.
- `TITLE` = `w3200,start,w60` -> title menu NEW GAME / LOAD GAME / OPTION, cursor on NEW GAME.
- NEW GAME -> mode menu ORIGINAL / BEGINNER / ARRANGE (cross; `down,w30` between entries) -> black, ~300 frames
  -> character select (S.T.A.R.S. ID cards on a desk; left/right switch Chris/Jill; cross confirms) -> film:
  "1998 JULY / Raccoon Forest", newspaper ("HORROR IN RACCOON! MORE VICTIMS DEAD."), the forest. Any button
  skips the film (tested start, select, cross, triangle at +600 and +1400: same result) -> prologue text
  "They have escaped into the mansion / where they thought it was safe. / Yet..." -> in-engine opening in the
  main hall (Wesker, Barry, Jill; a gunshot; Wesker sends the player to the dining room; voices, no subtitles)
  -> double-door transition -> dining room. Jill: Barry walks to the fireplace first, control ~500 frames
  after the door. Chris: alone, control right after the door.
- `NEWGAME` = `cross,w60,cross,w400,right,w60,cross,w630,start,w4800` (Jill, Original).
- `NEWGAME_CHRIS` = `cross,w60,cross,w400,cross,w630,start,w4000`; `NEWGAME_BEGINNER` / `NEWGAME_ARRANGE` add
  `down,w30` (once / twice) on the mode menu. All macros were run as one `do` from the `title` checkpoint.
- LOAD GAME: typewriter screen "CHECKING MEMORY CARD/S, DO NOT PULL OUT THE MEMORY CARD", then
  "MEMORY CARD 1 / THERE IS NO FILE" with an empty card (verified).

## Controls
Default configuration as the Options CONFIG screen shows it (verified on screen: `options_config` route).

| Context | Button | Action | Status |
|---|---|---|---|
| Title | any button | PRESS ANY BUTTON -> title menu | verified (start) |
| Menus (title, mode, card) | up / down, left / right | move cursor / switch Chris-Jill card | verified |
| | cross | confirm | verified (start and circle also confirm the title menu) |
| Field | up | walk forward (~44 units a frame) | verified |
| | down | step back (same speed with or without square) | verified |
| | left / right | turn on the spot (~47 of 4096 a frame; 44 frames = half turn) | verified |
| | square + up | run (about 2.5x walk) | verified |
| | R1 (hold) | get ready: aim the equipped weapon; nothing without one | verified (Beretta) |
| | R1 + cross | fire: `r1:40,r1+cross:8` fires one shot (Beretta 15 -> 14); after `r1:20` the press is too early, and a second shot 20 frames after the first did not fire | verified |
| | R1 + up / down | aim high / low ("UPPER/LOWER ATTACK") | verified (arm raised / lowered) |
| | cross | action: open doors, check, pick up | verified (hall door) |
| | start | status screen | verified |
| | L1 L2 R2 triangle circle select | no use in the field ("NO USE") | verified (no effect) |
| Status screen | d-pad | move the cursor (items; up from the items to MAP/FILE/-/EXIT) | verified |
| | cross | select: item menu EQUIP / CHECK / COMBN; MAP, FILE, EXIT | verified |
| | triangle | cancel / close the screen | verified |
| CHECK (3D item view) | R1 / L1, R2 / L2 | turn item, enlarge / shrink ("ITEM R.TURN", "EXPAND ITEM") | R1 turn verified; others source (config screen) |

Input timing: the default press (hold 8, wait 40) works in every menu tried; `down,w30` between menu entries is
enough. Holds are frame-exact (`up:30`). The first move after `@start` answers at once.

## Game structure
(source: Wikipedia; verified where marked)
- Modes (verified menu): ORIGINAL (the 1996 game), BEGINNER (weaker enemies, double ammunition), ARRANGE
  (items, enemies and camera angles moved, faster zombies, alternate costumes, upgraded handgun). HP at the
  start differs (RAM, verified): Jill Original 96, Beginner 150, Arrange 70; Chris Original 140. Arrange Jill
  carries item 04 (named BERETTA, the upgraded handgun) instead of 02.
- Characters: Chris (6 item slots, more health; partner Rebecca) and Jill (8 slots, lockpick; partner Barry).
  Start inventories (verified): Jill knife, Beretta 15, F.-Aid Spray; Chris knife, F.-Aid Spray.
- Areas in order (source): Spencer mansion (1F, 2F), courtyard and guardhouse (dormitory), mansion again,
  underground caves, laboratory; Tyrant fight and escape by helicopter. Map labels read "Mansion 1F" (verified).
- Rooms seen (verified): dining room (room 05; cameras 0 top view at the door, 1 long view along the table,
  4 far end), main hall (room 06), rooms 03 (green-papered corridor with wooden floor and stairs) and 04
  (narrow wood-floored corridor) through the door warp.

## Shot plan
The `main` set's plan lines with previewed routes are in `shots.txt` (25 lines, sheet
`work/preview/ps1/resident-evil-directors-cut-dual-shock/plan.png`). Further targets need play (by Ink Ribbon
saves) or the door warp:
- [x] boot: `boot_warning`, `boot_capcom`; title: `title_screen`; menus: `menu_title`, `menu_mode`,
  `menu_character_chris`, `menu_character_jill`; options: `options_config`; save: `save_load_nofile`
- [x] cutscene: `cutscene_newspaper`, `cutscene_text`, `cutscene_hall_team`, `cutscene_hall_wesker`
- [x] gameplay/env: `gameplay_dining_start`, `env_dining_long`, `env_dining_vase`, `gameplay_aim`,
  `gameplay_arrange`; inventory: `inventory_status_jill`, `inventory_status_chris`, `inventory_equip`,
  `inventory_check_beretta`; map: `map_mansion_1f`; system: `system_files`; hud: `hud_danger`
- [x] `dialogue_barry_blood`, `cutscene_kenneth`, `battle_zombie_fire`, `cutscene_barry_shoots`, `gameplay_door`
- [x] `save_typewriter`, `save_slots`, `system_item_box`, `system_item_box_take`, `system_combine_*` (herbs),
  `inventory_pickup`, `system_lockpick`, `inventory_shotgun`, `gameplay_shotgun_fire`, `hud_caution`
- [x] 28 `env_*` views (mansion 1F/2F, courtyard, caves, guardhouse, laboratory); zombies, giant spider, Hunter,
  Plant 42 (`boss_plant42`), Tyrant tank, Chris's cell, Barry
- [x] gameover `gameover_death`, `gameover_you_died` (HP poked to 6 in the zombie corridor)
- [x] round 2: pistol vs zombies (`battle_pistol_profile`, `battle_zombie_hit/falls/down/rises`, `battle_pistol_flash`,
  `battle_zombie_bite_blood`), dog window scene (`cutscene_dogs_glass/leap`, `battle_dog_lands/bite`), courtyard
  dogs, spiders, Black Tiger, Hunter, Chimera, Plant 42 fight, Tyrant scene and fight, shotgun retake, deaths by
  lab zombies (`gameover_zombies_*`), door types (`gameplay_door_*`, `gameplay_stairs_*`, `system_door_locked`)
- [ ] crows, Yawn, wasps, adders, sharks, Neptune (story-gated: see "Creatures and action"); a zombie crawling or
  feeding on Jill (not seen: zombies stand over the body); the ending; RADIO; Chris's own opening events with
  Rebecca; a second save later in the game
Reach: early mansion by play from `@start`; every other room by `WARP` (`tools/warps.txt`); HP held with `gs:800C51AC 0060`; weapons and ammunition by inventory
pokes (check icons).

## Strategy and walkthrough notes
- Jill is the easier character: 8 slots, the lockpick, Barry's help, the Beretta from the start; `NEWGAME` uses
  her. Equip the Beretta first (`EQUIP_BERETTA`).
- Critical path start (source, general RE knowledge, not yet played here): dining room -> Barry finds blood at
  the fireplace -> back door to the corridor -> first zombie feeding on Kenneth -> back to the main hall
  (Wesker gone) -> explore 1F west/east wing.
- Zombies are slow: aim (R1) and fire (cross) from a distance; the knife wastes HP. Hold HP with `gs:` while
  capturing fights.
- Ink Ribbons are limited; for the database, poking item 0x2F (Ink Ribbon) into an empty slot with a realistic
  count (3) is acceptable; say so in the save's description.

## Naming
None: the characters are fixed (Chris Redfield, Jill Valentine); the owner's naming rule does not apply.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Hold HP | `gs:800C51AC 0060` (Jill full) / `gs:800C51AC 008C` (Chris full) | GameShark lists (supercheats via search snippet) | verified (hold works, address verified) |
| Second health code | `800C867E 0060` | same | address holds 0x0060 at the start (RAM); purpose unknown |
| Items | poke `800C8784+2n` = id, `+1` = count | own RAM search | verified (names; icons see Traps) |
| Room warp | `@start,WARP:<hex>` (tools/warps.txt) | room files on the disc | verified (98 rooms, clean arrival) |
| Skip film | any button during the intro film after the character card | play | verified |
| Alternate costumes | hold L and R on controller 2 at "July 1998" (search snippet of GameFAQs cheats) | source | not possible: port 2 not set up; Arrange mode has costumes anyway |
| Unlocks for a fast clear | under 3 hours: special weapon with infinite ammunition (search snippet of GameFAQs cheats) | source | not tried |
| Debug menu / level select | none found (TCRF and GameFAQs refused automated access) | - | open |

### Saves (rom/saves/resident-evil-directors-cut-dual-shock/, never committed)
None downloaded: GameFAQs (the usual "Saves" source) answers 403 to automated access.

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 800C51AC | 2 | HP (Jill 96 / Chris 140 in Original; Beginner Jill 150; Arrange Jill 70) | GameShark address, verified by poke (ECG Danger at 18-20) |
| 800C5190 / 800C5194 | 2 / 2 | position X / Z (units: walking ~44 a frame) | dump diff while walking; a poke does not move the player (copy) |
| 800C5198 | 2 | facing angle 0-4095 | dump diff while turning; poke kept |
| 800C8660 | 1 | stage (0 = mansion) | dump diff across a door (inferred) |
| 800C8661 | 1 | room (05 dining room, 06 main hall) | dump diff, verified across doors |
| 800C8662 | 1 | camera of the room | verified (changes with the view) |
| 800C8663 | 1 | previous room | verified |
| 800C8784 | 16 | inventory: 8 x (item id, count) | verified by pokes on the status screen |
| 800C5126 | 1 | equipped weapon id (02 Beretta, 03 shotgun) | equip diff, RAM (a poke does not arm) |
| 800C8689 | 1 | equipped slot, 1-based | equip diff, RAM |
| 800C8724 | 96 | item box: 48 x (item id, count), shared by all boxes; Jill starts with CLIP 15 x2 in slots 1-2 | dump search, verified by take-out (`system_item_box_take`) |
| 8014AC24 | 26 | dining-room hall door record (room file loaded at 80122C00); `WARP` writes +10..+25 | room file, verified by 98 warps |
| 8014AC2C | 16+ | (scout) dining-room hall door record: ... `8014AC33` target room, `8014AC34` X, `8014AC38` Z | dump search, room poke verified |

Item ids (verified: name on the status screen for every id; 00 = empty): 01 COMBAT KNIFE, 02 BERETTA, 03
SHOTGUN, 04 BERETTA (Arrange's handgun), 05 COLT PYTHON, 06 FLAMETHROWER, 07-09 BAZOOKA (three ammunition
loads), 0A R. LAUNCHER, 0B CLIP, 0C SHELLS, 0D LOCKPICK, 0E MAGNUM ROUNDS, 0F FUEL, 10 EXPLOSIVE R., 11 ACID
ROUNDS, 12 FLAME ROUNDS, 13 EMPTY BOTTLE, 14 WATER, 15 UMB No.2, 16 UMB No.4, 17 UMB No.7, 18 UMB No.13, 19
Yellow-6, 1A NP-003, 1B V-JOLT, 1C BROKEN SHOTGUN, 1D-1E CRANK, 1F EMBLEM, 20 GOLD EMBLEM, 21 BLUE JEWEL, 22
RED JEWEL, 23 MUSIC NOTES, 24 WOLF MEDAL, 25 EAGLE MEDAL, 26 CHEMICAL, 27 BATTERY, 28 MO DISK, 29 WIND CREST,
2A FLARE, 2B SLIDES, 2C MOON CREST, 2D STAR CREST, 2E SUN CREST, 2F INK RIBBON, 30 LIGHTER, 31-32 MOON CREST,
33-36 MANSION KEY (four keys), 37 LAB KEY, 38 SPECIAL KEY, 39-3A DORMITORY KEY, 3B C. ROOM KEY, 3C LAB KEY, 3D
SMALL KEY, 3E RED BOOK, 3F DOOM BOOK 2, 40 DOOM BOOK 1, 41 F.-AID SPRAY, 42 SERUM, 43 RED HERB, 44 GREEN HERB,
45 BLUE HERB, 46-4B MIXED HERBS (mixes), 4C none, 4D COM. RADIO, 4E-4F none.

## Room data (verified 2026-11-29)
The disc (`chdman extractcd` to bin/cue in work/disc, then `tools/rdt_extract.py x OUTDIR RDT`) holds one file per
room and character: `PSXUSA/STAGEn/ROOMsrrp.RDT` (s = stage 1-7 = RAM stage 0-6, rr = room, p = 0 Chris / 1 Jill).
Offsets table at file 0x48 (19 longs); [6] is the room's init script, [7] its main script. Script opcodes used
here: 0x0C door (26 bytes), 0x18 item pick-up (26 bytes, +10 id, +11 count), 0x0D check/message area (18 bytes:
type 0x02 message, 0x07 message chain, 0x08/0x09 item box or typewriter, 0x10 "no time" message), 0x04 flag test
and 0x05 flag set (4 bytes: group, bit, value), 0x01 if (2 bytes, length), 0x03 endif, 0x12 area reset (10 bytes),
0x1B character/creature (22 bytes). Room files load at 0x80122C00 in the dining room; the base differs per room (the attic's at 0x80122400): find it per room before poking. The hall's ink ribbons and its doors are
switched by flag group 1 bit 5 ("hall not searched"). Stage files: 1 mansion 1F, 2 mansion 2F, 3 courtyard and
caves, 4 guardhouse, 5 laboratory, 6 and 7 mansion revisited (warp survey, `tools/warps.txt`).

## Creatures and action (verified 2026-11-29, capture round 2)
- **Where the creatures are** (warp, then what shows): zombies `w10e` (lamp-lit corridor, side view, best for
  pistol fire), `w003`, `w301`, Kenneth's zombie on the start route (profile view, falls after ~8 rounds, rises
  ~380 frames later), three naked zombies `w409`; dogs: 1F L-corridor `w008` (window scene on the first walk),
  courtyard `w200` (a dog runs at Jill), `w202`; giant spiders `w508` (drops from the ceiling), `w304`; Black
  Tiger `w20c` (on arrival); Hunter `w501` (attacks at once); Chimera `w410` (on the ceiling); Plant 42 `w30c`;
  Tyrant `w413`: tank scene, then `w300,w200*6`, 8 cross presses through Wesker's lines, then `cross,w300` x N:
  N=4 glass breaks, 6 claw through Wesker, 9 Wesker's body, 10-12 the fight (Tyrant strikes Jill at 12).
- **Not shown after a warp:** crows (`w017`, `w112`, `w517`), Yawn (`w110`, `w610` black, `w60c`), wasps (hive in
  `w308`), adders (`w201`), sharks (`w30e`), Neptune (`w30f` likely). Yawn's attic init script tests flag group 0
  bit 0 = 1 and bit 0x10 (file offset 0x2D6A8, in RAM at 0x8014FAA8 = file base 0x80122400 for this room); holding
  the test byte at 0 from the load (frames 100-200 of the door scene) did not bring Yawn. Candidate flag bytes
  800C870C and 800C87A1 change during the hall search (bit 0x08 each; not confirmed as the story flags); poking
  800C8708/870B/879C/87A0 did not bring Yawn either.
- **Frames:** the Beretta's muzzle flash is the 12th frame after the press (`r1+cross:6` then 6 x `r1:1`), the
  game draws at 30 fps (pairs of identical frames); blood shows 4-14 frames after a hit; the shotgun's flash in the
  second shot after `r1:2*2`. Hurt animations: dog `w008` `w8*19`, courtyard dog shot 7, Hunter (shotgun) `r1:2*2`
  after the first shot, Tyrant N=12, zombie bite `w10e` after 7 shots.
- **Death by zombies:** `@start,WARP:<w409>,poke:800C51AC=0A00,w20` + `w9*K`: K=2 bite with blood, K=9 Jill sinks
  among three zombies, ~K=13 white fade, then the YOU DIED sequence as before. No zombie feeds on the body (seven
  deaths in five rooms).
- **Equipped weapon:** 800C5126 = weapon id, 800C8689 = slot (1-based); poking them does not arm Jill. A weapon
  poked into a slot is equipped through the status screen once a door has been passed (icon shows the knife).
- **Door scenes:** the model comes from the door record (`WARP` argument bytes 0-3): `03..` single wooden with a
  lever, `01..`/`02..` single wooden, `06..`/`09..` carved double, `0b0109..` green ornate double, `0b010b..`
  X-braced double, `0c..` riveted metal double, `0001..` riveted single (opens late), `0a0c..` lab steel sliding,
  `0008..` iron gate, `0109..` steel stairs, `0004..` carpeted stairs, `0005..` wooden stairs. The door moves at
  frames 250-290 after the press (`cross,w180,w15*N`). A lock byte 0x89 with key 0x33 in the record gives
  "It's locked." (`system_door_locked`).

## Start-set route (Jill, Original, played)
`@start` -> run along the table to the far end (Barry's blood scene plays by itself near the fireplace) -> back
door by the fireplace (5300,14000) -> corridor (room 04) -> right turn at the end -> Kenneth's zombie (film) ->
run back to the dining door (10600,0) -> Barry shoots the zombie -> hall door (31600,6300) -> hall with Barry
(he leaves) -> stairs (15600,15900) up and back down -> search scene -> typewriter table (13000,16000): INK RIBBON
x2, then the typewriter: save in slot 1. Exact tokens: checkpoints `s_*`.

## Emulation notes
- Model `ntsc-u` with the real BIOS SCPH-5501; the disc boots without any setting. Speed ~400 frames/s.
- Frame sizes seen: 640x480 during the BIOS logos; 320x240 for everything of the game, the live-action and CG
  film included. The field views (dining room, hall) are letterboxed inside the 320x240 frame (black bars top
  and bottom); menus, status screen and the film fill it.
- `settle` stops on black fade frames and on screens with slow animation it runs 300 frames; the PRESS ANY
  BUTTON screen and the status screen never settle (animated ECG): end those routes with `!` or a fixed wait.
- Deterministic: every checkpoint reproduces (`cachecheck.py`, 4/4).
- Memory card 1 starts empty and formatted; LOAD GAME reads it (~600 frames of "CHECKING MEMORY CARD/S").

## Checkpoints
| Name | Route | Purpose |
|---|---|---|
| `title` | `pow,TITLE` | title menu |
| `start` | `@title,NEWGAME` | Jill, Original: first control in the dining room |
| `start_chris` | `@title,NEWGAME_CHRIS` | Chris, Original |
| `start_arrange` | `@title,NEWGAME_ARRANGE` | Jill, Arrange (alternate costume, upgraded handgun) |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Wikipedia, Resident Evil (1996 video game) | https://en.wikipedia.org/wiki/Resident_Evil_(1996_video_game) | release dates, version differences, inventory sizes, partners | 2026-11-28 |
| PSX Data Center, SLUS-00747 | https://psxdatacenter.com/games/U/R/SLUS-00747.html | release identity (search snippet only) | 2026-11-28 |
| SuperCheats GameShark list (search snippet; site not reachable) | https://www.supercheats.com/playstation/residentevildirectorscutcheats.htm | health codes 800C51AC / 800C867E | 2026-11-28 |
| GameFAQs cheats (search snippet; site refuses automated access, 403) | https://gamefaqs.gamespot.com/ps/198462-resident-evil-directors-cut/cheats | unlock and costume tips (source) | 2026-11-28 |
| Official manual (Director's Cut, English, 10 pages; the Dual Shock Ver. has the same game and menus) | https://secure.cdn.us.playstation.com/manuals/classic/games/resident-evil-directors-cut-manual-en.pdf | names of controls (GET READY, DASH), status screen (USE/EQUIP, CHECK, COMBN, MAP/FILE/RADIO), item boxes, modes, reset, characters | 2026-11-29 |
| Unavailable: GameFAQs FAQs (403), TCRF (403), StrategyWiki (403), gamehacking.org (403); almarsguides.com not allowed in the network | - | - | 2026-11-28 |

## Open questions
- Rate of fire: how many frames between two shots (a second `r1+cross` 20 frames after the first did not fire).
- Where the real player position lives (800C5190/94 are copies: a poke does not move Jill); a clean warp needs it
  or the door record's coordinates.
- What 800C867E (second health code) is: max HP or a copy.
- The door record address 8014AC2C is from one route; whether room scripts load at a fixed address.
- Icons of poked items: which table the status screen draws from.
- A debug menu or room jump code for this version (TCRF unreachable).
