# Ishar: Legend of the Fortress - content (variety lens)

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
| Environments | 6 map sections, 20 region names (ROM text) | meadow, coast, lake, forest edge, village, bridge, oak forests, magic gates | - |
| Opponents | 20+ monster picture files (BARBARE, ORC, DRAGON, SKELET, ZOMBI, MINOTOR ...) | 2 (warriors, barbarian) | - |
| Items | - | 6 shop wares | - |
| Equipment | - | sword, dagger, leather armour, light helmet | - |
| Abilities / spells | rune spells | Magic missile | - |
| Characters and people | Aramir + recruits, merchants, tavern folk | 3 party members, merchant, tavern | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Meadow with trees and flowers | Fragonir, the start | open grass, single trees | `gameplay_first_view`, `env_angarahn_meadow` |
| Rocky coast and lake | Fragonir | water edge | `env_fragonir_coast`, `env_fragonir_lake` |
| Forest edge | south of Angarahn | blocking wall of trees | `env_angarahn_forest` |
| Timber village | Angarahn, second village at x=23-27 | tall timber houses, doors | `env_angarahn_houses`, `env_angarahn_village_north`, `gameplay_house_door`, `env_village2_door` |
| Bridge over the water | x=19-21 y=11 | planks, huts on stilts | `env_bridge`, `env_bridge_end` |
| Red-trunked oaks | section 2 | different tree set | `env_red_oaks` |
| Deep forest of giant oaks | section 2 | trunks fill the view | `env_deep_forest`, `system_gate_arrival` |
| Special places | sections 1 and 3 | magic gates, signposts, a sword in the ground | `system_magic_gate`, `env_signpost`, `env_lake_sign`, `env_sword_meadow` |
| Interiors | shop, tavern | painted pictures instead of the 3D view | `shop_offer`, `system_tavern` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Three warriors with maces | south of the first Angarahn house | human group | attack together; beaten by about 8 swings | `battle_warriors`, `battle_won` |
| Barbarian | the bridge at y=11 | single human with a sword | holds the bridge; kills a lone level-1 Aramir | `battle_barbarian`, `battle_party_barbarian` |
| Krogh | intro, game over | the sorcerer | the enemy of the story | `cutscene_krogh`, `gameover_krogh` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Sword | weapon | Aramir's start | melee | `inventory_hands` |
| Dagger | weapon | Angarahn shop, 900 | melee | `shop_bought` |
| Leather armour (+2) | armour | Angarahn shop, 1800 | protection +2 | `shop_item_armour` |
| Light helmet (+1), salamander oil, dried mistletoe, a 320 ware | armour, ingredients | Angarahn shop: 1200, 500, 300, 320 | names seen on the message line (verified); the oil and mistletoe are likely rune ingredients (inferred) | `shop_wares` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Magic missile | Unknown (Occult Monk) | not seen | attack spell (by name) | `system_monk_spell` |
| Write runes | any caster | not seen | compose spells (manual) | `system_write_runes` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Aramir | hero, Warrior | start | `inventory_sheet`, `inventory_stats` |
| Kyrian | Ranger, first recruit | Angarahn tavern | `system_recruit_list`, `system_recruit_card`, `gameplay_party_two` |
| "Unknown" | hooded Occult Monk | second village tavern | `system_recruit_monk`, `hud_party_three` |
| Merchant | sells wares | Angarahn shop | `shop_offer` |

## Open questions
Monsters of the other sections (the enemy table EN1.FIC is not decoded); temples, caves and the walled town
(picture files TEMPLE, MCAVE, VILLE exist) were not found on the maps surveyed.
