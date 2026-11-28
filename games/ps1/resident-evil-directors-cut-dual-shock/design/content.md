# Resident Evil: Director's Cut - Dual Shock Ver. - content (variety lens)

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
| Environments | mansion, courtyard, guardhouse, caves, laboratory **(source)** | dining room, main hall | - |
| Opponents | zombies, Cerberus dogs, crows, Hunters, Chimeras, snakes (Yawn), Plant 42, Neptune, Tyrant **(source)** | none yet | - |
| Items | 77 item names in the item table **(verified)** | knife, Beretta, first aid spray | playbook "RAM map" |
| Equipment | knife, Beretta, shotgun, Colt Python, flamethrower, bazooka, rocket launcher **(verified names)** | knife, Beretta | playbook "RAM map" |
| Abilities / spells | none | - | - |
| Characters and people | S.T.A.R.S. members: Chris, Jill, Wesker, Barry, Rebecca, Kenneth and others **(source)** | Chris, Jill, Wesker, Barry | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Dining room | mansion 1F, room 05 | long table, clock, balcony, chequered floor; cameras overhead, along the table, at the far end **(verified)** | `gameplay_dining_start`, `env_dining_long`, `env_dining_vase` |
| Main hall | mansion 1F, room 06 | red carpet, twin staircases, balcony **(verified)** | `cutscene_hall_team` |

## 3. Opponents
None met by the scout (the first zombie is in the corridor behind the dining room **(source)**).

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Combat knife | weapon | start | close attack **(source)** | `inventory_status_jill` |
| Beretta | weapon | Jill's start | handgun, 15 rounds **(verified)** | `inventory_check_beretta` |
| F.-Aid Spray | healing | start | restores health fully **(source)** | `inventory_status_chris` |

## 5. Abilities and spells
None.

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Jill Valentine | playable | - | `menu_character_jill` |
| Chris Redfield | playable | - | `menu_character_chris` |
| Albert Wesker, Barry Burton | Alpha team, opening scene | main hall | `cutscene_hall_team` |

## Open questions
Every opponent and later area: reached by play from Ink Ribbon saves or a clean room warp.
