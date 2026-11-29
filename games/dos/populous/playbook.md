# Populous (DOS) - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
Scouted 2026-11-29 (game-scout). Model `svga-7800`, `rom/populous.zip` (eXoDOS ZIP, Promised Lands installed).
- **Start:** `@start` (Genesis, first control), `@conquest` (World to Conquer screen), `@custom`, `@paint`
  (Paint Map, cycle landscapes with `NEXTLAND`), `@town` (a raised hill on Genesis), `@world5`/`@desert`
  (SCOQUEMET, Desert). All reproduce from power-on (cachecheck "same" incl. memory, also after mouse input).
- **Boot:** `TITLE` goes through DOSBox Pure's "Go to Command Line" and runs `populous vga` (no sound
  arguments: deterministic; `POPULOUS.EXE` without arguments quits at once). The title and loading pictures
  are EGA (16 colours) even in VGA mode: the game loads `egatitle.dat` for VGA; play screens are 256-colour VGA.
  320x200 throughout, so the 640x200 aspect warning (from the DOS prompt) does not apply.
- **Name and shield:** name `ryz` + Enter; the shield copy-protection question accepts any answer, even an
  empty Enter (`CONQUEST` macro). The shield picture changes between routes.
- **Pointer:** `HOME` pushes it to (0,0); `AT:CX:CY` / `CLICK:CX:CY` = HOME + move CX,CY counts (+ left
  click). **Pixel = counts/2 in x, counts/4 in y** (x 0-318, y 0-199): screen (70,186) is `CLICK:140:744`.
  Use x counts divisible by 4 (odd remainders are lost). RAM `15299`/`1529B` = pointer x/y (watch `mx`, `my`).
- **Keys beat clicks:** interventions and zooms have keys (Controls table). `q` earthquake, `v` volcano,
  `s` swamp, `k` knight act at once (at the close-up centre / the leader); `p` then a click places the papal
  magnet. Left click on the close-up = raise land, right click (`mouse2`) = lower.
- **Manna:** `MANNA:N` pokes Good's manna (word `17FEE`; Evil `17FFE`); costs seen: earthquake ~2500,
  swamp ~5000, knight ~7500, volcano ~10000. Manna shows only as the marker on the bar: any value is "realistic".
- **Traps:** the game never settles: end in-play routes with `!` and a fixed wait. `type:` into the world
  name box sometimes loses the name (field empty, still GENESIS): always look at the World to Conquer screen.
  Flood (`f`) and Armageddon (`w`) did not fire even at 32700 manna (open). Conquest `STARTGAME` from a
  world can show only sea: `f6` (zoom to leader) / `f8` (settlement) find the people.
- **Open:** world-name generator not decoded (known names below); Flood/Armageddon; winning a world.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Populous |
| Platform / model used | DOS; `svga-7800` (see `game.json`) |
| Release (region, year) | UK release (ZIP: "Populous UK 3.5''.IMA"), 1989; with the data disk Populous: The Promised Lands installed (1989/1990) |
| Developer / publisher | Bullfrog Productions / Electronic Arts (title screen, verified) |
| Genre | real-time god game, isometric |
| Players / save system | 1 (2 by serial link / modem); save and load .GAM files from Game Setup (verified) |
| Dump | eXoDOS ZIP `rom/populous.zip`, SHA-1 in `game.json`; POPULOUS.EXE 84,959 bytes |

## Boot sequence
- Intake probe: `work/intake/dos/populous/sheet.png` (DOSBox Pure start menu, no input).
- Start menu lists A:\INSTALL.EXE (the Promised Lands floppy on A:), ASKECHO.COM, NETWORK.BAT, POP.BAT,
  POPULOUS.EXE, RUN.BAT, TRANS.EXE, RUN.BAT, "Go to Command Line". POPULOUS.EXE from the menu quits (no arguments).
- `DOSPROMPT` = `w120,down*8,enter,w120,type:cd populous\n,w30,type:cd populous\n,w30` (C:\POPULOUS\POPULOUS).
- `TITLE` = `DOSPROMPT,type:populous vga\n,w600` -> title (F1 Tutorial / F2 Conquest / F3 Custom), verified.
  `populous vga adlib sound` (eXoDOS run.bat) gives the identical title; sound arguments were left out on
  purpose (docs/emulator/dos.md: sound devices make states drift). Not checked: whether music plays without them.
- `CONQUEST` = `f2,w120,type:ryz\n,w120,enter,w120` -> name prompt, shield check (any answer), World to Conquer
  GENESIS. `STARTGAME` = `CLICK:140:744` (START GAME button). `NEWGAME` = `TITLE,CONQUEST,STARTGAME,w120`.
- Custom: `@title,f3,w120,type:ryz\n,w120,enter,w200` (shield check too). Tutorial: `f1`, same name and shield
  steps; it starts paused (`z` unpauses, source).

## Controls
Mouse (left = mouse1, right = mouse2) and keyboard; keys from the PC reference card, equal to `DATA/KEYS.DAT`
in this ZIP (= KEYS.DEF; scan codes checked).
| Context | Input | Action | Status |
|---|---|---|---|
| Title | F1 / F2 / F3 | Tutorial / Conquest / Custom | F2, F3 verified; F1 verified (name prompt) |
| Name, shield | type + Enter | deity name; shield answer (anything) | verified |
| World to Conquer | START GAME `CLICK:140:744` / NEW GAME `CLICK:530:744` | play / type another world name | verified (`WORLD:name`) |
| Close-up map | left click / right click | raise / lower land at the pointer | verified (`town`) |
| Play | `q` `s` `k` `v` | earthquake, swamp, knight, volcano (act at once) | verified (manna spent) |
| Play | `p` + click | place papal magnet | verified |
| Play | `f` / `w` | flood / armageddon | did not fire (open) |
| Play | kp+ / Enter | raise / lower mode (keyboard) | source |
| Play | `g` | Game Setup | verified |
| Play | `b` / `shift+b` | Options for Evil / for Good (his/your game balance) | verified |
| Play | `z` | pause | source (`z` showed no change in one frame) |
| Play | `shift+s` / `alt+s` (hold) | slower / faster | source |
| Play | F1-F8 | swap view to map cursor, zoom to shield, knight, battle, magnet, leader, small settlement, settlement | F6 verified (view moved, shield shows the leader) |
| Play | shift+F1 / F2 / F3 / F4 | settle / go to papal magnet / gather then settle / fight then settle | source |
| Play | `/`, kp* | computer helps build castle / raise | source |
| Play | Num Lock | query shield | source (no visible change in one try) |
| Play | ctrl+m | change pointer device (keyboard cursor) | source (the view jumped in one try) |
| Play | F10 / shift+F10 | music / sound effects | source |
| Play | ctrl+esc | quit | source |
| Paint Map | `=` (`NEXTLAND`) / `-` | next / previous landscape | `=` verified; `-` from Grassy Plains asks for the landscape disk in A: |
| Paint Map | F1/shift+F1, F2/shift+F2, F3, F4, F5, F6-F7, F8, F9 | good people/leader, evil people/leader, trees, rocks, remove, manna, reflect, clear | source |
| Menus | Enter / Ins / Del / Tab / arrows | select / OK / cancel / next field / move | source; mouse clicks used instead |

Icon panel (bottom left, isometric diamonds; pointer pixel x,y): volcano (15,147), earthquake (49,147),
knight (31,155) verified by click; papal magnet ankh (16,177), raise/lower (99,187), query `?` (111,177),
behaviour icons along the bottom (32,186), (47,195), (16,196) (inferred from the icons). Manna bar: top right,
the marker moves along raise - magnet - earthquake - swamp - knight - volcano - flood - armageddon.

Input timing: default press (8/40) works for keys and mouse buttons. Game Setup boxes need a click on the box;
OK at `CLICK:110:732`. In the save/load dialog click the FILE NAME field (`CLICK:300:652`) before typing;
`tab` did not move there.

## Game structure
- Title -> Tutorial / Conquest / Custom; each asks the deity name and the shield.
- Conquest: World to Conquer screen (name, battle number, landscape, his reactions, his rating, building
  rule, swamps, water, then YOU/HIM powers), START GAME or NEW GAME (type any known world name; unknown:
  "NO SUCH WORLD"). Winning moves to a later world (source: the next world depends on the score).
- Play screen: Book of Worlds (top left, whole 64x64 world), shield (top right), manna bar (diagonal, top),
  close-up map (centre), icon panel (bottom left), game-control icons (bottom right: FX, music, pause zz,
  balance scales, phone/message).
- Game Setup (`g`): One/Two players, Play Game/Paint Map, Good/Evil, Human vs PC / PC vs PC, Conquest/Custom
  Game; Game Options (water harmful/fatal, swamps, building rules), Save a Game, Load a Game, Move to Next Map,
  Restart this Map, Surrender this Game (verified screen).
- Landscapes (WORLD.DAT order, Paint Map `=`): 0 Grassy Plains, 1 Desert, 2 Snow and Ice, 3 Rock and Lava
  (lava sea), 4-7 Promised Lands: Bit Plains, Wild West, Blockland, Silly World (names by WORLD.DAT order,
  pictures verified; the 4->name mapping is inferred). An 8th press wraps to Grassy Plains; one more (or `-`
  from 0) asks for "the Populous landscape disk in A:" (Revolution Francaise is listed in WORLD.DAT).

## Shot plan
Routes in `shots.txt` (22 lines previewed 2026-11-29: `work/preview/dos/populous/plan.png`; planned lines as comments).
- title 1: `title_screen`. menu 6: deity name, shield check, World to Conquer (Genesis, Desert), Game Setup.
- options 2: Options for Evil / Good. save 1 (+ load planned).
- gameplay: Genesis start; env_ shots of the 8 Paint Map landscapes (empty seas: add land with clicks or
  Paint Map tools for nicer frames); planned: settled Genesis with castle, desert world, battle.
- system: raise land, earthquake, volcano, papal magnet; planned: swamp, knight, flood, armageddon, query
  shield, the four behaviour modes.
- hud, map (Book of Worlds), battle, gameover (Surrender this Game -> Game Lost), ending (a world won): planned.
- Fastest ways: manna by `MANNA:N`; landscapes by `@paint,NEXTLAND*N`; desert world by `WORLD:scoquemet`;
  game over by Game Setup > Surrender; a won world needs play (Genesis Evil is "very slow", "very poor").

## Strategy and walkthrough notes
- Flatten land around walkers (left clicks raise, right clicks lower) so they settle; bigger flat fields make
  bigger settlements, 5x5 for a castle (source). Raising one point five times makes a pyramid, not a field
  (verified: `town` has no settlement).
- Poke manna for interventions; armageddon ends a world in one battle (source) once it fires.
- Water is fatal on Genesis: lowering land under walkers drowns them.

## Naming
Deity name **ryz**: typed at "Deity please type in thy name" (`type:ryz\n`). No other names.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Shield copy protection | any answer + Enter | network.bat note; tested | verified |
| Conquest world by name | `@conquest,WORLD:name` (lower case is fine) | manual | verified: genesis 0, hurtoutord 1 (Grassy Plains), timuslug 3 (Grassy Plains), scoquemet 5 (Desert), killpeing 7 (Desert) |
| Other names from lists | caldiehill, eoamelas, haminmar (Amiga/SMS lists) | web search snippets | "NO SUCH WORLD" here (or lost typing) |
| Manna | `MANNA:N` = `set:17FEE=N:2` | RAM search | verified (bar marker moves, powers fire) |
| Any landscape | `@paint,NEXTLAND*N` | reference card (`+`/`=`) | verified |
| Save / load | `SAVEGAME:name`, `LOADGAME:name` (Game Setup dialogs) | tested | verified (save `01_start`) |
World names are three syllables from tables in POPULOUS.EXE (prefix: RING VERY KILL SHAD HURT WEAV MIN EOA COR
JOS ALP HAM BUR BIN TIM BAD FUT MOR SAD CAL IMM SUZ NIM LOW SCO HOB DOU BIL QAZ SWA BUG SHI; middle: OUT QAZ ING
OGO QUE LOP SOD HIP KOP WIL IKE DIE IN AS MP DI OZ EA US GB CE ME DE PE OX A E I O U T Y; suffix: HILL TORY HOLE
PERT MAR CON LOW DOR LIN ING HAM OLD PIL BAR MET END LAS OUT LUG ILL ICK PAL DON ORD OND BOY JOB ER ED ME AL T).
The world number -> syllable rule was not found (LCG 9377/9439 and MSC rand with common extractions tried;
`work/scout/populous/brute.py`); 16 random combinations were all "NO SUCH WORLD". Full lists exist on GameFAQs
(PC cheats page, 403 here) and a GOG forum PDF (host not allowed).

### Saves (rom/saves/populous/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| none downloaded | GameFAQs refuses automated access | - | - | - |
Own save: `games/dos/populous/saves/01_start.sav` (RYZ01.GAM, Genesis at first control); loaded back through
Game Setup > Load a Game, verified (`LOADGAME:ryz01` after `sav:01_start`).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 15299 | word | pointer x in screen pixels (0-318) | memory diff around mouse moves; copies at 155D5, 2049A |
| 1529B | word | pointer y (0-199) | same; copies at 155D7, 2049E |
| 17FEE | word | Good manna | find (falls on raise, rises with time); poke moves the bar marker |
| 17FFE | word | Evil manna (player records are 16 bytes apart) | same search; poke not checked on screen |

## Emulation notes
- `svga-7800`, `populous vga`: checkpoints are deterministic, also after mouse input and after a state load
  (`cachecheck --flat leaves`: 8/8 "same" with memory, 2026-11-29). Game speed looked normal (a walker moves
  about one tile per 30 frames); not compared with a slower cycle count.
- The game's pointer is drawn by the game; DOSBox's mouse driver clamps at the screen edges, so `HOME`
  (`mouse:-1400:-1400`) always gives (0,0).
- In-play frames never settle (water animation, walkers): `!` and fixed waits.
- Text in the world-name box: a name typed right after NEW GAME is sometimes lost (empty box, battle stays 0);
  repeat with a longer wait. Several unknown names shown as a single letter after "NO SUCH WORLD".

## Checkpoints
| Name | What |
|---|---|
| title | title screen (EGA picture) |
| conquest | World to Conquer GENESIS, after name and shield |
| start | Genesis, first control (2 s after START GAME) |
| town | Genesis, a hill raised on the start island, ~10 s later |
| world5 / desert | SCOQUEMET (battle 5, Desert): screen / first control (sea in view) |
| custom | Custom game running, flat sea world |
| paint | Paint Map on Grassy Plains |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Populous manual (OCR), archive.org | https://archive.org/stream/populousmanual/Populous-Manual_djvu.txt | layout, icons, modes, population, Game Setup, win/loss | 2026-11-29 |
| PC reference card (OCR), archive.org | https://archive.org/stream/populousmanual/Populous-ReferenceCard-PC_djvu.txt | all keys, menus, TRANS, saving, Paint Map keys | 2026-11-29 |
| eXoDOS run.bat / network.bat in the ZIP | rom/populous.zip | arguments `VGA Adlib Sound`, shield note | 2026-11-29 |
| POPULOUS.EXE, WORLD.DAT strings | rom/populous.zip | syllable tables, landscape names, menu texts | 2026-11-29 |
| Web search snippets (SMS FAQ, SNES/Amiga lists) | gamefaqs.gamespot.com (403), almarsguides.com, gog.com (not allowed) | candidate world names | 2026-11-29 |
| GameFAQs PC cheats | https://gamefaqs.gamespot.com/pc/564829-populous/cheats | unavailable (403) | 2026-11-29 |
| tetracorp Populous analysis, popre.net manual PDF | tetracorp.github.io, ts.popre.net | unavailable (hosts not allowed) | 2026-11-29 |

## Open questions
- World number -> name rule (would open all Conquest worlds); a RAM address for the battle number.
- Why Flood and Armageddon keys do nothing on Genesis (Options for Good flags? manna cap? only from the icons?).
- Whether music/sound play with `populous vga` (cannot be heard here); whether `adlib sound` changes determinism.
- The Promised Lands floppy on A: (INSTALL.EXE): the data is already installed on C:; the 9th landscape asks
  for the disk in A: (not tried).
- Exact icon coordinates of the behaviour, zoom and game-control icons.
