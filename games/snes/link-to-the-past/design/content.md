# The Legend of Zelda: A Link to the Past - content (variety lens)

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
| Environments | 2 overworlds of 64 areas each **(source)**; 11 dungeons plus Hyrule Castle and Ganon's Tower **(source)**; 129 overworld doors **(verified)** (`tools/entrances.py`) | 30 places | playbook entrance table |
| Opponents | about 100 kinds, 13 bosses **(source)** | soldiers, traps, Ganon | - |
| Items | 20 menu slots, some with two stages **(verified)** (`menu_items`) | 16 in use | - |
| Equipment | 4 swords, 3 shields, 3 tunics, gloves, boots, flippers, pearl **(source)** | menu and kit | - |
| Abilities / spells | 3 medallions, spin attack, dash **(source)** | all | - |
| Characters and people | uncle, Zelda, priest, Sahasrahla, shopkeepers, fortune teller, Agahnim, Ganon **(source)** | 7 | - |
| Minigames | chest games (2), archery, digging **(source)** | 3 | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Link's house and yard by night, rain | prologue | dark palette, falling rain | `14_rain_outside`, `env_rain_house`, `cutscene_zelda_telepathy` |
| Castle moat and grounds in the rain | prologue | moat, towers, hedges, patrolling soldiers | `15_castle_moat`, `env_rain_castle_moat`, `23_castle_garden`, `25_garden_path`, `26_soldiers` |
| Secret passage | under the castle | blue stone, stairs between levels | `16_passage`, `21_sword_shield`, `22_passage_stairs` |
| Hyrule Castle halls | prologue | red carpet, blue tiles, statues | `gameplay_castle_soldier`, `battle_castle_soldier` |
| Sewers | under the castle | grey-blue brick, narrow walkways | `env_sewers` |
| Sanctuary | north of the castle | church pews, stained windows | `dialogue_priest` |
| Light World fields by day | south | green grass, cliffs, Link's house | `env_lw_house_day`, `env_lw_south`, `env_river_cave` |
| Kakariko Village | west | houses with red roofs, fences | `env_kakariko` |
| Lost Woods | north-west | fog over dark trees | `env_lost_woods` |
| Death Mountain | north | brown rock terraces | `env_death_mountain`, `env_death_mountain_upper`, `env_old_man_cave` |
| House and shop interiors | everywhere | wooden floors, counters, beds | `env_kakariko_inn`, `env_smithy`, `env_fortune_teller`, `env_sahasrahla_house`, `env_dw_house` |
| Caves and halls | everywhere | rock walls, ponds, long halls | `env_pond_wishing`, `env_cape_hall`, `env_swamp_hall` |
| Light World dungeons | Eastern, Desert, Hera, Agahnim's tower | green, sand, blue tiles | `env_eastern_entrance`, `env_desert_entrance`, `env_desert_laser`, `env_hera_entrance` |
| Dark World pyramid | centre of the Dark World | gold steps under a red sky | `env_dw_pyramid`, `system_bunny` |
| Dark World dungeons | seven crystals, Ganon's Tower | darker stone, ice, lava rock | `env_pod_entrance`, `env_ice_entrance`, `env_turtle_entrance`, `env_gt_entrance`, `env_skull_woods_fire` |
| Ganon's chamber | inside the Pyramid | Triforce floor, torches | `boss_ganon`, `dialogue_ganon` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Green and blue soldiers | castle, fields | armoured guards with swords | patrol, chase on sight, strike and knock back **(verified)** | `26_soldiers`, `battle_castle_soldier`, `battle_soldier_hit`, `battle_soldiers_two`, `battle_heart_drop` |
| Rats, keese | sewers | small animals | wander, flutter **(verified)** picture | `env_sewers` |
| Fire bar | Skull Woods | rotating flames | sweeps the corridor; burned ryz to Game Over **(verified)** | `env_skull_woods_fire`, `gameover_menu` |
| Laser eye statue | Desert Palace | eye on a stone | fires a red beam at ryz **(verified)** | `env_desert_laser` |
| Ganon (boss) | Pyramid of Power | giant boar-demon with a trident | throws the trident, teleports **(verified)** | `boss_ganon`, `boss_ganon_trident`, `gameover_dying` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Lamp | Y item | chest in Link's house | lights torches and dark rooms **(verified)** message | `13_lamp` |
| Fighter's Sword and Shield | equipment | the uncle | slash, spin attack, block **(verified)** | `19_uncle_sword`, `gameplay_spin_charge` |
| Bow | Y item | Eastern Palace **(source)** | arrows **(verified)** | `item_bow` |
| Boomerang | Y item | castle **(source)** | stuns, fetches **(source)** | `item_boomerang` |
| Hookshot | Y item | Swamp Palace **(source)** | chain pulls ryz across gaps **(source)** | `item_hookshot` |
| Bombs | Y item | shops | blast walls and enemies **(source)** | `item_bomb`, `item_bomb_blast` |
| Magic Hammer | Y item | Palace of Darkness **(source)** | pounds pegs **(source)** | `item_hammer` |
| Cane of Somaria | Y item | Misery Mire **(source)** | makes a block **(verified)** | `item_somaria` |
| Cane of Byrna | Y item | Death Mountain cave **(source)** | shield of sparks **(verified)** | `item_byrna` |
| Magic Cape | Y item | graveyard **(source)** | invisibility **(verified)** | `item_cape` |
| Magic Mirror | Y item | old man **(source)** | Dark -> Light World warp **(verified)** | `system_mirror_warp`, `system_mirror_portal`, `system_mirror_flash` |
| Bug-Catching Net, Book, bottles | Y items | villagers **(source)** | - | `menu_item_select` |
| Potions | consumable | Potion Shop, shops | refill life/magic **(source)** | `shop_potion`, `shop_kakariko`, `shop_dark_world` |
| Pegasus Boots | equipment | Sahasrahla **(source)** | dash **(verified)** | `gameplay_pegasus_dash`, `env_sahasrahla_house` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Spin attack | ryz | none | circular slash after charging **(verified)** | `gameplay_spin_charge` |
| Ether | medallion | magic **(source)** | lightning, freezes foes **(verified)** picture | `item_ether`, `item_ether_freeze` |
| Bombos | medallion | magic **(source)** | fire pillars **(verified)** | `item_bombos` |
| Quake | medallion | magic **(source)** | quake, turns foes **(source)** | `item_quake` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Princess Zelda | calls for help, follower | castle dungeon | `08_zelda_help`, `09_zelda_dungeon`, `17_zelda_calls` |
| The uncle | gives sword and shield | house, secret passage | `10_uncle_leaves`, `18_uncle_wounded`, `20_uncle_last`, `dialogue_uncle` |
| The priest | keeps Zelda safe | Sanctuary | `dialogue_priest` |
| Sahasrahla | elder, quest giver | his hideout | `env_sahasrahla_house` |
| Shopkeepers, game hosts | sell, run games | shops, game rooms | `shop_kakariko`, `minigame_chest_game`, `minigame_dw_chest_game`, `minigame_archery` |
| Fortune teller, smiths | services | their houses | `env_fortune_teller`, `env_smithy` |
| Ganon | final enemy | Pyramid | `dialogue_ganon` |

## Open questions
- Most dungeon monsters and 12 of 13 bosses were not shot: dungeon rooms past the entrance need walking
  (`tools/bot.py`) or a room warp; Armos Knights and Agahnim are the next targets.
- Dark World village exteriors: leaving a Dark World interior entered by warp puts ryz back on the Pyramid.
