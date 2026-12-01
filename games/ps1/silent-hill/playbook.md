# Silent Hill - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `python3 tools/play.py start silent-hill --route @cafe` (Cafe 5to2, first control after Cybil leaves,
  NORMAL, handgun with 15 rounds). Needs `rom/silent-hill.chd` and `rom/bios/scph5501.bin`. ~400 frames/s; the
  chain power-on -> `cafe` is about 30 000 frames (one `goto` builds it in ~2 min). `--jobs 2`, one run at a time.
- **Checkpoint chain (played, honest except that headings are poked with `FACE`):** `title` -> `start` (Bachman
  Rd) -> `chase` (after the Cheryl film) -> `alley_entry` (garage lot) -> `alley_gate` (through the iron gate) ->
  `alley_dark` (door at the west end: darkness) -> `alley_lighter` (lighter lit) -> `alley_corpse` (corpse on
  the fence; the scripted death follows by itself) -> `cafe_wake` (Cybil dialogue) -> `cafe_gun` (handgun handed
  over) -> `cafe` (control) -> `cafe_counter` (Health drink + Flashlight) -> `cafe_map` (Residential area map)
  -> `cafe_saved` (first save, notebook on the counter). Branch `cafe_knife` (second Health drink + Kitchen knife
  at the window table, from `cafe_counter`). `continue` = CONTINUE from the committed save `01_first_save`.
- **Steering:** tank controls are slow to aim by hand; poke the heading: `FACE:0008` = angle 0x0800 (south),
  `FACE:0004` east (+x), `FACE:000c` west, `FACE:0000` north (+z). Value is the angle little-endian (0-0FFF).
  Then `up:N` (walk) or `square+up:N` (run). Position watch `x`/`z` (Q19.12, 4096 per unit).
- **Explorer:** `python3 games/ps1/silent-hill/tools/explore.py CHECKPOINT [MAXNODES] [CELL] [RUNFRAMES] [--act]`
  maps the reachable floor (ASCII), lists where the event flags change and (with `--act`) where cross picks
  something up; every cell has a replayable route in `work/scout/silent-hill/<out>/cells.txt`. 5-15 min per run.
- **Doors and gates open with cross** while facing them (the alley gate, the alley door): walking in does nothing.
- **Item pickup:** cross (shows "There is a X. Take it?" with Yes/No, cursor on Yes), cross again = take.
  Dialogue pages: `TALK` = `cross,w90` (typewriter text; `mash` is slower).
- **Cheats (verified):** health `poke:800BA0BC=00400600` (100.0 = 0x64000, Q19.12; hold `freeze:` for fights);
  all maps `poke:800BCB98=ffff` (Triangle shows the town map). Map markings: `poke:800BCC08=ffff`.
- **Traps:** title, field and menus never settle (snow, noise filter): end routes with `!` or fixed waits.
  The title has no attract demo within 300 frames but the opening film loops if you wait at the logos.
  Teleporting by poking x/z works but the camera can end up inside walls: prefer walking routes.
  The garage alley looks like a dead end: the way on is the iron gate in its SE corner (cross).
- **Save point:** the open notebook on the cafe counter: cross (text "Someday, someone may experience these
  bizarre events..."), cross (save screen SLOT1/SLOT2, "Create new file"), cross (saved "Cafe"); triangle or
  circle leaves (start = confirm: asks to overwrite). Saved file: `saves/01_first_save.sav` (loads: title shows
  LOAD / "CONTINUE" / START / OPTION, cursor on CONTINUE; `CONTINUE` = `start,w1200`). With a card the
  `OPTIONS` macro (down from START) lands on START: use `down*2` there.
- **State (2026-12-01, scout):** no shots taken; cachecheck 18/18. Open: how to leave the cafe (the Air Screamer
  and radio scene; the door did not answer cross in the explorer runs), first fight, game over, the town.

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
| Field | R2 (hold) | ready the weapon; cross attacks while held | source |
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
- [ ] `system_flashlight` - system - flashlight on/off in a dark place (circle)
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

## Emulation notes
- 320x240 in the field and films; the status/inventory screen and the map are drawn in a narrower mode (the
  preview tiles are half width): check the native frame size before cropping.
- Nothing in the field settles (snow particles, noise filter): end checkpoints with `!` (they do).
- The opening chain is deterministic; all checkpoints are fixed waits and poked headings, no luck involved yet.

## Checkpoints
See `checkpoints.txt` (17, all checked with `cachecheck.py --flat leaves`, sheet looked at). Headings are poked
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
| shdecompilations/silent-hill-decomp (GitHub) | https://github.com/shdecompilations/silent-hill-decomp | would give every RAM structure; not attached to this session | 2026-12-01 |

## Open questions
- Leaving the cafe: the radio, the Air Screamer through the window (first fight). `explore.py cafe_saved` found
  no event and no door; try cross at the doors by hand (the two glass doors by the window, `cafe` frame).
- Weapon controls (R2 + cross) and the flashlight toggle are source only.
- Item id table beyond A0/80/20; ammo ids.
- The decomp (GitHub, above) would give the warp variables (overlay/room in 800BCAD8 suggest a load-by-save warp).
