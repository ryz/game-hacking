# River City Ransom - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `@pw_max` (late-game Alex by password: stats 49-61, Stamina/Max Power 121/121, all six
  techniques, $612.45, Donut + Comic Times, no boss beaten) for everything but the `start` set; `@start` is the
  honest new game. NTSC, ROM `rom/river-city-ransom.nes`.
- **Warp anywhere: `WARP:NN`** (verified 2026-11-30, capture run): `poke:0046=NN,poke:0036=80,poke:0037=80,w240`
  asks the game for its own area load. NN is an entrance record (bank 3 file offset 0x643D, 5 bytes each:
  area, two pointers): records 00-22 = area NN entered from the west, 23-4A = other entrances (e.g. 28 = area
  05 from the east, 2A = 07 again). Clean picture, gangs spawn normally. 1C is refused (lands in 1B).
- **Fights: `tools/fightbot.py ROUTE [--advance right|left] [--until-flag] [--shots DIR]`** steers Alex by RAM
  (P1 x 0083/008C, depth 009E; enemy slots 2-3; enemy Stamina 04C1/04C2) and prints the tokens it pressed: append
  them to the route and the fight is reproducible. `--advance` walks on while nobody is near and stops at an
  area change; `--shots` writes a frame every N steps and at boss-flag changes plus a sheet. For bosses add
  `freeze:04BF=5A` (Stamina held at 90/121, the bar stays plausible). Step counts are not token counts: cut a
  bot route by steps with a small splitter (`a`/`b` after `left:2`/`right:2` belongs to the same step).
- **There is no title before the menu:** power-on -> Technos logo -> mode select -> speed/level -> Slick's
  letter -> title -> game. `TITLE` stops on the logo, `NEWGAME` starts play.
- **Buttons:** A punch, B kick, A+B jump, double-tap to run, Start pause, Select money. On a dropped weapon A or
  B picks it up; then A swings, B throws (verified).
- **Shops:** walk up into a door (`right:N,up:120,w300` after a WARP: door x in "Shops" below). A picks, A
  buys (YES), one A per result page (`a,w150`), B leaves. Pause menu is two rows: BELONGINGS PASSWORD / LEVEL
  STATUS HELP (`right*N` walks through them in that order).
- **Checkpoints:** `title`, `start`, `pw_max`, `pw_mshin`, `pw_grotto`, `pw_bakery`, `pw_sticks5`; start set:
  `s_fight1` (first gang beaten honestly, $20.50), `s_grotto` (Grotto Mall reached honestly), `s_cafe` (inside
  Rise & Shine Cafe, $20.50).
- **Traps that cost calls:**
  - Area 05: the "pillar" that stopped the scout is Moose's trigger plus students blocking; the fight bot walks
    through. The girder area ends at x ~0x1F6; the way on is the WARP.
  - `settle` at the end of a checkpoint changes what the gangs do next: a route copied from a preview must be
    built on the same base (s_grotto is built from `@start`, not from `s_fight1`).
  - Bosses come from a per-area spawn script (count of gang members, then boss types) and only when the
    bosses they depend on are beaten (Bosses below). Simon: `poke:0044=FF,poke:0045=0F,WARP:22`, walk left.
  - Poking enemy Stamina to 0 freezes them instead of knocking them out.
- **State:** captured 2026-11-30 (two rounds): `main` 94 shots incl. Dragon Twins, Simon and the true ending,
  four techniques, crate; `start` 26 shots. Open: Rocko, Blade, Thor, Ivan, Otis, Tex; Javelin Man and Fatal
  Steps on screen; chain/trash can/rock/tire.
- **Tool bug:** `tools/dis6502.py ... 8 ADDR --bank-kib 8` drops the bank (it removes the first "8" from the
  arguments): use the 16 KiB bank number instead (8 KiB bank 8 = `4 8xxx`).

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | River City Ransom / Downtown Nekketsu Monogatari (ダウンタウン熱血物語) |
| Platform / model used | see `game.json` (NES, NTSC, MMC3, 128 KiB PRG + 128 KiB CHR, no battery) |
| Release (region, year) | North America, January 1990 (title screen: "TM and (c) 1989 Technos Japan Corp."; Japan 1989) |
| Developer / publisher | Technos Japan / American Technos |
| Genre | side-view beat-'em-up with RPG elements (shops, stats, techniques) |
| Players / save system | 1-2 simultaneous; 33-character password per player (pause menu) |

Dump: SHA-1 50ddef044cbcdd681198697093858b82ef26bc8f, CRC32 527a65d6 (with header), NES 2.0 header,
the USA release (title screen and the US-only hidden password both work, verified).

## Boot sequence
Intake probe: `work/intake/nes/river-city-ransom/sheet.png`: Technos Japan logo (frames 60-120), mode select
from frame ~180, no attract mode in 30 s.
- `MODESEL` = `w180`: "1P PLAY / 2P PLAY", "Select game mode & character." (verified). Down/Up choose the mode
  (source), Start confirms.
- `TITLE` = `w180,start,w120,start,w120,start,w120`: Start -> "MESSAGE SPEED Slow/Normal/Fast, SKILL LEVEL
  Novice/Advanced" (defaults Normal, Novice) -> Start -> Slick's letter ("I hold your city captive & Ryan's
  girlfriend hostage ...") -> Start -> title logo (verified).
- `NEWGAME` = `start,w120`: Alex at Cross Town High, banner "* Cross Town High * The GENERIC DUDES' turf!"
  (verified).

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Mode select, options, letter, title | Start | confirm / next | verified |
| Mode select | A | nothing | verified |
| Play | D-pad | walk in 8 directions (depth with up/down) | verified |
| | double-tap left/right | run (RAM 005D = 0x80) | verified |
| | A | punch | verified (frames of `@start,a:8`) |
| | B | kick | verified (frames of `@start,b:8`) |
| | A+B | jump (with a direction: jump forward) | verified |
| | A or B on a weapon | pick it up; attack with it, throw it (source: manual, BillyWM) | source |
| | Start | pause menu: BELONGINGS, PASSWORD, LEVEL, STATUS, HELP | verified |
| | Select | health bar <-> money display | verified |
| Pause menu | Left/Right | move along the single row; A opens; Start closes | verified |
| Belongings | A | pick item -> USE / EXIT / THROW AWAY | verified |
| Shop | A | open list, pick, Yes/No | verified |
| Password screen | D-pad + A | type on a 6-row grid; AHEAD (skip), BACK, ERASE (twice: clears), SWAP (Alex/Ryan fields), END | verified |

Input timing: the default press (hold 8, wait 40) works in menus and play. Lost presses: while the pause menu
slides in (wait 60 after Start), while shop text types, right after ERASE (wait 30), and a Start right after
leaving the password screen (`PWOK` has the waits).

## Game structure
Areas in order (area byte 0042; names from BillyWM's notes, banners verified for 00, 01, 02-05 as seen):
`00` Cross Town High (Generic Dudes) -> `01` Sticksville (Home Boys) -> `02` Grotto Mall -> `03` Sticksville
(Generic Dudes) -> `05` Sticksville (girder over a pit, MEN AT WORK) -> `06` Waterfront Mall -> `07` Capitol
Avenue Bridge -> `08` bridge (Benny and Clyde, boss) -> `09` Downtown -> `0A`-`0C` W.S.L. Co. Warehouse
(inside, exit) -> `0D`-`0F` Armstrong Thru-way (tunnel) -> `10` Downtown -> `11`-`12` Flatirons Mall -> `13`
Downtown -> `14`-`17` Vacant 3rd Wheel Factory -> `18`-`19` Oak Hill Mall -> `1A`-`1B` Burb Village -> `1C` River
City High -> `1D` gym -> `1E`-`20` upstairs -> `21` classroom (rescue) -> `22` rooftop (Slick).
Side areas: `04` Sherman Park above `03`; `06` Waterfront Mall above `05` (BillyWM map; not walked yet).
Malls: Grotto (02), Waterfront (06), Flatirons (11-12), Oak Hill (18-19). Bosses (source, names to check on
screen): Benny and Clyde (bridge), Moose, Mojo, Otis, Rocko, Blade, Thor, Turk/Tex, Ivan, Simon, Slick.
Exits are records per area: some need a height (ledge) and some need boss flags (0044/0045: River City High
area 1C needs bit 4 of 0044, area 20 needs bits 6 and 7; code at bank 3 $8080). Being KO'd returns to the last
mall (verified once: area 05 pit -> Grotto Mall).

## Techniques (verified 2026-11-30, round 2)
Bit in 04DF: 0 Stone Hands, 1 Dragon Feet, 2 Grand Slam, 3 Acro Circus, 4 Javelin Man, 5 Fatal Steps. Code bank
8 $8960 (16 KiB bank 4) picks attack power per animation state (004F,X): punch 1A, kick 1C, weapon swings 22/23;
table at $D18B turns them into 27 (Stone Hands), 28 (Dragon Feet), 29/2A (Grand Slam). Acro Circus: in-air
attacks stronger plus a flip flag ($A928); Javelin Man acts on thrown object kind 9 ($A94D), not on a stick;
Fatal Steps on a knocked-down target ($92D2). Shots: `@pw_max,right:200,down:6,a:4,w4,!` (Stone Hands),
`...b:4,w4,!` (Dragon Feet), `...b+a:4,w10,b:4,w4,!` (jump kick).
Weapons: a crate lies by the brick wall in area 0A (`work`-made walk in shots.txt `weapon_crate_*`); a chain
lies in area 1B (students block the walk); stick from Generic Dudes. Lying objects use slots 4-7.

## Shops (verified, capture run)
Door positions after `WARP:NN` (`right:X,up:120,w300`): 02 Grotto: Rise & Shine Cafe X=61, Metro Bakery 151,
Sushi Bar 241. 06 Waterfront: Waterfront Books 91, Chez Walle's 181. 11 Flatirons: Flatirons Books 91 (Stone
Hands, Dragon Feet, Fatal Steps). 18 Oak Hill: Oak Hill Book Store 91 (Stone Hands, Dragon Feet, Grand Slam).
19: Read All About IT 91 (... Javelin Man 78.25), Hack's Chicken Shack 211. 1A Burb Village: Pop's Health Club
61 (Sauna 3.50). From s_grotto the cafe is `left:40,up:120,w300`.

## Bosses (verified where a route exists)
Text table decoded from bank 2 (8 KiB bank, file offset 0x4000+; letters C0-D9 = A-Z, DA-F3 = a-z).
| Boss | Area | Route / how | Flag set |
|---|---|---|---|
| Moose | 05 girder, right half | `rcr` bot `--advance right` from `@pw_max,WARP:05` (84 tokens to his line) | 0044 bit 3 |
| Benny (+ Clyde) | 08 below the bridge | `@pw_max,WARP:08,w420` + fight bot `--until-flag` | 0044 bit 0 |
| Mojo | 10 empty lot | bot from `@pw_max,WARP:10`, step 90 | 0044 bit 4 |
| Turk | 0F tunnel mouth | bot from `@pw_max,WARP:0f,freeze:04BF=5A`, step 225 | 0044 bit 5 |
| Cyndi scene | 21 classroom | bot from `@pw_max,WARP:21,freeze:04BF=5A`, steps 20-80 | 0044 bit 2 |
| Dragon Twins (Randy 14, Andy 15) | 20 top floor | bot from `@pw_max,poke:0044=3F,poke:0045=00,WARP:20,freeze:04BF=5A`, `--advance right`; intro at step 84, beaten 136 | 0044 bits 7, 6 |
| Simon (16) + true ending | 22 rooftop | `@pw_max,poke:0044=FF,poke:0045=0F,WARP:22,w60,left:60,w60,left:4,w4,left:40,w200,freeze:04BF=5A` + bot `--until-flag` (not reached: the ending comes first): beaten at step 300, ending text 320, staff roll 340-440, THE END 460 | - |
Not met: Rocko, Blade (Sherman Park 04: nothing with 0044 = 00/08/39/3F), Thor, Ivan, Otis, Tex.
Spawn scripts (verified by the Twins and Simon): pointer per area at bank 9 $B502 (8 KiB bank 9 at A000),
script bytes: count of gang members, gang types, boss types (09 Moose, 0A Mojo, 0B Turk, 0C warehouse boss,
0D/0E Benny/Clyde, 0F Blade, 10 Thor, 11 Otis, 12 Ivan, 13 Tex, 14/15 Twins, 16 Simon, 17 Roxy, 18 Cyndi);
0x81 = one, flagged. Boss check at $B717: Y = type-9, byte $B777 (00 = 0044, 81 = 0045), mask $B787: the boss
spawns only when (flags AND mask) = mask, so the mask lists the bosses it depends on (Simon: 0044 C0 = Twins).
Inferred, not verified: Blade 0045 bit 6, Thor 0045 B0. Spawn suppression: bank 9 $B717 (8 KiB bank 9 at A000) skips a boss type 09-18 whose bit is set
(tables $B777 byte index, $B787 mask; types 17/18 use 0045 with $B795 and set it when they spawn).

## Shot plan
Main set, about 45 shots. Capture 2026-11-30: 75 shots published ([x] done, [~] partly: bosses Moose, Benny, Mojo, Turk and the Cyndi scene; sticks only; [ ] not done). Routes for the first ones are in `shots.txt`; the rest need the route east.
- [x] `boot_technos` (boot) - Technos Japan Corp. presents: `w100,!`
- [x] `menu_mode` (menu) - 1P PLAY / 2P PLAY: `MODESEL`
- [x] `options_speed_level` (options) - Message speed / Skill level: `MODESEL,start,w120`
- [x] `cutscene_letter` (cutscene) - Slick's letter: `MODESEL,start,w120,start,w120`
- [x] `title_screen` (title) - `@title`
- [x] `start_crosstown` (gameplay) - first control with banner: `@start`
- [x] `hud_money` (hud) - Select: money display `@start,select,w60`
- [x] `env_crosstown`, `env_sticksville`, `env_grotto_mall`, `env_girder`, `env_bridge`, `env_downtown`,
      `env_warehouse`, `env_tunnel`, `env_park`, `env_factory`, `env_burb`, `env_rch` (gameplay, plain views)
- [x] `fight_generic_dudes` (gameplay) - gang with sticks at Cross Town High (`@start,right:300,w30,!`)
- [~] `fight_punch`, `fight_kick`, `fight_jump_kick`, `fight_run` (gameplay) - verbs at work against a gang
- [~] `weapon_chain`, `weapon_stick`, `weapon_trash_can`, `weapon_rock`, `weapon_crate`, `weapon_tire`
      (system) - pick up / swing / throw (chain dropped by a gang member at area 01, see `run6` preview)
- [~] `coins_drop` (system) - beaten student turns into coins
- [x] `barf_message` (dialogue) - a gang member's last word ("BARF!"), `Ralph: "You Jerk!"` lines
- [~] `technique_*` (system) - each of the six techniques in use (Stone Hands, Dragon Feet, Grand Slam, Acro
      Circus, Javelin Man, Fatal Steps) with `pw_max`
- [x] `mall_grotto` (gameplay) `@pw_grotto`; `shop_bakery_menu` (shop) `@pw_bakery`;
      `shop_buy_confirm` (shop); `shop_eat` (system: the eating picture and stat rise); `shop_bookstore`,
      `shop_sushi`, `shop_other_malls` (one per shop type: food, books, sauna/clothes etc.)
- [x] `inventory_belongings` (inventory) `@pw_mshin,PAUSE,a,w60` (six books); `inventory_read_book` (system)
- [x] `inventory_status` (inventory) `@pw_max,PAUSE,right*3,w20,a,w60`
- [x] `options_level` (options) pause LEVEL; `menu_help` (menu) pause HELP; `menu_pause` (menu)
- [~] `save_password` (save) `@start,PWSCREEN`; `save_wrong_password` (save) - "Wrong password."
- [x] `extra_mshin` (extra) - hidden password accepted, name "Shin"
- [~] `boss_benny_clyde`, `boss_<each>` (boss) - 4-6 bosses with their opening line
- [x] `gameover_ko` (gameover) - "ALEX has lost all of his power." (`@pw_sticks5` + walk into the pit;
      the `r5` route `@pw_grotto,RUN*5,w30,!` shows it)
- [x] `ending_rescue`, `boss_slick` (ending/boss) - River City High rooftop
- [ ] `mode_2p` (gameplay) - 2P mode needs a second controller: not supported; skip or show the menu only

Start set (`s_...` checkpoints, honest from `@start`): power-on, mode select, options, letter, title, Cross
Town High banner, first gang, coins, Sticksville, the ledge, Grotto Mall, the bakery purchase, eating, status
screen, password screen (the "save" of this game) - about 30 shots.

## Strategy and walkthrough notes
- Use `@pw_max` for everything but the `start` set: gangs fall in one or two hits, money buys anything.
- Crossing an area: `RUN` repeatedly; gangs interrupt (grabs, hits); `w30` between runs settles fights.
- Area 01 -> 02: the exit is the ledge at the top right: `LEDGE` (from the right end of area 01).
- Area 02 -> 03 -> 05: `RUN*4` from the Grotto Mall arrival. Area 05: stay on the girder (top) and do not
  walk off; the way on east is not found yet (Alex stops on a pillar at sect 1, x 0x17 with `up` + `RUN`).
- Shops: walk up into an OPEN door; the bakery is straight above the Grotto Mall arrival (`up:120`).
- Bosses must be beaten in the order the exits demand; `pw_max` has none beaten, so every boss can be shot on
  the way. For later areas a password with boss flags set can be made with `pw.py` (bytes 28/29 = RAM 0044/
  0045) once the bits are known.

## Naming
No naming: the heroes are Alex (player 1) and Ryan (player 2). The MShin password renames player 1 "Shin".

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Hidden password (US release): all stats 63, Stamina/Max Power 127, $999.99, six technique books, all six techniques, name Shin | `@start,PWSCREEN,PW_MSHIN,PWOK` (lines "MShin", "Technos", "Japan", rest blank) -> `pw_mshin` | TCRF/Kotaku via search, Data Crystal | verified |
| Realistic late-game password `XYOWSFBHMKy Wqr581Sh2ms ynqr7yutsjg`: Punch 58, Kick 61, Weapon 54, Throwing 49, Agility 57, Defense 52, Strength 60, Will Power 55, Stamina/Max Power 121/121, techniques all six, $612.45, Donut + Comic Times, no bosses | `@start,PWSCREEN,PW_MAX,PWOK` -> `pw_max` | made with `tools/pw.py` | verified |
| New-game password (Alex): `cERCeYsZkmd PVB'lSaLJcMS YNQRhYUTSIG` style (key varies) | read on screen | - | verified (decoded) |
| Password codec | `python3 games/nes/river-city-ransom/tools/pw.py decode|tokens|shown|mshin`; `pw.encode(stats, (cents,dollars,hundreds), inv[8], (f44,f45))` in Python | Bisqwit rcrpass.cc | verified both ways |
| Money / stats / techniques / belongings pokes | `set`/`poke` on the RAM map below (redrawn at once in menus) | BillyWM + here | verified |
| Debug menu, level select | none found (TCRF page refused automated access; Data Crystal lists none) | - | - |

Game Genie codes: not researched (GameFAQs refused access); RAM pokes cover the same.

### Saves (rom/saves/river-city-ransom/, never committed)
None: the cartridge has no battery; passwords instead (above).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 0042 | 1 | area number 00-22 (list in Game structure); kept inside shops | BillyWM; watched (verified) |
| 0044, 0045 | 1+1 | progress flags (boss beaten / passage open), password bytes 28/29 | encoder code bank 7 $BF40, exit code bank 3 $8080 |
| 0083 / 008C / 009E | 1 | player 1 x in section / 256-px section / depth y (up = larger) | BillyWM; watched |
| 00B9 | 1 | player 1 height above ground (0 ground, 31 jump top, 32 on a ledge) | BillyWM |
| 005D | 1 | 0x80 running, 0x40 jumping | BillyWM; verified |
| 003F | 1 | pause menu state (0xA0 open, 0 closed) | BillyWM; verified |
| 049F, 04A3, 04A7, 04AB, 04AF, 04B3, 04B7, 04BB | 1 each | Punch, Kick, Weapon, Throwing, Agility, Defense, Strength, Will Power (P1; P2 at +1) | BillyWM; verified on Status |
| 04BF / 04C3 | 1 | Stamina (current health) / Max Power, P1 (P2 +1) | verified |
| 04C7, 04C8, 04C9 | 3 | P1 money BCD: cents, dollars 0-99, hundreds 0-9 (P2 at 04CA-04CC) | verified ($612.45 = 45 12 06) |
| 04DF | 1 | P1 techniques, bit 0 Stone Hands, 1 Dragon Feet, 2 Grand Slam, 3 Acro Circus, 4 Javelin Man, 5 Fatal Steps (P2 04E0) | verified by reading books |
| 064D-0654 | 8 | P1 belongings (P2 0655-065C); 00 empty | verified |
| 0672-0676 | 5 | P1 name tiles ("Shin" = D2 E1 E2 E7 00) | MShin diff |
| 05C6-05E6 / 05EA-060A | 33+33 | password fields Alex / Ryan as tiles: C0+v plain, 70+(v-62) accented | verified |

Item ids seen (Belongings names): 01 Donut, 02 Muffin, 03 Bagel, 10 Salad Paris, 20 Classical, 40 Sirloin, 60
Roman Shake, A0 #Classical, B0-B5 the technique books (order above), B6 Scandal Rag, B7 Comic Times, B8 Mystic
Seer, B9 Nuclear Spy, BA Indian Lore, BB Excalibur, BC Zeus' Wand, BF Isis Scroll; B6-C1 raise one stat when read.

## Emulation notes
NTSC (header). Deterministic. Area screens never settle while gangs move: end gameplay routes with `!` or a
fixed wait. Sprite flicker with many students on screen (choose frames with `--timeline`).

## Checkpoints
| Name | What |
|---|---|
| `title` | title logo (after mode select, options, letter) |
| `start` | first control, Cross Town High, banner |
| `pw_max` | `start` + realistic late-game password, back in play |
| `pw_mshin` | `start` + hidden password (name Shin) |
| `pw_grotto` | `pw_max` walked to Grotto Mall (area 02) |
| `pw_bakery` | inside Metro Bakery, price list ready ("What can I get you today?"); `a` picks, `a` again buys |
| `pw_sticks5` | Sticksville area 05 arrival (girder over the pit) |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Data Crystal, River City Ransom | https://datacrystal.tcrf.net/wiki/River_City_Ransom | hardware, tool links, hidden password note | 2026-11-30 |
| BillyWM, FCEUX Lua Script Collection (RAM map, ROM notes) | https://github.com/BillyWM/FCEUX-Lua-Script-Collection | RAM map, area list and map | 2026-11-30 |
| Bisqwit, password_codecs/rcrpass.cc | https://github.com/bisqwit/password_codecs/blob/master/rcrpass.cc | password algorithm (ported to `tools/pw.py`) | 2026-11-30 |
| Web search summaries of Kotaku / Siliconera / TCRF (2016 hidden password) | https://kotaku.com/new-river-city-ransom-password-discovered-after-27-year-1787889753 | MShin password text | 2026-11-30 |
| TCRF, GameFAQs, StrategyWiki | tcrf.net / gamefaqs.gamespot.com / strategywiki.org | refused automated access (403) | 2026-11-30 |
| nesdev wiki, itch.io, siliconera.com | - | host not allowed from the container | 2026-11-30 |

## Open questions
- Which bit of 0044/0045 belongs to which boss (table at bank 9 $B787/$B795, exit masks bank 3 $A2FF).
- ~~The way east from area 05 ...~~ Bypassed by `WARP` (every area enters cleanly); the walking connection 05 -> 06 is still not mapped.
- ~~A clean warp~~ Found: `WARP:NN` (Read first).
  state 0036/0037 might do it).
- 04DF bits 6-7 (more techniques? Mach Punch/Kick are said to come from Will Power/Agility, not books).
- ~~Weapon pick-up button and throwing: source only.~~ Verified: A or B on the weapon picks it up, A swings, B throws (`weapon_pickup`, `weapon_throw`).
