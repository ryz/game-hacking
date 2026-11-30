# Little Samson - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/little-samson.nes` (SHA-1 e431682a..., USA, mapper 4), model ntsc. Always `play.py --name little-samson`.
  `@start` = first control in Samson's opening stage (Normal mode). No battery: progress is by 4-symbol passwords.
- **Checkpoints** (27, all pass `tools/cachecheck.py`): `title`, `menu` (START/PASSWORD), `stagesel` (Normal mode,
  four opening stages), `start` / `kikira` / `gamm` / `ko` (each hero's opening stage, that hero alone),
  `pwscreen` (empty password entry), `pw05` ... `pw15`, `pw1a`, `pw1c`: every Normal-mode password, each the start
  of that level with all four heroes and 3 lives. `pw1c` is the final stage (throne hall with the pink-robed
  figure); `pw1a` starts in the winged boss's arena.
- **Macros:** `TITLE`, `MENU`, `NEWGAME` (Normal, stage select), `NEWEASY`, `S_SAMSON/S_KIKIRA/S_GAMM/S_KO`,
  `PWSCREEN`, `PWTxx` (types the password of level xx and starts it; use after `@pwscreen`), `PWxx` (from power-on),
  `PAUSE` (= Start: character-switch screen), `GOD` (freezes all four life values full), `FIRE`/`FIRE10` (tap B),
  `WARP:xx` (any level 00-22 by freezing `$3F` during the stage-select start; Samson alone at first, then party
  poked to all four: `poke:0090=0F`).
- **Level ids** (`$3F`): 00 Samson, 01 Gamm, 02 K.O., 03 Kikira opening stages; 04 crab-boss pit; 05-15 the
  mixed stages (12-15 inside the skull castle); 16-22 boss arenas (warlords etc.); 23+ nothing (black).
  Thumbnails: `work/preview/nes/little-samson/levels.png` (rebuild with `preview.py little-samson work/scout/little-samson/levels.txt`).
- **Switch character:** Start opens the switch screen (life bars labelled L D G M, P=lives), Left/Right pick, Start
  confirms. Bits of `$90` say who is in the party.
- **Traps that cost calls:** a Select press does nothing (Start is the switch screen). The switch screen needs about
  40 frames after the stage begins (`S_*` macros already wait 200). PUSH START BUTTON blinks: pick the frame.
  Password `3MTT` (table row for level 0A) actually starts level 0C and `FWWF` starts 0A; the checkpoints are named
  after the table (`pw0a` shows 0C). `PWT12` includes the skull-castle cutscene (about 1200 frames); `PWT13/14`
  a short castle scene. While `GOD` is on, Samson blinks a lot (hit invulnerability): choose frames.
- **Boss life = `$9B`** (bar top right; 0x20-0x50 at the start). `BHIT` = `poke:009B=01,b:4,w6`, `BHIT10` = ten of
  them: from `WARP:xx,GOD,w10*10`, `BHIT10` x8 ends warlord fights; then `w10*30,w10*30` shows the password
  (7XGN after arena 16). Several bosses then change form (16 green monster, 19 winged demon, 22 bone dragon,
  1A beast with a second bar whose life is NOT in `$9B`: open). Final boss (`@pw1c`) pushes Samson left; not beaten.
- **GOD is not enough against big hits:** the 1A beast killed Samson held at 8; hold `0097=14` (his password max 20).
- **Climbing:** Samson grabs walls; climb by repeating `a+right:14,right:6` against the wall (or the left-hand
  version). The shaft of Samson's stage needs left-wall climbing past a blue shell creature (open).
- **Honest stage routes:** `games/nes/little-samson/tools/bot.py` (greedy search over jump/run/attack token groups,
  scored by $2F/$2E scroll + $5B screen x, vertical $33/$32 + $59; per-run state files) found Kikira's whole
  opening stage: checkpoint `s_kikira_clear` (stage select after Kikira's clear). Samson's to the shaft; Gamm
  lost a life; K.O. stuck at a tree-stump wall (needs climbing candidates).
- **Open:** items other than the heart; Gamm's and K.O.'s opening stages and the opening bosses; Samson's shaft;
  the 1A beast's life; the final boss and the ending.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Little Samson / Seirei Densetsu Lickle (聖鈴伝説リックル) |
| Platform / model used | NES, ntsc (see `game.json`) |
| Release (region, year) | USA, November 1992 (Japan 26 June 1992, Europe 13 March 1993) (source: Wikipedia) |
| Developer / publisher | Takeru / Taito (title screen: "© TAITO 1992 © TAKERU 1992", verified) |
| Genre | side-scrolling action platformer, four switchable heroes |
| Players / save system | 1 player; passwords (4 symbols), no battery |
| Dump | iNES/NES 2.0, mapper 4 (MMC3), PRG 256 KiB, CHR 128 KiB, CRC32 90ca728b |

## Boot sequence
- Power-on: title logo with copyright (frame 60), then the attract intro (dark mountain with a falling light,
  throne room, the green warlord before the castle), then back to the logo (frame ~1800). Verified on the intake sheet.
- `TITLE` = `w200,start,w60`: Start during the intro jumps to the title with PUSH START BUTTON (verified).
- `MENU` = `TITLE,start,w60`: START / PASSWORD (verified). START -> EASY / NORMAL (Start confirms) -> stage select.
- `NEWGAME` = `MENU,start,w90,down,start,w120`: Normal mode, stage select (verified). On the stage select,
  Up/Down move the hand between the four stage pictures (Samson, Kikira, Gamm, K.O. from top to bottom), Start
  starts it; A only spins the hand (verified).
- `start` checkpoint: `@stagesel,start,w200`, Samson in his opening stage, 2 lives (P=02), 4-segment life bar.

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Intro | Start | skip to title | verified |
| Title / menus | Up/Down, Start | move cursor, confirm (A does not confirm on the stage select) | verified |
| Password entry | D-pad, A, Start | move over the 4x8 symbol grid, A enters a symbol (4 total), Start checks | verified |
| Password entry | B | deletes the last symbol (code at bank 24 $9733) | source (code), not tried |
| Gameplay | Left/Right | walk | verified |
| | A | jump; Kikira: A again in the air flaps/hovers | verified (`ctl.txt` sheet) |
| | B | attack: Samson throws a bell, Kikira breathes fire, Gamm punches, K.O. drops a bomb (bursts ~60 frames later, `@ko,b:4,w40`) | verified |
| | B held (Kikira) | charged fire: glow while held (`b:90`), bigger fireball on release | verified |
| | Up+B (Gamm) | punch in other directions | source; not seen at `up+b:6` |
| | Start | character-switch screen (also pauses); Left/Right choose, Start confirms | verified |
| | Select | nothing seen | verified |
| Samson | A (short, 14 frames) + toward the wall, repeated | climb a wall by jumping on it again and again | verified (`system_samson_climb`) |
| K.O. | as Samson | climb walls and ceilings | source |
| Gamm | - | walks on spikes (verified `system_gamm_spikes`), slow, strong (source) | verified/source |
| K.O. | - | fits narrow passages, least health | source |

Input timing: the default press (hold 8, wait 40) works everywhere tried; `w20` between moves on the password grid
is enough. Right after a stage starts, the Start press is ignored for a short while (wait ~40 frames).

## Game structure
- Title -> START (EASY / NORMAL) or PASSWORD. Easy has no passwords past level 11 (table) and per the source does
  not reach the true final boss.
- Stage select: the four opening stages (one per hero, playable alone, any order) (verified screen; source:
  "tutorial stages"). Afterwards the stages are linear with all four heroes; a password is shown after each boss
  (source).
- Levels by id (`$3F`, verified by warp, names descriptive):
  | Id | Look | Password (Normal) |
  |---|---|---|
  | 00 | Samson: snowy mountains, grass ledges | stage select |
  | 01 | Gamm: rocky cave with ammonite fossils | stage select |
  | 02 | K.O.: dark forest, purple light | stage select |
  | 03 | Kikira: above the clouds | stage select |
  | 04 | cave pit with a giant red crab (boss) | - |
  | 05 | red cliffs, fang-lined pits | GWLH |
  | 06 | ice tower | D6HL |
  | 07 | floating ruins over a sky | 7XGN (table also has K7W6, not tried) |
  | 08 | lavender sky, green plain | ?2FK |
  | 09 | purple crags, pink rock | C92K |
  | 0A | red-sky jungle | FWWF (table row of 0C) |
  | 0B | tall forest | V5?3 |
  | 0C | yellow rock and blue crystal | 3MTT (table row of 0A) |
  | 0D | purple sunset, lava pit | XBQQ |
  | 0E | slope with ammonite | XSRR |
  | 0F | red forest | ZW4& |
  | 10 | above the clouds (second visit) | KK7B |
  | 11 | castle interior, skull balconies | GPLH |
  | 12 | skull castle: overgrown hall (after the castle cutscene) | JR6P |
  | 13 | skull castle: vines and ledges | 0ZZ6 |
  | 14 | skull castle: stained glass | BN7Z |
  | 15 | skull castle: stained glass over spikes | ?9MW |
  | 16-22 | boss arenas: green warlord (16), pink warlord (18), yellow warlord on flesh rock (19), winged boss on the temple roof (1A), ice hall boss (1D), cave boss (1E), others dark | 1A: 8NBX |
  | 1C | final stage: throne hall, pink-robed figure | N0QB |

## Shot plan
Done 2026-11-30: `main` 77 shots, `start` 27 shots (see `shots/*/index.md`). Not captured: bell, crystal orb,
potion, 1-up pick-ups; opening bosses of Samson/Gamm/K.O.; the ending.

Scout plan (kept):
Previewed plan (35 lines) in `shots.txt` (commented lines with routes; sheet `work/preview/nes/little-samson/plan*.png`):
boot 1, cutscene 4 (intro x3, skull castle), title 1, menu 2, map 1 (stage select), save 1 (password entry),
gameplay 15 (four opening stages, 9 later levels, final stage), system 6 (each hero's attack, jump, hover,
switch screen), hud 1, boss 2, gameover 2. Still to find (listed in `shots.txt`): K.O.'s bomb, climbing,
Gamm on spikes, charged fire, items on the ground (heart, bell, crystal orb, potion, 1-up), each opening
stage's boss, the password shown after a boss, the ending. `start` set: `@title` -> `@menu` -> difficulty ->
`@stagesel` -> Samson's stage played honestly to its boss and the first password.

## Strategy and walkthrough notes
- Use `GOD` (`freeze:` of all four life values) for boss and late-stage shots; `poke:0091=03` for lives.
- Later stages: start from `@pwXX` (all four heroes, lives 3). Switch hero with `PAUSE,right,w30,start,w90`
  (Kikira), `right` x2 Gamm, `left` K.O.
- Warlord bosses teleport around their arena and throw orbs; bells only hit while they stand (frames in
  `work/preview/nes/little-samson/routes.png` runs of 2026-11-30). 40 taps of B took part of the green warlord's
  bar in one play session.
- Game over: `poke:0091=00` then lose the life (`poke:0097=01` + walk into the first slug): GAME OVER at +450,
  CONTINUE/END at +630 frames after `a+right:30,right:60` (verified).

## Naming
No naming in this game.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Passwords, all levels | `PWxx` / `@pwscreen,PWTxx`; table `python3 games/nes/little-samson/tools/pw.py` (decoded from the ROM: bank 24 $9947, 21 rows Easy+Normal, level and `$A2` at $99EF) | ROM | verified (all Normal ones) |
| Easy passwords | CLZT 05, VM84 06, ?2KC 07, QLXZ 08, J62? 09, 1NWB 0A, BCWR 0B, 4RD7 0C, PHC& 0D, 5JSQ 0E, NS6K 0F, BN&S 10, DP03 11, 40N6 1A, 40N7 07, NB50 1C | ROM | not tried |
| Level warp | `WARP:xx` = freeze `$3F` while the stage select starts | almarsguides.com AR "level modifier 003F" (search snippet) | verified 00-22 |
| Invincibility | `GOD` | own RAM | verified (Samson) |
| Party | `poke:0090=0F` all four heroes | own RAM | verified |
| Lives | `poke:0091=NN` (P=NN on the switch screen) | own RAM | verified |
Debug menu / sound test: none found (TCRF page unreachable: 403).

### Saves (rom/saves/little-samson/, never committed)
None: the cartridge has no battery; passwords instead.

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 003F | 1 | level id (see table) | AR code, verified by warp |
| 0050 | 1 | active hero 0 Samson, 1 Kikira, 2 Gamm, 3 K.O. | stage-select diff, verified with the switch screen |
| 0090 | 1 | party bits: 1 Samson, 2 Kikira, 4 Gamm, 8 K.O. (password start sets 4F) | diff, verified |
| 0091 | 1 | lives (P=) | find after a death, verified |
| 0093-0096 | 4 | max life Samson, Kikira, Gamm, K.O. (2 per bar segment; start 8, 8, 16, 4) | poke, verified (Samson) |
| 0097-009A | 4 | current life, same order | poke + damage, verified (Samson) |
| 009B | 1 | boss life (bar top right); a hit at 1 ends the boss's first form | find + poke, verified |
| 002E-002F | 2 | horizontal scroll (pixel, page) | diff, verified |
| 0032-0033 | 2 | vertical scroll (larger = lower) | diff, verified |
| 0059 / 005B | 1 each | hero screen y / x | diff, verified |
| 009C | 1 | 80 = Normal mode (set by password check) | code bank 24 $982F |
| 06F0-06F3 | 4 | password symbols being entered (0-31 = BCDFGHJKLMNPQRSTVWXZ0123456789?&) | find, verified |
| 0000 | 1 | password cursor (row bits 3-4, column bits 0-2) | code |

## Emulation notes
ntsc, deterministic. The title's PUSH START BUTTON and the switch screen's labels blink; boss rooms and stage
screens never settle (animated enemies): use `!` frames. After a hit (or with `GOD`) Samson blinks.

## Checkpoints
See Read first. `s_kikira_clear` (start set): Kikira's opening stage cleared by the bot route, stage select. `pw0a` / `pw0c` start levels 0C / 0A (password table quirk). `title` sits on a frame with PUSH
START BUTTON blinked off.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Wikipedia | https://en.wikipedia.org/wiki/Little_Samson | release dates, developer, heroes' abilities, items, Easy/Normal | 2026-11-30 |
| almarsguides.com (search snippet only; host not reachable) | https://almarsguides.com/Retro/Walkthroughs/NES/Games/LittleSamson/ActionReplay/LevelModifier/ | `003F` = level | 2026-11-30 |
| ludo.guide (snippet only; host not reachable) | https://www.ludo.guide/guide/samson/samson-part-26 | partial password list (did not match the ROM; not used) | 2026-11-30 |
| TCRF, StrategyWiki, GameFAQs, gamehacking.org | tcrf.net/Little_Samson etc. | unavailable (403) | 2026-11-30 |
| ROM | bank 24 $9700-$9A00 | password entry and table | 2026-11-30 |

## Open questions
- ~~Boss life address~~ `$9B` (found 2026-11-30); the second forms' life is elsewhere.
- What `$A2` (from the password table) means; the second level-07 row (K7W6 / 40N7).
- Items: names and look of heart, bell, crystal orb, potion, 1-up (source: Wikipedia); where in the opening stages.
- Item/instruction-manual names (manual not found online from here).
- The ending after level 1C (Normal: true final boss per source).
