# Populous (DOS) - content (variety lens)

What the game is filled with: its worlds and landscapes, the two peoples and their buildings, and the divine
powers. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py populous`.
Shot files: `M:` = `../shots/main/`, `S:` = `../shots/start/`.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Worlds (Conquest) | a chain of named worlds from GENESIS (source: 500 in the original) | 4: Genesis, Hurtoutord, Scoquemet, Tutorial; 5 names known | playbook Shortcuts |
| Landscapes | 4 original + 5 Promised Lands (WORLD.DAT) | 8 | section 2 |
| Opponents | one: the Evil deity and his people | his settlements, walkers, his world settings | section 3 |
| Items, equipment | none | - | - |
| Abilities | 8 Divine Interventions | 7 at work | section 5 |
| People and buildings | walkers, leader, knight; huts to castles | walkers, leader, huts, tower, castles | section 6 |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Grassy Plains | Genesis, Hurtoutord, Custom | green hills, brown slopes, blue sea, trees | M: populous_dos_eu_gameplay_env_paint_grass.png, populous_dos_eu_gameplay_gameplay_genesis_start.png; S: populous_dos_eu_11_map_book_view.start.png |
| Desert | Scoquemet (5), Killpeing (7) | sand slopes, palm trees, water marked harmful | M: populous_dos_eu_gameplay_env_paint_desert.png, populous_dos_eu_gameplay_gameplay_desert_start.png |
| Snow and Ice | Paint Map | white land, ice-blue water | M: populous_dos_eu_gameplay_env_paint_snow.png |
| Rock and Lava | Paint Map | grey rock, red lava instead of water | M: populous_dos_eu_gameplay_env_paint_lava.png |
| Bit Plains (Promised Lands) | Paint Map | green-and-white striped circuit-board land | M: populous_dos_eu_gameplay_env_paint_bitplains.png |
| Wild West (Promised Lands) | Paint Map | sand and grass close to Desert, a different book colouring | M: populous_dos_eu_gameplay_env_paint_wildwest.png |
| Blockland (Promised Lands) | Paint Map | grey toy-brick land | M: populous_dos_eu_gameplay_env_paint_blockland.png |
| Silly World (Promised Lands) | Paint Map | black-and-white chequered board | M: populous_dos_eu_gameplay_env_paint_silly.png |
| Tutorial world | title F1 | steep green hills with rock fields | M: populous_dos_eu_gameplay_gameplay_tutorial.png |
| Revolution Francaise (Promised Lands) | listed in WORLD.DAT | not reached: asks for the landscape disk in A: | none (playbook) |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Evil deity (HIM) | every world | red face on the title, the hooded face of the conquered message | builds, breeds and uses the powers his world allows; on Genesis very slow, very poor, no powers | M: populous_dos_eu_menu_menu_world_to_conquer.png, populous_dos_eu_ending_ending_conquered.png |
| Evil walkers and settlements | every world | same buildings as Good, own flag colour | settle, fight Good walkers, march on Armageddon | M: populous_dos_eu_system_system_armageddon.png, populous_dos_eu_gameover_gameover_armageddon.png |

## 4. Items and equipment
None: the game has no items.

## 5. Abilities (Divine Interventions)
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Raise / lower land | both deities | a little manna per step | shapes the close-up | M: populous_dos_eu_system_system_raise_land.png; S: populous_dos_eu_07_system_raise_coast.start.png |
| Papal magnet | both | lowest | ankh target for leader and walkers | M: populous_dos_eu_system_system_papal_magnet.png |
| Earthquake | both, per world | ~2500 | breaks up the close-up land | M: populous_dos_eu_system_system_earthquake.png |
| Swamp | both, per world | ~5000 | swamp squares on flat land | M: populous_dos_eu_system_system_swamp.png |
| Knight | both, per world | ~7500 | leader becomes a knight | none (no knight seen: systems.md Open questions) |
| Volcano | both, per world | ~10000 | rocky mound at the centre | M: populous_dos_eu_system_system_volcano.png |
| Flood | both, per world | ~40000 | sea rises one step everywhere | M: populous_dos_eu_system_system_flood.png, populous_dos_eu_gameover_gameover_flood.png |
| Armageddon | if ticked in Options | most | everyone marches to the centre for one battle | M: populous_dos_eu_system_system_armageddon.png |

## 6. People and buildings
| Who | Role | Where | Shots |
|---|---|---|---|
| Walker | the Good deity's follower; settles on flat land | everywhere | S: populous_dos_eu_06_gameplay_first_control.start.png; M: populous_dos_eu_gameplay_gameplay_walkers_castles.png |
| Leader | walker with the ankh, goes to the papal magnet | F6 | S: populous_dos_eu_10_gameplay_zoom_leader.start.png |
| Hut | smallest settlement, little flat land | early | S: populous_dos_eu_08_gameplay_first_huts.start.png, populous_dos_eu_09_gameplay_zoom_settlement.start.png, populous_dos_eu_13_gameplay_settlements_grow.start.png, populous_dos_eu_14_gameplay_three_settlements.start.png |
| Tower and castle | the largest settlements, castle walls on 5x5 flat land | mid and late | M: populous_dos_eu_gameplay_gameplay_first_towns.png, populous_dos_eu_gameplay_gameplay_castles.png, populous_dos_eu_gameplay_gameplay_castles_late.png |

## Open questions
- The world list beyond the five known names; Promised Lands worlds in Conquest (if any); the 9th landscape
  (needs the disk in A:).
