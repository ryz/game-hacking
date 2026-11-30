# River City Ransom - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `@start` (Alex at Cross Town High, first control, honest new game: stats 15, $20.00) or
  `@pw_max` (same place, late-game Alex by password: stats 49-61, Stamina/Max Power 121/121, all six
  techniques, $612.45, Donut + Comic Times, **no boss beaten**). NTSC, ROM `rom/river-city-ransom.nes`.
- **There is no title before the menu:** power-on -> Technos logo -> "1P PLAY / 2P PLAY" (mode select) ->
  Message speed / Skill level -> Slick's letter -> title logo -> game. `TITLE` stops on the logo, `NEWGAME`
  starts play. The menus take Start (A does nothing on the mode select).
- **Buttons:** A punch, B kick (verified), A+B jump, double-tap a direction to run, Start pause menu, Select
  swaps the health bar for the money display.
- **Passwords:** entered and shown in the pause menu (PASSWORD). `PWSCREEN` opens it, `PW_MAX` / `PW_MSHIN`
  type a password (ERASE x2 first), `PWOK` leaves it and returns to play. New passwords:
  `games/nes/river-city-ransom/tools/pw.py` (`encode` in Python, `tokens PASSWORD` for the typing route,
  `shown` decodes the one on screen from RAM). The password keeps stats, money, belongings, techniques and boss
  flags, **not the place**: a password game continues where it was typed.
- **Macros:** `TITLE`, `NEWGAME`, `MODESEL` (mode select screen), `PAUSE`/`UNPAUSE`, `PWSCREEN`, `PW_MAX`,
  `PW_MSHIN`, `PWOK`, `RUN` (run right ~3 s), `LEDGE` (jump right onto a raised exit: area 01 -> Grotto Mall).
- **Checkpoints:** `title`, `start`, `pw_max`, `pw_mshin`, `pw_grotto` (Grotto Mall, area 02), `pw_bakery`
  (inside Metro Bakery), `pw_sticks5` (Sticksville area 05, girder over the pit).
- **Traps that cost calls:**
  - Pause menu entries are one row in order BELONGINGS, PASSWORD, LEVEL, STATUS, HELP: use `right*N`, down does
    nothing. Wait 60 frames after Start before moving (presses while the menu slides in are lost).
  - Shop/menu text types out; presses during typing are lost (`a,w60` per step, not `a,down`).
  - Area exits can need a height: area 01's exit is a ledge at the top right (`LEDGE`); exits compare the
    "height above ground" (RAM 00B9) and some need boss flags (RAM 0044/0045).
  - Area 05 is a girder over a pit: walking off kills ("ALEX has lost all of his power.") and returns you to
    Grotto Mall with less money. Good for the KO shot, bad for routes.
  - Poking the area byte (0042) does not warp cleanly (broken or black screen); walk, or find a better warp.
  - Enemies grab and block; with `pw_max` they fall in one or two hits. Routes through gang areas are not
    stable to small timing changes: keep checkpoints per area.
- **State:** scouted 2026-11-30; nothing captured. Open: route east of area 05, boss flag bits, best warp.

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

## Shot plan
Main set, about 45 shots. Routes for the first ones are in `shots.txt`; the rest need the route east.
- [ ] `boot_technos` (boot) - Technos Japan Corp. presents: `w100,!`
- [ ] `menu_mode` (menu) - 1P PLAY / 2P PLAY: `MODESEL`
- [ ] `options_speed_level` (options) - Message speed / Skill level: `MODESEL,start,w120`
- [ ] `cutscene_letter` (cutscene) - Slick's letter: `MODESEL,start,w120,start,w120`
- [ ] `title_screen` (title) - `@title`
- [ ] `start_crosstown` (gameplay) - first control with banner: `@start`
- [ ] `hud_money` (hud) - Select: money display `@start,select,w60`
- [ ] `env_crosstown`, `env_sticksville`, `env_grotto_mall`, `env_girder`, `env_bridge`, `env_downtown`,
      `env_warehouse`, `env_tunnel`, `env_park`, `env_factory`, `env_burb`, `env_rch` (gameplay, plain views)
- [ ] `fight_generic_dudes` (gameplay) - gang with sticks at Cross Town High (`@start,right:300,w30,!`)
- [ ] `fight_punch`, `fight_kick`, `fight_jump_kick`, `fight_run` (gameplay) - verbs at work against a gang
- [ ] `weapon_chain`, `weapon_stick`, `weapon_trash_can`, `weapon_rock`, `weapon_crate`, `weapon_tire`
      (system) - pick up / swing / throw (chain dropped by a gang member at area 01, see `run6` preview)
- [ ] `coins_drop` (system) - beaten student turns into coins
- [ ] `barf_message` (dialogue) - a gang member's last word ("BARF!"), `Ralph: "You Jerk!"` lines
- [ ] `technique_*` (system) - each of the six techniques in use (Stone Hands, Dragon Feet, Grand Slam, Acro
      Circus, Javelin Man, Fatal Steps) with `pw_max`
- [ ] `mall_grotto` (gameplay) `@pw_grotto`; `shop_bakery_menu` (shop) `@pw_bakery`;
      `shop_buy_confirm` (shop); `shop_eat` (system: the eating picture and stat rise); `shop_bookstore`,
      `shop_sushi`, `shop_other_malls` (one per shop type: food, books, sauna/clothes etc.)
- [ ] `inventory_belongings` (inventory) `@pw_mshin,PAUSE,a,w60` (six books); `inventory_read_book` (system)
- [ ] `inventory_status` (inventory) `@pw_max,PAUSE,right*3,w20,a,w60`
- [ ] `options_level` (options) pause LEVEL; `menu_help` (menu) pause HELP; `menu_pause` (menu)
- [ ] `save_password` (save) `@start,PWSCREEN`; `save_wrong_password` (save) - "Wrong password."
- [ ] `extra_mshin` (extra) - hidden password accepted, name "Shin"
- [ ] `boss_benny_clyde`, `boss_<each>` (boss) - 4-6 bosses with their opening line
- [ ] `gameover_ko` (gameover) - "ALEX has lost all of his power." (`@pw_sticks5` + walk into the pit;
      the `r5` route `@pw_grotto,RUN*5,w30,!` shows it)
- [ ] `ending_rescue`, `boss_slick` (ending/boss) - River City High rooftop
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
- The way east from area 05, and the entrances of Sherman Park (04) and Waterfront Mall (06).
- A clean warp (the exit record pointer $2A/$2B is read at bank 2 $BC69; a `rom:` patch or the transition
  state 0036/0037 might do it).
- 04DF bits 6-7 (more techniques? Mach Punch/Kick are said to come from Will Power/Agility, not books).
- Weapon pick-up button and throwing: source only.
