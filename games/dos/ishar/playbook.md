# Ishar: Legend of the Fortress - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/ishar.zip` (CD-compilation folder ISHAR1, SHA-1 e0b68d9f...). Model `svga-7800`. Boot through
  DOSBox Pure's menu to `START.EXE` (`BOOT`). No copy protection in this release, no install needed: the game
  saves into `C:\ISHAR1\` (the ZIP folder). Checkpoints: `title`, `language`, `start` (first control),
  `party2` (Aramir + Kyrian outside the Angarahn tavern) and the chain between (Checkpoints below).
- **Macros:** `TITLE` (title, settled), `NEWGAME` (title -> keypad 1 = English -> first control),
  `CLICK:X:Y` / `RCLICK:X:Y` / `PT:X:Y` take **screen pixels** (320x200; PT moves 4 x X counts),
  `SAVE:name` (keypad 9, Save, OK to the 1000 PO fee, type name, Enter), `LOAD:name`,
  `STATS1` (Aramir's power/exp/gold panel), `WARP:XX:YY` (poke position, turn left+right to redraw: area name
  and view follow), `PARK` (pointer to the top-right corner, off any text), `HIDE` (pointer to 319,199: off
  screen, use this at the end of every shot), `WARPF:XX:YY:0F` (also pokes the facing copy: unreliable).
- **Facing after WARP varies** (13F7E is only a copy; the kp1 of WARP is sometimes dropped): always preview with
  `--peek 13F7C:3` and add kp1/kp3 turns. Moves forward use the facing: 1 N (y-1), 2 E (x+1), 3 S, 4 W.
- **The island = six 54x90 map sections** CONT1-6.FIC, live copy at 0x14F4A (name "CONTn.FIC" at 0x14F3A),
  cell = x*90 + y; codes: 00 open, 01-25 scenery, E5/E6 forest, CC-CE water, EB-F6 houses (F0 shop door, ED
  tavern), AF/B0 magic gates, AB signpost, A9 sword in the ground, DF-E2 giant oaks, 36-39 bridge. Walking east
  off x=35 loads the next section at x=00 (open rows: `work`-style scan, e.g. `@start,WARP:31:22,kp8*8` = `c2`).
- **Keys (verified):** keypad 8 forward, 2 back, 4/6 step left/right, 1/3 turn left/right 90 degrees, 7 tactics
  board, 9 disk menu (Ctrl is not needed). Arrow keys = keypad 8/2/4/6. F1 = ACTION menu of member 1, F2 = ATTACK
  of member 1, F3 = ACTION of member 2 (so F(2n-1)/F(2n) per member, source: manual F1-F10). Language menu
  needs **keypad** 1-4 (the top-row 1 does nothing).
- **Fights are real time:** F2 every 30 frames won the first fight (3 warriors); idle 1500 frames = game over.
- **Traps that cost calls:** (1) preview sheets have a 14-pixel label above each tile: take click Y from native
  frames, not from the sheet (cost this scout ~6 calls). (2) Clicking the DISK icon does nothing, use keypad 9.
  (3) The second line of the disk menu is LOAD: a typo there gives "FILE NOT FOUND", not a save failure.
  (4) Houses: walking into a door enters it only for shops/taverns; ordinary houses stay shut (east house at
  x=12 y=3A). (5) Gold shown = thousands word x1000 + a units part not found yet; poke only the thousands.
- **State:** captured 2026-11-30: `main` 61 shots, `start` 30 shots (honest, to the first save), lenses done.
  Checkpoints added: `party3` (three members, second village), `c2` (section 2). Open: spell effects, pick
  lock, more opponents (EN1.FIC enemy table not decoded), temple/caves/walled town not located.
- **Commands (verified):** Kill / Dismiss / First aid = ACTION line, then click the member's portrait (Kyrian
  at 78,165). Buy = click a ware (names it), then click a portrait (pays at once). Eat/Sleep = tavern line then
  OK (272,131). Cast spell = ACTION (30,192). Second tavern: `WARP:26:37` then face east, kp8.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Ishar: Legend of the Fortress (French original "Ishar: La Légende de la Forteresse"; title screen in English) |
| Platform / model used | DOS, `svga-7800` (VGA 320x200) |
| Release (region, year) | Europe 1992 (Wikipedia); this dump: CD compilation folder `ISHAR1`, files dated 1996-05-28, START2.EXE/Install.bat 1999 (verified: ZIP listing) |
| Developer / publisher | Silmarils (Wikipedia); designers Michel Pernot, Pascal Einsweiler |
| Genre | first-person real-time party RPG, mostly outdoors, step movement on a grid |
| Players / save system | 1 player; save files `NAME.SAV` in `C:\ISHAR1\`, saving costs 1000 gold (verified) |

Programs in the ZIP (verified): `Install.bat` only makes `%1\ISHAR1` and prints "type START from your CD-ROM";
`START.EXE` (1996, packed) is the game; `START2.EXE` (1999, unpacked) is the same game with the Silmarils SETUP
built in (strings: "S I L M A R I L S  S E T U P by Julien Pierre", "Type DEL to enter game SETUP", video,
joystick, mouse, keyboard AZERTY/QWERTY/QWERTZU, sound card, save setup -> `START.STP`). START2 boots to the
same logo and intro; Delete during its start did not open the setup here (two tries). `START.STP`
(`RBVVSBP1J0M1KQ`) is that setup's saved choice, not a serial. Both programs look for a writable drive with
`\ISHAR1` by writing `cd.tst` (code at physical 0x3BE0) and save there; the ZIP is writable, so saves work.

## Boot sequence
- Intake probe: `work/intake/dos/ishar/sheet.png`; vault smoke sheet `work/vault/smoke/dos/ishar/sheet.png`.
- DOSBox Pure menu: `ISHAR1\INSTALL.BAT`, `ISHAR1\START.EXE`, `ISHAR1\START2.EXE`, (blank), Go to Command Line.
- `BOOT` = `w120,down,enter,w600`: START.EXE -> Silmarils logo (animated sparkle, waits for a key).
- A key (space) on the logo plays the intro by itself: hooded sorcerer at a skull gate (+300 frames), the
  fortress in the sky over a waterfall (+600), the title text (+900, still from then on). `TITLE` =
  `BOOT,space,w1000` (verified, settles).
- Space on the title -> language box (1 English, 2 Francais, 3 Deutsch, 4 Italiano); **keypad 1** picks English
  (verified; top-row `1`, Enter and a mouse click do nothing). `NEWGAME` = `TITLE,space,w300,kp1,w300`.
- No character creation: the game starts at once with Aramir (Warrior, human, level 1, 2000 gold) alone in a
  meadow in FRAGONIR at x=0B y=1D facing east (verified).
- No copy protection seen anywhere up to the first save (verified; the CD release).

## Controls
Screen: 3D view top-left (256x130), right panel (area-name scroll, compass, tactics icon, DISK icon, six arrow
buttons), bottom five member slots, each with ACTION/ATTACK buttons, portrait/hands/stats box and life bar.
| Context | Input | Action | Status |
|---|---|---|---|
| Logo / title | space | start intro / to language box | verified |
| Language box | kp1-kp4 | English / French / German / Italian | verified (kp1) |
| Field | kp8 / up, kp2 / down | step forward / back | verified |
| Field | kp4 / left, kp6 / right | step sideways left / right | verified (position changes) |
| Field | kp1 / kp3 | turn 90 degrees left / right | verified (facing 2 -> 1 / 3) |
| Field | kp7 | tactics board (5x5) in the right panel | verified |
| Field | kp9 | disk menu: Save current game / Load previous saved game / Play a new game / Exit | verified |
| Field | arrow buttons in the panel | same moves as the keypad | verified (clicks at 266/287/309, y 95/120 move or turn) |
| Field | F1, F3 | ACTION menu of member 1, 2 | verified |
| Field | F2 | ATTACK with member 1 (real time; the button changes colour while the swing lasts) | verified, F4..F10 source |
| ACTION menu | click line | Give item, Give money, Kill, Dismiss, Recruit, Cast spell (casters) / Pick lock, Orientation, First aid, Map, Exit | lines at y 143,153,163,172,182,192; left column x~30, right x~170 (verified) |
| Member box | click portrait (x 14, y 150) | portrait -> hands (items in hands) -> stats (power, psy, phys bars, experience, gold) | verified |
| Shop / tavern | click | OK (272,131), EXIT text (300,131), EXIT block (285,110) leaves | verified |
| Tavern bar | click | Listen (30,131), Eat (110,131), Sleep (200,131), Recruit (280,131) | verified |
| Any | Esc | pause (source); Ctrl+X quit (source) | source |
| Field | Ctrl+kp9 | also opens the disk menu | verified |
Mouse: `mouse:DX:DY` moves 4 counts per pixel horizontally and vertically (measured with the drawn pointer: 300
counts -> 75 px); the hotspot is the arrow tip. Clicking the DISK icon (around 296-304, 56-72) never opened the
menu in 6 tries: use kp9.

Input timing: default press (hold 8, wait 40) works everywhere tried; `kp8*N` walks N squares; a step takes the
40-frame wait. Movement into a wall/water simply does not change the position.

## Game structure
Island of Kendoria (map from ACTION > MAP), regions named on the scroll: FRAGONIR (start), ANGARAHN (south, the
first village), and from the ROM text: OSGHIROD, LOTHARIA, RHUDGAST, FIMNUIRH, ARAGARTH, KANDOMIR, SILMATIL,
URSHURAK, BALDARON, VARGAEON, ZENDORIA, HALINDOR, ULDONYAR, VALATHAR, ELWINGIL, FHULGROD, ISHAR, L'OCEAN (ROM text,
memory 0x2F5B2). Goal (Wikipedia): Aramir must defeat the sorcerer Krogh, who killed Lord Jarel, in his fortress
Ishar, helped by Jarel's surviving companions. Party up to five; recruiting and dismissing go to a team vote; a
member can be killed by another (source: Wikipedia, manual).
Verified map so far (x right/east, y down/south; coordinates hex):
- Start x=0B y=1D facing E in Fragonir: water at x>=1F on row 1D, coast at y<=15 (column 0B) and x<=05.
- Walking south along x=0B: Angarahn from y~36; forest blocks at y=3A.
- Angarahn village: house wall at x=0E y=36; a fight with three warriors triggers at x=0D y=39 (stepping right
  three times from `wall`); timber houses at x=10/12; **shop** door north of x=11 y=35 (walk north into it);
  **tavern** door east of x=11 y=38 (face east, step forward: `WARP:11:38,kp8` from anywhere facing E); a locked
  house door east of x=11 y=3A.
- Tavern: Listen (rumour), Eat (meal 500 GP), Sleep (room 900 GP), Recruit (Kyrian, Ranger).
- Second village x=23-27 y=32-37 (same look): tavern ED at 27:37 (enter from 26:37 facing E; recruit
  "Unknown", Occult Monk, MAGIC MISSILE 1), shop F0 at 26:32.
- Bridge y=11 x=19-21 (enter from 17:11 facing E): a barbarian guards it and kills Aramir alone; with
  `freeze:14142=0C` 16 F2 swings win. The bridge ends at open water (21:11).
- Magic gate AF at 11:43: walking in from 12:43 facing W lands at 14:0E among great oaks.
- Section 3 (CONT3, reached by edge walks from `c2`: `WARP:32:00,kp8*4`): sword in the ground at 2A:05,
  signpost by a lake at 31:4D, a red-veiled gate B0 at 04:34. Section 4 village codes (13:06 shop F0, 16:0A
  tavern ED) drew as empty grass in the frames taken (facing or region graphics: unclear).
- Shop: six wares, 320 / 900 / 1800 / 1200 / 500 / 300.

## Shot plan
Lines with routes in `shots.txt` (main: active lines; start: `#start` lines), previewed on
`work/preview/dos/ishar/main_plan.png`, `main_plan_2.png`, `start_plan.png`.
- main: captured 2026-11-30, 61 shots (published `shots/main/`): the scout's 37 plus HUD with three members,
  monk recruit and two-voter vote, Kill, Dismiss vote, Cast spell lists, Eat and Sleep, ware names and a
  purchase, the bridge barbarian (two shots), bridge, magic gate and arrival, signposts, second village,
  section-2 oaks and deep forest, sword in a meadow. Not taken: First aid (no visible change), Pick lock (no
  result), spell effect, temple, cave, other opponents.
- start: captured 2026-11-30, 30 shots (published `shots/start/`).
- start (21): logo -> intro -> title -> language -> first view -> map -> walk south -> house -> fight -> win ->
  village -> tavern -> rumour -> recruit -> card -> vote -> party -> disk menu -> fee -> name -> back in play.
  Played honestly (no pokes).

## Strategy and walkthrough notes
- Aramir alone wins the first fight by attacking (F2) every 30 frames; he ends with about 5 of 12 life. Doing
  nothing kills him in ~1500 frames.
- Money: Aramir starts with 2000; a save costs 1000, a meal 500, a room 900. For more, poke the thousands word
  (realistic: 3-8 thousands) or recruit members (they bring their own gold, Kyrian 200; source: CRPG Addict
  via search snippet: recruit then kill members for their gold).
- Recruiting: tavern > Recruit > click the face (30,30) > OK (127,133) on the card > OK (127,133) after the vote.
- Exploration is cheapest with `WARP:XX:YY` plus `--peek 13F7C:3` in preview batches.

## Naming
No naming: Aramir and the recruits have fixed names. Save files are named; use `ryz` (`SAVE:ryz` -> RYZ.SAV).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Warp | `WARP:XX:YY` = poke 13F7C/13F7D, kp1,kp3 to redraw (area name follows) | RAM, this scout | verified (`NEWGAME,WARP:11:38,kp8` enters the tavern) |
| Gold | `poke:1414E=05` (Aramir, thousands; member n at 1414E+2n) | RAM | verified (5000 / Kyrian 7200 shown) |
| Saves | `sav:02_angarahn_party2,NEWGAME,LOAD:ryz` | this scout | verified |
| Cheats, debug menu, level select | none found: GameFAQs/StrategyWiki refused automated access, TCRF has no page in search | - | - |

### Saves (rom/saves/ishar/, never committed)
None downloaded. Own saves (committed, `saves/README.md`): `01_start` (Aramir at the start, 1000 gold),
`02_angarahn_party2` (Aramir + Kyrian outside the tavern). Load: `sav:NAME,NEWGAME,LOAD:ryz` (verified both).

## RAM map (for `game.json` "ram" watches and pokes)
Physical addresses (same every boot with this ZIP and model). The block at 0x13F60 is what the save file holds
(save file bytes 0x30.. appear at 0x13F90..).
| Address | Size | Meaning | How found |
|---|---|---|---|
| 13F7C | 1 | x (east +1) | step diff, poke (WARP) verified |
| 13F7D | 1 | y (south +1) | sidestep diff, poke verified |
| 13F7E | 1 | facing 1 N, 2 E, 3 S, 4 W | turn diff (2 -> 1 left, -> 3 right, 2 -> 1 -> 4) |
| 1410C | 8 x 5 | member names ("ARAMIR", "KYRIAN") | peek |
| 14134 | 2 | party size? (2 with Kyrian) | peek, not tested |
| 14136 + 2n | 2 | experience of member n (Aramir 350 after the first fight) | peek against the sheet |
| 14142 + 2n | 2 | life of member n (12 full, 5 after the fight) | peek, poke not checked on screen |
| 1415A + 2n | 2 | maximum life? (12, 12) | peek |
| 14F3A | 10 | name of the loaded map section, "CONT1.FIC" .. "CONT6.FIC" | memory search |
| 14F4A | 4860 | live map of the section, 54 x 90, cell = x*90 + y (codes in Read first) | matched CONT1.FIC, then CONT2 after an edge walk |
| 12C80 | 4860 | a second copy of section 1's map (not updated on a section change) | memory search |
| 13F80 | 1 | 01 at start; poking 02 changed nothing visible (not the section number) | poke test |
| 1414E + 2n | 2 | gold of member n in thousands (shown x1000 plus a units part kept elsewhere: Kyrian 200) | poke verified for n=0 and n=1 |
Gold, experience and life live in this conventional-memory block; a full search of extended memory (16 MB) for
the gold value found nothing, so do not look in EMS.

## Emulation notes
- Model `svga-7800` (intake default) runs at a playable speed; no change needed.
- The outdoor view has wandering figures and clouds: frames differ with timing, but every planned screen settles.
- cachecheck: `disk_menu`, `gameover`, `shop_wares`, `party2` differ from the flat replay in memory only
  (cold == hit: shots on them reproduce); all frames on the sheet are right.
- The 3D view does not redraw after a position poke until a turn: WARP turns left and right.

## Checkpoints
`checkpoints.txt`, chain title -> language -> start -> wall -> fight -> fight_won -> tavern -> recruit_info ->
vote -> tavern_party2 -> party2 -> party3; start -> c2; fight_won -> shop -> shop_wares; start -> disk_menu; fight -> gameover.
Verified with `python3 tools/cachecheck.py ishar --flat leaves` (sheet `work/cachecheck/dos/ishar/sheet.png`).

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Ishar manual (MOCAGH scan, OCR on archive.org) | https://archive.org/stream/vgmuseum_miscgame_ishar-manual/ishar-manual_djvu.txt | screen layout, keyboard (keypad = mouse, F1-F10, Ctrl keys), action menu, stats, combat, spells | 2026-11-30 |
| Wikipedia | https://en.wikipedia.org/wiki/Ishar:_Legend_of_the_Fortress | release, designers, plot, votes, 1000-gold save | 2026-11-30 |
| Web search snippets (MobyGames, GamesRadar, CRPG Addict) | search results only | 1000-gold save fee, Kyrian as the first recruit, recruit-and-kill for gold | 2026-11-30 |
| StrategyWiki, GameFAQs | strategywiki.org/wiki/Ishar:_Legend_of_the_Fortress, gamefaqs.gamespot.com | unavailable (HTTP 403 to automated access) | 2026-11-30 |
| CRPG Addict, oldgames.sk | crpgaddict.blogspot.com, oldgames.sk/docs/ishar/1 | unavailable (hosts not allowed in this session) | 2026-11-30 |
| ROM text | memory dump | region names, menu and save strings | 2026-11-30 |

## Open questions
- Enemy table EN1.FIC (3640 bytes, big-endian word arrays) not decoded; where the temple (TEMPLE.IO), caves
  (MCAVE.IO) and the walled town (VILLE.IO) are; the debug teleport in the script ("POSITION X :", "NUMERO DE
  CONTREE ?", "EDITER TABLEAU ?" near memory 0x1DB23) and its key; codes 26-6E clustered in sections 3-4.
- Where the units part of gold is kept (Kyrian shows 200 with 0 thousands).
- Whether the DISK icon answers to some click at all; START2's setup screen (Delete did nothing).
- F4-F10 for members 2-5 (source only); Cast spell, Kill, Dismiss, First aid, Pick lock untried in full.
- Positions of other villages, the temple, dungeons; the map grid in memory was not found (a brute-force search
  for a byte grid matching the walked squares gave nothing convincing).
