# Questron - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py apple2/questron`.

## 1. Kinds and totals
| Kind | Total | Sample shown | Where the full list is |
|---|---|---|---|
| Environments | 2 lands, 6 terrains, 21 towns, 3 cathedrals, 1 castle, Mantor's castle, 3 dungeons (verified, playbook) | 25 | [../playbook.md](../playbook.md) "Game structure" |
| Opponents | 32 monsters per land plus dungeon monsters, guards and Mantor (source: monster files) | 13 | - |
| Items and equipment | 15 weapons, 6 armours, 14 items, 5 transports (source: program tables) | 10 | - |
| Abilities / spells | 5 spells (verified) | 1 list | - |
| Characters and people | RYZ, Mesron, the king, the princess, the doctor, prisoners, merchants, guards, Mantor | 9 | - |
| Minigames | 3 casino games (verified) | 3 | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Grassland | Questron | open green speckle, few monsters | `env_grass`, `gameplay_start` |
| Mountains | both lands | brown peaks, need rope & hooks | `env_mountains`, `evil_mountains` |
| Jungle | both lands | dark green dots | `env_jungle`, `evil_jungle` |
| Swamp | both lands | green and black | `env_swamp`, `evil_swamp` |
| Fog and lakes | Questron | grey fog over water | `env_fog` |
| Open sea | between the lands | blue lines | `evil_sea` |
| Walled towns | 15 on Questron | earth walls, shop letters, guards; each town its own plan | `town_geraldtown`, `town_hidden_port`, `town_free_town`, `town_royal_city`, `town_lake_centre` |
| Towns of the Land of Evil | 6 | stone-walled forts, crowds of guards | `town_bay_ridge`, `town_swamp_fort`, `town_snake_landing` |
| Cathedral | 3 on Questron | pews, altar, green walls | `cathedral_gate`, `cathedral_inside` |
| Mesron's Castle | island at (52,96) | moats, drawbridge, rooms of the court | `castle_courtyard`, `castle_princess`, `castle_doctor`, `castle_prisoner`, `castle_mesron` |
| Wire-frame dungeons | Land of Evil | first-person tunnels, ladders, chests | `dungeon_catacombs`, `dungeon_cat_walk`, `dungeon_cat_walk2`, `dungeon_death`, `dungeon_mantor`, `dungeon_mantor_walk` |
| Mantor's castle | below Mantor's Mountain | trap rooms, machine, Mantor's hall | `boss_castle`, `boss_mantor_speaks`, `ending_machine` |
| Dungeon entrances | Land of Evil | gate squares with locks | `gate_catacombs`, `gate_death`, `gate_mantor` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Maston Centaur | grass near Geraldtown | centaur | first fight: 1 damage a hit, dies in 4 rounds, 18 gold | `start` set |
| Irish Stalker | jungle of Questron | humanoid | hits for 3 | `env_jungle` |
| Pit Screamer | swamp of Questron | - | hits for 9 | `env_swamp` |
| Masher Whale | lakes | sea beast | hits for 9 | `env_fog` |
| Sea monster | the crossing | sea serpent | blocks the crossing | `evil_sea` |
| Were Jaguar | Land of Evil jungle | beast | hits for 17 | `evil_jungle` |
| Ogre Monkey | Land of Evil mountains | ape | hits for 26 | `evil_mountains` |
| Fire Beetle | Land of Evil swamp | insect | hits for 26 (83 seen by the scout) | `evil_swamp` |
| Morbeth Fighter | Land of Evil grass | armed humanoid | hits for 37 (118 seen by the scout) | `evil_grass` |
| Sparrow Piranha | Mantor's Mountain | winged fish | dungeon blow 286-309 | `dungeon_monster`, `dungeon_fight2` |
| Death Guard | Mountain Catacombs | armoured guard | blow 40, can miss | `dungeon_death_guard`, `dungeon_death_guard_fight` |
| Mantor (boss) | Mantor's castle | robed wizard | speaks, fire-eater magic for 99, destroys weapons | `boss_mantor_speaks`, `boss_mantor_attacks`, `boss_mantor_dies` |
| Guards | towns, castles | men-at-arms | take bribes, fight thieves | `town_bribe`, `town_bribe_paid` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Sling, whip | weapon | Geraldtown, 8 and 13 gold | first weapons | `shop_weapons` |
| Rope & hooks | equipment | weapon shops of the Land of Evil, 37 | crosses mountains on foot | `shop_weapons_evil` |
| Rawhide | armour | start, 25 gold | first armour | `shop_armour_buy`, `inventory_player` |
| Travel packs | food | general stores | one day of travel each | `shop_food`, `shop_food_buy` |
| Wam lamma | transport | transport shops, 266 | riding animal | `shop_transport_buy` |
| Trained eagle | transport | sold after Mesron's audience; given at the end | flies two squares a step | `ending_eagle` |
| Diamond ring | quest item | Dungeon of Death | opens Mantor's Mountain | `dungeon_inventory`, `gate_mantor` |
| Magic powder | quest item | Mesron, dungeon chests | slows guards; kills Mantor | `castle_mesron_rank`, `boss_mantor_dies` |
| Book of Magic | quest item | Mantor | destroys the machine; the ticket out | `boss_book`, `ending_machine_flash` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Magic missile, fire ball, stone spell | RYZ | 46, 112, 234 gold | attack spells for dungeons (source: names) | `shop_magic` |
| Armour enhance, wall pass | RYZ | 234, 468 gold | protection; walking through walls (source: program "WALK THRU WALL") | `shop_magic` |
| Hit points | RYZ | per gold | bought in magic shops | `shop_magic` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| RYZ | the serf who becomes a baron | everywhere | `inventory_player`, `ending_baron` |
| Mesron | the wizard: ranks, powder, the teleport | the Castle | `castle_mesron`, `castle_mesron_page`, `ending_mesron` |
| The king | knights, makes RYZ baron | the Castle throne | `castle_king`, `ending_lands` |
| The princess | sells charisma | the Castle | `castle_princess` |
| The doctor | sells strength | the Castle | `castle_doctor` |
| Prisoners | hints ("FIND THE TRUMPET") | the Castle, town prisons | `castle_prisoner`, `town_prisoner` |
| Merchants | shops, guard against robbery | towns | `town_rob` |
| Gambling hosts | Gerald's Place, The Easy Winner | casinos | `gamble_blackjack`, `gamble_roulette` |
| Mantor | the enemy | Mantor's castle | `boss_mantor_speaks` |

## Open questions
- Most of the 64 land monsters and the dungeon monster list are not shown; their names are in the monster
  files on disk 2 (MONSTERS-1, MONSTERS-2).
