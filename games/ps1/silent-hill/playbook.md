# Silent Hill - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `python3 tools/play.py start silent-hill --name silent-hill --route @cafe_knife` (cafe, all items) or
  `@town_street` (Old Silent Hill streets, control). Needs `rom/silent-hill.chd`, `rom/bios/scph5501.bin`. ~400
  frames/s; the whole chain from power-on builds in ~5 min. `--jobs 2`, one PS1 run at a time.
- **Sets (2026-12-02):** `start` 35 shots (power-on to the first save, honest), `main` 98 shots (48 + school,
  Otherworld school, Split Head, dogs, flashlight off/on); both verified.
- **Checkpoint chain (honest: real turns and walks, no pokes, up to `cafe_radio`):** `title` -> `start` ->
  `chase` -> `alley_entry` -> `alley_gate` -> `alley_dark` -> `alley_lighter` -> `alley_corpse` -> `cafe_wake` ->
  `cafe_gun` -> `cafe` -> `cafe_counter` (drink, flashlight) -> `cafe_map` -> `cafe_saved` (first save) ->
  `cafe_knife` (drink, knife) -> `cafe_door` (radio scene starts) -> `cafe_fight` -> `cafe_armed` (handgun
  equipped) -> `cafe_killed` (8 hits) -> `cafe_radio` -> `town_cafe` (door reached by a position poke, see
  traps) -> `town` -> `town_street`. `continue` = CONTINUE from `saves/01_first_save.sav`.
- **Steering (2026-12-02):** the shared `python3 tools/walk.py silent-hill go ROUTE "go X Z; face ANG; t TOKENS"`
  (game.json "walk"; `map ROUTE --act [--poke]` surveys an area) replaces the game's own nav.py/explore.py, which
  stay for reference. Checked from @start: a route it prints replays to the same position and heading.
- **Old steering helpers:** `games/ps1/silent-hill/tools/nav.py ROUTE "go X Z; face ANG; t TOKENS"` plays a plan with
  real turns and walks and prints the tokens (x/z in game units; heading hex, 0 north +z, 400 east, left lowers
  it; ~30-34 units per frame of turning). `tools/steer.py CP` converts a checkpoint that pokes the heading.
  Walking (`up`) is slow (~0.008 units a frame); run (`square+up`) for anything over half a unit.
- **Weapons must be equipped:** select, right (Handgun), cross, cross (Equip), select. Then `r2>cross:20` fires
  (R2 held aims at the creature), `r2:30` between shots. Air Screamer health at 800BA210 (NPC 0, Q19.12).
- **Story gates (decompilation, verified):** the cafe door starts the Air Screamer scene only when knife AND map
  are taken; the first cross at the door often does nothing: `up:12,w10,cross,w90` again. The radio is taken
  facing north (heading 0) at x 2.38, z 273.4 after the kill; the door then leads to Old Silent Hill.
- **Cheats (verified):** health `poke:800BA0BC=00400600` (100.0 = 0x64000); 0 = instant death (game over at
  +510 frames, TIPS +750, title after). All maps `poke:800BCB98=ffff`; map markings `poke:800BCC08=ffff`.
- **Traps:** title, field and menus never settle: end routes with `!`. After a message or menu the first turn
  presses are ignored (nav.py waits). The Air Screamer's body blocks the window aisle after the fight: the route
  to the door pokes `POS:66160000:00d81000` (x 1.4, z 269.5). Entering the town plays a map-marking scene
  (~600 frames) before control (`town_street`). Item screen and maps are 320x480.
- **Warps (2026-12-02):** `tools/mksave.py` writes a memory card whose save puts Harry in any map at any spot
  (map index, x/z, heading, flags, items; checksum fixed); `sav:NAME,TITLE,CONTINUE,w300,!` loads it through the
  game's own CONTINUE: area, creatures and lighting as the game sets them up. Saves are listed in
  `tools/warps.txt` (`mksave.py --table` rewrites `saves/`). Maps: 3 school 1F, 4 school 2F, 5 Otherworld school
  1F, 6 Otherworld 2F/roof, 8 Split Head, 10 Old Silent Hill (all 43: decompilation `include/bodyprog/map/map.h`).
  Checkpoints `school`, `otherworld_school`, `school_boss`, `town_dogs`. Pick x/z from the decompilation's
  `src/maps/mapN_sNN/chara_spawns.h` (creatures) and `map_points.h` (doors, objects): open ground there; a spot
  over a building puts Harry on its roof (y -6, out of view). New save = a line in `warps.txt`, then preview.
- **Examine = stand on the map point:** cross works right after CONTINUE (`w600,cross,w60`) only with Harry
  exactly on the event's map point (map_events.c -> mapPointIdx -> map_points.h) and facing the object; one unit
  off, nothing. Lists: `games/ps1/silent-hill/tools/events.py mapN_sNN`.
- **Creatures:** Old Silent Hill spawns nothing until flag 146 (scene outside the cafe); dogs then appear at
  the spawn points (RAM 800F1CAC: 3 tables x 2 groups x 16 x 12 bytes; group 1 = dogs). Grey Children spawn
  in both schools on load. Split Head: in `boss`, after `w800` walk back (`down:90`): it rises at +60..+110.
- **Flashlight:** circle toggles it (verified); the item ring shows On/Off. Radio static is sound only.
- **Open:** Creepers (not at their spawn points; Larval Stalker: `s1_larval`, +360 frames), the Split Head kill, later areas (any map
  is one warp save away), knife/pipe attacks, the Status tab (health colours), Controller Config.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Silent Hill / サイレントヒル (Japan) |
| Platform / model used | PlayStation, `ntsc-u`; disc SLUS-00707, 1 track, boot `SLUS_007.07` |
| Release (region, year) | North America 23 Feb 1999 (JP 4 Mar 1999, EU 16 Jul 1999; Wikipedia) |
| Developer / publisher | Konami Computer Entertainment Tokyo ("Team Silent") / Konami; director Keiichiro Toyama |
| Genre | survival horror, real-time 3D, third person, tank controls, fog and darkness |
| Players / save system | 1 player; memory card, save at notebooks (save points) (source: general knowledge) |

On screen (verified): "(c)1999 KONAMI COMPUTER ENTERTAINMENT TOKYO ALL RIGHTS RESERVED." on the title; logos
Sony, PlayStation (SCEA), content warning "There are violent and disturbing images in this game.", KONAMI, KCET.

## Boot sequence
Verified with `preview.py --timeline` (frames from power-on):
- 0-1000 BIOS logos; ~1000-1400 warning; ~1440 KONAMI; ~1740 KCET; ~2000 "The fear of blood tends to create
  fear for the flesh."; then the opening film (Harry, Cheryl, Dahlia, Kaufmann, Cybil, Lisa, Alessa...).
- `TITLE` = `w2400,start,w300`: Start skips the film -> title "SILENT HILL", menu `"START"` / `OPTION` (a fresh
  card: no LOAD/CONTINUE). The background (light behind the window) moves: never settles.
- Start on START -> EASY / "NORMAL" / HARD, cursor on NORMAL; Start -> film: Harry in the crashed Jeep, wakes,
  the passenger door open, Cheryl gone; in-engine: Harry walking on the foggy street ("Cheryl. Where could you
  be?", "It's strange...", "It's quiet. Too quiet.", "This place is like a ghost town.", "Cheryl.").
- `NEWGAME` = `start,w60,start,w3400` (NORMAL), `NEWGAME_EASY` / `NEWGAME_HARD` (up/down on the difficulty
  menu; not previewed). Ends on first control, Harry on Bachman Rd facing south (angle 0x0800).

## Controls
Default controller config (Controller Config screen not yet read; table from sources, checked in play where marked).

| Context | Button | Action | Status |
|---|---|---|---|
| Title | Start | skip film; START / OPTION; difficulty | verified |
| Title | cross | does not skip the film (it plays on) | verified |
| Field | up / down | walk forward / backward (tank) | verified |
| Field | left / right | turn (~30 angle units a frame; left lowers the angle) | verified |
| Field | square (hold) + direction | run | verified |
| Field | L1 / R1 (hold) | sidestep left / right | verified |
| Field | L2 (hold) | search view: camera behind Harry | verified |
| Field | R2 (hold) | ready the weapon (one must be equipped from the item ring); cross fires while held | verified (`r2>cross:20`) |
| Field | cross | examine / take / open doors and gates; advance text | verified |
| Field | circle | flashlight on/off (once found) | source (no effect before the flashlight) |
| Field | triangle | map ("I don't have the map for this place." without one) | verified |
| Field | select | inventory / status screen (Status, Equipment, Command; Option, Exit, Map) | verified |
| Field | start | pause | verified (frame dims nothing visible; holds the picture) |
| Options | L1+L2+R1+R2 together | EXTRA OPTIONS (Weapon Control, Blood Color, View Control, Retreat Turn, Walk/Run Control, Auto Aiming) | verified (`l1+l2+r1+r2:10`) |
| Prompts | cross | Yes (cursor starts on Yes) | verified |

Input timing: default press (hold 8, wait 40) works in menus. Text is typed: one `cross,w90` per page.

## Game structure
- Opening (MAP0, overlay 0): Bachman Rd -> chase Cheryl -> garage lot behind the shops between Levin St and
  Bachman Rd south of Finney St -> iron gate -> second alley -> door -> the alley turns dark (lighter) ->
  dead end with the corpse on the barbed-wire fence -> Grey Children attack, Harry dies (scripted) -> wakes in
  Cafe 5to2 (overlay 1, room 0x24) with Cybil Bennett, who gives him the handgun and leaves.
- Cafe (verified): on the counter a Health drink, the Flashlight, the Residential area map and the save notebook;
  on the table by the window a Health drink and the Kitchen knife (each: cross, then Yes). (source:) the radio
  and the Air Screamer through the window when Harry tries to leave.
- Then (source): Old Silent Hill streets -> the alley with Cheryl's sketchbook ("To School") -> Midwich
  Elementary School (boss: a giant lizard, "Split Head") -> Balkan Church,
  Alchemilla Hospital, Central Silent Hill, Resort area, Nowhere; endings Bad, Bad+, Good, Good+, UFO.
- Town map (verified with the map cheat): FINNEY St, MATHESON St, BLOCH St, BRADBURY St; MIDWICH St, LEVIN St,
  BACHMAN Rd, ELLROY St; CAFE 5to2 on Bachman between Finney and Matheson; Midwich Elementary School SW;
  Balkan Church, Gas Station, Bridge Control Room; "to Central Silent Hill" east.

## Shot plan
Done 2026-12-01: everything below except the items marked open (see `shots/main/index.md`, `shots/start/index.md`).
Open: `system_health_states` (pokes did not change the ring picture), `battle_knife`. Done 2026-12-02:
flashlight off/on, dogs, Midwich school (fog and Otherworld), Split Head (see the four targets below).
Main set targets (ids, category, how to reach). Routes go into `shots.txt` (plan lines are there as comments).
- [ ] `boot_konami`, `boot_kcet` - boot - power-on `w1500` / `w1800`
- [ ] `boot_warning` - boot - content warning ~`w1150`
- [ ] `cutscene_intro_film` - cutscene - opening film frame `w3400..w6400`
- [ ] `title_screen` - title - `@title`
- [ ] `menu_difficulty` - menu - `@title,start,w60`
- [ ] `options_main` - options - `@title,OPTIONS`
- [ ] `options_extra` - options - `@title,OPTIONS,EXTRA`
- [ ] `cutscene_crash_jeep` - cutscene - `@title,start,w60,start,w900` (Harry in the Jeep)
- [ ] `env_bachman_fog` - gameplay - `@start` plain street view
- [ ] `cutscene_cheryl_fmv` - cutscene - `@start,square+up:200,w1060`
- [ ] `env_garage_lot` - gameplay - `@alley_entry` / along the alley
- [ ] `gameplay_alley_gate` - gameplay - `@alley_gate` (blood on the ground)
- [ ] `gameplay_dark_lighter` - gameplay - `@alley_lighter`
- [ ] `cutscene_corpse_fence` - cutscene - `@alley_corpse`
- [ ] `cutscene_cafe_wake` / `dialogue_cybil` - dialogue - `@cafe_wake`, `@cafe_gun`
- [ ] `hud_none` / `inventory_status` - inventory - `@cafe,select,w90` (no HUD in the field: the status screen is the HUD)
- [ ] `inventory_items` - inventory - `@cafe_items,select,...` (flashlight, knife, health drink)
- [ ] `system_pickup_prompt` - system - "There is a Flashlight. Take it?" (route of `cafe_items` cut at the prompt)
- [ ] `map_town` - map - `poke:800BCB98=ffff,triangle` (Old Silent Hill map), with markings `800BCC08`
- [ ] `system_no_map` - system - `@start,triangle` ("I don't have the map for this place.")
- [x] `system_flashlight_off`, `system_flashlight_off_creature`, `gameplay_dark_lobby` - flashlight off/on in the dark (circle)
- [x] school (fog): `env_school_*`, `gameplay_clock_tower`, `system_tower_locked`, `system_piano_keys`, `system_hand_statue`,
  `system_take_chemical`, `battle_school_*`, `map_school` (warp saves `s1_*`, `s2_*`)
- [x] Otherworld school: `env_otherworld_*`, `gameplay_otherworld_*`, `cutscene_phone*`, `system_book_lizard`,
  `battle_grey_child*`, `gameover_tips_surrounded`; boss `boss_fire_pit`, `boss_split_head_*` (warp saves `a1_*`, `a2_*`, `boss`)
- [x] dogs: `battle_dog_*` (warp saves `t_dog_yard`, `t_dog_bite`); `gameplay_air_screamer_perched`
- [x] Larval Stalker `battle_larval_stalker`; classroom `env_school_classroom`
- [ ] Creeper, Split Head's death, the radio On in a creature room (sound only)
- [ ] `system_health_states` - inventory - status portrait at full / orange / red (poke 800BA0BC)
- [ ] `battle_air_screamer`, `battle_knife`, `battle_handgun` - battle - after the cafe (open)
- [ ] `gameover_death` - gameover - poke health 0 during a fight (open)
- [ ] `save_notebook` - save - the cafe save point: route of `cafe_saved` cut after the second cross (save screen)
- [ ] `menu_title_continue` - menu - `sav:01_first_save,TITLE` (LOAD / CONTINUE / START / OPTION)
- [ ] `env_*` - gameplay - several plain views: Bachman Rd, garage lot, second alley, dark alley, cafe interior
Start set (`start`, played in order): 01 sony ... title, difficulty, crash film, first control, footsteps,
Cheryl film, garage lot, gate, darker, lighter, corpse, cafe wake, Cybil, gun, cafe control, items, first save.

## Strategy and walkthrough notes
- Critical path to the cafe is the checkpoint chain above (all scripted except the gate and the door).
- The death in the alley is scripted: health falls to 0 and the game moves on to the cafe by itself.
- Health 100.0 at start (Q19.12 0x64000). The status portrait turns orange around 48 and red/dark below ~16.

## Naming
No names to enter.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Infinite health | `gs:300BA0BD 0040` + `gs:800BA0BE 0006` (= 100.0 at 800BA0BC) | psxdatacenter / Almar's Guides (via search result text) | address verified by poke |
| Have map | `poke:800BCB98=0200` (single map) / `=ffff` (all) | Almar's Guides CodeBreaker list (search result text) | verified (map screen) |
| Map markings | `poke:800BCC08=ffff` | same | verified (red marks on the map) |
| Extra Options | L1+L2+R1+R2 on the Options screen | general knowledge | verified |
| Debug menu / level select | none found | TCRF (403) | unavailable |

### Saves (rom/saves/silent-hill/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| none | GameFAQs refused automated access (403) | | | |

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 800BA00C | 0x154? | Harry's character record (the next record, an NPC, at 800BA160) | inferred from the fields below |
| 800BA024 / 800BA028 / 800BA02C | 4 each | x / y / z, Q19.12; +z north, +x east; y negative = up | diff while walking; poke moves Harry (verified) |
| 800BA032 (copy 800BA036) | 2 | heading 0-0FFF: 0 north (+z), 0400 east, 0800 south, 0C00 west | verified (turn and poke) |
| 800BA0BC | 4 | health, Q19.12 (100.0 = 00064000) | GameShark code; poke changes the status portrait (verified) |
| 800BCA34 | 40 x 4 | inventory slots: id, count, ?, ? (FF = empty). Ids seen: A0 Handgun (count 15), 80 Kitchen knife, 20 Health drink, E0 Flashlight | verified in play |
| 800BCAD8 | 1 | map overlay (0 opening streets, 1 cafe) | RAM (changes at the cafe) |
| 800BCADA | 2 | save count (1 after the first save) | RAM (changes when saving) |
| 800BCAD9 | 1 | room/area index (03 start street, 08 chase, 1A garage lot, 16 second alley, 24 cafe) | RAM |
| 800BCADF | 1 | inventory slot count (8 at start) | inferred |
| 800BCB98 | 4 | maps owned (bit field) | code + verified |
| 800BCB9C | 4+ | event flags (bits set one by one along the opening: 0x2 start ... 0x01F7FFFE at the corpse) | RAM, `explore.py` |
| 800BCC08 | 2+ | map markings | code + verified |
| 800BCC74 | 4 | health copy kept in the save block | RAM |
| 800B9FC0 | | g_SysWork (decompilation): player record at +0x4C (800BA00C), NPC records from +0x1A0 (800BA160), 0x128 bytes each | decomp, health offset verified |
| 800BA210 | 4 | NPC 0 health, Q19.12 (Air Screamer 477.9 = 0x1DE444; handgun hit ~105) | decomp + RAM (falls with hits) |
| 800BCA34 + | | savegame block (decompilation `s_Savegame`): +0xA4 mapIdx, +0xA5 room, +0xAA equipped weapon (A0 handgun), +0x164 maps, +0x168 event flags (flag n = bit n%32 of word n/32) | decomp, equipped byte verified |
| 800F1CAC | 3 x 32 x 12 | Old Silent Hill (map 10) spawn tables, s_SpawnInfo {x, chara, rot, flags, difficulty, z}; table by zone flags 172-174, group 0 Air Screamers, group 1 dogs | decomp map2_s00.c + dump |
| 800BCAE0 | 4 | item toggles (save +AC): bit 0 radio on, bit 1 flashlight off | decomp |
| 800BCC78 / 800BCC80 | 4 each | saved x / z (save +244 / +24C), heading +248 | decomp, used by mksave.py |
| 800BCBA0 | 4 | event flags 32-63: 35 knife, 36 flashlight, 37 radio, 38 map, 43 knife+map, 45/50/52 Air Screamer scene, 48 Air Screamer died, 51 its death scene played | decomp, each seen set in play |

## Emulation notes
- 320x240 in the field and films; the status/inventory screen and the map are drawn in a narrower mode (the
  preview tiles are half width): check the native frame size before cropping.
- Nothing in the field settles (snow particles, noise filter): end checkpoints with `!` (they do).
- The opening chain is deterministic; all checkpoints are fixed waits and poked headings, no luck involved yet.

## Checkpoints
See `checkpoints.txt` (24, all checked with `cachecheck.py --flat leaves` 2026-12-01). Since 2026-12-01 headings are turned, not poked; only `town_cafe` pokes a position
(`FACE`, the poke tokens in the explorer routes): steering only, nothing skipped. Scratch checkpoints made while
scouting (not committed): `alley_end`, `alley_sw`.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Wikipedia | https://en.wikipedia.org/wiki/Silent_Hill_(video_game) | release dates, developer, plot of the opening, radio/flashlight/map facts | 2026-12-01 |
| Web search summaries (psxdatacenter, almarsguides CodeBreaker NTSC-U) | https://almarsguides.com/retro/walkthroughs/PS1/Games/SilentHill/CodeBreaker/ | health and map codes (sites themselves not reachable from here) | 2026-12-01 |
| Web search summary (StrategyWiki controls) | https://strategywiki.org/wiki/Silent_Hill/Controls | default controls (page 403) | 2026-12-01 |
| TCRF, GameFAQs, StrategyWiki, gamehacking.org | tcrf.net/Silent_Hill etc. | unavailable (403) | 2026-12-01 |
| silenthillmemories.net, video-games-museum.com, gamerevolution.com | | not allowed in this environment (DNS) | 2026-12-01 |
| shdecompilations/silent-hill-decomp (GitHub) | https://github.com/shdecompilations/silent-hill-decomp | save block layout and checksum, map indexes, event flags, spawn lists, map points (read-only clone outside the repo; no code copied) | 2026-12-02 |

## Open questions
- (2026-12-01, capture) Leaving the cafe: solved (knife + map, door, fight, radio, door). Still open below.
- Leaving the cafe: the radio, the Air Screamer through the window (first fight). `explore.py cafe_saved` found
  no event and no door; try cross at the doors by hand (the two glass doors by the window, `cafe` frame).
- Weapon controls (R2 + cross) and the flashlight toggle are source only.
- Item id table beyond A0/80/20; ammo ids.
- ~~The decomp would give the warp variables~~: done 2026-12-02, warp saves (`tools/mksave.py`).
- Why a few spawn points show no creature (Larval Stalkers are invisible in the fog school? Creepers need a flag?).
