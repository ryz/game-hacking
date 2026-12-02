# Questron - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py apple2/questron`.
Shot ids below are in the `main` set (`../shots/main/index.md`); the `start` set replays the opening honestly.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
The serf RYZ walks the overworld of Questron one square per key, meets monsters that step up beside him and
fights them for gold, and spends the gold in walled towns on weapons, armour, food, transport, magic and hit
points (verified: start set, `gameplay_start`, `town_geraldtown`). Food runs down with every step and time
counts up, so the loop is "earn, spend, travel further" (verified: food 90 -> 63 over 48 steps, start set).
Strength comes from hit points and better gear, and from ranks that the wizard Mesron grants in the Castle
(verified: `castle_mesron_page`). The second half moves across the sea to the Land of Evil, whose monsters hit
ten times harder, and down three first-person dungeons to Mantor (verified: `evil_grass`, `dungeon_monster`).

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Overworld commands | One letter runs a command at once: Arm, Board, Dismount, End, Fight, Gamespeed, Hold item, Inventory, Operate, Pass, Speak, Wear, Xamine (verified) | first letter, arrows | - | [interface.md](interface.md) | `gameplay_start`, `env_grass` | shown |
| Player verbs | Town commands | Adds Kill self, Rob, Unlock, Vacate (leave) to the list; Speak transacts with the person or counter beside RYZ (verified) | letters | - | - | `town_geraldtown`, `town_rob`, `town_kill_self`, `town_prisoner` | shown |
| Player verbs | Dungeon commands | Arm, Climb, Fight, Gamespeed, Hold item, Inventory, Operate, Pick spell, Steal, Use magic, Wear, Xamine (verified) | letters, arrows turn and walk | - | - | `dungeon_catacombs`, `dungeon_spell`, `dungeon_xamine`, `dungeon_climb`, `dungeon_steal` | shown |
| Player verbs | Rob | Robbing a shop counter fails while the merchant watches: "THE MERCHANT WON'T LET YOU" (verified) | R | - | - | `town_rob` | shown |
| Player verbs | Bribe | A guard post asks 5 gold; paid, the guard looks the other way once (verified: gold 57 -> 52) | Speak, Y | 5 gold | - | `town_bribe`, `town_bribe_paid` | shown |
| Player verbs | Gamespeed | Five speeds; the game's message waits are this delay times a factor (source: program) | G, 1-5 | delay 150-750 | - | none: a menu line only, seen on every command list | described |
| Characters and progression | Character creation | Only a name; every new character starts as a serf with all five statistics 15, 200 hit points, 57 gold, rawhide armour, 90 days of food (verified) | name | 15/15/15/15/15, HP 200 | - | `menu_new_name`, `cutscene_story3`, `inventory_player` | shown |
| Characters and progression | Statistics | Strength, stamina, dexterity, intelligence, charisma; dexterity sets the chance to dodge, charisma lowers prices (verified food .5 -> .4 gold per day with charisma 29) | buy, ranks | food price | - | `inventory_hero`, `shop_food`, `shop_food_buy` | shown |
| Characters and progression | Ranks | Serf, page, squire, soldier, knight, baron; Mesron appoints the rank earned (+5 strength, +5 dexterity or +10 stamina) and gives 5 jars of magic powder; the king knights; baron after Mantor (verified to page, knight, baron; rest source: program) | Speak to Mesron / the king | hit points >50, time >500, gold >20 and gear for the first test (source) | [../playbook.md](../playbook.md) | `castle_mesron`, `castle_mesron_page`, `castle_mesron_rank`, `castle_king`, `ending_baron` | shown |
| Characters and progression | Castle trainers | Princess: +20 charisma for 2,000 gold; Doctor: +20 strength for 10 holy water vials (verified prompts; source: program for the effect) | Speak, Y | 2,000 gold; 10 vials | - | `castle_princess`, `castle_doctor` | shown |
| Resources and economy | Gold | From killed monsters (18 for a Maston Centaur), dungeon chests and gambling; spent in shops (verified) | - | - | - | `start` set, `gameover_death` | shown |
| Resources and economy | Food | Bought in travel packs per day of travel; drops on every step and turn on foot; at 0 RYZ dies (verified price; death source: program) | type a number | .5 gold/day at charisma 15, .4 at 29 | - | `shop_food`, `shop_food_buy` | shown |
| Resources and economy | Bank | Savings bank in some towns: deposit, withdraw, balance (verified menu) | arrows, Return | - | - | `shop_bank` | shown |
| Resources and economy | Gambling | Three games in casinos: blackjack, double or nothing, roulette (lucky number pays 25 times); bets typed (verified) | Y, numbers | 25x bonus number | - | `gamble_blackjack`, `gamble_blackjack_play`, `gamble_blackjack_hand`, `gamble_double`, `gamble_double_play`, `gamble_double_bet`, `gamble_roulette`, `gamble_roulette_play`, `gamble_roulette_bet` | shown |
| Resources and economy | Hit points for sale | Hit points are bought in magic shops (item 6) and cathedrals (verified list; cathedral source) | number | - | - | `shop_magic` | shown |
| Conflict | Overworld fights | A monster steps beside RYZ and attacks each turn ("HIT: n TIMES. DAMAGE: n"); FIGHT strikes it with the armed weapon, a hit or a miss, until it dies and drops gold (verified) | F | Maston Centaur: 4 rounds, blows 7 | - | `env_jungle`, `env_swamp`, `env_fog`, `start` set | shown |
| Conflict | Dungeon fights | Monsters walk up in the corridor and strike once per turn for hundreds of hit points ("BLOW: 286 H.P."), may miss; fought with F (verified) | F | Sparrow Piranha 286-309, Death Guard 40 | - | `dungeon_monster`, `dungeon_fight2`, `dungeon_death_guard`, `dungeon_death_guard_fight` | shown |
| Conflict | Guards | Town and castle guards attack whoever attacks or steals; "YOU CAN GET HURT HERE" (source: program) | - | - | - | none: not provoked in this run | described |
| Opponents | Land monsters | One monster at a time, 32 per land, its name in the message; the Land of Evil's hit 50-120 a blow on a 200 HP serf (verified) | - | - | [content.md](content.md) | `evil_jungle`, `evil_mountains`, `evil_swamp`, `evil_grass`, `evil_sea` | shown |
| Opponents | Mantor | Mantor speaks when RYZ reaches him and attacks with magic each turn ("FIRE EATER. BLOW: 99"), or destroys the armed weapon; weapons always miss him; magic powder sprinkled on his square kills him (verified) | Hold item, Operate | blow up to HP/32 | [../playbook.md](../playbook.md) | `boss_mantor_speaks`, `boss_mantor_attacks`, `boss_mantor_dies` | shown |
| Items and equipment | Weapons and armour | Bought per shop (each town sells a few); Arm and Wear choose what is used; the armed item flashes a star in the inventory (verified) | A, W | sling 8, whip 13, rawhide 25, rope & hooks 37 | - | `shop_weapons`, `shop_armour_buy`, `shop_weapons_evil`, `inventory_player` | shown |
| Items and equipment | Quest items | Iron key (Catacombs) opens the Dungeon of Death, diamond ring opens Mantor's Mountain, magic powder kills Mantor, Book of Magic destroys the machine (verified) | Hold item, Operate | - | - | `gate_death`, `gate_mantor`, `dungeon_inventory`, `boss_book` | shown |
| Items and equipment | Transport | Horse, wam lamma, raft, clipper, trained eagle; bought at transport shops; the eagle flies two squares a step (verified: wam lamma 266; eagle seen) | Speak, Board, Dismount | - | - | `shop_transport`, `shop_transport_buy`, `ending_eagle` | shown |
| Abilities and magic | Spells | Magic missile 46, fire ball 112, stone spell 234, armour enhance 234, wall pass 468; bought in magic shops of the Land of Evil, picked and used in dungeons (verified prices; use source) | P, U | prices | - | `shop_magic`, `dungeon_spell` | shown |
| World and navigation | Two lands | Questron and the Land of Evil, 110 by 110 squares each; the sea crossing is 30 squares off the north edge (verified) | arrows | - | [../playbook.md](../playbook.md) | `castle_maproom`, `castle_maproom2`, `evil_sea` | shown |
| World and navigation | Terrain | Grass, jungle, swamp, mountains (need rope & hooks: "NOT EQUIPPED FOR MOUNTAINS"), water (needs a boat), fog (verified) | - | - | - | `env_grass`, `env_mountains`, `env_jungle`, `env_swamp`, `env_fog` | shown |
| World and navigation | Towns, cathedrals, castle | 15 towns and 3 cathedrals on Questron, 6 towns on the Land of Evil, Mesron's Castle on its island; entered with a yes/no prompt (verified) | Y | - | - | `town_hidden_port`, `town_free_town`, `town_royal_city`, `town_lake_centre`, `town_bay_ridge`, `town_swamp_fort`, `town_snake_landing`, `cathedral_gate`, `cathedral_inside`, `castle_courtyard` | shown |
| World and navigation | Map room | The castle's map room shows both continents for 500 gold (verified) | Speak, Y | 500 gold | - | `castle_maproom`, `castle_maproom2` | shown |
| World and navigation | Dungeons | Three first-person wire-frame dungeons of 11 by 11 squares per level, ladders up and down, walls stop RYZ ("STAY OUT OF WALLS."), traps found with Xamine (verified; Mantor's Mountain has 17 levels, source) | arrows, C, X | - | - | `dungeon_catacombs`, `dungeon_cat_walk`, `dungeon_cat_walk2`, `dungeon_death`, `dungeon_mantor`, `dungeon_mantor_walk` | shown |
| Goals and gating | Main quest | Ranks from Mesron, then Catacombs (iron key) -> Dungeon of Death (diamond ring) -> Mantor's Mountain -> Mantor's castle; kill Mantor, recite the book at the machine and on the exit square, return to the king and Mesron, enter the teleport (verified from Mantor's castle on) | - | - | [../playbook.md](../playbook.md) | `gate_catacombs`, `gate_death`, `gate_mantor`, `boss_castle`, `ending_machine_flash`, `ending_machine`, `ending_welcome`, `ending_audience`, `ending_teleport` | shown |
| Goals and gating | Ending | Victory march, baron's rank and lands, Mesron's teleport speech, "TO BE CONTINUED IN... QUESTRON II", the game saves the character and shows the credits (verified) | - | - | - | `ending_march`, `ending_march2`, `ending_baron`, `ending_lands`, `ending_mesron`, `ending_questron2`, `credits` | shown |
| Chance | Rolls | Monster appearances (about 1 in 20 grass steps), hits, misses, gold found and cards are random; the dice advance only when the game rolls, so the same actions give the same results (verified) | - | - | [findings.md](findings.md) | `start` set | shown |
| Failure and recovery | Death | At 0 hit points or food: "YOU DIED. MESRON'S MAGIC GIVES YOU ANOTHER CHANCE": back with 200 hit points, a little food, 15 gold, items and transport lost (verified gold 15) | - | - | - | `gameover_death`, `town_kill_self` | shown |
| Saving and sessions | END | Saves the character to the character disk and offers to power off or continue; several characters per disk (verified) | E, disk swaps | 8 slots | - | `menu_view_chars`, `start` set | shown |
| Pacing and difficulty | Ramp | Questron's monsters hit for single figures, the Land of Evil's for dozens to over a hundred, dungeon monsters for hundreds: hit points must be bought by the thousand before crossing (verified) | - | - | - | `evil_jungle`, `dungeon_fight2` | shown |

## 3. How the systems feed each other
- Fights -> gold -> hit points, weapons, armour, food -> longer trips and harder fights.
- Gold + hit points + time + gear -> rank tests -> Mesron's ranks (+statistics, magic powder) -> clipper and eagle sales.
- Charisma (princess) -> lower prices; strength (doctor, ranks) -> harder blows.
- Dungeon chests -> keys and ring -> next dungeon; magic powder -> Mantor's death -> Book of Magic -> machine -> ending.

## Open questions
- Cathedral services (donation for hit points) and the urn routine were not tried: the cathedral program was
  entered but not read.
- Rank test numbers beyond the first are from the program listing, not seen.
