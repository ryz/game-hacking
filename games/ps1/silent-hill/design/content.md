# Silent Hill - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids are from the set `main` unless written `start:`.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | town streets, alleys, Otherworld darkness, interiors (school, church, hospital...); 43 map overlays (decompilation) | fog streets, back yards, alleys, dark alley, cafe, Midwich school (fog and Otherworld), its courtyard, boiler room, roof | |
| Opponents | about 20 creature kinds (decompilation character list) | Air Screamer, dogs, Grey Children, Split Head (boss) | |
| Items | health drinks, ammunition, maps, keys, puzzle items, radio | 9 | |
| Equipment | knife, steel pipe, handgun, shotgun, rifle, hammer, axe... (decompilation item list) | 3 | |
| Characters and people | Harry, Cheryl, Cybil, Dahlia, Kaufmann, Lisa, Alessa (source: Wikipedia) | Harry, Cheryl, Cybil, Dahlia | |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Fog street | Bachman Rd, Old Silent Hill | grey fog, falling snow, empty roads | `env_bachman_fog`, `env_town_road`, `env_town_trees`, `env_town_shops`, `env_town_cafe` |
| Back alleys | garage lot, alley past the gate | dumpsters, fences, blood on the ground | `env_garage_lot`, `gameplay_alley_blood` |
| Dark alley (Otherworld) | past the alley door | near-black, rust, wire fences, only a lighter | `env_dark_alley`, `gameplay_lighter`, `cutscene_corpse` |
| Interior | Cafe 5to2 | booths, counter, pinball machines | `env_cafe`, `gameplay_search_view` |
| Back yards | Old Silent Hill behind the houses | sheds, brick walls, grass, fog; dogs roam | `battle_dog_prowl`, `battle_dog_leap` |
| School (fog world) | Midwich Elementary School | wooden floors, posters, benches, toilets, music room, storeroom; dark, flashlight only | `env_school_corridor`, `env_school_doors`, `env_school_poster`, `env_school_storeroom`, `env_school_classroom`, `gameplay_music_room`, `gameplay_dark_lobby`, `battle_school_toilet` |
| School courtyard | between the school wings | grass, the clock tower and its locked door | `env_school_courtyard`, `gameplay_clock_tower` |
| Boiler room | school basement | green boiler, grilles, stained concrete | `env_school_boiler` |
| Otherworld school | the same school in the other world | rusted, blood-streaked walls, grated floors over a void, near darkness | `env_otherworld_corridor`, `env_otherworld_2f`, `env_otherworld_lobby`, `env_otherworld_roof`, `gameplay_otherworld_lockers`, `gameplay_otherworld_bundle`, `cutscene_phone` |
| Otherworld courtyard | boss arena | a burning pit ringed with spikes on a grating | `boss_fire_pit`, `boss_split_head_rears` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Air Screamer | Cafe 5to2, first fight | pterodactyl-like flying creature | crashes through the window, circles and dives; 477.9 health (RAM) | `cutscene_window_crash`, `battle_air_screamer`, `battle_shot_down` |
| Dog (Groaner) | Old Silent Hill yards and streets | skinned red dog | prowls, runs at Harry, leaps and bites; blood sprays on hits | `battle_dog_prowl`, `battle_dog_shoot`, `battle_dog_pounce`, `battle_dog_leap`, `battle_dog_bite` |
| Air Screamer (perched) | Old Silent Hill alleys | the cafe's flying creature at rest | waits at the end of an alley | `gameplay_air_screamer_perched` |
| Grey Children | dark alley (scripted death), Midwich school in both worlds | small grey child-sized figures with knives | walk at Harry in pairs, cut him and knock him down; several at once kill him | `battle_school_toilet`, `battle_school_classroom`, `battle_school_2f`, `battle_clock_tower`, `battle_grey_children`, `battle_grey_child_hall`, `battle_grey_child_knife`, `battle_grey_child_aim` |
| Split Head (boss) | Otherworld courtyard | a giant grey lizard with a split jaw | rises from below the grating beside the burning pit and lunges with its jaws | `boss_split_head_rears`, `boss_split_head_jaws`, `boss_split_head_snout`, `boss_split_head_aim` |
| Larval Stalker | fog school rooms | a small dark shadow of a child | runs about the room; harmless (source) | `battle_larval_stalker` |
| Creeper | Otherworld school (decompilation spawn lists) | | not met at its spawn points in this run | none: not found in the warp survey |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Health drink | healing | cafe counter and window table | restores a little health | `inventory_drink`, `system_take_item` |
| Handgun | weapon | Cybil | 15 rounds, aim with R2 | `inventory_handgun`, `inventory_equip`, `dialogue_cybil_gun` |
| Kitchen knife | weapon | cafe window table | melee, "hard to use" | `inventory_knife`, `system_take_knife` |
| Flashlight | tool | cafe counter | light in the dark, chest pocket | `inventory_flashlight` |
| Residential area map | map | cafe counter | Old Silent Hill map | `map_cafe`, start: `32_map` |
| Pocket radio | tool | cafe table after the fight | static near creatures; On/Off in the ring | `system_take_radio`, `cutscene_radio`, `inventory_radio` |
| Steel pipe, First aid kit | weapon, healing | Old Silent Hill (source) | melee weapon; full heal (source) | `inventory_school` |
| Chemical | puzzle item | school lab | used on the hand statue (source) | `system_take_chemical` |
| School map | map | school (1F, 2F, roof, basement; fog and Otherworld) | per-floor plan with room names | `map_school` |

## 5. Abilities and spells
None in the game.

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Harry Mason | the player | everywhere | `cutscene_jeep`, `cutscene_intro_harry` |
| Cheryl | Harry's daughter, the goal | opening street; her voice on the Otherworld school's phone | `cutscene_cheryl`, `cutscene_phone`, `cutscene_phone_cheryl` |
| Cybil Bennett | police officer from Brahms | Cafe 5to2 | `cutscene_cybil_film`, `dialogue_cybil` |
| Dahlia Gillespie, unnamed girl, a woman in the graveyard | opening film | film | `cutscene_intro_graveyard`, `cutscene_intro_girl`, start: `06_film_dahlia` |

## Open questions
- Creepers (school) were not seen; the Split Head kill was not shot.
