# Resident Evil: Director's Cut - Dual Shock Ver. - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
Started by the scout 2026-11-28: shot ids are the planned ones in `../shots.txt` (routes previewed, not yet shot).

## 1. Core loop
Walk room to room under fixed cameras, check everything with the action button, pick up keys, crests and
ammunition, and open the locks and puzzles they fit **(source)**. Creatures block the way: aim and fire, run
past, or spend health; heal with sprays and herbs **(source)**. Space is short (8 or 6 slots), so items go back
and forth to item boxes, and every save costs an Ink Ribbon at a typewriter **(source)**. The mansion opens up
wing by wing, then the grounds, the caves and the laboratory **(source)**.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Tank movement | up walks forward, down steps back, left/right turn on the spot **(verified)** | d-pad | walk ~44 units a frame, half turn in 44 frames **(RAM)** | playbook Controls | `gameplay_dining_start`, `env_dining_long` | shown |
| Player verbs | Run | square + up runs about 2.5x walking speed; backing up is never faster **(verified)** | square + up | **(RAM)** | playbook Controls | - | described (motion; a clip later) |
| Player verbs | Get ready / fire | R1 raises the equipped weapon, cross fires; R1 + up/down aims high or low **(verified)**; nothing without an equipped weapon **(verified)** | R1, cross | one shot uses one round **(verified)** | playbook Controls | `gameplay_aim` | shown |
| Player verbs | Action | cross opens doors, checks and picks up what the character faces **(verified for doors)** | cross | - | - | `cutscene_hall_wesker` | shown |
| Characters and progression | Two characters | Jill: 8 slots, Beretta and lockpick, partner Barry; Chris: 6 slots, more health, partner Rebecca **(source)**; slots, start items and HP 96 / 140 **(verified)** | character card | Jill 96, Chris 140 HP in Original **(RAM)** | playbook Game structure | `menu_character_chris`, `menu_character_jill`, `inventory_status_jill`, `inventory_status_chris` | shown |
| Characters and progression | No levels | the characters never grow; only weapons and healing items change their strength **(source)** | - | - | - | - | described |
| Resources and economy | Ammunition | each weapon has its own ammunition, counted in the slot **(verified for the Beretta)** | - | Beretta 15 at the start **(verified)** | - | `inventory_status_jill` | shown |
| Resources and economy | Ink Ribbons | one ribbon per save **(source)** | - | - | - | - | described (no ribbon at the start) |
| Conflict | Health | hidden number; the ECG on the status screen shows Fine / Caution / Danger **(verified for Fine and Danger)** | - | Danger at 18-20 of 96, Fine at 50 **(RAM)** | - | `hud_danger`, `inventory_status_jill` | shown |
| Conflict | Death | health at zero ends the game, back to the last save **(source)** | - | - | - | - | described (gameover not shot yet) |
| Opponents | Creatures of the mansion | zombies, dogs, crows, snakes, sharks, Hunters, the Tyrant **(source)** | - | - | [content.md](content.md) | - | described |
| Items and equipment | Inventory grid | 8 slots (Jill) or 6 (Chris); item menu EQUIP / CHECK / COMBN **(verified)** | start, cross | 77 item names **(verified, RAM)** | playbook RAM map | `inventory_equip`, `inventory_check_beretta` | shown |
| Items and equipment | Equip | one weapon is equipped; it shows in the box beside the ECG **(verified)** | EQUIP | - | - | `inventory_equip` | shown |
| Items and equipment | Combine | items combine: herbs into mixes, ammunition into weapons **(source)** | COMBN | 6 herb mixes in the item table **(verified names)** | - | - | described |
| Items and equipment | Item boxes | spare items stored in boxes shared between rooms **(source)** | - | - | - | - | described |
| Abilities and magic | none | - | - | - | - | - | none |
| World and navigation | Fixed cameras | each room has several fixed views that switch with the character's position **(verified: dining room cameras 0, 1, 4)** | - | - | - | `gameplay_dining_start`, `env_dining_long`, `env_dining_vase` | shown |
| World and navigation | Door transitions | every room change plays a door-opening scene (about 6 s) **(verified)** | cross at a door | ~360 frames **(verified)** | - | - | described (a `gameplay_door` shot is planned) |
| World and navigation | Map and files | the status screen shows a map of the current floor and the documents found **(verified)** | MAP, FILE | - | - | `map_mansion_1f`, `system_files` | shown |
| Goals and gating | Keys and puzzle items | crests, medals, keys and jewels open the way **(source)**; their names **(verified, item table)** | - | - | playbook RAM map | - | described |
| Chance | not known yet | - | - | - | - | - | open |
| Failure and recovery | Healing | first aid sprays and herbs restore health **(source)** | item menu | - | - | - | described |
| Saving and sessions | Typewriters | save at a typewriter with an Ink Ribbon onto memory card 1 **(source)**; LOAD GAME reads card 1 **(verified)** | - | - | - | `save_load_nofile` | shown (load only) |
| Pacing and difficulty | Modes | ORIGINAL, BEGINNER (weaker enemies, double ammunition), ARRANGE (rearranged items, enemies and cameras) **(source)**; the menu and start health 96 / 150 / 70 **(verified, RAM)** | mode menu | - | - | `menu_mode`, `gameplay_arrange` | shown |

## 3. How the systems feed each other
- Exploring gives ammunition, healing and keys; keys open more rooms with more of both, and more creatures.
- Slots limit what can be carried, so item boxes and route planning connect exploration with combat readiness.
- Ink Ribbons gate how often progress can be saved, so health and ammunition use carry risk.

## Open questions
- Exact health thresholds of Caution (yellow and orange) and how much each enemy takes.
- Whether Beginner and Arrange change damage numbers or only the start health (150 / 70 seen).
