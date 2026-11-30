# Questron II (DOS) - content (variety lens)

A sample spanning what fills the game, not a full catalogue. Rules: [systems.md](systems.md); screens:
[interface.md](interface.md). Notation: [README.md](README.md).

## 1. Kinds of content
Places (towns, cathedrals, castles, tombs, dungeons, a fortress, the Conclave), overworld terrain, creatures,
shops and their stock, spells, people, story pages.

## 2. Places
Landor's places and their squares on the 90 by 90 map (verified: entry prompts, `work/preview` survey;
names also in START.EXE's place list, source):

| Place | Kind | Square | Look | Shots |
|---|---|---|---|---|
| Folman | village | 71-72, 42 | open green, two huts (Country Grocer, Leather and More) | `env_folman_green`, `env_folman_huts` |
| Ontaga | town | 66-67, 53 | walled shops on red tiles, a pond; Ham Hall, Silver Spider, Might & Mace, Baying Wolf Inn, Friendly Card | `env_ontaga_gate`, `env_ontaga_pond` |
| Bay View | town | 53-54, 36 | red-paved square among trees, grey rocks outside | `env_bay_view` |
| Hidden Rock | town | 74-75, 9 | houses round a pond | `env_hidden_rock` |
| Long View | town | 33-34, 44 | walled red-floored shop, red ground | `env_long_view` |
| Seacrest | town | 22-23, 35 | a walled hall, crowds | `env_seacrest` |
| Octapoint, Cramford, Lyton, Crooked Pine, Santor | towns | 9,3; 33,15; 24,52; 67,72; 48,79 | entered in the survey, not shot | none (one look per kind is enough) |
| Sanctuary Cathedral | cathedral | 59-60, 59-60 | grey nave, cyan columns, green floor | `gameplay_cathedral_icon`, `env_sanctuary_cathedral` |
| Great Plains Cathedral | cathedral | 51-52, 8-9 | grey halls, green floor | `env_great_plains_cathedral` |
| Rivercrest Cathedral | cathedral | 11-12, 12-13 | cyan-walled hall | `env_rivercrest_cathedral` |
| Redstone Castle | castle | 17-18, 73-74 | purple halls, garden courtyard, the Hall of Maps and the Hall of Visions | `env_redstone_castle`, `env_hall_of_maps`, `env_hall_of_visions` |
| Realm of the Sorcerers: Slippery Rock, Lookout Point, Big Oak, Demph, Grissold, Orchard Lake, Brantown, Burnside, Twilight Cathedral, A dungeon, The Dungeon of Despair, A great fortress | second continent | - | - | none (not reached) |
| Rivercrest Tomb, Twilight Tomb, The Conclave of Sorcerers | tombs, endgame | - | map of Twilight Tomb only | `map_twilight_tomb` |

## 3. Overworld terrain
| Terrain | Walkable | Shots |
|---|---|---|
| Grass | yes | `gameplay_start` |
| Dark forest and hills | yes | `env_overworld_forest` |
| Red mountains | no: "You need rope and hooks" (verified) | `env_overworld_mountains` |
| Grey rocks | not tried | `env_overworld_rocks` |
| Sea, lakes, coast | no | `env_overworld_lakes`, `env_overworld_island` |

## 4. Creatures
Over 60 kinds (source: booklet). Met here (verified):
| Creature | Behaviour | Shots |
|---|---|---|
| Slasher Boar | attacks, 0-2 damage a round, 11 gold | `battle_boar`, `battle_hit`, `battle_won` |
| Sovan Priest | "stands before you", does not attack | `battle_priest` |
| Grub Snuffler | attacks, 1-2 damage, killed the 3-H.P. hero | `battle_grub`, `gameover_died` |
| Ramdart | attacks, 2 damage | `battle_missile` |
| Beggar | "stands before you" (seen in the encounter scan) | none (looks like a townsman) |
| Vipod, Mavin | met by the scout near the start | none |

## 5. Items, equipment, spells, prices
| Thing | Where | Price | Shots |
|---|---|---|---|
| Dagger (start weapon) | Might & Mace | 25 | `shop_might_mace`, `inventory_weapons` |
| Rawhide (start armour), Studded Leather | Leather and More | 60, 140 | `shop_leather_buy`, `inventory_armor` |
| Gold Key, Book of Magic | start items | - | `inventory_items` |
| Travel packs (food) | Country Grocer, Ham Hall | 1 gold for 2 | `shop_grocer`, `shop_ham_hall` |
| Magic Missile | Silver Spider | 30 | `shop_silver_spider`, `menu_cast_missile` |
| Inn room | Baying Wolf Inn | 9 | `shop_inn` |
| Map of Twilight Tomb | Hall of Maps | 1000 | `map_twilight_tomb` |

## 6. People and story
Mesron (intro voice, Hall of Visions, resurrection), townsfolk with one-line hints, shopkeepers behind
counters, innkeepers with rumours (verified: `cutscene_intro_1`, `cutscene_hall_of_visions`,
`gameover_resurrect`, `dialogue_townsfolk`, `shop_inn_rumour`). The rumour list (source: `infomsgs.txt`)
names Morle, Simon, the Holy Ones, the Wand of Power, the Eternal Flame and the Bread of Life.

## Open questions
- The creatures of the second continent and the dungeons; the stock of shops at higher ranks.
