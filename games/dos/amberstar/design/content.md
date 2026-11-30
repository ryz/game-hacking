# Amberstar - content (variety lens)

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
| Environments | 151 maps: 63 world map pieces of Lyramion, 88 towns, houses and labyrinths (RAM: map archive) | 14 | - |
| Opponents | about 40 monster kinds share the character file with the companions (RAM: GIANT RAT, GOBLIN, SKELETON, MUMMY, DRAGON ...) | 1 | - |
| Items | not counted | ryz's starting kit | - |
| Characters and people | companions such as Sir Marillion, Gwendolyn, Shandra, Breth, Silk, Torg (RAM: character file) | hero, beggar | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Graveyard | Twinlake | top-down, trees and graves, winding paths | `gameplay_graveyard` |
| Tomb | Sir Marillion's tomb | blue floor, red carpet, statues | `gameplay_tomb` |
| Town in 3D | City of Twinlake | grey stone walls under clouds | `env_twinlake_street` |
| Town in 3D | Town of Crystal | high stone walls | `env_town_crystal` |
| Tavern | The Dancing Dragon | wooden floor, tables | `gameplay_tavern` |
| Houses | House of family, House of Shandra | wooden or tiled floors | `env_house_family`, `env_house_shandra` |
| Stone halls | Swampstation guardhouse, Guild of the Black Wizards | blue stone | `env_swampstation`, `env_guild_black_wizards` |
| Wilderness | Lyramion | grassland, lake shore with Twinlake's walls, open sea | `env_lyramion_grass`, `env_lyramion_twinlake`, `env_lyramion_sea` |
| Dark labyrinth | Sewers below Twinlake, Realm of Manyeye | nothing visible without light | `gameplay_dark_sewers`, `env_realm_manyeye` |
| Green labyrinth | Old Villa | mossy walls (seen in battle) | `battle_screen` |
| Open-air 3D | Dragon Keep entrance | walls under the sky, mossy floor | `env_dragon_keep` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Goblin (25 LP, RAM) | Old Villa entrance, groups of four | green humanoids with swords | close in on the grid, swing and miss or hit | `battle_screen`, `battle_hit` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Key, weapon, armour | starting kit | character maker | weapon 3, armour 2 | `inventory_equipment` |
| Horse | mount | Horse merchant of Twinlake | faster travel (source) | `shop_horse` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Spells | magic classes | SP | not reached: ryz is a warrior without spells | none: no caster in the party |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| ryz | the hero, made in the maker | everywhere | `menu_makechar_ryz`, `cutscene_story` |
| Anxious old beggar | gives a clue about Sir Marillion's ghost | the Dancing Dragon | `dialogue_beggar` |
| Horse merchant | sells horses | Twinlake | `shop_horse` |

## Open questions
- Companions joining, other monsters (rats in the sewers), shops' wares.
