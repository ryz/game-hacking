# Resident Evil: Director's Cut - Dual Shock Ver. - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
Shot ids are those of the `main` set (`../shots/main/index.md`); the `start` set (`../shots/start/`) shows the
opening in play order up to the first save. Official names from the manual ([Sources](../playbook.md#sources)).

## 1. Core loop
Walk room to room under fixed cameras, check everything with the action button, pick up keys, crests and
ammunition, and open the locks and puzzles they fit **(source)**. Creatures block the way: aim and fire, run
past, or spend health; heal with sprays and herbs **(source)**, mixing herbs **(verified)** (`system_combine_result`).
Space is short (8 or 6 slots), so items go back and forth to item boxes **(verified)** (`system_item_box_take`),
and every save costs an Ink Ribbon at a typewriter **(verified)** (start set `30_use_ribbon` to `33_done`).
The story gates the first rooms: the main hall must be searched before its doors open **(verified)**
(`start` set `22_no_time`, `24_search_hall`). The mansion opens wing by wing, then the courtyard, the
guardhouse, the caves and the laboratory **(source)**; all of them exist as rooms on the disc **(verified,
warp survey: `env_courtyard_gate`, `env_guardhouse_hall`, `env_cave_door`, `env_lab_corridor`)**.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Tank movement | up walks forward, down steps back, left/right turn on the spot **(verified)** | d-pad | walk ~44 units a frame, turn ~48 of 4096 a frame (half turn 43 frames) **(RAM)** | playbook Controls | `gameplay_dining_start`, `env_dining_long` | shown |
| Player verbs | Run | square + up runs ("DASH" in the options) about twice walking speed **(verified)** | square + up | ~80 units a frame **(RAM)** | playbook Controls | `14_dining_long` (start set) | shown |
| Player verbs | Get ready / fire | R1 raises the equipped weapon ("GET READY"), cross fires; up/down aim high/low **(verified)**; nothing without an equipped weapon **(verified)** | R1, cross | one round per shot **(verified)** | playbook Controls | `gameplay_aim`, `battle_zombie_fire`, `gameplay_shotgun_fire` | shown |
| Player verbs | Action / check | cross opens doors, checks things and picks items up; a checked spot answers with a message line **(verified)** | cross | - | - | `inventory_pickup`, `system_lockpick` | shown |
| Characters and progression | Two characters | Jill: 8 slots, Beretta, lockpick, partner Barry; Chris: 6 slots, more health, partner Rebecca **(source, manual)**; slots, start items and health 96 / 140 **(verified, RAM)** | character card | Jill 96, Chris 140 health in Original **(RAM)** | playbook Game structure | `menu_character_chris`, `menu_character_jill`, `inventory_status_jill`, `inventory_status_chris` | shown |
| Characters and progression | No levels | the characters never grow; only weapons and healing change their strength **(source)** | - | - | - | - | described (nothing to show) |
| Characters and progression | Partners | Barry follows the story with Jill: he finds the blood, shoots the first zombie when Jill runs back, searches the hall with her and goes his own way **(verified)** | - | - | - | `dialogue_barry_blood`, `cutscene_barry_shoots`, `dialogue_barry_library` | shown |
| Resources and economy | Ammunition | each weapon has its own ammunition, counted in its slot; a full clip loads automatically when the gun is empty **(verified count; reload source, manual)** | COMBN clip onto gun | Beretta 15, shotgun 7 shells in the box test **(verified)**; CLIP 15 from Kenneth's body **(RAM, room data)** | - | `inventory_status_jill`, `inventory_shotgun` | shown |
| Resources and economy | Ink Ribbons | one ribbon per save; the first ones lie on the typewriter table of the main hall **(verified)** | - | Original: the table gave 2 ribbons, the save left 1 **(RAM)** | - | `inventory_pickup`, `save_typewriter` | shown |
| Conflict | Health | hidden number; the ECG on the status screen shows Fine / Caution / Danger in green, orange and red **(verified)** | - | Fine at 50+ of 96, Caution at 45, Danger at 18-20 **(RAM)** | - | `inventory_status_jill`, `hud_caution`, `hud_danger` | shown |
| Conflict | Zombie grab | a zombie that reaches the character grabs and bites, blood bursts from her neck; Jill lost 48 of 96 in one grab **(verified, RAM)** | mash to break free **(source)** | 48 per bite seen **(RAM)** | - | `battle_zombie_bite`, `battle_zombie_bite_blood`, `19_zombie_rises` (start) | shown |
| Conflict | Being hurt | every attacker has its own hurt animation with a blood spray: dog bite, Hunter claw, Tyrant claw, zombie bite **(verified)**; health is held by a cheat in these shots | - | - | - | `battle_dog_bite`, `battle_dog_courtyard_bite`, `battle_hunter_slash`, `boss_tyrant_hit`, `battle_zombie_bite_blood` | shown |
| Conflict | Shooting | aiming seems to turn Jill toward the nearest creature **(inferred: R1 alone hit creatures that were not straight ahead)**; a round shows as a small muzzle flash about 12 frames after the press and as blood where it hits **(verified)** | R1, cross | Beretta: a zombie fell after about 8 rounds and later rose again **(verified)**; shotgun: one shell per shot **(RAM)** | - | `battle_pistol_profile`, `battle_pistol_flash`, `battle_zombie_hit`, `battle_zombie_falls`, `battle_zombie_down`, `battle_zombie_rises`, `gameplay_shotgun_fire`, `boss_black_tiger_fire` | shown |
| Conflict | Death | health at zero: the killing blow plays (three lab zombies bite at once), the character sinks to the floor and the screen fades to white, then she lies in a pool of light, "YOU DIED" runs in blood, then the Capcom logo and the title (continue from the last save) **(verified)**; the zombies stand over the body: no feeding animation in seven deaths tried **(verified)** | - | - | - | `gameover_zombies_bite`, `gameover_zombies_body`, `gameover_death`, `gameover_you_died` | shown |
| Opponents | Creatures of the mansion | zombies, dogs, giant spiders, Hunters, Chimeras, bosses (Plant 42, Black Tiger, Tyrant); each room sets its own creatures in its init script, some behind story flags **(verified for those shown; flags from the room files)** | - | - | [content.md](content.md) | `battle_zombie_hall`, `battle_hunter`, `battle_spider`, `battle_chimera`, `boss_plant42_fight`, `boss_black_tiger_hit`, `boss_tyrant` | shown |
| Opponents | Scripted ambushes | the first walk along the 1F L-shaped corridor sends two dogs crashing through its windows **(verified)**; the Tyrant is released in a scene and fought at once **(verified)** | - | - | - | `cutscene_dogs_glass`, `cutscene_dogs_leap`, `battle_dog_lands`, `cutscene_tyrant_glass`, `cutscene_tyrant_wesker` | shown |
| Items and equipment | Inventory grid | 8 slots (Jill) or 6 (Chris); item menu USE (EQUIP for weapons) / CHECK / COMBN **(verified)** | start, cross | 77 item names **(verified, RAM)** | playbook RAM map | `inventory_equip`, `system_combine_menu` | shown |
| Items and equipment | Equip | one weapon at a time; it shows in the box beside the ECG with its rounds **(verified)** | EQUIP | - | - | `inventory_equip`, `inventory_shotgun` | shown |
| Items and equipment | Check | CHECK turns the item in 3D; R1/L1 rotate, R2/L2 zoom **(verified turn; zoom source)** | CHECK | - | - | `inventory_check_beretta` | shown |
| Items and equipment | Combine | COMBN on one item, then the other: herbs mix ("Will you mix the herbs?"), clips load into guns **(verified for herbs; clips source)** | COMBN | green + red herb = MIXED HERBS in one slot, freeing a slot **(verified, RAM)** | - | `system_combine_menu`, `system_combine_prompt`, `system_combine_result` | shown |
| Items and equipment | Item boxes | items stored in a box are reachable from every box; take out into an empty slot, or swap **(verified take-out; shared source)** | cross at the box | 2 CLIPs already inside at the start of Jill's game **(verified)** | - | `system_item_box`, `system_item_box_take` | shown |
| Abilities and magic | none | - | - | - | - | - | none |
| World and navigation | Fixed cameras | each room has several fixed views that switch with the character's position **(verified)** | - | dining room: 5 cameras **(RAM)** | - | `gameplay_dining_start`, `env_dining_long`, `env_dining_vase` | shown |
| World and navigation | Door transitions | every room change plays a door-opening scene in the dark: the door model comes from the door record (single wooden, carved or ornate double, riveted metal, lab steel sliding, iron gate), stairs show steps instead **(verified)** | cross at a door | ~360 frames (6 s); the door swings at 250-290 frames **(verified)** | - | `gameplay_door`, `gameplay_door_wooden`, `gameplay_door_green`, `gameplay_door_metal`, `gameplay_door_lab`, `gameplay_door_gate`, `gameplay_stairs_carpet`, `gameplay_stairs_lab` | shown |
| World and navigation | Map and files | the status screen shows the map of the current floor and the documents found **(verified)** | MAP, FILE | - | - | `map_mansion_1f`, `system_files` | shown |
| Goals and gating | Story gates | early doors answer "I've got to search this hall first!" and items "There is no time to check it." until the hall search scene with Barry has played **(verified)** | - | - | - | `24_search_hall`, `22_no_time` (start set) | shown |
| Goals and gating | Locked doors | "It's locked."; Jill's lockpick opens the doors marked for it ("Use the lockpick to open the door.") **(verified)**; others need keys (Mansion keys) **(source; key ids in the door data, RAM)** | cross | - | - | `system_lockpick`, `system_door_locked` | shown |
| Goals and gating | Keys and puzzle items | crests, medals, keys and jewels open the way **(source)**; their names **(verified, item table)** | - | - | playbook RAM map | - | described (no puzzle solved in this run) |
| Chance | not known yet | - | - | - | - | - | open |
| Failure and recovery | Healing | first aid sprays and herbs restore health **(source)** | item menu USE | - | - | `system_combine_result` | described (healing amounts not measured) |
| Saving and sessions | Typewriters | save at a typewriter with an Ink Ribbon onto memory card 1, five slots, named character / save count / room ("Jill /01/M.Hall 1F") **(verified)**; LOAD GAME lists the same slots **(verified)** | cross, Yes | 1 ribbon per save **(RAM)** | - | `save_typewriter`, `save_slots`, `save_load_nofile` | shown |
| Saving and sessions | Reset | on the status screen hold SELECT + START for two seconds to return to the title **(source, manual)** | - | - | - | - | described (not tried) |
| Pacing and difficulty | Modes | ORIGINAL, BEGINNER (easy), ARRANGE (new enhanced version) **(source, manual)**; the menu, start health 96 / 150 / 70 and Arrange's costume **(verified, RAM)** | mode menu | - | - | `menu_mode`, `gameplay_arrange` | shown |
| Pacing and difficulty | Scripted scenes | films and in-engine scenes take control away (zombie turning its head, Barry's rescue) **(verified)** | any button skips films only | - | - | `cutscene_kenneth`, `cutscene_barry_shoots`, `cutscene_tyrant_tank` | shown |

## 3. How the systems feed each other
- Exploring gives ammunition, healing and keys; keys open more rooms with more of both, and more creatures.
- Slots limit what can be carried, so item boxes and route planning connect exploration with combat readiness;
  combining herbs frees a slot.
- Ink Ribbons gate how often progress can be saved, so health and ammunition use carry risk; death sends the
  player back to the last typewriter.

## Open questions
- Exact health thresholds between Fine, Caution and Danger, damage of each enemy and healing amounts.
- Whether Beginner and Arrange change damage numbers or only start health and ammunition.
- The rate of fire of each weapon (a second Beretta shot 20 frames after the first did not fire).
