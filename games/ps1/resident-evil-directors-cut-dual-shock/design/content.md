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
| Opponents | zombies, giant spiders, Hunters, Plant 42, the Tyrant; dogs, crows, snakes, sharks, Chimeras **(source)** | zombie, spider, Hunter, Plant 42, Tyrant in its tank | - |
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
| Zombie | everywhere | shambles up, grabs and bites (48 of Jill's 96 health in one grab) **(verified, RAM)** | `cutscene_kenneth`, `battle_zombie_fire`, `battle_zombie_bite`, `battle_zombie_hall`, `battle_zombie_guardhouse` |
| Giant spider | mansion revisited | hangs from the ceiling of a corridor **(verified)** | `battle_spider` |
| Hunter | mansion revisited | crouched green creature by the stairs **(verified)** | `battle_hunter` |
| Plant 42 | guardhouse | boss: roots and tentacles fill its room **(verified)** | `boss_plant42` |
| Tyrant | laboratory | floats in a green tank before the fight **(verified tank; fight source)** | `cutscene_tyrant_tank` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Combat knife | weapon | start | close attack **(source, manual)** | `inventory_status_jill` |
| Beretta (9mm hand gun) | weapon | Jill's start | 15-round clip, reloads itself from spare clips **(verified count; reload source)** | `inventory_check_beretta`, `battle_zombie_fire` |
| Shotgun | weapon | later (here: item box) | spreads its shot, strong at close range **(source)** | `inventory_shotgun`, `gameplay_shotgun_fire` |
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
| Albert Wesker | Alpha team leader | main hall | `cutscene_hall_team`, `cutscene_hall_wesker` |
| Barry Burton | Jill's partner | dining room, hall, later rooms | `dialogue_barry_blood`, `cutscene_barry_shoots`, `dialogue_barry_library` |
| Kenneth J. Sullivan | Bravo team, found dead | corridor behind the dining room | `cutscene_kenneth` |

## Open questions
Dogs, crows, snakes (Yawn), sharks (Neptune), Chimeras and the Tyrant fight were not reached in this run; the
rooms that hold them are on the warp list (playbook).
