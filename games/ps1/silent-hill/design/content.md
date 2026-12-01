# Silent Hill - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids are from the set `main` unless written `start:`.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | town streets, alleys, Otherworld darkness, interiors (school, church, hospital... source) | fog streets, alleys, dark alley, cafe | |
| Opponents | about 20 creature kinds (source: decompilation character list) | Air Screamer | |
| Items | health drinks, ammunition, maps, keys, radio (source) | 6 | |
| Equipment | knife, handgun, later more weapons (source) | 2 | |
| Characters and people | Harry, Cheryl, Cybil, Dahlia, Kaufmann, Lisa, Alessa (source: Wikipedia) | Harry, Cheryl, Cybil, Dahlia | |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Fog street | Bachman Rd, Old Silent Hill | grey fog, falling snow, empty roads | `env_bachman_fog`, `env_town_road`, `env_town_trees`, `env_town_shops`, `env_town_cafe` |
| Back alleys | garage lot, alley past the gate | dumpsters, fences, blood on the ground | `env_garage_lot`, `gameplay_alley_blood` |
| Dark alley (Otherworld) | past the alley door | near-black, rust, wire fences, only a lighter | `env_dark_alley`, `gameplay_lighter`, `cutscene_corpse` |
| Interior | Cafe 5to2 | booths, counter, pinball machines | `env_cafe`, `gameplay_search_view` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Air Screamer | Cafe 5to2, first fight | pterodactyl-like flying creature | crashes through the window, circles and dives; 477.9 health (RAM) | `cutscene_window_crash`, `battle_air_screamer`, `battle_shot_down` |
| Grey Children (source) | dark alley | small knife-wielding figures | the scripted death at the end of the alley | none: they attack in the dark, nothing recognisable on screen |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Health drink | healing | cafe counter and window table | restores a little health | `inventory_drink`, `system_take_item` |
| Handgun | weapon | Cybil | 15 rounds, aim with R2 | `inventory_handgun`, `inventory_equip`, `dialogue_cybil_gun` |
| Kitchen knife | weapon | cafe window table | melee, "hard to use" | `inventory_knife`, `system_take_knife` |
| Flashlight | tool | cafe counter | light in the dark, chest pocket | `inventory_flashlight` |
| Residential area map | map | cafe counter | Old Silent Hill map | `map_cafe`, start: `32_map` |
| Pocket radio | tool | cafe table after the fight | static near creatures | `system_take_radio`, `cutscene_radio` |

## 5. Abilities and spells
None in the game.

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Harry Mason | the player | everywhere | `cutscene_jeep`, `cutscene_intro_harry` |
| Cheryl | Harry's daughter, the goal | opening street | `cutscene_cheryl` |
| Cybil Bennett | police officer from Brahms | Cafe 5to2 | `cutscene_cybil_film`, `dialogue_cybil` |
| Dahlia Gillespie, unnamed girl, a woman in the graveyard | opening film | film | `cutscene_intro_graveyard`, `cutscene_intro_girl`, start: `06_film_dahlia` |

## Open questions
- Dogs and the school (Midwich Elementary) were not reached; no other creatures in the set.
