# ShadowCaster - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/shadowcaster`.
Shots are named by id (set `main`).

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 24 levels in the floppy release plus 2 on the CD; the CD files name 27 maps (ruinsa, ruinadrn, ruinawat, ruinsb ... vestefin) **(source; map names from RAVEN.EXE)** | Garden Ruins: corridor, courtyard, alcove, open garden | playbook "Game structure" |
| Opponents | Garden Ruins alone: Jumping Boleth 6, Floro 19, Super Boleth 7, Disk of Woe 3, flames, a chest **(source: cluebook)** | Jumping Boleth, Floro | cluebook |
| Items | potions, weapons (wands, shuriken, tri-wand), keys and triggers **(source)** | Health Potion | cluebook map keys |
| Abilities / spells | two to six per form **(source)** | 13 of them used: section 5 | |
| Forms (characters) | Kirt and six metaforms **(verified)** | all seven | section 6 |
| People | Kirt, Grandfather, Veste's minions, the evil Zardaz (in cutscenes) **(verified)** | intro and part cutscenes | |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Ivy corridor | Garden Ruins start | narrow stone corridor, ivy, cracked brown floor, grey sky **(verified)** | `gameplay_first_control`, `env_garden_corridor` |
| Walled courtyard | Garden Ruins | open square under the sky, the obelisk in the middle, carved walls with lion heads, one wooden door **(verified)** | `env_garden_courtyard`, `env_courtyard_east`, `system_obelisk`, `gameplay_door` |
| Exit alcove | behind the courtyard door | medallion walls, a black floor with purple sparkles **(verified)** | `gameplay_door_open`, `env_teleporter_pad` |
| Open garden | Garden Ruins part two | wide ground with trees, red flowers, stone pillars and walls with medallions **(verified)** | `gameplay_ruins2_arrival`, `env_garden_open`, `env_garden_trees`, `env_garden_dead_tree`, `env_garden_flowers` |
| Rendered cutscene places | intro and part change | a night street with a bench and gargoyles; stone ruins; Zardaz's throne **(verified)** | `cutscene_grandfather`, `cutscene_gargoyle`, `cutscene_ruins`, `cutscene_zardaz` |
| Later levels | Flooded Palace, temples, castle, mines, lava, Veste's Lair | water, darkness, lava **(source)** | none: not reached |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Jumping Boleth | first corridor | purple horned beast with an orange crest **(verified)** | leaps down the corridor and bites (3 Life per bite) **(verified, RAM)**; 10-80 HP, 25%, 4-16 damage, resists electric and fire **(source)** | `battle_boleth_leap`, `battle_boleth_punch`, `battle_maorin_leap`, `system_opsis_fire`, `battle_ssair_fire` |
| Floro | open garden | a green plant with a red flower **(verified)** | stands still and strikes when Kirt is beside it (1 Life) **(verified, RAM)**; 30 HP, 4-8 damage **(source)** | `battle_floro_punch`, `battle_floro_close` |
| Super Boleth, Disk of Woe | Garden Ruins | | electric attack, drains Power (Super Boleth) **(source)** | none: not met |
| Veste and the bosses | last levels | | **(source)** | none: not reached |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Health Potion | potion (red vial) | courtyard floor (map key A or L) **(verified place, source key)** | restores Life when drunk **(source)** | `item_potion_named`, `item_potion_taken`, `inventory_overview` |
| Fire Wand, Tri-Wand, Shuriken | weapons | Garden Ruins (map keys B, G, H, I) **(source)** | ranged attacks **(source)** | none: not reached |
| Silver Triangle Key | key | Garden Ruins chest (break it open) **(source)** | goes on the pedestal before the Zardaz statue **(source)** | none: not reached |

## 5. Abilities and spells
Power costs measured from 83 of 100 (RAM). F5 = first, F6 = second ability of the form.

| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Punch | Kirt (hands) | 0 | melee **(verified)** | `battle_boleth_punch`, `battle_floro_punch` |
| Jump / kick | Kirt F5 / F6 | 0 | jump; kick at close range **(verified)** | none: the kick is the same view as a punch |
| Jump | Maorin F5 | 0 | leaps forward onto the enemy **(verified)** | `battle_maorin_leap` |
| Cat Sight | Maorin F6 | 2 | the view turns red, hidden things show **(verified view, source purpose)** | `system_cat_sight` |
| Jump / heal | Caun F5 / F6 | 0 / 6 | F6 spent 6 Power with nothing visible at full Life (heal, source) **(RAM)** | `system_forms_caun` |
| Fire missiles | Opsis F5 | 6 | three fireballs fly ahead **(verified)** | `system_opsis_fire` |
| Cold blast | Opsis F6 | 3 | a blue star at the target **(verified)** | `system_opsis_cold` |
| Electric shock | Kahpa F5 | 3 | lightning between both hands and at the target **(verified)** | `system_kahpa_shock` |
| Second Kahpa ability | Kahpa F6 | 6 | nothing visible (sonic attack, source) **(RAM)** | `system_forms_kahpa` |
| Tail | Ssair F5 | 0 | a red tail sweeps in from the lower left **(verified)** | `system_ssair_tail` |
| Fire breath | Ssair F6 | 6 | a fireball bursts on the target **(verified)** | `battle_ssair_fire`, `system_forms_ssair` |
| Grost F5 | Grost | 25 | nothing visible in the open (punching through stone walls, source) **(RAM)** | `system_forms_grost` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Kirt | the player, human form | everywhere | `gameplay_first_control`, `system_mega_mode`, `hud_power` |
| Maorin | six-limbed cat warrior form | first obelisk | `system_maorin_morph`, `hud_life`, `inventory_overview`, `cutscene_maorin` |
| Caun, Opsis, Kahpa, Ssair, Grost | the other five forms | later obelisks **(source)**; here by poke | `system_forms_caun`, `system_forms_opsis`, `system_forms_kahpa`, `system_forms_ssair`, `system_forms_grost` |
| Grandfather | tells Kirt of his heritage | intro | `cutscene_grandfather` |
| Veste's minions (gargoyles) | the enemy | intro | `cutscene_gargoyle` |
| Zardaz | the evil statue-god of the ruins | part cutscene | `cutscene_zardaz` |

## Open questions
What exists but was not seen, and how it could be reached:
- The rest of Garden Ruins part two (Super Boleths, the chest, the wands, the teleporter E to Flooded Palace):
  play on from checkpoint `ruins2`.
- Later levels and bosses: need much play or a level warp (none found; position RAM not settled).
