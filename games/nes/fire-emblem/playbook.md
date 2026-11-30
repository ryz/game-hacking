# fire-emblem - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/fire-emblem.nes` = Japanese dump + Polinym 2022 English retranslation (game.json "source").
  NTSC. Always `play.py --name fire-emblem` (other scouts run in parallel). Checkpoints: `title`, `start`
  (chapter 1, first player phase), `ch1_castle` (Mars on Talis castle, CASTLE command), `ch2_start` (after the
  game's own save), `ch4_start`, `ch8_start` (chapters loaded from the save with a poked map number). All six
  pass `tools/cachecheck.py` (2026-11-30).
- **Plan:** `shots.txt` has 43 previewed lines (title, menus, map menu, unit windows, a full battle, boss,
  game over, castle clear, save prompt, armory, chapter intros). Copy them into the working set and shoot.
- **Controls:** A on a unit = select it (unit window); A again on the same square = status page; move the cursor
  and A = move there, then the command menu (Attack/Castle/Armory/Item/Standby). A on an empty square or
  Select = map menu (List, Storage, Funds, Suspend, Switch, End turn). B = cancel. Talk text: one `TALK`
  (`a,w150`) per press; `mash` does not advance text.
- **Any chapter, fast:** `sav:02_chapter2,LOADMAP:NN:CC` (NN = chapter in hex, CC = hex(0x99 + chapter), e.g.
  `LOADMAP:04:9D`, `LOADMAP:08:A1`, `LOADMAP:19:B2` for 25), then `TALK*k` until the map shows (ch4 k=7, ch8 k=8;
  one more opens the map menu: harmless, B closes it). The army is the chapter 1 roster at level 1 plus whoever
  the chapter itself adds. `@title,CHAPTER:NN` (new game, map poked) only shows the chapter's intro talk and map:
  its roster can be empty (chapter 4).
- **Warping a unit** (no redraw problem if done before the cursor scrolls there): set y/x in its record
  (record + 0x10/0x11), write the class cell code (jid*2, Mars = 2A) at `72AF + y*32 + x` and restore the old
  square from the record's +06 byte (terrain under the unit, usually 30). Then `select,w30,a,w60,a,w60,a,w60`
  (List, jump to Mars, select him) and move with the D-pad. In a single preview route the jump-A is sometimes
  lost (chapter 4): split it over `play.py do` calls or add waits and check the frame.
- **Traps:** CASTLE (seize) appears only when Mars *moves* onto the castle gate square (chapter 1: y4 x5), not
  when poked onto it. `a,w150*13` repeats only the wait: use `TALK*13`. Enemy phases are long (600-1800 frames).
  The game saves only at chapter clear; no `01_start` save exists.
- **Open:** village visit, vendor, arena, talk/recruit, level-up and promotion routes (see Shot plan); the
  `start` set needs chapter 1 played honestly (several turns) up to the save after the clear.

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
Lines with routes are in `shots.txt` (previewed: `work/preview/nes/fire-emblem/plan.png`). Planned ids:
- [x] boot/title: `boot_nintendo`, `cutscene_attract_text`, `title_screen`, `extra_attract_class`
- [x] menus: `menu_beginning`, `menu_file`, `menu_load_file`, `menu_load_file1`, `menu_map`, `options_switch`
- [x] story: `cutscene_prologue_pan`, `dialogue_ch1_intro`, `dialogue_ch1_sheeda`, `dialogue_ch2_oguma`,
  `dialogue_ch4_intro`, `dialogue_ch8_intro`, `dialogue_ch24_intro`, `dialogue_ch25_intro`, `cutscene_ch1_clear`
- [x] map/env: `env_ch1_start`, `env_ch2_start`, `env_ch4_start`, `env_ch8_start`, `gameplay_enemy_phase`
- [x] units: `inventory_unit_window`, `inventory_unit_status`, `inventory_list`, `inventory_storage`, `system_funds`
- [x] battle: `gameplay_command_attack`, `battle_weapon_select`, `battle_terrain`, `battle_attack`,
  `battle_damage`, `battle_exp`, `boss_gazack`
- [x] clear/save/fail: `system_castle_command`, `system_next_story`, `save_prompt`, `save_done`, `save_suspend`,
  `gameover_mars_fell`, `gameover_no_save`, `shop_armory`
- [ ] `shop_vendor`, `minigame_arena` (wager screen + fight), `system_village_visit`, `dialogue_recruit_talk`
  (Sheeda talks to Navarre in chapter 3, Mars to Julian/Lena: source memory, check), `system_levelup`,
  `system_promotion` (needs a promotion item), `battle_heal_staff` (Lena), `battle_magic`, `battle_dragon`
  (manakete), `boss_medeus` (chapter 25), `env_*` for castle interiors (ch6, ch12, ch25), desert (ch15), snow?
  Method: `LOADMAP` to the chapter, warp a unit next to the building, move onto it.
  Map cell codes seen: 45 = shop building (chapter 2 (10,7) is the Armory, entered from the right; in chapter 4
  (19,17) could not be entered from above), 47 = a round building (chapters 4, 8, 11, 16, 18, 20: arena or
  vendor candidate), 3x2 `b6 a6 b7 / a7 a5 a8` = village (a5 the gate, thieves stand on it), 4c = castle gate
  (seize), 4a/46/48 = houses/decor (no command). Full code grids: `work/scout/fire-emblem/maps_raw.txt` (rebuild:
  `preview.py ... chapters.txt --peek 7676:2 --peek 72AF:1088`), `grid.py cNN` prints one.
- `start` set: title, menus, chapter 1 intro, then play chapter 1 honestly (Abel/Kain cavaliers, Jeigan;
  the thief raids the villages), clear and save. Several turns with enemy phases.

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

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| StanHash fe1 disassembly | https://github.com/StanHash/fe1 (`include/wram.asm`, `sram.asm`, `structs/unit.asm`) | unit layout, map/turn addresses, RNG | 2026-11-30 |
| Data Crystal | https://datacrystal.tcrf.net/wiki/Fire_Emblem:_Shadow_Dragon_%26_the_Blade_of_Light | only a TBL page, no RAM map | 2026-11-30 |
| Wikipedia | https://en.wikipedia.org/wiki/Fire_Emblem:_Shadow_Dragon_and_the_Blade_of_Light | release facts, systems | 2026-11-30 |
| TCRF, GameFAQs, StrategyWiki game page | tcrf.net, gamefaqs.gamespot.com | unavailable (403) | 2026-11-30 |
| Nintendo eManual (Switch NES release) | csassets.nintendo.com (host not allowed) | unavailable; owner could fetch it | 2026-11-30 |

## Open questions
- Which building code is the vendor and which the arena (47?); how to enter 45 in chapter 4.
- Village visit: the 3x2 village gate did not give VISIT in a quick chapter 2 test (move may have failed).
- Start button on the map: exact function.
- Chapter-select roster: which chapters give an empty army with `CHAPTER` (use `LOADMAP` instead).
- Promotion items and the chapters with arenas/secret shops: no source reachable.
