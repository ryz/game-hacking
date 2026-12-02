# legend-of-zelda - content (variety lens)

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
| Environments | overworld 128 screens in about six terrains; 9 Levels, each with its own colour | 9 overworld looks, 8 Level colours | playbook Game structure |
| Opponents | about 40 enemy kinds and 8 bosses plus Ganon **(source)** | 17 enemies, 7 bosses | - |
| Items | about 30 treasures **(verified: treasure list)** | all in the treasure list, 9 in use | `attract_treasures`, `attract_treasures_late` |
| Equipment | 3 swords, 2 rings, shield **(source)** | wooden and white sword, shield for sale | - |
| Abilities / spells | none of its own; item powers only | recorder whirlwind, sword beam | - |
| Characters and people | Link, Zelda, old men and women, merchants **(verified)** | all four kinds | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Green forest and clearings | overworld centre and south | green trees, sand ground | `gameplay_start`, `env_ow_level2`, `14_east` |
| Bush fields | overworld east of the start | round bushes in a grid | `14_east`, `15_octoroks`, `env_ow_forest` |
| Brown hills | overworld north and west | brown rock walls, dead trees | `env_ow_level3`, `gameplay_l1_entrance` |
| Death Mountain | overworld top row | brown boulders, Lynels | `env_ow_death_mountain` |
| Desert | overworld north-east | flat sand, Leevers | `env_ow_desert` |
| Lake and coast | overworld centre and east | blue water, bridges, Zoras | `env_ow_lake`, `env_ow_coast`, `19_lake`, `21_bridge`, `env_ow_level4` |
| Graveyard | overworld north-west | grey ground, headstones, Ghini | `env_ow_graveyard` |
| Caves | behind dark doors | black room, fires, one person | `dialogue_sword`, `shop_items` |
| Level 1 (Eagle) | teal | statues, stepped blocks | `env_l1_first_room`, `enemy_stalfos` |
| Level 2 (Moon) | blue | - | `env_level2`, `enemy_rope` |
| Level 3 (Manji) | green | - | `enemy_bubble_keese` |
| Level 4 (Snake) / 6 (Dragon) | olive | - | `boss_gleeok`, `enemy_wizzrobe` |
| Level 5 (Lizard) | green | - | `boss_digdogger` |
| Level 8 (Lion) / 9 (Death Mountain) | grey | water strips, sand rooms, the skull room | `enemy_pols_voice`, `env_level9`, `gameplay_l9_skull`, `enemy_lanmola` |
| Treasure rooms | Levels | rupees laid out in a pattern | `gameplay_l9_rupees` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Octorok (red, blue) | overworld | squid | walks, spits rocks **(verified)** | `15_octoroks`, `17_kill`, `23_appear` |
| Zora | water | fish-man | surfaces, fires a fireball, dives **(verified)** | `20_zora`, `23_appear` |
| Lynel | Death Mountain | centaur | throws swords **(source)** | `env_ow_death_mountain` |
| Leever | desert | burrowing | rises from the sand **(source)** | `env_ow_desert` |
| Ghini | graveyard | ghost | - | `env_ow_graveyard` |
| Tektite | overworld | spider | jumps **(source)** | `env_ow_level3` |
| Stalfos | Level 1 | skeleton | walks | `enemy_stalfos` |
| Goriya (red, blue) | Levels 1, 9 | dog-man | throws a boomerang **(verified picture)** | `enemy_goriya`, `enemy_goriya_blue` |
| Rope | Level 2 | snake | charges in a line **(source)** | `enemy_rope` |
| Keese, Bubble, Zol | Level 3 | bat, skull, blob | fly / curse / split **(source)** | `enemy_bubble_keese` |
| Wizzrobe (red, blue) | Levels 6, 9 | wizard | teleports or walks through walls and casts **(verified: blue one casting)** | `enemy_wizzrobe`, `enemy_wizzrobe_blue` |
| Like Like | Level 9 | tube | swallows Link and eats the magic shield **(source)** | `enemy_like_like` |
| Blade trap | Level 9 | spiked block | slides when Link lines up **(source)** | `enemy_like_like` |
| Darknut (blue) | Level 9 | knight | blocks the sword from the front **(source)** | `enemy_darknut` |
| Pols Voice | Level 8 | rabbit-eared | jumps; weak to arrows **(source)** | `enemy_pols_voice` |
| Lanmola | Level 9 | centipede | races through sand rooms **(source)** | `enemy_lanmola` |
| Aquamentus (boss) | Level 1 | dragon | three fireballs in a fan **(verified)**; 6 hits (RAM) | `boss_aquamentus`, `boss_aquamentus_hit`, `boss_aquamentus_dies` |
| Dodongo (boss) | Level 2 | rhinoceros | killed with bombs **(source)** | `boss_dodongo` |
| Manhandla (boss) | Level 3 | four-clawed plant | - | `boss_manhandla` |
| Gleeok (boss) | Level 4 (2 heads), 8 (4 heads) | dragon | heads fly off when cut **(source)** | `boss_gleeok`, `boss_gleeok_four` |
| Digdogger (boss) | Level 5 | eye blob | shrinks at the recorder's tune **(verified hint, `dialogue_l5_hint`)** | `boss_digdogger` |
| Gohma (boss) | Level 6 | crab | arrow in the eye **(verified hint, `dialogue_l6_hint`)** | `boss_gohma` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Wooden sword | weapon | old man's cave | A attack, beam at full hearts | `gameplay_sword`, `system_beam` |
| White sword | weapon | cave, 5 hearts | stronger sword **(source)** | `dialogue_white_sword` |
| Bombs | B item | shops, drops | blast enemies and walls **(verified blast)** | `system_bomb`, `shop_buy` |
| Boomerang | B item | Level 1 **(source)** | stuns, fetches items | `system_boomerang` |
| Bow and arrow | B item | Level 1 / shops | arrow, 1 rupee each **(verified)** | `system_arrow` |
| Blue candle | B item | shop 60 | fire burns bushes **(verified flame)** | `system_candle`, `shop_items` |
| Recorder | B item | Level 5 **(source)** | whirlwind warp, drains a lake | `system_recorder` |
| Letter | quest item | cave | lets the old woman sell potions **(source)** | `dialogue_letter` |
| Potion, heart container | choice | take-any cave | one of the two | `dialogue_take_any` |
| Heart container | upgrade | bosses | one more heart **(verified)** | `system_heart_container`, `system_heart_pickup` |
| Triforce piece | quest | each Level | 8 open Level 9 | `system_triforce`, `inventory_subscreen` |
| Magical shield, key | shop | caves | blocks projectiles / opens a door | `shop_items` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Sword beam | Link | full hearts | ranged sword | `system_beam`, `16_beam` |
| Whirlwind | recorder | - | carries Link to a Level | `system_recorder` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Link | the player | everywhere | `gameplay_start` |
| Old man | gifts and hints | caves, Levels | `dialogue_sword`, `dialogue_grave_hint`, `dialogue_l4_hint` |
| Old woman | paid hints, potions | caves | `dialogue_pay_hint` |
| Merchant | shops | caves | `shop_items`, `shop_buy` |
| Zelda | the princess | Level 9 | `gameplay_zelda`, `ending_rescue` |

## Open questions
- Ganon not reached (see systems.md); Moblins, Peahats, Gibdos, Vires, Patra and Darknuts in red not shot.
- Underground item cellars (side view) and the raft and ladder in use not shown.
