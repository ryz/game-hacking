# sweet-home - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/sweet-home`.
Japanese names are as on screen; English glosses are ours unless marked (source).

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments (rooms) | 79 room numbers, about 75 used in the retail game (source: Data Crystal) | 24 rooms | Data Crystal RAM map, room table (playbook Sources) |
| Opponents | 24 ordinary enemy types + Lady Mamiya in 2 phases (verified: every id forced in battle) | all 26 | section 3 |
| Items | 72 item codes incl. unused ones (source: Data Crystal) | the 5 tools | Data Crystal item table |
| Equipment | weapons: knives, spears, axes, swords, club, mace, forks (source) | none: no weapon found in budget | Data Crystal item table |
| Abilities | prayer (こころ) only | 1 | section 5 |
| Characters | 5 playable crew members; Lady Mamiya; Yamamura (source) | 5 + Lady Mamiya | section 6 |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Entrance hall | start | green carpet, two gargoyle statues, rubble over the front door | `env_entrance`, `11_first_control` |
| Main hall | ground floor hub | brown planks, orange rubble, a floor gap; scrolls | `env_main_hall_stairs`, `dialogue_hall_arrival`, `20_main_hall` |
| Small rooms with frescoes | ground floor | grey stone walls, a fresco in the north wall | `21_room_left`, `env_photo_room`, `env_coffin_room`, `env_basement_fire_room` |
| Corridors | throughout | long narrow halls, lamps or pillars | `env_fire_hallway`, `env_hallway_ring` |
| Living rooms | upper floor | carpets, beds, desk | `env_bedroom`, `env_ichirou_study` |
| Fountain room | ground floor | statue fountain in a stone square | `env_fountain_room` |
| Gardens and outdoors | backyard, veranda, lakes | hedges, outer walls, water | `env_backyard`, `env_veranda`, `env_west_lake`, `env_south_lake` |
| Sanctuary | inner sanctuary | pink stone and yellow walls | `env_inner_sanctuary` |
| Basement and dungeon | below ground | cyan stone, skeletons, mine cart, lava | `env_skeleton_room`, `env_cart_room`, `env_dungeon`, `env_fire_room_basement` |
| Special rooms | various | sand whirlpool, wooden bridges over a void, pool behind skulls, rubble field, ice floor | `env_sand_trap_room`, `env_gem_room_bridge`, `env_water_room`, `env_rubble_room`, `dialogue_ice_voice` |
| Battle backdrops | all battles | a purple pillared corridor for most enemies, a brick wall for mirror and wall face, green mist for Lady Mamiya | `battle_menu`, `battle_mirror`, `boss_lady_mamiya` |

## 3. Opponents
All shown on their appearance message ("...だ!!"), forced in the main hall (see playbook "Shortcuts").

| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| ひとだま will-o'-wisp | (source: early rooms) | fire spirit | | `battle_wisp` |
| のろいの にんぎょう cursed doll | main hall (verified, random) | doll | | `battle_doll` |
| こうもり bats | | animals, three on screen | | `battle_bats` |
| うじむし maggots | main hall (verified, random) | vermin | poison (source); 6 experience (verified) | `battle_maggots`, `battle_win` |
| ドクロへビ skull snake | | small skull | | `battle_skull_snake` |
| つちおとこ mud man | | rises from the floor | | `battle_mud_man` |
| はんしんおとこ half-body man | | crawling torso | | `battle_half_man` |
| かがみ haunted mirror | | object, own wall backdrop | | `battle_mirror` |
| かべがお wall face | | face in the bricks, own backdrop | | `battle_wall_face` |
| きょうけん mad dog | | animal | | `battle_mad_dog` |
| ひと a person | | human seen from behind | | `battle_person` |
| どうのよろい bronze armour | | living armour | | `battle_bronze_armor` |
| ナタおとこ hatchet man | | brute with a hatchet | | `battle_hatchet_man` |
| ゾンビ zombie | | undead | claws for 68-70; curse gaze when fleeing (verified) | `battle_zombie`, `battle_enemy_attack`, `battle_run` |
| しにがみ reaper | | ghost in purple flames | | `battle_reaper` |
| さかさゾンビ upside-down zombie | | undead hanging from the ceiling | | `battle_upside_zombie` |
| スケルトン skeleton | | undead | | `battle_skeleton` |
| ふりむきおとこ man who turns round | | human seen from behind | | `battle_turning_man` |
| いきりょう living spirit | | ghost orb | | `battle_spirit` |
| ドクロゴースト skull ghost | | large skull in flames | | `battle_skull_ghost` |
| ふらんしたい rotting corpse | | crawling corpse | | `battle_corpse` |
| おおかみ wolf | | ghostly white wolf | | `battle_wolf` |
| ぎんのよろい silver armour | | stronger palette of the armour | | `battle_silver_armor` |
| きょうじん madman | | stronger palette of the hatchet man | | `battle_madman` |
| まみやふじん Lady Mamiya (boss) | her bedroom, final area (source) | ghost in a red dress | taunts on sight | `intro_lady_mamiya`, `boss_mamiya_bedroom`, `boss_lady_mamiya` |
| Lady Mamiya transformed (boss) | final battle (source) | blue demon wrapped in the children's grudges | | `boss_lady_mamiya_transformed` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| ライター lighter | Kazuo's tool | start | burns ropes (verified) | `menu_items`, `system_lighter_used`, `system_rope_burning` |
| くすりばこ first-aid kit | Akiko's tool | start | cures poison (verified) | `system_medkit_used`, `system_medkit_cured` |
| カメラ camera | Taguchi's tool | start | photographs frescoes to reveal hidden text (verified) | `system_camera_tool`, `system_camera_photo` |
| そうじき vacuum cleaner | Asuka's tool | start | clears glass shards (verified) | `system_vacuum_used`, `16_vacuum_menu` |
| カギ key | Emi's tool | start | opens locked doors (source); "nothing happened" where nothing is locked (verified) | `system_key_nothing` |
| boards, rope, tonic, keys, weapons | quest items, healing, equipment | rooms of the mansion (source) | bridge gaps, heal, fight | none: not picked up in budget |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| こころ pray | everyone | 2 prayer points (RAM) | attack whose strength is set by the 0-4 gauge | `battle_pray_gauge`, `battle_pray_result` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| かずお Kazuo | director, lighter, 150 HP | entrance | `env_entrance`, `system_lighter_used` |
| あきこ Akiko | nurse, first-aid kit, 100 HP | entrance | `system_poisoned` |
| たぐち Taguchi | cameraman, camera, 120 HP | entrance | `system_camera_tool` |
| あすか Asuka | restorer, vacuum, 100 HP | entrance | `system_vacuum_used`, `dialogue_hall_arrival` |
| えみ Emi | Kazuo's daughter, key, 100 HP | entrance | `system_key_nothing`, `intro_trapped` |
| まみやふじん Lady Mamiya | the ghost who traps them | everywhere | `intro_lady_mamiya`, `boss_mamiya_bedroom` |
| The crew together | intro | van, door, entrance | `intro_van`, `intro_door`, `title_screen` |

## Open questions
- Where each enemy is met in normal play (only the cursed doll and maggots were met unforced).
- Weapons and quest items: none picked up; the item table is in Data Crystal.
- Yamamura (the old man) was not met.
