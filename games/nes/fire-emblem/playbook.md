# fire-emblem - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/fire-emblem.nes` = Japanese dump + Polinym 2022 English retranslation (game.json "source").
  NTSC. Always `play.py --name fire-emblem`. Checkpoints: `title`, `start` (chapter 1, first player phase),
  `ch1_castle` (CASTLE menu), `ch2_start`, `ch4_start`, `ch8_start`, and the start set's `s_t1` ... `s_t4_jeigan`
  (chapter 1 played, turns 1-4). Sets captured 2026-11-30: `main` 81 shots, `start` 38 (both verified from an
  empty cache).
- **Moving units by route (the trap that cost ~60 calls):** do not use List jumps or Select blindly. Use
  `python3 games/nes/fire-emblem/tools/turn.py CY.CX "UY.UX:path:cmd" ... [end]`: it walks the map cursor (RAM
  008E/008F, watched as cursor_y/x) from its square to the unit, selects, doubles the first direction (the first
  press only closes the unit window), moves, and does `stand`, `atk` (6 A + 2 B: survives any battle length) or
  `none`. At turn start the cursor is on Mars; add `w300` after an enemy phase before the first key.
  The cursor cannot leave the unit's reachable squares: a path through water or out of range stops short.
  Acting in place: path out and back (`l1r1`). Select opens the map menu only on an empty square or a moved
  unit; menu cursors do not wrap (End turn = 5 x down). Each battle ends with messages that need A.
- **Any chapter, fast:** `sav:02_chapter2,LOADMAP:NN:CC,TALK*14,b,w40,b,w40,b,w40,b,w40,b,w40,w60` (NN = chapter
  hex, CC = hex(0x99 + chapter)): map with the army for every chapter tried (3-25; shots env_ch*).
- **Warp Mars:** `python3 games/nes/fire-emblem/tools/warp.py CHK OLDY.OLDX CURY.CURX DY.DX PATH` prints the route
  (pokes record + map cells, then moves him by PATH and opens the command menu). Cells: `72AF + y*32 + x`.
- **Survey by poke through the unit window** (`@start,...,a,w60` shows Abel's window): item ids 01-5C and class
  ids 01-18 are listed in the RAM map below; a cleric (13) with Live (36), a mage (12) with Fire (2B), Knight crest
  (50) at level 10 for promotion: shot routes in `shots/main/shots.txt`.
- **Buildings:** 47 = arena; 45 = armory (chapter 2) or convoy (chapters 4, 8): command depends on the chapter.
  No vendor found. Village gates `a5` give VISIT.
- **Open:** vendor/secret shop; CASTLE after a poke on a later turn (turn 4 gave only Item/Standby: the start
  set uses `ch1_castle` for its last five shots); other promotion items; Mamkute stones; mid-game bosses; ending.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Fire Emblem: Shadow Dragon and the Blade of Light (official 2020 name); patch title "Shadow Dragons and the Blade of Light" / ファイアーエムブレム 暗黒竜と光の剣 (Ankoku Ryuu to Hikari no Tsurugi) |
| Platform / model used | Famicom, NTSC (see `game.json`) |
| Release (region, year) | Japan, 20 April 1990 (source: Wikipedia); first official English release Switch 2020 |
| Developer / publisher | Intelligent Systems, Nintendo R&D1 / Nintendo (source) |
| Genre | turn-based tactical RPG |
| Players / save system | 1 player; battery, two files, saved at chapter clear; Suspend (verified) |
| Dump | header MMC4 (mapper 10), 256 KiB PRG, 128 KiB CHR, 8 KiB battery RAM; base SHA-1 `dbb7c47a...` |
| Patch | "Fire Emblem (USA).ips" = Polinym 2022 retranslation (owner). Not used: a 2017 "Official NoA names" beta patch, which needs a Quirino-translated ROM as base and is unfinished |

## Boot sequence
- Power-on: "1990", "Nintendo", "PRESENTS" (f60-f420), sword with "AT FIRST. THERE ARE DARK DRAGON, FALCION SWORD
  AND" (f600-f1000), logo and title from f1380, attract mode (class cards, e.g. Social Knight) from about f1740
  (verified, intake sheet).
- `TITLE` = `w1500` (title; checkpoint `title` = `TITLE,!`). Start opens BEGINNING (blank cartridge) or
  BEGINNING / LOAD FILE / COPY FILE / ERASE FILE (with a save).
- `NEWGAME` = Start, A (BEGINNING), A (File 1), w660 (map pan), then 9 `a,w150`: chapter 1 player phase
  (verified). A file with a save offers only the free file under BEGINNING.
- `LOADFILE1` = load File 1 from the title (verified with `sav:02_chapter2`).

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Title | Start | start menu | verified |
| Map | D-pad | move the cursor (the map scrolls) | verified |
| | A on own unit | select: unit window (name, class, level, HP, items) | verified |
| | A again on the same square | status page (strength ... resistance, EXP, portrait) | verified |
| | A on a destination | move there, command menu | verified |
| | A on empty square / enemy | map menu (empty square) | verified |
| | B | cancel / close | verified |
| | Select | map menu | verified |
| | Start | scrolls the view to the army (cursor jump, inferred) | partly verified |
| Command menu | A | Attack, Castle, Armory, Item, Standby (what applies) | verified |
| Attack | A | weapon list, then target; D-pad cycles targets, A fights | verified |
| Talk text | A | next lines; one press per page with `w150` | verified |
| Menus | A / B | confirm / back; YES/NO defaults to YES | verified |

Input timing: default press (hold 8, wait 40) works. Text needs `a,w150` per press; `mash:a` does not advance it.
After `select,w30,a` (List) the next A (jump to a unit) can be dropped inside one long route: add `settle`.

## Game structure
25 chapters (titles in `design/README.md`), each: map title + opening talk, then turns (player phase, enemy
phase). Clear: Mars moves onto the boss's castle gate, CASTLE, the freed lord talks, NEXT STORY, "Save your
progress?" YES, "Your data has been saved. Will you continue playing?" YES, next chapter (verified ch1 -> ch2).
Map menu: List (army roster), Storage (convoy, 40 slots), Funds (gold, map, turn), Suspend ("hold RESET while
you turn the POWER off"), Switch (Sound, Animation, Timer), End turn (verified). Recruits join through talk or
by chapter script (Oguma + 3 men at chapter 2, Caesar at chapter 8; verified).

## Shot plan
Captured 2026-11-30 (main 81, start 38; routes in `shots/<set>/shots.txt`):
- [x] boot/title/menus/story/map menu/unit windows (scout lines)
- [x] env: chapters 1, 2, 3, 4, 5, 6, 8, 10, 13, 15, 16, 23, 24, 25
- [x] battle: attack, counter, follow-up, terrain, damage, EXP, level-up, magic (Fire), staff (Live)
- [x] system: castle, next story, talk command, staff command, item use/discard, promotion, arena, convoy
- [x] recruit talk Sheeda -> Navarre (chapter 3), boss Gazack, boss Mediuth (chapter 25, transform + breath)
- [x] gameover, save prompt, suspend, armory
- [ ] vendor, secret shop, phase banner (PLAYER/ENEMY) shot, other promotions, dragon stone use, ending
- start set: title, menus, chapter 1 turns 1-4 played (thief, village 10000G, enemy phases, kills by Kain,
  Sheeda, Gordon, Jeigan), then the clear and save from `ch1_castle` (warp, not played).

## Strategy and walkthrough notes
- Chapter 1: Gazack (pirate, level 5, 24 HP, steel axe) waits next to Talis castle at the west end; pirates and a
  thief (heading for the villages) between. Abel from the start can reach the thief on turn 1
  (`left,down,down`, Javelin) (verified). Honest play: let pirates come to Jeigan/the cavaliers on forests, Mars
  takes the castle once Gazack falls.
- Fast fights: warp a unit next to an enemy (Read first), poke the enemy HP (red record + 3) for a kill, or give it
  skill (+8) to force hits. To lose (game over): Mars HP 1 (`poke:6A93=01`) and an enemy with skill 30.
- Late chapters with the level-1 roster are deadly: poke levels/stats/items in the blue records first (keep them
  realistic), or freeze Mars's HP.

## Naming
No name entry (Mars is fixed); the owner's name rule does not apply.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Load any chapter with the saved army | `sav:02_chapter2,LOADMAP:NN:CC` (CC = 0x99 + chapter, file checksum) | here (RAM) | verified ch4, ch8 |
| Chapter intro/map of any chapter | `@title,CHAPTER:NN` (map number poked right after File 1 is chosen) | here | verified 1-25 (roster may be empty) |
| Gold | `set:7678=NNN:2` (shown x10: 817 -> 8170G); in File 1 at 651D | here | verified |
| Unit warp | see Read first | here | verified ch1, ch2, ch4 |
| Remove a unit | pid (record +0) = 00 and its map cell = terrain | here | verified (Gazack) |
| Debug menu, codes | none found: TCRF and GameFAQs refused automated access (403) | | |

### Saves (rom/saves/fire-emblem/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| (none downloaded) | GameFAQs refused automated access | | | |
Own save: `saves/02_chapter2.sav` (committed; README there), File 1 = chapter 2, chapter 1 roster.

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 6A90 | 27 x n | blue units: +0 pid, +1 class, +2 level, +3 HP, +4 max HP, +5 EXP, +6 terrain under the unit, +7 str, +8 skill, +9 weapon level, +A speed, +B luck, +C defense, +D move, +F resistance, +10 y, +11 x, +13 4 items, +17 4 uses | StanHash/fe1 `unit.asm`, checked on 2nd and 11th record | verified |
| 7078 | 27 x n | red units, same layout (pid 81+ = bosses, 85 = generic) | same | verified |
| 72AF | 32 x h | map squares, row stride 32: terrain codes 30+ (30 plain, 31 forest), units as class*2 (+1 enemy) | dump vs screen | verified |
| 7674 | 1 | map (chapter) number | sram.asm | verified |
| 7675 | 1 | turn | sram.asm | verified |
| 7676 / 7677 | 1+1 | map height / width | sram.asm | verified |
| 7678 | 2 LE | gold / 10 | poke + Funds | verified |
| 008E / 008F | 1+1 | map cursor y / x | RAM diff of cursor moves | verified |
| item ids | | 01-04 swords, 05 Rapier, 0B Falchion, 0C Iron lance, 0F Javelin, 11-14 bows, 1B-1F axes, 22-29 stones, 2B Fire, 2C Thunder, 36 Live, 37 Relive, 38 Recover, 3A Warp, 40 Vulnerary, 42-44 keys, 50 Knight crest, 51 Hero proof, 52 Bishop ring, 53 Orion bolt, 54 Dragon whip, 5C Fire Emblem (full list: design/content.md) | poke + unit window | verified |
| class ids | | 01 Social knight, 02 Armor, 03 Pegasus, 04 Paladin, 05 Dragon knight, 06 Mercenary, 07 Fighter, 08 Pirate, 09 Thief, 0A Hero, 0B Archer, 0C Hunter, 0D Shooter, 0E Horseman, 0F Sniper, 10 Commando, 11 Mamkute, 12 Mage, 13 Cleric, 14 Bishop, 15 Lord, 16 General, 17 Mamkute, 18 Earth dragon; map cell = id*2 (+1 enemy) | poke + unit window | verified |
| 6000 | 0x544 | File 1: 24-byte unit records (no position), 6519 map, 651D gold/10, 6542 16-bit sum of 6000-6541 (LE) | diff + sum | verified |
| 0031-0032 | 2 | RNG (zRngA/B) | disassembly | source |
| 0304- | | battle work area (attacker stats, hit, damage, crit) | disassembly | source |
Tool: `python3 games/nes/fire-emblem/tools/units.py` prints both unit tables of the running session.

## Emulation notes
NTSC. The title shows from about f1380 and the attract mode starts near f1740: `TITLE` stops at f1500. Battle and
talk screens never settle (blinking cursor/arrow): end shots with `!` or a fixed wait. Enemy phases take 600-1800
frames on chapter 1. A position poke is drawn only after the map cell is written too (and the view scrolls).

## Checkpoints
| Name | What |
|---|---|
| title | title screen, f1500 |
| start | chapter 1, first player phase (new game, File 1) |
| ch1_castle | Mars warped south of Talis castle, Gazack removed, moved onto the gate: CASTLE menu |
| ch2_start | after the chapter 1 clear and the game's save; chapter 2 player phase |
| ch4_start / ch8_start | `sav:02_chapter2` + `LOADMAP`, first player phase |
| s_t1 ... s_t4_jeigan | start set: chapter 1 turns 1-4 played (after turn-1 actions, each turn start, each turn's moves) |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| StanHash fe1 disassembly | https://github.com/StanHash/fe1 (`include/wram.asm`, `sram.asm`, `structs/unit.asm`) | unit layout, map/turn addresses, RNG | 2026-11-30 |
| Data Crystal | https://datacrystal.tcrf.net/wiki/Fire_Emblem:_Shadow_Dragon_%26_the_Blade_of_Light | only a TBL page, no RAM map | 2026-11-30 |
| Wikipedia | https://en.wikipedia.org/wiki/Fire_Emblem:_Shadow_Dragon_and_the_Blade_of_Light | release facts, systems | 2026-11-30 |
| TCRF, GameFAQs, StrategyWiki game page | tcrf.net, gamefaqs.gamespot.com | unavailable (403) | 2026-11-30 |
| Nintendo eManual (Switch NES release) | csassets.nintendo.com (host not allowed) | unavailable; owner could fetch it | 2026-11-30 |

## Open questions
- ~~Which building code is the arena (47?)~~ 47 = arena (verified chapter 4 (5,15) from the left); 45 in
  chapter 4 (19,17) entered from below gives CONVOY. Vendor code still unknown.
- ~~Village visit failed~~ VISIT works on the gate square (chapter 1 (5,27): 10000G); the scout's test move
  had lost its first key press (see Read first).
- Start button on the map: exact function.
- Chapter-select roster: which chapters give an empty army with `CHAPTER` (use `LOADMAP` instead).
- Promotion items and the chapters with arenas/secret shops: no source reachable.
