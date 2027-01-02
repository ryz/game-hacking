# Etrian Odyssey - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `python3 tools/play.py start etrian-odyssey --route @s_b1f` (honest party of five at the first dungeon
  square; still fading in, add `w280`), `@s_ready` (town, mission accepted), or the save: `sav:01_first_save,w900,a,w200,a,w200,start,w200,a,w200`
  (inn, five members, 469 en). Model `ds`; `rom/etrian-odyssey.nds` from the vault.
- **Two chains:** the honest chain `s_party` -> `s_formed` -> `s_skills` -> `s_plaza` -> `s_shop` -> `s_bought` ->
  `s_armed` -> `s_medica` -> `s_mission` -> `s_ready` -> `s_b1f` -> `s_walk` -> `s_prefight` -> `s_turn2` -> `s_won` ->
  `s_healed` -> `s_task` -> `s_stairs` -> `s_home` -> `s_sold` -> `s_morning` -> `s_saved` (set `start`); the quick
  chain `town` -> `mission` -> `labyrinth` has ryz alone (dies in the first fight on B2F), good for map views only.
- **Go anywhere:** the stairs warp under Shortcuts takes any floor and square (tried in all six strata). All floors, zones,
  boxes, stairs, F.O.E.s are listed in `design/maps/floors.txt` and `design/data/`: look the target up, then warp.
- **Forced enemy or numbers:** poke the enemy table before the fight starts (RAM map), not during it.
- **Traps that cost calls:**
  - Every line of dialogue needs about `w120` to `w200` to print; an A pressed while it prints only completes it.
  - The first visit to a place has extra dialogue, later visits go straight to the menu: a route counted on the
    first visit buys things on the second.
  - Each entry of the Y menu explains itself the first time it is opened (one or two boxes, once per game).
  - Learning a skill can be followed by "... is now available!"; it takes one A of its own.
  - The save question starts on NO. The title menu starts on Load Game.
  - After a sale the cursor sits one line lower, at first on the unsellable Map: press up before each sale.
  - Guild menu: Organize dismisses adventurers. The party is set in Formation (rows also in Y, Party); rules in `design/party.md`.
  - After Cure the target cursor stays: another A casts again.
  - The view is animated: `settle` runs to its limit in the Labyrinth; use fixed waits.
- **State (2026-12-29):** set `start` (54) published, all floor, encounter, item and enemy data exported, first save in
  `saves/`. No `main` set.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Etrian Odyssey / Sekaiju no Meikyuu (source: Wikipedia) |
| Platform / model used | see `game.json` |
| Release (region, year) | Japan 18 January 2007, North America 15 May 2007, Europe 6 June 2008 (source: Wikipedia); this dump: USA, title screen (C) ATLUS 2007 (verified) |
| Developer / publisher | Atlus and Lancarse / Atlus USA (source: Wikipedia; publisher also in the banner) |
| Genre | first-person dungeon RPG with a hand-drawn map |
| Players / save system | 1 player; one save, written at The Rooster Inn (Save), 64 KiB chip (verified) |

## Boot sequence
Power-on to the title and to first control. Put the result in `game.json` "macros" (e.g. `TITLE`, `NEWGAME`)
and make `title` / `start` checkpoints from them.
- Intake probe: `work/intake/nds/etrian-odyssey/sheet.png` (frame every 60 frames, no input).
- Route to the title: `TITLE` = `w400,start,w60,a,w240` (Atlus logo, prologue poem, title menu) - verified
- Route to first gameplay: `NEWGAME` = `up,w30,a,w200,mash:a:2400,w120` (to the guild name) - verified; then the checkpoint chain

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Title | up / down, A | choose, confirm | verified |
| Labyrinth | up / down | one step forward / back | verified |
| Labyrinth | left / right | quarter turn | verified |
| Labyrinth | A | the prompt in the upper right corner: Up, Down, Check, Open, Ride, Talk | verified |
| Town and Labyrinth | Y | main menu: Items, Skills, Status, Equip, Custom, Party, Quests | verified |
| Main menu | Select | Option (label on the screen) | not tried |
| Lower screen, full map | touch | zoom in on that spot | label only |
| Lower screen | X | zoom in on the party / back to the full map | verified |
| Lower screen | L / R | floor up / floor down (labels) | not tried |
| Lower screen, zoomed | touch a tool, then squares | draw walls, erase walls, paint floors, erase paint; icons are dragged onto the map | paint verified, the rest source (the soldier's lesson) |
| Battle | up / down, A; left / right for the target; Y | command, target; B = member before; Y = the member's status | verified |
| Shop, Sell list | Y | sell every copy of the marked item (asks first) | verified |
| Name entry | stylus | keys on the lower screen; Enter at 128,173 (guild) or 78,173 (adventurer) | verified |
| Menus | A / B | confirm / back; B on a place's top menu moves to Leave | verified |

Input timing: the default press works; put `w30` to `w40` between cursor moves and `w100` after an A that opens a
screen. A step takes `up,w60`, a floor change `w300` (first floor of a stratum `w600`).

## Game structure
- **Town (Verda Plaza):** prices in `design/town.md`. The Rooster Inn (Sleep, Nap, Talk, Save), Ceft Apothecary (Revive, medicine),
  Shilleka's Goods (Buy, Sell, Talk; the stock is made of what is sold), Golden Deer Pub (no work before the first
  mission is done), Explorers Guild, Radha Hall (missions), Forest Entrance.
- **First mission:** meet the soldier at B1F (6,7), map the area inside the red border, report back to him. Until
  then the paths out of the area are refused ("There's no need to explore virgin territory yet.").
- **Labyrinth:** 30 floors in 6 strata of 5: Emerald Grove, Primitive Jungle, Azure Rainforest, Sandy Barrens, Lost
  Shinjuku, Claret Hollows. Geomagnetic Fields return to town and back (choice at the Forest Entrance).
- **Classes:** Landsknecht, Survivalist, Protector, Dark Hunter, Medic, Alchemist, Troubadour; Ronin and Hexer locked.

## Shot plan
Set `start` is done. For `main` (reach: W = stairs warp, T = town, S = strong party needed, pokes on HP and levels):
- [ ] title, option, class list with all portraits (4 per class), Quests, Party, Option, Items menus (T)
- [ ] `env_` plain views: two per stratum, B1F, B6F, B11F, B16F, B21F, B26F and one deeper floor each (W)
- [ ] special squares: treasure box, door, shortcut, Geomagnetic Field, sand current, crumbling floor, lily pad ride,
      damage floor, healing spring, elevator, warp, Chop, Mine and Take points (W; squares in `floors.txt`)
- [ ] F.O.E. on the map and beside the party, one per movement kind (W)
- [ ] battle: each row of commands, skills of every class, boost, binds and ailments, Y INFO, escape, level up, defeat (S)
- [ ] bosses: one per stratum (W + S; `enemies.csv` kind)
- [ ] map drawing: walls, icons, memo, full map of a finished floor
- [ ] pub quests, Radha discoveries, codex of monsters and items, shop stock after selling materials (T, needs the mission)

## Strategy and walkthrough notes
- Party that works from the start: Landsknecht and Protector in front, Survivalist (bow), Medic, Alchemist behind.
  Skills: ATK Up 3; DEF Up 3; Bows 3; Healer 1 + Cure 2; Fire Up 1 + Fire 2 (3 points each).
- 1,000 en: Scramasax 150, Wood Bow 140, Targe 110, eight Medica 160. Sold back for 40 percent.
- First fight at (6,9) on the honest chain: 2 Treerat + 1 Woodfly (19 HP each). Three attackers on one Treerat or
  the Woodfly plus Fire (Treerat is weak to it) ends it in two turns; condi drops to 7 HP.
- A lone level-1 character dies on B2F. With warps, raise HP (RAM map) before any fight.
- The bulb at the right edge of the view goes from blue over green and yellow to red as a fight gets nearer.

## Naming
Main character: **ryz** (owner's rule); further party members condi, ebo, cubi, deddo, mnz. Name entry: touch
keyboard, `TYPE_RYZ` types "ryz" (key rows on the lower screen: qwerty y 85, asdf y 104, zxcv y 125).


## Shortcuts
Cataloguing beats fair play: completed saves, passwords, GameShark (`gs:`) and Game Genie (`rom:` variant)
codes, debug menus, level select, sound test, RAM pokes. Values that show on screen stay realistic.
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Warp to floor F, square (x,y), facing D | `@labyrinth,poke:021e81a8=0102,up,w60,poke:02213fd9=XXYYfD,poke:021e81a2=MM,a,w300`: XX, YY, MM = hex bytes of x, y, F-2; D = 1 N, 2 S, 3 E, 4 W. It rewrites the stairs on B1F and uses them; stairs down lead to the current floor + 1 | found here | verified on at least 11 floors in all six strata; `w600` for B16F and B26F |
| Unmapped first visit of B2F | shows "After reaching the new floor, you suddenly remember..." first | - | verified |
| Forced enemy strength | poke `0218F0F0 + 96*id` before the fight | found here | verified |
| First save | `sav:01_first_save` | made here | verified through Load Game |

Codes and downloaded saves: none found (sites unavailable, see Sources). Passwords: the game has none that were seen.

### Saves (rom/saves/etrian-odyssey/, never committed)
none

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| `021E8194` | 4 | money | search, poke |
| `021E81BE` | 2 | clock: hour, minute (2 per step; `design/time.md`) | code, poke |
| `021E7BA1 + 0x64*n + 20` | 1 | member n's Chop, Mine or Take level (last skill slot; Survivalist: slots 18, 19, 20) | code, poke |
| `020F2D40` | 12 | last gather: item (-1 none), rate (float), uses per day | code, peek |
| `021E8238` | 3 | gathering uses spent today (Chop, Mine, Take) | code, poke |
| `021EA09C` | 160 | days until an F.O.E. is back, 4 bits each | code, poke |
| `021EA448` | 4 | days passed | code, peek |
| `021E81C0` | 120 | the bag: 60 item ids of 2 bytes, 0 = empty; new items take the first empty slot; the byte after it starts other data (gathering counters are near) | filled, bought, sold |
| `021E7B54 + 0x64*n` | 100 | roster member n (0 to 15, all zero = free): `+2C` HP, `+2E` TP, `+30` EXP (4 bytes), `+46` conditions (bit 0 dead), `+48` level | code, peek |
| `021E819C` | 6 | formation: member numbers front row, back row, FF = empty | poke before a fight |
| `020F0F10+4` | 4 | pointer to the running fight (`02234BDC` in the first fight; offsets below) | code, pokes |
| `021E8198` | 1 | facing: 0 N, 1 E, 2 S, 3 W | search while turning |
| `021E81A2` | 1 | current floor, 0 = B1F (copy at A3) | poke, warp |
| `021E823B` | 1 | known Geomagnetic Fields, bit 1 = 2nd stratum (B6F) to bit 5 = 6th (B26F); poke `3e` for all | code, poke |
| `021E81A8`, `A9` | 1, 1 | x, y (`AA`, `AB` the square before) | search, poke |
| `021E7B80`, `82` | 2, 2 | first member's HP, TP; name at `021E7B88` | search |
| `02213D80 + 16*(y*35+x)` | 16 | square of the loaded floor | compared with the cartridge file |
| `0218F0F0 + 96*id` | 96 | enemy table, copied at the start of a fight | compared with the cartridge file |
| about `0220C1C0` | | encounter zones of the loaded floor | compared with the cartridge file |

The fight (offsets from the pointer): `+194` round (2 bytes, 0 = first), `+196` escape attempts, `+19C` opening (1 preemptive,
2 blindside), `+1A0 + 2F8*n` 13 fighters: party first, enemies in the next free places. In a fighter: `+20 + 8*k` value and
maximum of HP, TP, boost, STR, VIT, AGI, LUC, TEC; `+C0` condition (1 dead); `+288` tie number; `+290` order: actor, target,
action, sort key (2 bytes: class in the top 3 bits, speed << 5, tie << 1). Sorted list of pointers to the orders: `+293C`,
their number `+29A8`. With HP set to 1 a fight ends at once.

File formats and every table on the cartridge: `tools/rom.py`, `tools/data.py`.

## Emulation notes
- The whole game runs without problems on the backend so far; about 165 frames per second in the 3D view.
- Fights are decided by the frame the keys arrive in: the same route always gives the same fight, one more frame
  of waiting can give another.
- The view, the A mark in message boxes and cursor bars are animated and never settle: end routes with `!`.
- Until the clerk at Radha Hall hands over the map, the lower screen is black in town.

## Checkpoints
Named states are in `checkpoints.txt` (built from routes, never committed as files). Describe the important ones
here if their purpose is not obvious from the name.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| The cartridge itself | - | floors, encounters, items, enemies, names, texts | 2026-12-29 |
| Wikipedia | https://en.wikipedia.org/wiki/Etrian_Odyssey_(video_game) | releases, developer, description of map and F.O.E.s | 2026-12-29 |
| GameFAQs, StrategyWiki, TCRF, Data Crystal, gamehacking.org | - | unavailable: bot check (403) | 2026-12-29 |
| Internet Archive, dump of the Etrian Odyssey Codex wiki | https://archive.org/details/miraheze-wiki-etrianwiki-20260704 | not read: the download host is not allowed by the network policy | 2026-12-29 |

No manual found.

## Open questions
- Meaning of `stat4` and `stat5`, F.O.E. movement codes, event script entries.
- The formula of the encounter gauge; accuracy.
- How Ronin and Hexer are unlocked (source needed). What makes shop stock appear besides the materials in
  `equipment.csv`.

