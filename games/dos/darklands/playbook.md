# Darklands - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/darklands.zip` (`python3 tools/vault.py pull dos/darklands`), model `svga-7800`, no sound (the
  game's own DARKLAND.CFG names the "no sound" driver; run.bat is not used). Pictures are 320x200.
  `@title` = title menu, `@s_inn` = the New World party (ryz, Gunther, Hans, Ebhard) at the first choice in the
  Zieher inn, Schleswig; `@s_map` = travel map outside Schleswig; `@s_saved` = after the first save
  (= `saves/01_start.sav`); `@quick` = the game's own Quickstart party at the same choice.
- **Boot:** `BOOT` = `w120,down,enter` (DARKLAND.EXE is the 2nd entry of the DOSBox Pure menu). Gray version box
  "Darklands(TM) - Version 483.07", MPS Labs logo, gargoyles; **Space skips the opening** (acts when the logo has
  been drawn, about 500 frames later). `TITLE` = `BOOT,w400,space,w800`. Without Space the opening (night town,
  gargoyle) runs from about +2760 frames (`BOOT,w60,w120*N,!`).
- **Input = mouse first.** Letter hotkeys (the red first letter) work in menus that show them (title Q/C/T,
  character menus). Text-choice lists ("...go to the main street") have no letters: **click the line**
  (`CLICK:X:Y`, X,Y = frame pixels, 2 mouse counts per pixel, verified) or let the pointer hover a line and use
  `DN` (down) / `OK` (enter). Up/down only move from the line the pointer hovers: with the pointer parked off the
  list (`PARK`) the keys do nothing. Text pages: `enter` (or `PAGE` = `enter,w200,settle`) shows the choices.
  **Clicks and keys need long holds**: `mouse1:20` (inside `CLICK`), `down:20`, `enter:20`; 8-frame presses are
  lost on most screens. Find a line's Y by hovering (`PT:150:Y` for several Y in one preview) rather than reading
  it off a sheet: estimates from the picture were 10-16 pixels off twice.
- **Macros:** `RYZ` (creates ryz: Nobility, Recruit, 5 years, a few EPs spent; ends at the skills screen),
  `PARTY` (ryz + Gunther + Hans + Ebhard from the roster; 4 is the maximum here), `NEWGAME` = `RYZ,b,...,PARTY,b`
  -> pact text; `QUICK`; `PAGE`; `CLICK:X:Y`, `PT:X:Y`; `DN`, `OK`, `SKP` (keypad + on an attribute/skill),
  `TOP` (12 x up), `PARK`, `EQRYZ` (F1 > Equipment, click each item, `a` arms it: ryz wears his pack).
- **Checkpoints:** title, chargen, s_pact, s_inn, s_equipped, s_mainst, s_markt, s_goods, s_map, s_saved, camp,
  alchemy, pilgrims, escort, spiders, spiderfight, spiders_won, flensburg, flens_main, toll, guards, guards_lost,
  quick. cachecheck (`--flat leaves`): 21 same, s_saved and alchemy differ from flat in memory only (cold == hit:
  shots on them reproduce); the sheet shows every one on its screen.
- **Traps:** ryz starts with gear in his pack but nothing equipped (sheet says "No weapon"): `EQRYZ` arms it
  (`s_equipped`); the s_map chain was made before that, so ryz is knocked down first in `spiderfight`. The pointer
  stands in most frames: end shot routes with `PARK` (or `PT` to an empty corner) where it covers text. The battle is real time: it
  starts paused, `space` runs it; end shot routes on battlefields with `!`. Arriving at the city you just left
  does not trigger the city interaction (clicking Schleswig from right outside does nothing); cities fire their
  arrival page when you come from elsewhere (Flensburg). Menus remember nothing: the highlight follows the pointer.
- **Copy protection:** not met in this release. The game holds the quiz (PICS/COPY0-19.PIC, "SELECT THE SYMBOL
  FOR ...") but leaving Schleswig twice, entering Flensburg and leaving it by the gate asked nothing. Watch for it;
  the answers are alchemical symbols (manual, "Copy Protection Codes" sheet on archive.org).
- **Money RAM:** florins `3CC8B`, groschen `3CC8D`, pfennige `3CC8F` (16-bit each; poke verified on F6).
- **Losing a battle is not game over:** beaten by the Flensburg guards, the party is stripped of gear and dumped
  in a forest (`guards_lost`). A real game over (DEATH.PAN) needs the whole party dead: not reached.
- **State:** captured 2026-11-30: `start` 36 shots (honest New World start: equip, torch, gate, wild boars,
  save `02_after_boars`, load check), `main` 71 shots, both verified and published; lenses clean. Start chain
  checkpoints `s_street` -> `s_shop` -> `s_torch` -> `s_gate` -> `s_out` -> `s_boars` -> `s_boarfight` ->
  `s_boars_won` -> `s_night` -> `s_end`.
- **Click zones:** the gate page answers about 16 px below the drawn lines (`CLICK:150:80` = "simply walk out");
  inn, market and event pages match the lines. Shops: clicking an offer does nothing, hover it and press `p:20`.
- **Character records (RAM):** 0x80 apart from 3D89A (ryz name), 3D91A Gunther, 3D99A Hans, 3DA1A Ebhard; +0x38..+0x3E
  current End Str Agl Per Int Chr DF, +0x3F.. maximum, +0x46 skills (19 bytes). Game over = all current Str 1
  before the Flensburg guards fight (`gameover_*` routes); the game then quits to DOS (front-end screen: not a shot).
- **Open:** potion brewing (Schleswig's pharmacists sell only Gold, Mandragora, Nikel and three bases; none of
  Hans's four formulae can be completed: needs another city or an inventory poke, item records not found),
  a successful prayer (St. Aidan stays at Success 0 for Ebhard), mines/castles, copy protection.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Darklands ("Darklands(TM) - Version 483.07", verified on the boot box) |
| Platform / model used | IBM PC (MS-DOS), VGA 320x200 256 colours; `game.json` model `svga-7800`, no sound |
| Release (region, year) | 1992, North America (MicroProse); this dump: version 483.07 of 1993-02-26 (README.TXT), files dated 1996-12-24 (a re-release folder `darkland/` with run.bat for SB16/MT-32) |
| Developer / publisher | MPS Labs ("The MicroProse Design Group", logo verified) / MicroProse Software |
| Genre | Historical-fantasy role-playing game: party of up to 4 (5 later) in 15th-century Holy Roman Empire; text-and-picture city menus, overhead travel map, real-time-with-pause isometric battles, alchemy and saints |
| Players / save system | 1 player; up to 100 save slots `SAVES/DKSAVEn.SAV` + `.BSV`, Alt+S (Game menu, F10) on the travel map, at inns, in camp (README.TXT; verified on the map) |
| Dump | `rom/darklands.zip`, SHA-1 in `game.json`; 670 files; DARKLAND.EXE is the game. The ZIP ships 4 downloaded saves (DKSAVE0-3: a late party Albert/Orpix/Henri/Henny, 1403, Heidelberg and wilderness) and SAVES/DEFAULT (the 4 default characters, needed by character creation): never base routes on DKSAVE0-3 |

## Boot sequence
- **verified** Power-on: DOSBox Pure menu (BOOTDISK.EXE first, DARKLAND.EXE second). `w120,down,enter` starts the
  game. +0: gray box "Darklands(TM) - Version 483.07 / In Medieval Germany, reality is more horrifying than fantasy
  / Program & Audio-Visual Copyright (C) 1992 by MicroProse" (`BOOT,w60`, about 240 frames); +360 MPS Labs logo;
  +840..+2640 gargoyles flutter around the logo; +2760 the opening (blue night town). Timeline:
  `preview.py darklands -r "boot | BOOT,w60" --timeline 24:120`.
- **verified** `TITLE` = `BOOT,w400,space,w800`: title menu with Quickstart / Create a New World / The Story
  Continues (gray stone, hand pointer). Hotkeys `q`, `c`, `t`; Enter does nothing here.
- **verified** `QUICK` (`q`): the default party Gretch(en Wilburg), Gunther (Langer), Hans (Muller), Ebhard (of
  Achdorf) swear the pact in the Zieher inn in Schleswig; four story pages (`PAGE`) lead to the first choice.
- **verified** `c` = Create a New World: the party screen (roster on the right with the 4 default characters;
  Create a Character, Add to the Party, Heraldry, Select Character Image, 1st/2nd/3rd color, Delete from the
  Party, Kill character, Begin the Adventure, Return to Main Menu). `NEWGAME` makes ryz and starts with ryz,
  Gunther, Hans, Ebhard: same pact in the Zieher, Schleswig (start city verified twice, both parties; the
  date differs: Quickstart August 26, New World June 28, 1400).
- `t` = The Story Continues: Load / Delete Saved Game / Return, list "Place yyyy/m/d hour comment".

## Controls
| Context | Key | Action | Status |
|---|---|---|---|
| Title / option screens | red letter | the action (q Quickstart, c Create, t Story Continues; a Add, b Begin...) | verified |
| Text choices ("...") | mouse click on the line | choose | verified |
| | hover + up/down, Enter | move highlight from the hovered line, choose | verified (only with the pointer on the list) |
| Text page | Enter / Space | show the choices or the next page | verified |
| Character creation lists | click | family, occupation; `+`/`-` (keypad, `SKP`) raise/lower the selected attribute or skill | verified |
| Anywhere | F1-F4 | character sheet of member 1-4 (Equipment, Formulae, Saints buttons) | verified |
| | F6 | Party information (fame, time, date, location, reputation, wealth, notes, small map) | verified |
| | F10 | menu bar: Game (Save AltS, Load AltL, Difficulty AltD, Show Changes AltC, Music AltM, Sound FX AltF, Pause AltP, Quit to DOS AltQ), Party | verified |
| | Alt+S | Save Game Comment box (Enter saves) | verified on the travel map |
| | Esc | back to the previous screen | source (reference card) |
| | Ctrl+F1..F5 | make that member leader | source |
| Travel map | click a spot | the party walks there (time passes, events and arrivals interrupt) | verified |
| | keypad / cursor keys | step one hex | verified (kp2, kp4, down) |
| | c / F8 | camp | verified |
| | F7 | ambush (wait by the road) | source |
| Battle | Space | pause / run (starts paused) | verified |
| | 1-5 | pause and select that member | source |
| | E W F H G Q U O P D S L X | enemy info, walk, flee, halt, group, single file, use door/stairs, open chest, pick lock, disarm, surrender, loot, exit | source (reference card); `x` did not end a running battle (verified) |
| | arrows / shift+arrows | move target or leader / scroll the view | source |

Input timing: hold keys and mouse buttons 20 frames (`down:20`, `enter:20`, `mouse1:20`); with 8 frames most
presses are lost (verified on the family list, the inn choices and the travel map). Text pages print at once.

## Game structure
- **Start:** a party in the Zieher inn, Schleswig (north of the map), July-ish 1400, almost no money (0 fl 9 gr 10 pf).
- **Cities** are menus of text pages with a picture: inn (stay, relax, residence, stables, store items, party
  composition), main street (Stadtplatz/city square, Schloss/Burg = the lord's fortress, Rathaus-markt or
  Schrongen = market, churches, craft guilds and alleys, inn, wharves, side street, grove, main gates). The market
  holds the Goods Merchant, Foreign Trader (weapons), herbalist/pharmacists (alchemical ingredients), Fugger bank,
  Medici office, Hanseatic League hall. Gates: guarded, with choices (walk out, hide, alchemical distraction,
  saint, fight, wall). Arriving at a city: toll, night, wall options (verified Flensburg: toll 8 pf).
- **Travel map:** hex map of Germany with roads, rivers, cities, villages, castles, monasteries; random events
  on the road (pilgrims, giant spiders verified).
- **Battles:** isometric fields, real time with pause; skills rise during combat ("Edged Wpns changed from 17 to
  21" verified).
- **Systems:** alchemy (formulae, ingredients, Alchemy work at inn/camp), saints (prayer, divine favor), virtue
  ("Virtue changed from 52 to 58" after escorting pilgrims, verified), fame, local reputation, aging.
- **Goals** (source, README.TXT): no fixed ending; the big challenges are raubritters, dragons, mine problems and
  Baphomet's Citadel of the Apocalypse (the Templar quest).

## Shot plan
Routes in `shots.txt` (main) and as comments for `start`; summary:
- boot/title: version box, MPS Labs logo, gargoyles, opening night town; title menu; load list.
- chargen: party screen, Create a Character, name entry, family background, attributes, occupation list, skills,
  roster with ryz, heraldry/image/colour cycling, the pact page.
- city: inn page + inn options, main street (Schleswig, Flensburg), Stadtplatz, Schloss Gottorf, Rathaus-markt,
  churches, guild alleys, wharves, side street, grove, gate; Goods Merchant, Foreign Trader, herbalist, Fugger,
  Medici, Hansa; Flensburg arrival, toll.
- map/travel: travel map (day and night), the time dial during travel, F6 party information.
- encounters: pilgrims page + choices, escort result with virtue change, giant spiders page + choices.
- battle: spiders paused, mid-fight, skill-change message, aftermath page.
- camp, alchemy book, formulae scroll, saints scroll, character sheets (equipped knight vs empty ryz),
  equipment list, F10 menu, save comment box.
- env: travel map plain (day), main street pictures, a battlefield with nothing happening.
- open: game over (whole party down), saint prayer result, potion made, a dungeon/mine battle.

## Strategy and walkthrough notes
- Start route used by the `start` set (verified): `s_equipped` (EQRYZ) -> main street `CLICK:150:81` -> market
  `CLICK:150:90` + enter -> Goods Merchant `CLICK:150:80` -> torch `PT:100:88,w30,p:20` -> `l`, enter, main
  street `CLICK:150:146` -> gate `CLICK:150:176` + enter -> walk out `CLICK:150:80` + 2 x enter -> map ->
  `CLICK:300:150` = wild boars (a different event from the scout's pilgrims, because the timing differs) ->
  attack `CLICK:160:141` -> battle `space,w300,w300*12` won (ryz and Hans knocked down, Edged Wpns 17 -> 18).
- Saint prayer: on the boar page `CLICK:160:125` + enter opens St. Aidan (Ebhard): M/L change the favor spent,
  P prays, D declines; Success stayed 0 (also with 30 x M and Relg poked), so the Pray line stays grey.
- Church: main street `CLICK:150:107` + enter -> church menu; `CLICK:150:66` the Dom; enter -> Mass, priest
  (`CLICK:150:84`), relic donation and sanctuary (grey).
- Alchemy ingredients seen: Noxious Aroma = 4 Brimstone + Choleric, Sanguine, Melancholic base; Stone-tar = Gum,
  Alum, Brimstone, Phlegmatic, Melancholic; Thunderbolt = Manganes, Orpiment, Aqua Regia, Choleric; Essence
  o'Grace = Zinoblende, Camomile, Phlegmatic, Sanguine. In the herbalist, `b:20` switches the buyer (Gunther, Hans).
- Early money is tiny (118 pf). The 8 pf toll at Flensburg is the first cost; the pilgrims escort gives virtue,
  not money. For shots with money, poke the purse (realistic: e.g. 37 fl 14 gr 10 pf).
- ryz (new character) carries V:Cuirboulli, L:Leather and a Short Sword unequipped; equip before battles. The
  default characters are equipped (Ebhard: Military Flail, Plate, Chainmail).
- Item actions on the character sheet (F1-F4 > Equipment): click the item, then `a` arms/wears it (verified);
  Enter or Esc closes the list. Hovering "use an alchemical distraction" at a gate pops up who carries which
  potion (Hans: Noxious Aroma (1), verified `toll`).
- Guard battle (`guards`, `space,w1500,w1500`): the party loses; Enter shows "BattleResults - defeat", Enter again
  the forest page, Enter the travel map (verified).
- Spider battle (`spiderfight`, then `space,w3000,w1500`): won by the party unaided in this route, ryz knocked
  down; Hans knows four formulae (Gerard C's Noxious Aroma, al-Tamimi's Thunderbolt, Albertus M's Stone-tar,
  Michael S' Essence o'Grace), Ebhard five saints (St. Aidan, St. Clare, St. Eric, St. Finnian, St. Raymond Lull).
- Battle saves only on the large battlefields (mines, Templar monastery, Baphomet) when no enemy lives on the
  level (README.TXT).

## Naming
Main character: **ryz** (name and nickname both typed). Creation starts with "Michel Miller"; `e` Enter a new
name, `c` Create a nickname, each a box that takes `type:ryz,w20,enter`. The party is ryz + three of the four
default characters (Gunther, Hans, Ebhard); Create a New World takes at most 4 members (a 5th could not be
added, verified), so condi/ebo/cubi were not made (each takes about 20 inputs; the defaults come equipped).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Skip the opening | Space after the MPS logo | README.TXT | verified |
| Quickstart party | `q` on the title | in game | verified |
| Money | `set:3CC8B=37:2` (florins), `3CC8D` groschen, `3CC8F` pfennige | RAM search | verified (F6) |
| `DARKLAND /Q` | no animations at all | README.TXT | not tried (needs the command line) |
| Character editor | on the clue book disk (not in this ZIP) | README.TXT | n/a |

### Saves (rom/saves/darklands/, never committed)
none fetched (GameFAQs refused automated access). The ZIP's own DKSAVE0-3 are downloaded saves of a late party
(Albert, Orpix, Henri, Henny; 1403/10-11, Heidelberg and wilderness): seen in the load list only, not used.
Own saves: `saves/02_after_boars.sav` (slot DKSAVE4, after the boar fight, end of the `start` set; loads with `sav:02_after_boars,TITLE,settle,t,w300,settle,CLICK:240:91,w60,l,w600,settle`, verified) and `saves/01_start.sav` (slot DKSAVE4, loads from The Story Continues: `sav:01_start,TITLE,settle,t,w300,settle,CLICK:240:91,w60,l,w600,settle`, verified).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 3CC8B | 2 | party florins | 9 gr 10 pf -> 9 gr 2 pf after the Flensburg toll; poke verified on F6 |
| 3CC8D | 2 | party groschen (12 pf) | same |
| 3CC8F | 2 | party pfennige (20 gr = 1 fl) | same |
| 3D89A + 0x80*n | 0x80 | character n (0 ryz, 1 Gunther, 2 Hans, 3 Ebhard): name, nickname +0x19 | name search |
| record +0x38 | 7 | current End, Str, Agl, Per, Int, Chr, DF (+0x3F: maximum) | poke shown on F1 sheet |
| record +0x46 | 19 | skills (order not fully mapped; +0x46 Edged Wpns) | dump |

## Emulation notes
- svga-7800 runs the game at a normal speed; no sound device (NSOUND driver in DARKLAND.CFG). The `e:\` in
  DARKLAND.CFG is the install source path; the game never asked for a CD or drive E: (verified: boot, play, save).
- Battles are real time: in `spiderfight` the result after `space,w3000` in one route differed from the same
  frames split as `w1500,w1500` in a timeline. Copy routes exactly as printed.
- `s_saved` and `alchemy` differ from the flat replay in memory only (cold == hit), like other real-time DOS games.
- The pointer is a hand; its hotspot is the top-left of the sprite (PT:100:100 draws it at 101-125,101-110).

## Checkpoints
See `checkpoints.txt`. Chain: title -> s_pact -> s_inn -> (s_equipped), (s_mainst -> s_markt -> s_goods), (s_map ->
s_saved, camp -> alchemy, pilgrims -> escort -> spiders -> spiderfight -> spiders_won, flensburg -> flens_main,
toll -> guards -> guards_lost); quick.
`chargen` stands at the first creation screen.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| README.TXT, README, README.NOW in the ZIP | (game files) | version 483.07, saves, battle saves, /Q, DEFAULT, retire, no ending | 2026-11-30 |
| Reference card (OCR) | https://archive.org/stream/darklandsdoscdrom1995forwindows10/MicroProse_Darklands_Reference_Card_djvu.txt | key list (general, battle orders, money) | 2026-11-30 |
| Manual (OCR) | https://archive.org/stream/darklandsdoscdrom1995forwindows10/MicroProse_Darklands_Manual_djvu.txt | travel, saving, alchemy at inn/camp, saints scroll | 2026-11-30 (first 100k characters only) |
| Copy Protection Codes Quick Sheet (OCR) | https://archive.org/stream/darklandsdoscdrom1995forwindows10/MicroProse_Darklands_Copy_Protection_Codes_Quick_Sheet_djvu.txt | the quiz asks alchemical terms/symbols (Congelation, Digestion, Distillation, Projection, Multiplication, Gold, Mercury, Arsenic ...) | 2026-11-30 |
| archive.org item darklandsdoscdrom1995forwindows10 | https://archive.org/details/darklandsdoscdrom1995forwindows10 | holds manual, clue book, reference card, map, copy sheet (PDF downloads blocked here) | 2026-11-30 |
| TCRF | https://tcrf.net/Darklands | unavailable (403) | 2026-11-30 |
| GameFAQs | https://gamefaqs.gamespot.com/pc/564585-darklands/faqs | unavailable (403) | 2026-11-30 |
| mocagh.org, darklands.miraheze.org | - | not reachable from this session (host not allowed) | 2026-11-30 |

## Open questions
- Copy protection: when does "SELECT THE SYMBOL FOR" appear in this version (never seen in 3 city
  exits/entries)? If it shows, the answer is the symbol of the named substance or process; the Quick Sheet
  OCR (above) and the PICS/COPY0-19.PIC pictures give the table. Code: not located (the EXE has an overlay;
  the strings sit at linear 38A20-38A5C in memory at the title).
- Game over: does a party with everyone at 0 endurance end the game (screen DEATH.PAN exists)?
- Why the Schleswig arrival page never fires when clicking the city from just outside it.
- Saint prayer and potion brewing routes (camp > Alchemy work > Use this formula > Spend a day).
