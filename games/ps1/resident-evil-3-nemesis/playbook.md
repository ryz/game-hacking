# Resident Evil 3: Nemesis - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `python3 tools/play.py start resident-evil-3-nemesis --name re3 --route @start` (Jill, HARD MODE,
  burning alley R10D, first control). Needs `rom/resident-evil-3-nemesis.chd` and `rom/bios/scph5501.bin`
  (`vault.py pull`). ~400 frames/s. Run `preview.py`/`shoot.py` with `--jobs 2`, one run at a time.
- **State (2026-11-29, capture):** `start` 41 shots (power-on to the first save, played) and `main` 70 shots
  published and verified from an empty cache. Save `saves/01_first_save.sav` (slot 1 "Warehouse").
- **Checkpoints:** `title`, `start`, `start_easy`, `live_selection_1`; honest start chain `s_warehouse` (warehouse
  after Dario's container scene), `s_office` (warehouse office R100), `s_saved` (first save made, 2 ribbons left).
- **Honest route out of the start alley (no door record: it is a scripted scene):** run -x down the alley
  (`square+up:500`), cross at the dumpster climbs it, run on (`square+up:200`), cross: the zombie-crowd scene, the
  door, Jill's monologue and Dario's scene play by themselves (~5600 frames); control in R101 (`s_warehouse`).
  Stairs and walkway to the office door: route of `s_office`. Typewriter: stand at (-25110,-21190) facing +z
  (angle ~3008); Ink Ribbons x3 just left of it at x ~ -25950. Route of `s_saved`.
- **Warp (clean in about 130 of 157 rooms):** `@start,WARP:<36 hex>` (ladders: `WARPL`); every room in
  `tools/warps.txt`. Rooms place their own creatures by stage, whatever the story.
- **Creatures by warp (verified, `main` routes):** zombies `w121` (bar door, best for fire/blood/grab), `w718`
  (street, blood + falling), `w40e` (park jetty); dogs `w202`; crows `w40d` (perched); Hunters `w61e`, `w621`,
  `w714`; Drain Deimos `w60e`; Brain Sucker `w713`; Nemesis `w620` (grabs Jill at once), `w110` (gate film).
  Not seen after a warp: Grave Digger, Carlos (story-gated).
- **Action recipes:** fire = `r1:30,r1+cross:6,r1:1*6` (muzzle flash on that frame); later shots
  `r1:24,r1+cross:6,r1:1*6`. Death by zombies: `@start,WARP:<w121>,poke:800CCC90=1400,w9*72` (Jill sinks), `w9*110` YOU DIED.
  Condition: HP 38 Caution, 16 Danger (Jill walks bent over). Hold HP `gs:800CCC90 00C8`.
- **Item box:** RAM 800D21DC, 4 bytes per item (id, count, 0, 0); Jill's box starts with a Knife. Poke the
  entries after the knife from `@s_saved`, open the box (`left:28,up:50,cross,w120`) and take items out: they
  then show on the status screen (slot pokes at 800D2134 do not). Combine: route of `system_reloading_tool`.
- **Navigation:** `tools/nav.py SESSION X Z [run]` (fixed 2026-11-29: left LOWERS the angle ~34 a frame; forward =
  (cos a, -sin a)). Turns overshoot a little: read the angle back and correct.
- **Traps:**
  - The title falls into an attract demo ~1500 frames after `@title`; the cursor starts on LOAD GAME.
  - At `@start` zombies grab Jill within ~100 frames; the honest route takes one bite (HP 200 -> 140).
  - After an item prompt the first cross can be swallowed: `cross,w90` twice (see `s_saved`).
  - LOAD GAME with `sav:01_first_save`: `TITLE,cross,w300,cross,w600,cross,w600` = the "I will survive" text, then
    the office ~800 frames later.
  - Status screen, title and most rooms never settle: end routes with `!` or fixed waits.
- **Open:** dodge timing, Carlos' section, Grave Digger, later live selections, Mercenaries and epilogues (need a
  cleared save), the Sony manual (not on secure.cdn.us.playstation.com under the RE1 naming: 404).

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Resident Evil 3: Nemesis / Biohazard 3: Last Escape (JP) |
| Platform / model used | PlayStation, `ntsc-u`; disc SLUS-00923, volume SLUS_00923, 1 track |
| Release (region, year) | North America, 11 Nov 1999 (JP 22 Sep 1999, EU 21 Feb 2000; Wikipedia) |
| Developer / publisher | Capcom / Capcom (Eidos in PAL regions); director Kazuhiro Aoyama, producer Shinji Mikami |
| Genre | survival horror, fixed pre-rendered camera angles, tank controls |
| Players / save system | 1 player; memory card, typewriters with Ink Ribbons (source; item 81 Ink Ribbon in the game text) |

On-screen (verified): title "RESIDENT EVIL 3 / NEMESIS", "(c) CAPCOM CO., LTD. 1999 (c) CAPCOM U.S.A., INC. 1999
ALL RIGHTS RESERVED". The North American release names the modes HARD MODE / EASY MODE (Heavy/Light elsewhere,
source: general knowledge, not checked).

## Boot sequence
Verified with `preview.py --timeline` (frames from power-on):
- 0-1000 BIOS (Sony, PlayStation logos); ~1800 warning "This game contains scenes of explicit violence and gore.";
  ~2100 Capcom logo; 2400-3300 intro film (Raccoon City, police, "NEMESIS"); title menu from ~3600.
- `TITLE` = `w3700` -> NEW GAME / LOAD GAME / GAME CONFIG, cursor on LOAD GAME. Idle ~1500 frames -> attract
  demo (Jill in Uptown alleys).
- NEW GAME (`left,w30,cross`) -> HARD MODE / EASY MODE (cursor on HARD; `right` then wait 60 for EASY: the
  labels fade between choices) -> opening films: Raccoon City streets (Grady's Inn, Umbrella logo), Jill in her
  apartment, the outbreak (police versus zombies, helicopter), Jill's escape. Cross/triangle/circle skip one film
  part each, select skips faster; start does not skip. `mash:select:600` reaches the caption "This is my last
  chance for survival... / This is my, last escape..." and the in-engine scene (Jill climbs off a car in the
  burning alley); control ~1070 frames after the mash.
- `NEWGAME` = `left,w30,cross,w100,cross,w400,mash:select:600,w1070`; `NEWGAME_EASY` adds `right,w60` on the mode
  menu. Both run as one `do` from `@title` (preview from the checkpoint, inventory peeked).
- Start inventory (RAM + status screen): HARD 03 Hand Gun 15, 82 Reloading Tool, 83 Game Inst. A, 84 Game Inst. B;
  EASY 0F Assault Rifle 100 (equipped), 82, 83, 84, 2A F. Aid Box x3. HP 200 in both.

## Controls
Default KEY CONFIG TYPE A as the game shows it (verified on screen: `options_keyconfig`).

| Context | Button | Action | Status |
|---|---|---|---|
| Title / menus | left / right, cross | move, confirm | verified |
| Field | up / down | walk forward (~39 units a frame) / back | verified |
| | left / right | turn (~24 of 4096 a frame; right lowers the angle) | verified |
| | square + up | run | verified |
| | down + square | quick 180-degree turn (angle +0x800 in ~20 frames) | verified |
| | R1 (hold) | aim at enemies ("AIM (ENEMY)"); R2 "AIM (ALL)" | R1 verified; R2 source (config screen) |
| | R1 + cross | fire: `r1:30,r1+cross:8` (Hand Gun 15 -> 14) | verified |
| | up / down + R1 | upper / lower attack | source (config screen) |
| | R1 or cross at the moment an enemy attacks | dodge (not when badly hurt) | source (search snippets of the manuals) |
| | cross | action: doors, check, pick up; "Yes" on prompts | verified (doors, ladder prompt) |
| | circle | status screen (EXIT / FILE / MAP, items, condition ECG) | verified |
| | L2 | map ("POLICE STATION 1F", visited rooms only) | verified |
| | L1 | CHANGE AIM | source (config screen) |
| | triangle | cancel / close | verified |
| | start | pause ("Paused") | verified |
| | select | GAME CONFIG (KEY CONFIG, VIBRATION, SOUND, MONITOR ADJUST, RESET, EXIT) | verified |

Input timing: default press (hold 8, wait 40) works in menus and play; the mode menu needs `w60` after `right`.

## Game structure
- Disc stages (room files `CD_DATA/STAGEn/Rsrr.ARD`; RAM stage = n-1), from the warp survey (verified pictures):
  1 Uptown alleys, warehouse, bar, bookshop, R.P.D. (police station); 2 Downtown: streets, city hall square,
  tram, gas station, sewer; 3 clock tower; 4 hospital (B3 lab with the vaccine tank) and park (fountain, pond
  with crows, cabin); 5 dead factory; 6 Uptown later (new creatures); 7 Downtown later. Story order (source,
  Wikipedia + map names in the item list): Uptown, police station, Downtown, clock tower, hospital, park, dead
  factory.
- Nemesis first appears at the R.P.D. gate (R110): film of Nemesis killing Brad, then Nemesis in play, then the
  first live selection "Fight with the monster. / Enter the police station." (verified, `live_selection_1`).
- Characters: Jill (player), Carlos (U.B.C.S.; playable in one section, source), Nicholai, Mikhail, Brad, Dario
  (warehouse); Carlos and Nicholai are seen in warps R701 and R501 (verified pictures).
- Mercenaries - Operation Mad Jackal: unlocked by clearing the game (source, Wikipedia); a timed run through the
  city as a mercenary. Not reachable here without a cleared save (GameFAQs saves unreachable): open.
- Epilogues and costumes: unlocked by clears and rank (source); open.

## Shot plan
Done 2026-11-29: `start` 41 and `main` 70 shots (sets in `shots/`; plan lines below kept as history).
Originally 41 lines with previewed routes in `shots.txt` (sheet `work/preview/ps1/resident-evil-3-nemesis/plan.png`):
boot 2, title 1, menu 1, options 2, cutscene 6, gameplay 1 + 14 `env_*`, battle 7, boss 1, system 1 (live
selection), inventory 2, map 1, dialogue 1 (ladder prompt), gameover 1.
Still needed (capture): typewriter save and item box (R100 warehouse office, R300 clock-tower chapel), gunpowder
and the Reloading Tool combining (status screen COMBINE; items via the item box), quick turn and dodge as clips,
muzzle flash and blood frames (`?` marks every 2-6 frames as in RE1), more Nemesis encounters, Carlos, the file
screen, the second live selection, the hospital Hunters and the park/clock-tower creatures, the ending (not
reachable), Mercenaries (needs a clear).

## Strategy and walkthrough notes
- Cataloguing: warp to the room you need (`tools/warps.txt`), hold HP with `gs:800CCC90 00C8` (realistic
  values: HP shows only as Fine/Caution/Danger on the ECG).
- The start alley: Jill faces -x; zombies come from the burning door ahead within 100 frames. The alley continues
  behind the camera (quick turn and run: new camera with graffiti, more zombies). The honest route out of R10D was
  not found (the room has no real door record: its exit is set by script): for the `start` set, play it with the
  HP hold and look for the exit by camera views.
- Nemesis at the gate: `@start,WARP:<w110>,w1800` then fire (`r1:30,r1+cross:8`) for an action shot; `@live_selection_1` then
  cross (fight) or down,cross (police station).

## Naming
None: the characters are fixed; the owner's naming rule does not apply.

## Shortcuts
| What | How | Source | Status |
|---|---|---|---|
| Hold HP | `gs:800CCC90 00C8` | GameShark list (almarsguides via search snippet; site not reachable) | verified address (HP 200 = 0xC8) |
| Room warp | `@start,WARP:<hex>` / `WARPL:<hex>` (tools/warps.txt) | room files on the disc | verified: about 130 rooms clean, ladder rooms with WARPL |
| First Nemesis, live selection | `boss_nemesis_first` route, `@live_selection_1` | warp + timeline | verified |
| Skip films | select during the opening (`mash:select:600`) | play | verified |
| Skip all FMVs | `80083456 3C00` | GameShark list (search snippet) | not tried |
| Item slot counts | `300D2135 0063` (slot 1 count) | same | address verified (inventory 800D2134) |
| Hyper mode | `800D454C 0002` | same | not tried |
| Debug menu / Mercenaries unlock | none found (TCRF 403) | - | open |

### Saves (rom/saves/resident-evil-3-nemesis/, never committed)
None: GameFAQs (saves) answers 403 to automated access. No in-game save made yet (`01_start` export left to the
capture run: the first typewriter is in R100, the warehouse office).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 800CCC90 | 2 | HP (200 full); 800CCC92 max HP 200 | GameShark address, verified (bites 200 -> 140 -> 80) |
| 800CCC4C / 50 / 54 | 4 each | X / Y / Z (signed); copies at 800CCC58 (short), 800CCBF8, 800CCC04: pokes are overwritten | dump diff while walking |
| 800CCC32 | 2 | facing angle (low 12 bits) | dump diff; quick turn +0x800 |
| 800D1F76 | 1 | stage 0-6 | warp survey (157 rooms) |
| 800D1F78 | 1 | room | dump diff across a door, survey |
| 800D1F7A | 1 | camera | survey |
| 800D1F7C | 1 | previous room | dump diff |
| 800D2134 | 4 x 10 | inventory slots: item id, count, flags, 0 (Hand Gun 03 0F 01) | status screen against RAM |
| 800D21DC | 4 x N | item box: item id, count, 0, 0 (Knife at the start); Carlos' inventory and box sit 0x140 higher (800D2274, 800D231C) | box screen, verified by pokes and take-out |
| 8011A708 | - | room file (RDT) load address (same in R10D and R100; WARP relies on it) | RAM search for the disc file |
| 8011CFAA | 32 | R10D dummy door record (zero box on the disc); `WARP` writes it | RAM search; AOT pointer at 800CC890 = record + 2 |

### Item ids (game text in SLUS_009.23, encoding byte = ASCII - 36; ids checked: 03, 0F, 2A, 82, 83, 84)
01 Knife, 02 Merc's Handgun, 03 Hand Gun, 04 Shotgun, 05 Magnum, 06-09 G. Launcher (loads), 0A R. Launcher, 0B
Gatling Gun, 0C Mine Thrower, 0D EAGLE 6.0, 0E-0F Assault Rifle, 10 Western Custom, 11 SIGPRO E, 12 M92F E, 13
Benelli M3S E, 14 M. Thrower E, 15 H. Gun Bullets, 16 Magnum Bullets, 17 Shotgun Shells, 18 Grenade Rounds, 19
Flame Rounds, 1A Acid Rounds, 1B Freeze Rounds, 1C M.T. Rounds, 1D A.R. Bullets, 1E H.G. Bullets E, 1F S.G.
Shell E, 20 F. Aid Spray, 21 Green Herb, 22 Blue Herb, 23 Red Herb, 24-29 Mixed Herb, 2A F. Aid Box, 2B Crank,
2F S.T.A.R.S. Card (name in a special glyph), 31 Battery, 32 Fire Hook, 33 Power Cable, 34 Fuse, 36 Oil Additive,
37 Card Case, 39 Machine Oil, 3A Mixed Oil, 3C Wrench, 3D Iron Pipe, 3F Fire Hose, 40 Tape Recorder, 41 Lighter
Oil, 42-43 Lighter, 44 Green Gem, 45 Blue Gem, 46 Amber Ball, 47 Obsidian Ball, 48 Crystal Ball, 4C Gold Gear, 4D
Silver Gear, 4E Chronos Gear, 4F Bronze Book, 50 Bronze Compass, 51 Vaccine Medium, 52 Vaccine Base, 55 Vaccine,
58 Medium Base, 59-5A EAGLE Parts A/B, 5B-5C M37 Parts A/B, 5E Chronos Chain, 5F Rusted Crank, 60 Card Key, 61
Gun Powder A, 62 B, 63 C, 64 AA, 65 BB, 66 AC, 67 BC, 68 CC, 69 AAA, 6A AAB, 6B BBA, 6C BBB, 6D CCC, 6E Inf.
Bullets, 6F Water Sample, 70 System Disk, 71 Dummy Key, 72 Lockpick, 73 Warehouse Key, 74 Sickroom Key, 75 Emblem
Key, 77-78 Clock T. Key, 79 Chronos Key, 7B-7D Park Key, 7E-7F Facility Key, 80 Boutique Key, 81 Ink Ribbon, 82
Reloading Tool, 83-84 Game Inst. A/B, 85-A3 files (Dario's Memo ... Jill's Diary), A4-AA maps (Uptown, Downtown,
Clock Tower, Park, Dead Factory, Police Station, Hospital), B0 Backdoor Key, B2 S.T.A.R.S. Key, B3 Empty Lighter,
B4 Sapphire, B5 Emerald, B6 Rust Hex Crank, B8 Graveyard Key, BB Book of Wisdom, BC Future Compass, BD Square
Crank, BE Bezel Key, BF Winder Key, C0 Main Gate Key, C1 Rear Gate Key. Unnamed ids read "BOTU" (unused).

## Room data (verified 2026-11-29)
`chdman extractcd -i rom/resident-evil-3-nemesis.chd -o work/disc/re3/re3.cue -ob work/disc/re3/re3.bin`, then
`python3 tools/disc_extract.py x work/disc/re3/x .ARD` (game tools/; `RE3_BIN` env sets the image). Each
`Rsrr.ARD` is an archive; the room file (RDT) is entry 9 (type with low 16 bits 0). RDT: 8-byte header, 23
offsets; [16] = script. Doors are opcode 0x61 (32 bytes) and 0x62 (40 bytes, four corner points), RE2's
layout (`tools/rdt_scan.py` docstring). `tools/rdt_doorwarp.py DIR [ROOM]` prints WARP arguments. Enemy
placement records are not decoded yet (0x70 records are 16-byte positions, not enemies). R10D (start) has no
real door; nothing leads into it.

## Emulation notes
- `ntsc-u`, BIOS SCPH-5501; 320x240 for everything after the BIOS (films letterboxed). Deterministic:
  cachecheck: all checkpoints reproduce.
- Memory: see Read first. preview workers leak per route; batches of 30-40.

## Checkpoints
| Name | Route | Purpose |
|---|---|---|
| `title` | `pow,TITLE` | title menu |
| `start` / `start_easy` | `@title,NEWGAME` / `NEWGAME_EASY` | first control, HARD / EASY |
| `live_selection_1` | `@start,WARP:<w110>,w600,w300*6` | first live selection on screen |
| `s_warehouse` / `s_office` / `s_saved` | played from `@start` (checkpoints.txt) | start set: warehouse, office, first save made |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Wikipedia, Resident Evil 3: Nemesis | https://en.wikipedia.org/wiki/Resident_Evil_3:_Nemesis | release dates, staff, Mercenaries unlock, characters, live choices, dodge | 2026-11-29 |
| almarsguides GameShark lists (search snippets only; host not in the allowed list) | https://almarsguides.com/retro/walkthroughs/PS1/Games/ResidentEvil3Nemesis/Gameshark/MiscCodes | HP 800CCC90, skip FMV, hyper mode, slot counts | 2026-11-29 |
| Search snippets (StrategyWiki controls, Dreamcast manual text on archive.org) | https://strategywiki.org/wiki/Resident_Evil_3:_Nemesis/Controls | dodge and quick turn description | 2026-11-29 |
| Game text (SLUS_009.23) | - | item names | 2026-11-29 |
| Unavailable: Sony manual host (secure.cdn.us.playstation.com does not resolve here), GameFAQs (403), TCRF (403), StrategyWiki (403), residentevil.fandom.com (not allowed), archive.org downloads (dn* host) | - | - | 2026-11-29 |

## Open questions
- ~~The R10D exit in honest play~~: climb the dumpster at the alley end (cross) and walk on; the rest is a scene.
- Dodge timing in frames; gunpowder combining through the status screen; how to get poked items onto the status
  screen (item box, as in RE1?).
- Enemy placement opcode and the story flags that decide which creatures a room shows.
- Black warp targets: R101, R114, R118, R20C, R20F, R211, R214, R312, R316, R507-R509, R50C, R50D, R600, R700,
  R708, R70C (most likely scenes or dark rooms; try `w600` more); R700 did not trigger at all.
- Where the save rooms are besides R100 and R300.
