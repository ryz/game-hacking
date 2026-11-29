# Resident Evil 3: Nemesis - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Which kinds exist depends on the game, its genre and structure: keep the kinds this game has, drop the rest,
add its own (vehicles, tracks, puzzles, levels, minigames ...). For each kind say how many there are in total
if known, then show a sample that spans the range: early and late, common and rare, plain and strange, one of
each visual family. A complete table belongs in its own document (items.md, enemies.md) and is linked here.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | about 170 room files in 7 disc stages (verified: disc) | 18 env shots plus the fight rooms | ../tools/warps.txt |
| Opponents | zombies, dogs, crows, Hunters, Drain Deimos, Brain Sucker, Grave Digger, Nemesis (source + warps) | 7 kinds | - |
| Items | 193 item ids, about 25 unused (verified: game text) | weapons, gunpowder, ammunition, Ink Ribbon | ../playbook.md Item ids |
| Characters and people | Jill, Carlos, Nicholai, Mikhail, Dario, Brad, Nemesis | Jill, Dario (start set), Brad, Nicholai | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Burning alleys | Uptown, the start | fire, wrecked cars, graffiti | `gameplay_start`, `battle_blood_street` |
| Warehouse | Uptown | crates, forklift, walkway, office with the first typewriter | `env_warehouse`, `env_warehouse_office` |
| Uptown streets and shops | Uptown | bookshop corner, bar with a deer head, neon bar entrance | `env_bookshop`, `env_bar`, `battle_fire_bar` |
| R.P.D. police station | Uptown | marble hall, offices | `env_rpd_hall`, `env_rpd_office` |
| Downtown | Downtown | city hall square, tram, parking garage | `env_city_hall`, `env_tram`, `env_parking_garage` |
| Sewer and caves | Downtown, park | brick tunnels, rock | `env_sewer`, `env_cave` |
| Clock tower | St. Michael clock tower | dining hall, tiled hall with columns | `env_clocktower_dining`, `env_clocktower_hall` |
| Hospital | Raccoon hospital | lobby, wards, B3 laboratory | `env_hospital_lobby`, `env_hospital_ward`, `env_hospital_lab` |
| Park | Raccoon park | fountain, pond, well among trees at night | `env_park_fountain`, `env_park_well`, `battle_fire_park` |
| Dead factory | the end | control room | `env_factory_control` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Zombie | everywhere | citizens and police | shuffles, grabs and bites; falls dead after several Hand Gun hits; feeds on the dead | `battle_fire_bar`, `battle_blood_bar`, `battle_zombie_grab`, `battle_zombie_down`, `gameover_zombies_feed` |
| Dog (Cerberus) | Downtown streets | zombie dogs | feed on a body, then run at Jill | `battle_dog_shot`, `battle_dogs_down` |
| Crow | park pond | birds | perch and swoop | `battle_crows` |
| Hunter | Uptown and Downtown later | red skinless reptiles | leap and slash | `battle_hunters`, `battle_hunter_bar`, `battle_hunter_cage` |
| Drain Deimos | Uptown later | giant insects | crawl, grab | `battle_drain_deimos` |
| Brain Sucker | Downtown later | huge insect mutant | lunges | `battle_brain_sucker`, `battle_brain_sucker_fire` |
| Nemesis (boss) | R.P.D. gate, alleys | Tyrant in a coat | kills Brad, grabs Jill, takes shots without falling | `cutscene_nemesis_brad`, `boss_nemesis_first`, `boss_nemesis_grab`, `boss_nemesis_fire` |
| Grave Digger (boss) | park cemetery | giant worm | - | none: story-gated, not present after a warp |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Hand Gun | weapon | start | 15 rounds | `inventory_status` |
| Assault Rifle | weapon | EASY MODE start | 100 rounds | `inventory_easy` |
| Knife, Shotgun | weapons | item box | - | `system_item_box` |
| Gun Powder A | crafting | rooms | with the Reloading Tool -> H. Gun Bullets | `system_item_box_take`, `system_reloading_tool` |
| Reloading Tool | tool | start | makes ammunition from gunpowder | `system_combine_pick` |
| Ink Ribbon | save item | warehouse office (3) | one save each | `save_typewriter` |

## 5. Abilities and spells
None.

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Jill Valentine | player, ex-S.T.A.R.S. | throughout | `cutscene_jill_face`, `gameplay_start` |
| Brad Vickers | S.T.A.R.S. pilot, killed by Nemesis | R.P.D. gate | `cutscene_nemesis_brad` |
| Nicholai | U.B.C.S. | dead factory scene | `cutscene_factory` |
| Dario Rosso | survivor who stays in a container | warehouse | none: start set 21_dario to 23_container |
| Carlos Oliveira | U.B.C.S., partner | - | none: his scenes were not reached |

## Open questions
- Grave Digger, Carlos' section, Mercenaries characters; the gas station and press office rooms were not shot.
