# Resident Evil: Director's Cut - Dual Shock Ver. - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `python3 tools/play.py start resident-evil-directors-cut-dual-shock --route @start` (Jill, Original
  mode, dining room, first control). Needs `rom/resident-evil-directors-cut-dual-shock.chd` and the real BIOS
  `rom/bios/scph5501.bin` (model `ntsc-u`; `vault.py pull` restores both). First PlayStation game here: about
  400 frames per second, a `do` of 5000 frames takes ~12 s; `preview.py` runs four routes in parallel.
- **Checkpoints:** `title` (title menu, cursor on NEW GAME), `start` (Jill, Original), `start_chris` (Chris,
  Original), `start_arrange` (Jill in her alternate costume, Arrange mode). All pass `cachecheck.py`.
- **Macros:** `TITLE` (power-on to the title menu, 3260 frames), `NEWGAME` (title menu -> Original -> Jill ->
  skip the film -> wait out the in-engine opening, ~6000 frames), `NEWGAME_CHRIS`, `NEWGAME_BEGINNER`,
  `NEWGAME_ARRANGE`, `EQUIP_BERETTA` (status screen, equip the Beretta, back: nothing is equipped at the start,
  R1 does nothing until a weapon is equipped).
- **Controls (verified):** tank controls: up forward, down step back, left/right turn on the spot; square+up
  run; R1 hold = get ready (aim) with an equipped weapon, + cross fire; cross = action (doors, check, pick up);
  start = status screen; triangle = cancel/close. Fire one shot: `r1:40,r1+cross:8` (aim must be up first). The Options CONFIG screen shows the whole layout.
- **RAM (verified):** HP `800C51AC` (16 bit; Jill 96 and Chris 140 at the start of Original; ECG shows Danger at
  18-20, Fine at 50+); inventory `800C8784` (pairs item id, count; 8 slots for Jill, 6 for Chris); room
  `800C8660` (stage, room, camera, previous room: dining room 05, main hall 06); position X `800C5190`,
  Z `800C5194`, angle `800C5198` (0-4095). Item ids: table under "RAM map" (all 0x01-0x4D read on screen).
- **Cheats:** `gs:800C51AC 0060` holds HP (verified the `gs:` hold works; the GameShark list's
  `800C51AC`/`800C867E` health codes match this version's addresses).
- **Warp (partial, verified):** the dining room's hall door record is in RAM at `8014AC2C`; poke its target room
  `8014AC33=RR` from `@start` and use the door (`right:44,w5,up:10,cross`): rooms 03 and 04 load cleanly
  (camera 0), but Jill keeps the hall's arrival coordinates (`8014AC34` X, `8014AC38` Z, 16 bit) and is off
  screen. Set those too for a clean warp; the address is valid only for this route.
- **Traps that cost calls:**
  - Never `settle` on the PRESS ANY BUTTON screen: the eye in the background moves, `settle` runs its 300 frames
    and the game falls into the attract demo (prologue text "this horror.", then a recorded Chris demo). `TITLE`
    uses fixed waits.
  - The film and the opening scene are long: any button skips the live-action film (`start` 630 frames after
    the card), the in-engine hall scene cannot be skipped (mashing does nothing). Start from a checkpoint.
  - Fades are black frames and `settle` stops on them: after a door use `w300`+ (a door takes ~360 frames).
  - After Jill's first return to the hall (Wesker sends her back), the dining-room door to the hall no longer
    opens: the way on is the back door near the fireplace (corridor, Kenneth scene), as in the game.
  - Status screen icons are drawn from a cache: an item poked into a slot shows its name but may show the old
    icon or none; get items in play or poke before the room loads, and look before a shot.
- **Saving:** only at a typewriter with an Ink Ribbon (item 0x2F); none in the dining room, so no `01_start`
  export yet: the capture run makes the first save at the first typewriter (main hall area) and exports it.
- **State:** scouted 2026-11-28; plan of 25 shots previewed (`shots.txt`), nothing captured.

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
- [ ] `dialogue_barry_blood` (Barry at the fireplace, Jill's game), `cutscene_kenneth` (first zombie, corridor
  behind the dining room), `battle_zombie` (Beretta firing at a zombie), `gameplay_door` (door transition)
- [ ] `save_typewriter` (Ink Ribbon prompt and the save screen), `system_item_box`, `system_combine` (herbs),
  `inventory_pickup` (pick-up prompt), `system_lockpick` (Jill)
- [ ] environments `env_*`: main hall, gallery (statue room of the demo), garden/courtyard, guardhouse, caves,
  laboratory; opponents: zombie, Cerberus (dog), Hunter, Chimera, Web Spinner, Neptune, Yawn (boss), Plant 42
  (boss), Black Tiger, Tyrant (boss)
- [ ] gameover "YOU DIED" (HP poked to 1, one bite), `ending` only from a late save
Reach: early mansion by play from `@start` (Jill, Barry helps); later areas by Ink Ribbon saves of the capture
run or the door warp with coordinates; HP held with `gs:800C51AC 0060`; weapons and ammunition by inventory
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
| Room warp | `poke:8014AC33=RR` before the dining-room hall door | own RAM search | partial (rooms 03, 04 load; coordinates not set) |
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
| 8014AC2C | 16+ | dining-room hall door record: ... `8014AC33` target room, `8014AC34` X, `8014AC38` Z | dump search, room poke verified |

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
| Unavailable: GameFAQs FAQs (403), TCRF (403), StrategyWiki (403), gamehacking.org (403); official manual (secure.cdn.us.playstation.com) and almarsguides.com not allowed in the network | - | - | 2026-11-28 |

## Open questions
- Rate of fire: how many frames between two shots (a second `r1+cross` 20 frames after the first did not fire).
- Where the real player position lives (800C5190/94 are copies: a poke does not move Jill); a clean warp needs it
  or the door record's coordinates.
- What 800C867E (second health code) is: max HP or a copy.
- The door record address 8014AC2C is from one route; whether room scripts load at a fixed address.
- Icons of poked items: which table the status screen draws from.
- A debug menu or room jump code for this version (TCRF unreachable).
