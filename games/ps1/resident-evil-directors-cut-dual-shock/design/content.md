# Resident Evil: Director's Cut - Dual Shock Ver. - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Most later rooms were reached with a door warp (playbook "Warp"), so the creatures and partners shown in them
are the ones each room places by default, not always those of a real playthrough at that moment **(verified:
warp survey of 98 rooms)**.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 7 stage sets on the disc for Jill: mansion 1F (16 rooms), mansion 2F (12), courtyard and caves (12), guardhouse (12), laboratory (15), mansion 1F and 2F revisited (22, 20) **(verified, disc files)** | 40 rooms | playbook "Warp" |
| Opponents | creature records in the room files (type byte): 00/01/11 zombies, 02 Cerberus, 03 giant spider, 05 crows, 06 Hunter, 07 wasps, 08 Plant 42, 09 Chimera, 0A adders (courtyard), 0B small sharks, 0C Tyrant, 0D/12 Yawn, 0E Neptune (likely), 13 with Black Tiger **(RAM, room files; names of 05, 07, 0A, 0B, 0D, 0E, 12 inferred from their rooms)** | zombies (three kinds), Cerberus, giant spider, Black Tiger, Hunter, Chimera, Plant 42, Tyrant | playbook "Creatures" |
| Items | 77 item names in the item table **(verified)** | knife, Beretta, shotgun, spray, herbs, ink ribbon, clip, lockpick | playbook "RAM map" |
| Equipment | knife, Beretta, shotgun, Colt Python, flamethrower, bazooka, rocket launcher **(verified names)** | knife, Beretta, shotgun | playbook "RAM map" |
| Abilities / spells | none | - | - |
| Characters and people | S.T.A.R.S. Alpha and Bravo: Chris, Jill, Barry, Wesker, Rebecca, Kenneth and others **(source, manual)** | Chris, Jill, Wesker, Barry, Kenneth's body | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Dining room | mansion 1F | long table, clock, fireplace, chequered floor **(verified)** | `gameplay_dining_start`, `env_dining_long`, `env_dining_vase` |
| Main hall | mansion 1F / 2F | red carpet, arcades, staircase to a landing under a stained-glass window, typewriter table **(verified)** | `cutscene_hall_team`, `env_hall_2f` |
| Corridors | mansion 1F / 2F | long wooden corridor with lamps; green-papered corridor; pale corridor with arched doors **(verified)** | `env_corridor_1f`, `battle_zombie_bite`, `env_corridor_2f` |
| Rooms of the mansion | 1F / 2F | save room with item box, stair hall, cracked room, ivy room, bedroom, dark bar, tiled room seen from above, dining balcony, armour room, red study, trophy room, gallery **(verified)** | `env_save_room`, `env_stair_room`, `env_cracked_room`, `env_ivy_room`, `env_bedroom`, `env_bar`, `env_tile_room`, `env_dining_balcony`, `env_armor_room`, `env_study`, `env_trophy_room`, `env_gallery` |
| Courtyard | outdoors, night | hedges, a gate, a pool; stone water channel **(verified)** | `env_courtyard_gate`, `env_waterway` |
| Caves | underground | green-lit rock tunnels, red doors **(verified)** | `env_cave_door`, `env_cave_tunnel` |
| Guardhouse | across the courtyard | wooden walls, statues, roots and vines, a storeroom, a flooded basement **(verified)** | `env_guardhouse_statue`, `env_guardhouse_roots`, `env_guardhouse_hall`, `env_guardhouse_store`, `env_flooded_corridor` |
| Laboratory | under the mansion | concrete corridors, steel stairs, machinery, cells, tanks **(verified)** | `env_lab_corridor`, `env_lab_stairs`, `env_lab_power_room`, `gameplay_chris_cell`, `cutscene_tyrant_tank` |

## 3. Opponents
| Opponent | Where met | Behaviour seen | Shots |
|---|---|---|---|
| Zombie | everywhere | shambles up, grabs and bites (48 of Jill's 96 health in one grab) **(verified, RAM)**; bleeds where the rounds hit; falls after about 8 Beretta rounds and can get up again **(verified, Kenneth's room)**; the lab's naked zombies come in threes **(verified)** | `cutscene_kenneth`, `battle_zombie_fire`, `battle_pistol_profile`, `battle_zombie_hit`, `battle_zombie_falls`, `battle_zombie_down`, `battle_zombie_rises`, `battle_pistol_flash`, `battle_zombie_bite_blood`, `battle_zombie_bite`, `battle_zombie_hall`, `battle_zombie_guardhouse`, `gameover_zombies_bite` |
| Cerberus (dog) | 1F L-shaped corridor, courtyard | two dogs crash through the corridor windows the first time Jill walks along it; leap and bite, blood sprays **(verified)** | `cutscene_dogs_glass`, `cutscene_dogs_leap`, `battle_dog_lands`, `battle_dog_bite`, `battle_dog_courtyard_fire`, `battle_dog_courtyard_bite` |
| Giant spider | mansion revisited, guardhouse | drops from the ceiling on a thread, then scuttles at Jill **(verified)** | `battle_spider`, `battle_spider_drop`, `battle_spider_fire`, `battle_spider_guardhouse` |
| Black Tiger | caves, web-filled den | boss spider, much larger, bleeds purple **(verified)** | `boss_black_tiger_fire`, `boss_black_tiger_hit` |
| Hunter | mansion revisited | crouched green reptile; leaps and claws, blood sprays **(verified)** | `battle_hunter`, `battle_hunter_leap`, `battle_hunter_fire`, `battle_hunter_slash` |
| Chimera | laboratory | crawls on the walls and ceiling of the lab corridors **(verified)** | `battle_chimera` |
| Plant 42 | guardhouse | boss: roots fill its room, tentacles lash across it **(verified)** | `boss_plant42`, `boss_plant42_fight` |
| Tyrant | laboratory | wakes in its tank, breaks out, kills Wesker, then fights Jill with its claw **(verified scene and first blows)** | `cutscene_tyrant_tank`, `cutscene_tyrant_wakes`, `cutscene_tyrant_glass`, `cutscene_tyrant_wesker`, `boss_tyrant`, `boss_tyrant_hit` |
| Crows, Yawn, wasps, adders, sharks, Neptune | 1F gallery and 2F corridor; 2F attic and library; guardhouse; courtyard; guardhouse basement | not seen: their rooms hold the records but a warp arrival does not show them (Yawn's attic tests a story flag; patching the test at load did not make it appear); the wasps' hive hangs in the guardhouse vine hall **(verified rooms; behaviour not seen)** | - |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Combat knife | weapon | start | close attack **(source, manual)** | `inventory_status_jill` |
| Beretta (9mm hand gun) | weapon | Jill's start | 15-round clip, reloads itself from spare clips **(verified count; reload source)** | `inventory_check_beretta`, `battle_zombie_fire` |
| Shotgun | weapon | later (here: item box) | spreads its shot, strong at close range **(source)**; one shell per shot (7, 6, 5) **(RAM)** | `inventory_shotgun`, `gameplay_shotgun_fire`, `battle_hunter_slash` |
| F.-Aid Spray | healing | start | restores health **(source)** | `inventory_status_chris` |
| Green herb, red herb, mixed herbs | healing | rooms, item box | mix into one slot **(verified)** | `system_combine_result` |
| Ink Ribbon | save item | main hall typewriter table | one per save **(verified)** | `inventory_pickup` |
| Clip | ammunition | Kenneth's body, item box | 15 rounds **(verified box list)** | `system_item_box` |
| Lockpick | tool | Barry (source) | opens Jill's locked doors **(verified)** | `system_lockpick` |

## 5. Abilities and spells
None.

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Jill Valentine | playable | - | `menu_character_jill`, `gameplay_aim` |
| Chris Redfield | playable; in Jill's game found in a laboratory cell **(verified scene)** | - | `menu_character_chris`, `inventory_status_chris`, `gameplay_chris_cell` |
| Albert Wesker | Alpha team leader; killed by the Tyrant he releases in the laboratory **(verified scene)** | main hall, laboratory | `cutscene_hall_team`, `cutscene_hall_wesker`, `cutscene_tyrant_wesker`, `cutscene_wesker_dead` |
| Barry Burton | Jill's partner | dining room, hall, later rooms | `dialogue_barry_blood`, `cutscene_barry_shoots`, `dialogue_barry_library` |
| Kenneth J. Sullivan | Bravo team, found dead | corridor behind the dining room | `cutscene_kenneth` |

## Open questions
Crows, Yawn, wasps, adders, sharks and Neptune were not brought on screen (see the opponents table); the
ending was not reached.
