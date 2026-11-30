# Final Fantasy (NES, USA) - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/final-fantasy.nes` (SHA-1 e8f34d93...), model ntsc, default press timing works everywhere.
  `@title` = Continue / New Game / Respond Rate menu (the game's title screen; the FINAL FANTASY logo only
  appears in the bridge scene and the 15-puzzle). `@start` = first control on the overworld below Corneria,
  party ryz Fighter, cond Black Belt, ebo White Mage, cubi Black Mage, L1, 400 G.
- **Checkpoints:** `title`, `start`, `corneria` (inside town, walked), `s_inn_saved` (Inn stay = first save,
  370 G; also exported as `saves/01_start.sav`), `mid` (level-22 party MIDPARTY at Corneria, 6845 G, ship,
  bridge, canoe item), `mid_ship` (aboard at Pravoka), `mid_airship` (flying south of Corneria), `mid_canoe`
  (river east of Crescent Lake).
- **Warps (all verified 2026-11-30):** `WARP:SX:SY:dir` pokes the overworld scroll, opens and closes the menu
  (that redraws the map) and steps once onto an entrance. Table "Warp table" below: every town, castle and
  dungeon entrance has a ready token. `LOC:SX:SY` does the same inside a town/dungeon (scroll poke + menu
  redraw, no step); `OWLOC:SX:SY` on the overworld. The party stands at scroll + (7,7).
- **Fights:** `FIGHT:FF:dir` forces formation FF on the next step (dir = a step onto a tile with encounters:
  forest/grass/dungeon floor; Corneria's own grass ring has none). Bosses: 7F Garland, 7E Pirates, 7D Astos,
  7C Vampire, 7A Lich, 79 Kary, 78 Kraken, 77 Tiamat, 7B Chaos (76-73 = the four fiends again). The backdrop is
  the one of the place: do boss fights inside their dungeon (`@mid,WARP:79:74:right,FIGHT:7F:up` = Garland in the
  Temple of Fiends). `ENCOUNTER:dir` = a random encounter of that area on the next step. `NOENC` = no random
  encounters (freeze); it must be dropped with `unfreeze` before FIGHT/ENCOUNTER.
- **Party:** `MIDPARTY` (all four at L22, gear, spells L1-L5, items, ship/bridge/canal state), `CLASSUP` (Knight,
  Master, White Wizard, Black Wizard sprites and names), `CANOE`, `AIRSHIP:X:Y` (airship parked at world tile
  X,Y: walk onto it, press A to take off), `PUZZLE` (aboard the ship: the 15-puzzle).
- **Traps that cost calls:** a position poke does not redraw: always through WARP/LOC/OWLOC. Names take 4
  characters: a 3-letter name is padded with the blank square (row 3, last column) then A confirms. The canoe
  needs $6012 (CANOE macro), the item $6031 alone only lists it. Inside dungeons, rooms behind doors are drawn
  white/blank until entered (not a bug). Exits are one step from the arrival square: a step "down" from the Earth
  Cave arrival square gave a black (leaving) frame; test steps elsewhere with up/left/right.
- **Menus drop early presses:** after a screen change (shop list, menu opened, battle command) a press within
  ~40 frames can be lost. Write every menu key as `key,w40` (equip screens: `a,w40,down,w40`) and preview;
  `play.py` screenshots of the equip screen looked one step behind while playing: trust `emu.py --seq`/preview.
- **Battles:** default FIGHT targets the same monster for everyone; once it dies the rest are "Ineffective".
  A round takes 900-1400 frames; let `preview.py --timeline N:45` find message frames. After "Monsters
  perished": `a,w60,a,w60` = EXP/GOLD, one more `a` = back on the map (walk needs `w120` first).
- **Town walking:** `tools/tpath.py` (town map dump at $7000 + tile properties) gives shortest walks as tokens;
  exits from shops leave the party on the door tile; people wander and can block (check the position after).
- **State (2026-11-30 capture):** `start` set 40 shots (honest, to the Inn save, checkpoints `s_*`), `main` set
  84 shots, three lenses written. Open: level-up message, Princess/ending scenes, deep dungeon floors (only
  floor 1 by WARP), sailing (the ship at the Pravoka dock did not move with d-pad steps), Sea Shrine/Flying
  Fortress backdrops.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Final Fantasy / ファイナルファンタジー |
| Platform / model used | NES (USA), ntsc; mapper 1 (MMC1), 256 KiB PRG, 8 KiB battery RAM |
| Release (region, year) | North America, July 1990 (Japan: Famicom, December 1987) (source: Wikipedia) |
| Developer / publisher | Square / Nintendo (title screen: "(C) 1987 Square, (C) 1990 Nintendo", verified) |
| Genre | turn-based fantasy RPG, party of four, top-down overworld and towns, side-view battles |
| Players / save system | 1 player; battery save, written only at an Inn (verified) or with Tent/Cabin/House on the overworld (source) |
| Dump | SHA-1 e8f34d93576048528be4cb736f292edb431083e0, CRC32 8125B019 (No-Intro "Final Fantasy (USA)") |

## Boot sequence
- Power-on: the prologue text types itself on a blue screen ("The world is veiled in darkness...", 4 paragraphs,
  complete from about frame 1000) (verified, intake sheet). Start skips it to the title menu.
- `TITLE` = `w200,start,w60,settle` -> CONTINUE / NEW GAME / RESPOND RATE 1 (verified).
- `NEWGAME` = `down,a,w60,PARTY,a,w120,settle` -> party creation (four class boxes), names, then the overworld
  south of Corneria (verified). No opening scene: the story intro plays later, when the party first crosses the
  bridge north of Corneria (verified via `@mid,OWLOC:91:92,up:16*2`: "And so, their journey begins...").
- Continue: `sav:01_start,TITLE,a,w120` loads the save and stands the party on the overworld at Corneria (verified).

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Prologue | Start | skip to title menu | verified |
| Title menu | Up/Down, A | choose Continue / New Game / Respond Rate (battle message speed) | verified (Respond Rate not changed) |
| Party creation | Up/Down | cycle the class of the box (Fighter, Thief, Bl.Belt, RedMage, Wh.Mage, Bl.Mage) | verified (Down = next) |
| | A | name this character | verified |
| Name entry | D-pad, A | pick a letter (grid 10 x 7: capitals, digits, lowercase); 4 letters fill the name, A once more confirms | verified |
| | B | delete the last letter | verified |
| | Start / Select | nothing | verified |
| Field | D-pad | walk (one tile per 16 frames held) | verified |
| | A | talk / examine ("Nothing here." on an empty square); on a landed airship: take off; in the air: land | verified |
| | B | nothing on foot | verified |
| | Start | main menu (ITEM, MAGIC, WEAPON, ARMOR, STATUS) | verified |
| | Select | party order screen | verified |
| | hold A + tap B 55 times (on the ship) | 15-puzzle minigame | verified (PUZZLE) |
| Menus | A / B | confirm / back | verified |
| Battle | A | FIGHT / MAGIC / DRINK / ITEM / RUN, then target | verified (FIGHT) |

Input timing: the default (hold 8, wait 40) works on every screen tried, name grid included. Walking: `dir:16`
is exactly one tile on the overworld and in towns.

## Game structure
Classic critical path (source: StrategyWiki/GameFAQs, names as on screen where seen):
1. Corneria: King asks to rescue Princess Sara from Garland in the Temple of Fiends (northwest). Beat Garland,
   the King builds the bridge north; crossing it plays the title scene.
2. Pravoka: beat the pirates (Bikke) -> ship. Elfland (sleeping prince), Marsh Cave (Crown), Northwest Castle
   (Astos), Matoya's Cave (Herb), Dwarf Cave (TNT, canal opens), Melmond, Earth Cave (Vampire, then the Sage's
   Rod in Sarda's Cave), Lich (Earth fiend). Crescent Lake: the sages give the Canoe.
3. Gurgu Volcano (Kary, fire fiend); Ice Cave (Floater) -> airship raised in the desert; Castle of Ordeals
   (Tail) -> class change from Bahamut; Gaia, Onrac, Waterfall (Cube), Oxyale -> Sea Shrine (Kraken); Lefein
   (Chime) -> Mirage Tower -> Flying Fortress (Tiamat).
4. Four orbs lit -> Temple of Fiends 2000 years ago (Lute) -> the four fiends again -> Chaos -> ending.
Maps (map id at $48, verified): 00 Corneria, 01 Pravoka, 02 Elfland, 03 Melmond, 04 Crescent Lake, 05 Gaia,
06 Onrac, 07 Lefein, 08 Corneria Castle, 09 Elf Castle, 0A Northwest Castle, 0B Castle of Ordeals, 0C Temple of
Fiends, 0D Earth Cave B1, 0E Gurgu Volcano B1, 0F Ice Cave B1, 10 Cardia islands, 11 Bahamut's cave, 12
Waterfall, 13 Dwarf Cave, 14 Matoya's Cave, 15 Sarda's Cave, 16 Marsh Cave B1, 17 Mirage Tower, 3C Titan's
Tunnel. Entrance table in ROM bank 0 $AC00 (x), $AC20 (y), $AC40 (map), 32 entries.

## Warp table (overworld entrances; all verified on one sheet 2026-11-30)
| Place | Token | Notes |
|---|---|---|
| Corneria (town) | `CORNERIA` (= `WARP:91:99:left`) | or walk from `@start`: `up:16*3,left:16*2,w120` |
| Corneria Castle | `WARP:91:99:up` | |
| Pravoka | `WARP:CB:8F:up` | ship dock just south: `OWLOC:CB:93,up:16` boards it (MIDPARTY) |
| Elfland | `WARP:7F:D5:down` | |
| Elf Castle | `WARP:80:D7:up` | |
| Melmond | `WARP:4A:97:down` | |
| Crescent Lake | `WARP:D4:D2:up` | |
| Gaia | `WARP:D6:16:up` | |
| Onrac | `WARP:36:31:down` | |
| Lefein | `WARP:E4:5D:up` | |
| Northwest Castle | `WARP:5F:B4:up` | |
| Castle of Ordeals | `WARP:7A:27:up` | |
| Temple of Fiends | `WARP:79:74:right` | |
| Earth Cave | `WARP:3A:B4:up` | |
| Gurgu Volcano | `WARP:B5:C5:up` | |
| Ice Cave | `WARP:BE:B1:up` | |
| Matoya's Cave | `WARP:A1:6F:up` | |
| Marsh Cave | `WARP:5F:E6:up` | |
| Sarda's Cave | `WARP:17:B8:up` | |
| Titan's Tunnel | `WARP:23:A8:up` | |
| Cardia (cave) | `WARP:48:2B:up` | other Cardia caves: entrances 1B-1D (5D,3A / 69,3B / 74,42) |
| Bahamut | `WARP:59:2B:down` | class change: needs Tail ($602D) - source |
| Mirage Tower | `poke:602C=01,WARP:BB:34:up` | needs the Chime: without it the step does nothing |
| Waterfall, Dwarf Cave | entrances 13 (36,1D), 14 (64,9B) | canoe-only/inside-mountain approach; not tested |

Corneria town doors (verified, `@start,CORNERIA,LOC:SX:SY,up:16,w120`): weapon `LOC:04:04`, armor `LOC:3F:04`,
white magic `LOC:00:3E`, black magic `LOC:3C:3E`, clinic `LOC:11:3E`, item `LOC:14:04`, inn `LOC:04:0C`.

## Shot plan
**Done 2026-11-30:** every target below is in `shots/main` except: level up, Princess/King in main (King is in `start`), ship sailing, later dungeon floors (Sea Shrine, Flying Fortress, ToF past), airship landing in the desert. Battle shots: FIGHT (`battle_2hits`), MAGIC (`battle_wmagic_list`, `battle_cure`, `battle_fire`), DRINK, ITEM, RUN, victory (`battle_perished`, `battle_reward`).
Routes for the verified ones are commented lines in `shots.txt`. Main set (~70):
- boot/cutscene: `prologue` (blue text screen, `w1100`), `bridge_title` (bridge scene, logo + "And so, their journey begins").
- title/menu: `title_screen` (the menu), `class_select`, `name_entry` (ryz typed), `party_done`.
- gameplay, first control and environments (`env_`): overworld at Corneria, coast, desert, mountains; towns
  Corneria, Pravoka, Elfland, Melmond, Crescent Lake, Onrac, Gaia, Lefein; castles Corneria, Elf, Northwest,
  Ordeals; dungeons Temple of Fiends, Marsh Cave, Earth Cave, Gurgu Volcano, Ice Cave, Matoya, Sarda, Titan's
  Tunnel, Mirage Tower, Bahamut; later floors where reachable (Sea Shrine, Flying Fortress, ToF past).
- vehicles: `ship_sailing`, `canoe_river`, `airship_landed`, `airship_flying`.
- shop: weapon, armor, white magic, black magic, item, clinic, inn (welcome, price prompt, "Hold RESET" save message), a buy list with prices.
- battle: random encounter (Imps), command menu, FIGHT hit, magic (FIRE/CURE), "Chance to strike first",
  victory (gold/EXP), level up, RUN.
- boss: Garland (ToF), Pirates, Astos, Vampire, Lich (Earth Cave), Kary (Gurgu), Kraken, Tiamat, Chaos.
- Town arrivals (WARP) stand at the town's south edge with open grass below: for `env_` shots move inside with
  `LOC` or a few steps.
- inventory: menu with orbs and gold, ITEM, MAGIC (ebo, cubi), WEAPON, ARMOR, STATUS.
- system: party order (Select), class change (CLASSUP menu, ideally the Bahamut scene), orbs lit, save at inn.
- dialogue: King, Princess, "Nothing here.", shop keeper text.
- minigame: `puzzle_15` (ship).
- gameover: `party_perished` ("ryz party perished").
Start set (~30, honest, `s_` checkpoints): prologue, title, New Game, class select, each name, party done,
first control, walk into Corneria, King (castle), weapon/armor shops buying, equip, first fights outside town,
victory, inn stay and save message (`s_inn_saved` already made with the Inn alone; buying and fights come before).

## Start set route (honest, 2026-11-30)
`@corneria` -> weapon shop (Rapier ryz, Wooden nunchucks cond, Iron hammer ebo, Small dagger cubi) -> armor shop
(Wooden armor ryz, Cloth x3) -> `s_wmagic` -> CURE for ebo -> FIRE for cubi = `s_shopped` (85 G) -> equip all in
WEAPON/ARMOR = `s_equipped` -> leave town south, castle: up the centre to the stairs at (0C,12), throne room
2F, King = `s_king` -> out, forest edge south of town = `s_outside` -> 29 forest steps (left/right pairs) =
`s_battle` (six Imps, "Chance to strike first") -> 2 rounds = `s_battle3` -> win (7 EXP, 30 G) -> walk back
-> Inn (30 G) -> saved (`saves/02_corneria_equipped.sav`). Magic shops ask WHO first, then the spell.
Castle: tile 44 (centre courtyard) = stairs up; the 'C0' tiles at the top and bottom edges leave the castle.
The encounter counter $F5 advances only on encounter terrain (one per forest step, none on the grass ring).

## Battle formations seen (FIGHT:FF)
00 Imps x6, 01 Bones, 02 GrImp/Wolf/Imp, 03 Wolf x2; 7F Garland, 7E Pirates x9, 7D Astos, 7C Vampire, 7A Lich,
79 Kary, 78 Kraken, 77 Tiamat, 7B Chaos. ENCOUNTER:up gives: Earth Cave Asps, Marsh Cave Zombie/Ghoul,
Gurgu WzOgre/GrOgre/Hyena, ToF Ghoul, Mirage Chimeras, desert Tyro/Wyvern; Ice Cave needs ENCOUNTER:left
(Cocktrice/Mummy); at sea `@mid_ship,poke:00F5=3C,left:16,w4*60` gives Sahags. Matoya's Cave has no encounters.

## Strategy and walkthrough notes
- Cataloguing: use MIDPARTY + WARP + FIGHT for nearly everything; play honestly only for the `start` set.
- The `start` set at L1: fight only on the grass/forest around Corneria (Imps, wolves). Buy weapons first
  (Fighter: Rapier/short sword; Black Belt: Wooden nunchucks), then Leather/Wooden armor; CURE and FIRE from the
  magic shops (spell shop: choose who learns). Inn costs 30 G (verified). (source: StrategyWiki)
- Garland is in the inner room of the Temple of Fiends, behind the door north of the entrance (source); rooms
  appear white until entered (verified). With FIGHT:7F he can be fought anywhere; L22 party wins easily.
- L1 party against Chaos dies in about 2600 frames of A presses: the game-over route below.
- Spells and equipment shown with MIDPARTY are ordinary early/mid items; for late-game gear poke weapon ids
  (table in RAM map) on a CLASSUP party.

## Naming
ryz (Fighter), cond (Black Belt; "condi" does not fit the 4-letter limit), ebo (White Mage), cubi (Black Mage).
Macros `N_RYZ`, `N_COND`, `N_EBO`, `N_CUBI`, all from the A square (the cursor returns there for each name);
`PARTY` sets classes and names. Lowercase letters are rows 5-7 of the grid; the blank square is row 3, column 10.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Overworld warp to any entrance | `WARP:SX:SY:dir` (table above) | own (ROM entrance table + menu redraw) | verified |
| Move inside a map | `LOC:SX:SY` | own | verified |
| Forced battle | `FIGHT:FF:dir` (freeze $6A during the step that triggers; $F5=3C makes the next step an encounter) | own ($6A from code at C56D) | verified |
| No encounters | `NOENC` (freeze $F5=7F) | own | verified (Earth Cave, 24 steps) |
| Mid-game party | `MIDPARTY` | own | verified (menu, status, magic, weapon, armor screens) |
| Class change look | `CLASSUP` | own | verified (menu sprites) |
| Vehicles | `poke:6000=01` ship at $6001/2; `AIRSHIP:X:Y`; `CANOE` | Data Crystal + own | verified |
| 15-puzzle | aboard the ship: `PUZZLE` | GameFAQs/TCRF summary | verified |
| Mirage Tower entry | `poke:602C=01` (Chime) | own | verified |

### Saves (rom/saves/final-fantasy/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| none downloaded | GameFAQs save pages not checked (budget); own exported save `games/nes/final-fantasy/saves/01_start.sav` | - | - | - |

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 0027 / 0028 | 1+1 | overworld scroll x / y (party at +7,+7, world tile coordinates) | Data Crystal, verified |
| 0029 / 002A | 1+1 | scroll x / y inside towns and dungeons (party at +7,+7; 0-3F) | Data Crystal, verified |
| 0042 | 1 | vehicle: 01 on foot, 02 canoe, 04 ship, 08 airship | verified |
| 0048 | 1 | current map id (towns/dungeons; stale on the overworld) | verified |
| 006A | 1 | battle formation to load (7F Garland ... 7B Chaos) | code C56D, verified |
| 00F5 / 00F6 | 1+1 | encounter step index into the random table at $F100 (encounter if value < rate) / direction | Data Crystal + code C571, verified |
| 6000-6002 | 3 | ship visible, x, y (start: hidden at D2,99 = Pravoka dock) | verified |
| 6004-6006 | 3 | airship visible, x, y | verified |
| 6008-600A | 3 | bridge visible, x, y (98,98) | verified |
| 600C-600E | 3 | canal: 01 = still blocked at 66,A4 | inferred |
| 6012 | 1 | canoe usable | code C5EC, verified |
| 601C | 3 | gold, little-endian | verified (400 -> 370 at the inn) |
| 6020+id | 1 each | key items: 21 Lute, 22 Crown, 23 Crystal, 24 Herb, 25 Key, 26 TNT, 27 Adamant, 28 Slab, 29 Ruby, 2A Rod, 2B Floater, 2C Chime, 2D Tail, 2E Cube, 2F Bottle, 30 Oxyale, 31 Canoe, 32-35 orbs; counts 36 Tent, 37 Cabin, 38 House, 39 Heal, 3A Pure, 3B Soft | Lute/Key/Canoe/Chime/consumables verified, rest source order |
| 6100 + 40*n | 40 | character n: +00 class (0 Fighter, 1 Thief, 2 Bl.Belt, 3 RedMage, 4 Wh.Mage, 5 Bl.Mage, 6-B the promoted classes), +01 status, +02-05 name (a=A4 ... z=BD, blank FF), +07-09 EXP, +0A/+0C HP/max HP (2 bytes), +10-14 STR AGL INT VIT LUCK, +16 EXP to next level (2), +18-1B weapons, +1C-1F armor (id, +80 = equipped), +20-23 DAMAGE HIT ABSORB EVADE, +26 level-1 | Data Crystal, verified with MIDPARTY |
| 6300 + 40*n | 40 | spells of character n: +00 4 bytes per level (3 used), value 1-4 white / 5-8 black spell of that level; +20-27 MP left per level, +28-2F max MP | verified |
Weapon ids 01-28 (01 Wooden nunchucks, 02 Small dagger, 09 Iron nunchucks, 0A Large dagger, 0C Sabre, 10 Silver
knife, 11 Silver sword, 12 Silver hammer, 14 Flame sword, 28 Masmune), armor ids 01-28 (01 Cloth, 02 Wooden, 03
Chain, 06 Silver armor, 0C Silver bracelet, 13 Silver shield, 18 Buckler, 19 ProCape, 1A Cap, 1D Silver helm,
24 Silver gauntlet, 28 ProRing): the ones named here verified on the menus, the order is the game's shop order.

## Emulation notes
- ntsc; nothing unusual. Every screen settled except battles with animated enemies, the airship (propeller) and
  Elfland, Lefein and the Marsh Cave (animated tiles).
- Battle results and encounters follow the frame timing: routes are deterministic; vary `wN` before a step to
  get another formation.

## Checkpoints
See Read first. All 8 pass `tools/cachecheck.py final-fantasy` (2026-11-30).

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Data Crystal RAM map | https://datacrystal.tcrf.net/wiki/Final_Fantasy/RAM_map | positions, party/magic records, encounter bytes, battle area | 2026-11-30 |
| Data Crystal world map data | https://datacrystal.tcrf.net/wiki/Final_Fantasy/World_map_data | world map format (decoder `tools/wmap.py`: `--entrances` lists every entrance with its WARP token) | 2026-11-30 |
| TCRF | https://tcrf.net/Final_Fantasy_(NES) | unavailable (403 to automated access) | 2026-11-30 |
| Web search summaries (TrueAchievements, Tom's Guide via search) | - | 15-puzzle input | 2026-11-30 |
| ROM (own) | bank 0 $8000 tile properties, $AC00 entrance table; bank 15 $C500-$C590 encounter code | warps, FIGHT, canoe flag | 2026-11-30 |

## Open questions
- Level up: `set:6107=...` (EXP 8 short of the next level) + a 12-EXP fight showed no level-up and the EXP
  read back unchanged: the battle works on a copy; find where it is written back (not done).
- Ship sailing: from `@mid_ship` d-pad steps (with waits) left the ship at the dock; find the exit direction.
- Deeper dungeon floors: a teleport recipe (normal-map teleport table) not decoded; walk with NOENC for now.
- Is Garland present before talking to the King? (source says yes; not checked)
- Which story flags show the Princess back in the castle, the bridge built (bridge: $6008 verified), the orbs lit
  in the menu ($6032-35, menu picture not checked).
- 15-puzzle prize (100 G per TCRF summary) not checked.
- Respond Rate (title menu) effect on battle message speed not checked.
