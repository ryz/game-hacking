# Etrian Odyssey - content (variety lens)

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
| Environments | 6 strata, 30 floors, one town | the first stratum and the town | maps/floors.txt |
| Opponents | 139 named, 312 F.O.E. and boss placements **(data)** | the first two | data/enemies.csv, data/foes.csv |
| Items | 285 **(data)** | medicine, three materials | data/items.csv |
| Equipment | 244 **(data)** | the shop's first stock | data/equipment.csv |
| Abilities / spells | about 190 skill names over 9 classes **(data)** | those of the first party | none yet |
| Characters and people | 9 classes with 4 portraits each; one person per place | five classes, five people | - |

## 2. Environments
One row per distinct look or place type (tile or wall set, terrain, interior, special place), not per map.

| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Verda Plaza | Etria | stone square, blue sky; changes with the clock | `16_plaza`, `47_plaza_return` |
| Interiors of the town | inn, shop, apothecary, guild, Radha Hall | one painted room each, a person at the right | `07_guildmaster`, `17_shilleka`, `22_medicine`, `23_radha_hall`, `49_inn` |
| Forest Entrance | edge of the town | meadow and cliffs | `04_prologue_town`, `26_forest_entrance` |
| Emerald Grove | B1F-B5F | light green forest, grass floor, trunks as gates | `27_first_stratum`, `28_floor_name`, `29_first_control`, `30_forest_path`, `31_clearing`, `46_stairs_up` |

## 3. Opponents
A spread over families, strengths and behaviours; bosses and named ones marked.

| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Treerat | B1F-B3F | magenta and white rodent | 19 HP; weak to fire **(data)** | `33_fight_start`, `37_turn_two` |
| Woodfly | B1F-B2F | blue butterfly | 19 HP; weak to volt **(data)** | `35_target`, `39_new_monster` |

## 4. Items and equipment
A spread over types and tiers; the special ones (quest items, cursed, charged) marked.

| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Scramasax | knife | shop, 150 en | ATK +8 | `18_weapons`, `19_buy_scramasax`, `21_equip` |
| Tweed, Targe, Hairpin, Knit Glove, Leaf Boot | armour | shop, 70 to 110 en | DEF +1 each, some AGI | `20_armor` |
| Medica, Amrita, Axcela | medicine | apothecary | 30 HP; TP; boost | `22_medicine` |
| Tiny Petal, Small Fang, Soft Hide | materials | Woodfly, Treerat | sold to the shop | `38_result`, `48_sell` |
| Map | event item | Radha Hall | opens the lower screen; cannot be sold | `25_map_obtained` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| ATK Up | Landsknecht | - | more physical damage | `13_custom`, `14_learn_atk_up` |
| Fire | Alchemist | 4 TP | fire damage to one enemy | `15_learn_fire`, `36_fire_skill` |
| Cure | Medic | 4 TP | restores a small amount of HP | `40_cure` |

## 6. Characters and people
Playable classes or characters, and the people of the world (shopkeepers, quest givers, rulers).

| Who | Role | Where | Shots |
|---|---|---|---|
| ryz | Landsknecht, main character | party | `09_portrait`, `12_status`, `34_command` |
| condi, ebo, cubi, deddo | Protector, Survivalist, Medic, Alchemist | party | `11_formation`, `36_fire_skill`, `40_cure` |
| Guildmaster | registers adventurers | Explorers Guild | `07_guildmaster`, `10_guild_menu` |
| Shilleka | shopkeeper | Shilleka's Goods | `17_shilleka` |
| Clerk of the Radha | gives missions | Radha Hall | `23_radha_hall` |
| Soldier | guards the way in, teaches mapping | B1F | `41_soldier`, `44_map_task` |
| Innkeeper | beds and saves | The Rooster Inn | `49_inn`, `51_morning` |

## Open questions
What exists but was not seen, and how it could be reached.
- Strata 2 to 6, F.O.E.s, bosses and the other classes: in the data and reachable with the stairs warp, not captured yet.
