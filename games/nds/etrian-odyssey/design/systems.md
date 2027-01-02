# Etrian Odyssey - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
The party walks the forest square by square, fights what it meets, collects what is left, and draws the map as it goes
**(verified)**. When HP and TP run low it walks back to the stairs, sells its finds, sleeps and saves **(verified)**. The money buys
equipment, the experience skill points, both let the next trip go further **(verified)** for the first trip. Between loops the map
stays: every trip starts with more of the floor known **(verified)**.

## 2. Systems
Go through every group; write "none" where the game has nothing, do not drop the group.

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Step and turn | one square forward or back, quarter turns; everything else moves only when the party does **(verified)** steps, **(source)** rest | D-pad | - |  | `30_forest_path`, `31_clearing` | shown |
| Player verbs | Square prompt | the upper right corner names what A does here: Up, Down, Check, Open, Ride, Talk **(verified)** | A | - |  | `46_stairs_up` | shown |
| Player verbs | Draw the map | the player paints floors, draws walls and sets icons and memos **(verified)** painting, icons shown in the lesson | stylus, X | 9 icon kinds and the memo | interface.md | `43_map_lesson`, `45_map_drawing` | shown |
| Characters and progression | Guild and registration | name, class and one of 4 portraits per class; five adventurers go out **(verified)** | stylus, D-pad, A | roster of 16; 9 classes, 2 locked | party.md, content.md | `05_guild_name`, `06_guild_name_confirm`, `08_class_list`, `09_portrait`, `10_guild_menu` | shown |
| Characters and progression | Formation | two rows of up to three places **(verified)**; a bow still reaches from the back; members change only at the guild, rows also in Y, Party **(verified)** | D-pad, A | 1 to 5 members | party.md | `11_formation` | shown |
| Characters and progression | Statistics | HP, TP, STR, VIT, AGI, LUC, TEC, ATK, DEF, boost **(verified)** | Y, Status | ryz level 1: 26 HP, 7 TP, ATK 15, DEF 10 |  | `12_status` | shown |
| Characters and progression | Skill points | 3 at level 1, one more per level (in-game help); a point opens or raises a skill, levels unlock others **(verified)** | Y, Custom | Cure needs Healer 1, Cure II needs Healer above 3 |  | `13_custom`, `14_learn_atk_up`, `15_learn_fire` | shown |
| Resources and economy | Money and shop | 1,000 en to start; finds sell for 8 to 10 en at first **(verified)** | A | most goods sell for 40 percent of the price; 48 equipment pieces and Warp Wire deviate, mostly far lower (Knife 10 percent) **(data)** | data/equipment.csv | `17_shilleka`, `18_weapons`, `19_buy_scramasax`, `20_armor`, `48_sell` | shown |
| Resources and economy | Stock from materials | sold materials make the shop offer new goods **(data)**; the first three finds added nothing, four Small Fang added the Dagger, which stays on sale after one is bought **(verified)** | - | materials per piece in the table | data/equipment.csv | none: nothing new after the first trip | described |
| Resources and economy | Medicine | bought at Ceft Apothecary **(verified)** | A | Medica 20 en, 30 HP; Amrita 200, Axcela 500 en | data/items.csv | `22_medicine` | shown |
| Conflict | Rounds | all members get a command, then both sides act in one order: action class, then speed from AGI and skill, then a shuffle **(verified)** | A, B back | 5 AGI = 1 step of speed | combat.md | `34_command`, `35_target`, `37_turn_two` | shown |
| Conflict | Damage | ATK against DEF, times the target's percentage for the attack type **(data)**, ATK and DEF **(verified)** | - | Treerat takes 200 percent from fire **(data)** | data/enemies.csv | `36_fire_skill` | shown |
| Conflict | Boost | a gauge per member that fills in fights; at 100 a switch on top of the command: double attack damage **(verified)**, skills 5 levels higher **(code)** | BOOST | attack +5, skill +7, Defend +3, being hit +2 | combat.md | `34_command` | described |
| Conflict | Openings | preemptive: enemies lose round 1; blindside: the party does **(verified)** effect | - | 3 percent each, plus skills **(code)** | combat.md | none | described |
| Conflict | Escape | an order of one member, several can try per round **(verified)** | ESCAPE | 30 percent + 2 per attempt, then a LUC roll **(code)** | combat.md | `34_command` | described |
| Opponents | Random encounters | every square belongs to a zone with three groups and their chances; the gauge fills by the square's danger value **(data)** | - | 194 zones, 313 groups, 0 to 30 per floor listed | data/encounter_zones.csv | `32_gauge`, `33_fight_start` | shown |
| Opponents | F.O.E.s | strong monsters walk the map in the open and join fights **(source)** | - | 312 placements **(data)** | data/foes.csv | none: beyond the first mission's area | described |
| Items and equipment | Inventory | one bag for the party, 60 slots, no stacks, no storage; worn gear is outside it, spare gear, materials and event items (Map) are in it **(verified)** | Y, Items | 60 | RAM map in playbook.md | none | described |
| Items and equipment | Full bag | buying refused; a treasure box stays shut and can be opened later; Unequip is grey, swapping gear works; after a fight the player picks what to discard from bag plus loot **(verified)**; a gathered find is lost, and so is the use **(verified)** | - | - | - | none | described |
| Items and equipment | Use and discard | Medica works in town, Labyrinth and fights, and is spent even at full HP; Ward Chime and Warp Wire only in the Labyrinth; discard asks first; Map and Clear Key can be neither discarded nor sold **(verified)** | Y, Items | - | data/items.csv | none | described |
| Items and equipment | Gathering | Chop, Mine and Take at 72 marked squares; 2 uses a day per skill level, one of three items or nothing **(verified)** | A on the square | common 50, second 25, rare 15 percent | gathering.md, data/gathering.csv | none | described |
| Items and equipment | Equipment | one weapon and three pieces of armour or accessories; classes limit weapons **(verified)** | Y, Equip | 244 pieces **(data)** | data/equipment.csv | `21_equip` | shown |
| Items and equipment | Drops | one item per monster at most, out of up to three kinds, one of them under a condition; no money from fights **(verified)** | - | Treerat: 25 percent Soft Hide, else 45 Small Fang | combat.md, data/enemies.csv | `38_result` | shown |
| Abilities and magic | Skills | cost TP, in fights or from the menu **(verified)** | SKILLS; Y, Skills | Cure and Fire 4 TP each at level 2 |  | `36_fire_skill`, `40_cure` | shown |
| World and navigation | Town | one plaza, seven places; services, prices, retirement in town.md **(verified)** | A | - | town.md, content.md | `16_plaza`, `26_forest_entrance`, `47_plaza_return` | shown |
| World and navigation | The Labyrinth | 30 floors of 35 x 30 squares, 6 strata **(data)** | - | tile kinds in the map legend | maps/floors.txt | `27_first_stratum`, `28_floor_name`, `29_first_control` | shown |
| World and navigation | Entry, exit, jumps | no floor select: start at B1F or at a known Geomagnetic Field (B6F, B11F, B16F, B21F, B26F); out by B1F stairs, field or Warp Wire **(verified)** | Forest Entrance; A | Magnet fails and is lost after an entry on foot | progression.md | `26_forest_entrance` | described |
| World and navigation | Special squares | boxes, doors, one-way passages, sand currents, crumbling and damage floors, warps, springs, lily pads, elevators **(verified)** on the map, **(data)** places | A, step | 875 entries | data/floor_features.csv | none: outside the start of the game | described |
| World and navigation | Time of day | 2 minutes per step, the inn jumps to 5 am or 6 pm; midnight refills gathering and counts down F.O.E. respawns; few things depend on the hour **(verified)** | - | 720 steps a day | time.md | `51_morning` | shown |
| Goals and gating | Missions | Radha Hall gives them, the first one opens the Labyrinth beyond a small area **(verified)** | A | - |  | `23_radha_hall`, `24_mission_accept`, `25_map_obtained`, `42_soldier_question`, `44_map_task` | shown |
| Goals and gating | Codex | new monsters and items are announced and recorded **(verified)** announcement | - | - |  | `39_new_monster` | shown |
| Chance | Fights | group, order and damage vary with the moment of the key press **(verified)** | - | - |  | none: a rule without its own screen | described |
| Failure and recovery | Defeat | all members down ends the game: "The adventurers have fallen..." **(verified)** | - | - |  | none: not part of the honest start | described |
| Failure and recovery | Rest | Sleep and Nap restore HP and TP, the apothecary revives **(verified)** | A | 2 en per level, 3 from level 30, fifth member free; reviving 30 to 500 en |  | `49_inn`, `50_sleep`, `51_morning` | shown |
| Saving and sessions | Save at the inn | one save; asked first, cursor on NO **(verified)** | A | - |  | `52_save_question`, `53_saving`, `54_saved` | shown |
| Pacing and difficulty | The first trip | skill advice, a fight of three monsters ten squares in, then the soldier's map lesson **(verified)** | - | condi fell from 27 to 7 HP in two rounds |  | `37_turn_two`, `41_soldier`, `43_map_lesson` | shown |

## 3. How the systems feed each other
- Fights cost HP and TP and leave materials; materials become money and new shop stock **(data)**; both pay for the next trip.
- The map is what the player keeps from a failed trip: shortcuts and fields shorten the way back in **(data)**.
- Skill points are few, so the choice of five classes decides which hazards and enemies are cheap **(verified)** for the start.

## 4. The early game in play order (set `start`)
The first trip as a new player meets it, played honestly with five members **(verified)**. Categories and routes: the set's
`index.md`.

| Step | What happens |
|---|---|
| `01_nintendo` | Licensed by Nintendo, the Atlus logo |
| `02_logo` | Intro: the logo in the dark, "The Labyrinth swallowed all..." |
| `03_title` | Title menu: New Game, Load Game, Option |
| `04_prologue_town` | Prologue: "One day, in the small, isolated town of Etria..." |
| `05_guild_name` | The guild's name on the touch keyboard: ryz |
| `06_guild_name_confirm` | Is this guild name acceptable? YES / NO |
| `07_guildmaster` | The guildmaster: "ryz, huh? Not a bad name." |
| `08_class_list` | Registering ryz: the class list, Landsknecht on top |
| `09_portrait` | Registering ryz: choosing the Landsknecht's portrait |
| `10_guild_menu` | Explorers Guild menu: all five are registered |
| `11_formation` | Formation: ryz and condi in front; ebo, cubi, deddo behind |
| `12_status` | Status: ryz, Landsknecht level 1, 26 HP, Knife and Tweed |
| `13_custom` | Custom: 3 skill points for ryz, seven of the Landsknecht's skills |
| `14_learn_atk_up` | Custom: learn level 1 ATK Up? |
| `15_learn_fire` | Custom: deddo's Fire at level 2, all points spent |
| `16_plaza` | Verda Plaza: the town's seven places, 10 am |
| `17_shilleka` | Shilleka's Goods: "Allo! Need items? Weapons? Equipment?" |
| `18_weapons` | Shilleka's Goods: weapons, Scramasax for 150 en, ATK+8 |
| `19_buy_scramasax` | That's 150en. Still want it? |
| `20_armor` | Shilleka's Goods: armor, Tweed to Leaf Boot |
| `21_equip` | Equip: ryz changes the Knife for the Scramasax, ATK up to 17 |
| `22_medicine` | Ceft Apothecary: Axcela, Amrita and Medica |
| `23_radha_hall` | Radha Hall: "This is Radha Hall, home to Etria's governing body." |
| `24_mission_accept` | Adventurer's initiation: "Will you accept this quest?" |
| `25_map_obtained` | Obtained Map. |
| `26_forest_entrance` | The forest entrance: Yggdrasil Labyrinth, Geomagnetic Field |
| `27_first_stratum` | 1st Stratum: into the Emerald Grove |
| `28_floor_name` | B1F, "The first hope-filled step" |
| `29_first_control` | First control: B1F facing north, the map on the lower screen |
| `30_forest_path` | The forest path after the first four steps |
| `31_clearing` | The clearing with single trees, no enemy in sight |
| `32_gauge` | The gauge in the corner has turned from blue to red: a fight is near |
| `33_fight_start` | Two Treerats and a Woodfly: "Monsters have appeared!" |
| `34_command` | Battle menu for ryz: Attack, Defend, Skills, Items, Boost, Escape |
| `35_target` | Choosing a target: the Woodfly |
| `36_fire_skill` | deddo's skill list in battle: Fire, 4 TP |
| `37_turn_two` | Turn 2: one Treerat is left, condi is down to 13 HP |
| `38_result` | Result: 4 EXP for each and three finds |
| `39_new_monster` | Encountered a new monster: Woodfly! |
| `40_cure` | cubi's Cure on condi between fights |
| `41_soldier` | The soldier: "You must be the new guys..." |
| `42_soldier_question` | Ask him something? Three choices |
| `43_map_lesson` | Lesson: draw walls, erase walls, paint floors, erase paint |
| `44_map_task` | The area inside the red border has to be mapped |
| `45_map_drawing` | Map drawing: three corridor squares painted with the brush |
| `46_stairs_up` | Back at the entrance: the stairs up to town |
| `47_plaza_return` | Verda Plaza after the first trip, cursor on the inn |
| `48_sell` | Selling the finds: Tiny Petal for 8 en |
| `49_inn` | The Rooster Inn: "We cater to adventurers who explore the forest." |
| `50_sleep` | Sleep: "Your stay will be 8en. Is that all right with you?" |
| `51_morning` | 5 am the next morning: HP and TP are full, 469 en left |
| `52_save_question` | Would you like to save? The cursor starts on NO |
| `53_saving` | Saving game data... |
| `54_saved` | Save successful. |

## Open questions
- Combat (rules in combat.md): which fights have a fixed opening, how F.O.E.s walk up to a running fight. The encounter gauge.
- F.O.E. movement kinds.
