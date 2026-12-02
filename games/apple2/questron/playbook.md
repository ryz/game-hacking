# Questron - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/questron.zip` (three RDOS disks), model `iie`. `python3 tools/play.py --name q1 start apple2/questron --route @start`.
  Disk 1 (`1 Disk 1.dsk`) boots and is the **character disk**; disk 2 is the game's "DISK I" (overworld, towns,
  dungeons), disk 3 is "DISK 2" (castles, dungeons' second part). Prompts say "INSERT DISK n AND HIT 'ESC'":
  DISK I/1 -> `disk:2,esc`, DISK 2 -> `disk:3,esc`, CHARACTER DISK -> `disk:1,esc`.
- **The game is an Applesoft BASIC program** (one program per mode: MAP DRIVER, TOWN DRIVER, MAZE DRIVER,
  CASTLE DRIVER ...). `games/apple2/questron/tools/basic.py` lists the running program and its variables from
  a `play.py dump`: every rule, price and message is readable there (RAM map below). Values are 5-byte
  Applesoft floats: `basic.py float N` gives the bytes for `poke:`.
- **Macros:** `TITLE` (fixed wait, title banner; end routes on it with `!`), `MENU`, `NEWCHAR:NAME`, `NEWGAME`
  (RYZ to first control), `AT:XF:YF:XB:YB` (overworld position: two floats + two bytes, then take one step),
  `ENC` / `NOENC` (overworld encounters almost always / never, until the map program reloads), `HERO`
  (realistic strong stats, HP 3870, gold 2614), `CROSS:ADDR` (walk off the north edge into the Land of Evil).
- **Checkpoints:** `title menu story start` -> `s_geraldtown s_whip s_outside` (honest start chain) ->
  `castle`, `evil_arrive` -> `evil_catacombs_gate evil_death_gate evil_mantor_gate` -> `dungeon_catacombs
  dungeon_death dungeon_mantor` -> `mantor_castle` (endgame room).
- **Traps that cost calls:**
  - Array addresses (inventory `PI%`, weapons `PW%`, encounter table `AM%`) move whenever a new simple
    variable is created: find them in a dump of the exact state (`basic.py arrays`) before poking. Simple
    variables up to `TQ` (0x09E4) do not move for a character made by `NEWGAME`.
  - Messages wait for a key; a move key pressed during "ATTACKED BY ..." only ends the wait. Clear the
    monster flag (`poke:09A7=00`, or `freeze:09A7=00` during a warp step) before warping.
  - The text window (bottom four lines) is the text page: `play.py text` reads it; the map is hi-res.
  - Random monsters are rare on grass (5% per step) and the dice are Applesoft `RND`, which advances only when
    the program rolls: different waits do not change the next monster, different actions do. Use `ENC`.
  - The character disk of this dump already holds three strangers' characters (<<KAZUO>>, RONIN, Falcon).
- **State (2026-12-02):** scouted; nothing captured. Open: Mesron's audience (rank ups), cathedral interior, the
  Mantor fight and the ending sequence, gambling games, the urn routine.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Questron (cover: "Questron: A Fantasy Adventure Game") |
| Platform / model used | Apple II, enhanced //e (`iie`), see `game.json` |
| Release (region, year) | North America, 1984 (title screen: COPYRIGHT 1984 - CHARLES DOUGHERTY) |
| Developer / publisher | Charles Dougherty and Gerald Wieczorek (Dougherty Brothers) / Strategic Simulations, Inc. (SSI) |
| Genre | top-down fantasy RPG, one character; first-person wire-frame dungeons |
| Players / save system | 1 player; saves with END to the character disk (disk 1), several characters per disk |

The dump: three SSI RDOS 5.25" disks (SHA-1s in `game.json` "header"); the plain disk 1 of the two in the
upload was registered. Credit screen: "GAME STRUCTURE AND STYLE USED UNDER LICENSE OF RICHARD GARRIOT" (verified, menu).

## Boot sequence
- Power-on: "GAME LOADING / PRESS 'ESC' TO SKIP FIRST MENU / PRESS 'RETURN' TO SKIP TITLE DISPLAY", then the
  castle picture with "QUESTRON IS LOADING" (~frame 700), the gate opens, a figure walks out, then banners:
  STRATEGIC SIMULATIONS PRESENTS (~2500), QUESTRON (~2800), BY CHARLES DOUGHERTY (~3100), AND GERALD WIECZOREK
  (~3400). All animated: end routes with `!`. (verified)
- `TITLE` = `w2800` (QUESTRON banner with `,!`). `MENU` = `TITLE,enter,w400`: QUESTRON MENU (text page):
  1 Scenes from Questron, 2 Some simple instructions (J/K: joystick or keyboard pages), 3 Play a game,
  4 Change # drives. (verified)
- Play a game -> "WHENEVER I ASK YOU TO SWITCH DISKS, DO SO AND THEN HIT 'ESC' KEY", then GAME START: 1 Start a
  new character, 2 Restart an old character, 3 View characters on disk, 4 Delete a character from disk,
  5 Change # drives, 6 Toggle sound. (verified)
- `NEWCHAR:RYZ` = `MENU,3,w300,1,w300,type:RYZ\n,w2400`: "WELCOME RYZ / YOUR ADVENTURE IS ABOUT TO BEGIN /
  CHARACTER CREATED", then story page 1 (hi-res, typed). Three pages, KEY TO CONT; the third needs two keys
  (the first ends the typing). Then "** INSERT DISK I ** THEN HIT 'ESC' KEY". (verified)
- `NEWGAME` = `NEWCHAR:RYZ,space,w900*4 ...,disk:2,esc,w900`: overworld next to Geraldtown at (21,22),
  HP 200, food 90, gold 57, time 0, rawhide armour, bare hands. Stats all 15. No dice, no choices. (verified)
- Restart a saved character: `MENU,3,w300,2,w300,type:NAME\n,w1500,disk:2,esc,w1200` (verified with
  <<KAZUO>>, see Shortcuts).

## Controls
| Context | Key | Action | Status |
|---|---|---|---|
| Menus with numbers | `1`-`6` | choose | verified |
| Command menus | first letter | runs the command at once (A arm, D dismount, E end = save, F fight, G gamespeed, H hold item, I inventory, O operate, P pass, S speak, W wear, X xamine) | verified (A, E, F, I, S, X) |
| Map, town | arrows (`left up right down`) | move one square | verified |
| Town extra | K kill self, R rob, U unlock, V vacate (leave) | | V, S verified |
| Dungeon | arrows (turn / step), C climb, P pick spell, S steal, U use magic, X xamine (traps) | | source: program listing |
| Yes/No prompts | `y` / `n` (or arrows + Return) | | verified |
| Shop number entry | digits, Return | | verified (weapon list) |
| Joystick | button 1 accept, button 0 menu | not used here | source: program |

Input timing: the default press (8 frames, 40 wait) works everywhere tried. Messages wait (`LI` loop) and a key
ends the wait instead of acting. Idle: the overworld passes a turn by itself after a few seconds ("PASS TURN").

## Game structure
- **Questron** (continent 1, 110x110 squares) and the **Land of Evil** (continent 2, reached by sea to the
  north: walking 30 squares off the north edge in a boat, or on foot with `CROSS`). (verified)
- Continent 1: towns Geraldtown (17,21), Hidden Port (56,19), Prison Mines (55,28), Fort Cavern (75,17),
  Mall Cave (28,43), River Junction (78,35), Lost Chasm (98,35), Free Town (78,55), Lake Centre (38,55),
  Lagoon (16,60), Gambler's Grotto (32,74), Ghost Hollow (62,74), Wimp Cave (16,91), Blind Pass (83,83),
  Royal City (69,93); cathedrals Swamp (24,14), Island (54,49), Ocean Point (98,90); the Castle (52,96).
  Continent 2: Bay Ridge (36,16), Island View (71,15), Lizard Crossing (27,31), Swamp Fort (78,34),
  Devil Lake Post (22,87), Snake Landing (91,67); dungeons Mountain Catacombs (61,66), Dungeon of Death
  (82,94), Mantor's Mountain (92,14). (program tables TW$/TX%/TY% and the map, RAM; verified entering
  Geraldtown, Swamp Cathedral gate, the Castle, Bay Ridge gate and the three dungeons)
- Terrain: water, grass, jungle, mountain (needs ROPE & HOOKS on foot), swamp, fog ("LOST IN A DENSE CHOKING
  FOG", lifted by the TRUMPET); transports HORSE, WAM LAMMA, RAFT, CLIPPER, TRAINED EAGLE, bought in towns
  (clipper and eagle only after seeing Mesron). (program)
- Ranks: SERF, PAGE, SQUIRE, SOLDIER, KNIGHT, BARON. "MESRON WANTS TO SEE YOU" when the rank test passes
  (HP > 50, time > 500, gold > 20 and a weapon and armour -> 1; weapons 6-9 and HP > 200 -> 2; HP > 700 -> 3);
  Mesron is in the Castle. (program, town line 7520)
- Dungeons: Mountain Catacombs (safe holds the IRON KEY), Dungeon of Death (needs the iron key; safe holds the
  DIAMOND RING), Mantor's Mountain (needs the ring; 17 levels of 11x11; its safe "vanishes" into a hole).
  Below level 17 lies Mantor's castle (CASTLE DRIVER): kill Mantor with MAGIC POWDER (sprinkle until it is used
  up, or on his square), the BOOK OF MAGIC falls out, RECITE it at the death machine ("MACHINE DESTROYED /
  MISSION ACCOMPLISHED / ALMOST..."), then at the exit square ("I AM YOUR TICKET OUT") -> back to Questron at
  the Castle (52,96). The final scene with Mesron is not yet seen. (program listings, castle lines 13800-20720)
- Death: "YOU DIED. MESRON'S MAGIC GIVES YOU ANOTHER CHANCE": HP 200, some food, 15 gold, items and transports
  lost, a random square. (program line 2843)

## Shot plan
Routes in `shots.txt` (30 lines previewed 2026-12-02, sheet `work/preview/apple2/questron/plan.png`). Planned
ids by category:
- boot/title (3): `boot_loading`, `title_screen`, `title_credits`.
- menu (5): `menu_main`, `menu_instructions`, `menu_game_start`, `menu_view_chars`, `menu_new_name`.
- cutscene (2): `cutscene_story1`, `cutscene_story3`.
- gameplay/hud: `gameplay_start` (HUD: menu, H.P./FOOD/GOLD/TIME), `town_geraldtown`, `system_cathedral_gate`,
  `gameplay_castle`, `gameplay_evil_sea`, `dungeon_catacombs`, `dungeon_death`, `dungeon_mantor`, `gate_death`,
  `gate_mantor`.
- shop/system (5): `shop_weapons`, `shop_food`, `shop_armour`, `shop_bank`, `system_blackjack`.
- inventory (1), battle (2), save (1), boss (1): `inventory_player`, `battle_attacked`, `battle_fight`,
  `system_save`, `boss_mantor_castle`.
- Still to plan (capture run): `env_*` plain views (grassland, jungle, swamp, mountains, a Land of Evil coast,
  a dungeon level 9+); a horse/lamma/clipper ride; a transport shop (54) and magic shop (50) in another town;
  Speak to a wandering friendly (merchant: buy offers, "VALUABLE INFORMATION"); Xamine; Hold item/Operate
  (holy water); gambling games (blackjack, double or nothing, roulette); savings bank deposit; Rob and the
  guards; Mesron's audience ("MESRON HAS CALLED" on the inventory, rank up); cathedral inside (donation ->
  hit points); dungeon fight, steal from a chest/safe, urn routine, traps, spells (MAGIC MISSILE, FIRE BALL,
  STONE SPELL, ARMOUR ENHANCE, WALL PASS); Mantor's fight, MANTOR DIES, the Book of Magic, MACHINE DESTROYED,
  the ending; death ("YOU DIED. MESRON'S MAGIC ..."); KILL SELF.
- `start` set: `@title`, `@menu`, `menu_game_start`, name prompt, `@story` (3 pages), `@start`, `@s_geraldtown`,
  weapon shop -> `@s_whip`, inventory, `@s_outside`, a first fight (walk; no `ENC` in the honest set: about 1
  fight per 20 grass steps), END save (`e,w300,disk:1,esc,w900,disk:2,esc`).

## Strategy and walkthrough notes
- The serf starts weak (15 in every stat). Buy a WHIP (13) or SLING (8) in Geraldtown, armour later. Gold comes
  from fights (`MG` table x2-4 per kill) and dungeon chests/safes; HIT POINTS are bought in magic shops and
  cathedrals ("SPEND HOW MUCH ON HIT POINTS?", charisma scales it). (program)
- Land of Evil monsters hit for 50-120 per blow on a 200 HP serf (verified: Fire Beetle 83, Morbeth Fighter
  118). Use `HERO` (HP 3870) before going there; for the Mantor fight HP above ~5000 and MAGIC POWDER
  (PI%(3), found in dungeon chests) are needed.
- Critical path (program + hint fragments): rank up through Mesron (Castle), buy a clipper or eagle, Mountain
  Catacombs -> iron key, Dungeon of Death -> diamond ring, Mantor's Mountain to level 17 and down, kill Mantor
  with magic powder, recite the Book of Magic at the machine, leave, return to Mesron.
- Pokes that are safe: the simple variables in the RAM map (floats). Arrays: find the address in the same state.
  `ENC`/`NOENC` patch one byte of the map program; it reloads (patch gone) after a town, castle or dungeon.

## Naming
Main character **RYZ** (one character, no party). The name is typed: `type:RYZ\n` at "WHAT IS THE CHARACTER'S
NAME?" (letters arrive as capitals; the game keeps small letters: "Falcon" on the disk). (verified)

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Overworld warp | `AT:XF:YF:XB:YB` then one step (float X, float Y, byte X, byte Y; e.g. Castle `AT:8650000000:8742000000:34:61,up`) | RAM (MAP DRIVER) | verified (Geraldtown, Castle, cathedral, 4 sites in the Land of Evil) |
| To the Land of Evil | `AT:8650000000:8300000000:34:04,CROSS:0ABF` from `s_outside` (`0ABF` = the sea counter YI in that chain: find it with `basic.py vars` in other chains) | program lines 1430, 11200 | verified |
| Encounters on/off | `ENC` = `poke:61F1=D1`, `NOENC` = `poke:61F1=D0` (token of line 2065 of the MAP DRIVER) | program | verified (ENC: Black Knight at once) |
| Strong character | `HERO` (stats 38/41/33/36/29, HP 3870, food 412, gold 2614) | RAM | verified on the inventory |
| Dungeon gate items | IRON KEY `PI%(8)`, DIAMOND RING `PI%(9)`: `poke:0D65=0001` / `poke:0D67=0001` at the `evil_*_gate` checkpoints | program (MAZE INITIALIZER 18000) | verified |
| Mantor's castle | in `dungeon_mantor`: `poke:0A3A=8508000000` (LV=17), `poke:400C=1F` (ladder down under the player), `c` | program (MAZE DRIVER 8160) | verified |
| Saved character on the dump | `<<KAZUO>>`: gold 2067, HP 91, food 234, time 438, riding a WAM LAMMA at (62,96), 4 weapons, 2 armours, rank PAGE: `MENU,3,w300,2,w300,shift+comma,shift+comma,type:KAZUO,shift+period,shift+period,enter,w1500,disk:2,esc,w1200` | disk 1 of the dump | verified (RONIN and Falcon: "never saved") |
| Codes, debug menus | none found (no GameFAQs/TCRF access; program listing has none) | | |

### Saves (rom/saves/apple2/questron/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| 01_start (made here) | disk 1 with RYZ saved at the start (see `saves/README.md`) | - | in saves/README.md | export verified to hold disk 1 |

## RAM map (for `game.json` "ram" watches and pokes)
Applesoft variable table at 0x0840 (pointers $69 VARTAB, $6B ARYTAB, $6D STREND); each simple variable is
7 bytes: 2 name bytes, 5 value bytes (float: exponent, then mantissa with the sign in bit 7). Addresses below
hold for a character made with `NEWGAME` (and for one restarted from disk: the table is saved as is).
| Address (value) | Variable | Meaning | How found |
|---|---|---|---|
| 08A4 | TT | transport: 0 on foot, 1 horse, 2 wam lamma, 3 raft, 4 clipper, 5 trained eagle | listing |
| 08AB | GO | gold | listing + poke (HERO) |
| 08B2 | FO | food (days; drops .5 per step on foot) | listing + poke |
| 091B 0922 0929 0930 093E | ST AG ZT KA SM | strength, dexterity, stamina, charisma, intelligence (WI 0937: unused 15) | inventory screen after poke |
| 0945 | CT | continent: 1 Questron, 2 Land of Evil | verified |
| 094C | HP | hit points | poke (HERO) |
| 095A 0961 | XP YP | overworld position (floats); bytes 1745/1746 = same as integers (machine code) | warp verified |
| 09A7 | AF | 0 none, 1 monster attacking, 2 approaching, 3/4 friendly | watched |
| 09DF | TI | time | listing |
| 09BC 09C3 | XX YY | town position (town 30x20 map at $4000, square codes: 0 floor, 48 food, 50 magic, 52 weapons, 54 transport, 56 armour, 72-74 gambling, 80 bank, 64 bribe, 65 prisoner, 20 guard) | listing + walks |
| $4000 | - | overworld: 110 rows x 55 bytes, two squares per byte (`tools/worldmap.py`) | dis6502 $18D1 |
| varies | PW% PA% PI% PM% | counts of weapons (WE$), armours (AR$), items (IT$), spells (MA$) | `basic.py arrays` |
| varies | RA, IR, Q2, GF | rank, rank earned, "seen Mesron" (transport sale), Mantor dead | listing |
| Dungeon | LV 0A3A, M 0AF0, H 0A09, V 0A10, F 0AFE (in `dungeon_mantor`) | level, level map address ($4000 + (LV-1)*FX*FX), x, y, facing | listing |

## Emulation notes
- `iie` works; disk swaps as above. The first menu can be skipped with ESC at power-on (not needed).
- The game writes the character to disk 1 (files NAME-VARIABLES, NAME-STRINGS, NAME-POINTERS, DISK-0) and
  "DISK-n" marker reads. Export holds disk 1 only.
- Hi-res screens (title, story, overworld, town, dungeon) do not settle while animated (title, castle,
  inventory cursor): fixed waits and `!`.
- Crash seen: answering a dungeon gate's disk prompt with the wrong disk drops to the monitor (`AE91-`).
- Dungeons of the Land of Evil need disk 3 ("DISK 2").
- `cachecheck --flat leaves` (2026-12-02): 15/16 same; `castle` differs from the flat replay in the frame only
  (memory equal, cold == hit): its "WAIT HERE ONE MOMENT" line flashes, and the flash phase after a state load
  differs. Shots on it reproduce; pick its frame with `!`. Idle screens pass turns by themselves (food drops).

## Checkpoints
| Name | What |
|---|---|
| title, menu, story, start | boot chain; start = first control |
| s_geraldtown, s_whip, s_outside | honest start: walk into Geraldtown (4 steps), buy and arm a whip, VACATE |
| castle | Castle courtyard (warped to its island from s_outside) |
| evil_arrive | Land of Evil, in the sea at (52,106) after CROSS |
| evil_catacombs_gate, evil_death_gate, evil_mantor_gate | standing on the dungeon squares, enter prompt |
| dungeon_catacombs, dungeon_death, dungeon_mantor | level 1 of each dungeon |
| mantor_castle | endgame room below Mantor's Mountain |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| The game's own BASIC programs (listings via `tools/basic.py`) | - | every rule, table, price, message | 2026-12-02 |
| Wikipedia, Questron (video game) | https://en.wikipedia.org/wiki/Questron_(video_game) | release facts (via search summary) | 2026-12-02 |
| Internet Archive, Atari Game Manual: Questron | https://archive.org/details/agm_Questron | story, places, monster list | 2026-12-02 |
| GameFAQs ASchultz guide | https://gamefaqs.gamespot.com/appleii/582136-questron/faqs/12400 | unavailable (403) | 2026-12-02 |
| mocagh.org reference card and manual | https://www.mocagh.org/ssi/questron-refcard-alt.pdf | unavailable (host not allowed) | 2026-12-02 |
| discmaster.textfiles.com hint files | (search result) | unavailable (host not allowed); the search summary gave: clipper 2380 gold, Mesron in the Castle, eagle for Mantor's Mountain | 2026-12-02 |

## Open questions
- Mesron's audience in the Castle (route from the courtyard, what Q2 and rank change) and the final scene after
  "I AM YOUR TICKET OUT".
- Which squares of Mantor's castle are Mantor (TC 72/73), the machine (74) and the exit (76).
- Cathedral interior (CATHEDRAL DRIVER) and the URN ROUTINE, GAMBLING ROUTINES programs: not yet listed.
- Rank variable addresses (RA, IR) move: read them with `basic.py vars` in the state you need.
