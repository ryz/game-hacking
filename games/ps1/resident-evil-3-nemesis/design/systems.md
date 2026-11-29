# Resident Evil 3: Nemesis - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Explore fixed-camera rooms of a city in collapse, collect items and ammunition, open the way with keys and item
puzzles, fight or avoid creatures, and survive Nemesis, who hunts Jill through the city; live selections branch
some encounters **(verified: `system_live_selection`; branching source)**. Progress is saved at typewriters with
Ink Ribbons **(verified: start set 30-37, `save_typewriter`)**.
Shot ids are those of the `main` set (`../shots/main/index.md`); the `start` set (`../shots/start/`) shows the
opening in play order, from power-on to the first save in the warehouse office.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | walk, run, turn | tank controls: up walks forward, left/right turn on the spot, square + up runs | d-pad, square | walk ~39 units a frame, run ~80, turn ~34/4096 a frame, left lowers the angle (RAM) | ../playbook.md Controls | `gameplay_start`, `env_warehouse` | shown |
| Player verbs | quick turn | down + square spins Jill 180 degrees in about 20 frames | down + square | 0x800 of 4096 (RAM) | ../playbook.md Controls | `system_quick_turn` | shown |
| Player verbs | aim and fire | R1 raises the weapon and turns to the nearest enemy; cross fires while R1 is held | R1, R1 + cross | muzzle flash on the 12th frame after the press; Hand Gun 15 rounds | ../playbook.md Creatures and action | `battle_fire_bar`, `battle_fire_park`, `boss_nemesis_fire` | shown |
| Player verbs | dodge | aim or fire at the moment of an attack sidesteps or shoves the attacker (manual) | R1 / cross | timing not measured | - | none: the frame-exact window was not found in this run (six timings tried at the bar zombie, none clearly a dodge) | described (source) |
| Player verbs | act: doors, check, pick up | cross in front of a door, object or item; items ask "Will you take ...?" | cross | reach ~500 units in front of Jill (RAM) | ../playbook.md Room data | `gameplay_door`, `dialogue_ladder` | shown |
| Player verbs | climb | cross at a low obstacle climbs it (the dumpster in the start alley) | cross | - | ../playbook.md Start-set route | none: start set 15_dumpster | shown (start set) |
| Characters and progression | Jill | no levels or statistics; only HP and what she carries | - | HP 200 (RAM 800CCC90) | - | `inventory_status` | shown |
| Characters and progression | Carlos | playable in one section (source) | - | - | - | none: his section was not reached (story-gated) | described (source) |
| Resources and economy | ammunition and healing | found in rooms; no money, no shops | - | Hand Gun 15 at the start; EASY MODE adds an Assault Rifle 100 and three F. Aid Boxes | ../playbook.md Item ids | `inventory_status`, `inventory_easy` | shown |
| Resources and economy | gunpowder and the Reloading Tool | COMBINE the Reloading Tool with gunpowder to make ammunition; powders mix into 13 kinds | status screen USE / COMBINE / CHECK | Gun Powder A + Reloading Tool = H. Gun Bullets 15 (verified) | ../playbook.md Item ids | `system_combine_menu`, `system_combine_pick`, `system_reloading_tool` | shown |
| Resources and economy | item box | every box shares one store; take items into a free slot | cross at the box, then slot and item | box at RAM 800D21DC, 4 bytes an item; Jill starts with a Knife in it (RAM) | ../playbook.md RAM map | `system_item_box`, `system_item_box_take` | shown |
| Resources and economy | Ink Ribbons | one ribbon per save | - | three in the warehouse office (verified) | - | `save_typewriter` | shown |
| Conflict | real-time shooting | zombies grab and bite, dogs leap, Hunters slash; hits spray blood, the dead fall and stay down | R1, cross | a bite takes 60 HP (RAM: 200 -> 140) | ../playbook.md Creatures and action | `battle_blood_bar`, `battle_blood_street`, `battle_zombie_down`, `battle_dog_shot`, `battle_dogs_down`, `battle_zombie_grab` | shown |
| Conflict | health condition | HP shows only as the ECG: Fine (green), Caution (orange), Danger (red); badly hurt Jill walks bent over | - | Caution at HP 38, Danger at HP 16 (RAM pokes); Fine at 110 | - | `inventory_caution`, `inventory_danger`, `gameplay_hurt` | shown |
| Opponents | creatures | zombies, dogs, crows, Hunters, Drain Deimos, Brain Sucker, Nemesis; rooms place their creatures by story stage | - | - | content.md | `battle_hunters`, `battle_drain_deimos`, `battle_brain_sucker` | shown |
| Opponents | Nemesis | pursues Jill at scripted points, grabs and strikes; first at the R.P.D. gate | - | - | ../playbook.md Game structure | `boss_nemesis_first`, `boss_nemesis_grab`, `boss_nemesis_fire` | shown |
| Items and equipment | 10 inventory slots, weapons equipped from the status screen | key items vanish when used up; files go to FILE | circle, cross | 10 slots (RAM 800D2134, 4 bytes each) | ../playbook.md Item ids | `inventory_status`, `inventory_file` | shown |
| Abilities and magic | none | - | - | - | - | none: the game has no abilities | - |
| World and navigation | rooms and doors | fixed cameras per room; doors play a door-opening scene that hides the load; ladders ask first | cross | about 170 room files in 7 stages (disc) | ../tools/warps.txt | `gameplay_door`, `dialogue_ladder`, `map_police` | shown |
| World and navigation | map | L2 shows the map of the area, visited rooms drawn | L2 | - | - | `map_police` | shown |
| Goals and gating | keys and story | keys, items and scripted scenes open the city step by step (Warehouse Key in the office) | - | - | ../playbook.md Item ids | none: the start set shows the first gate (Dario's container, the office) | described |
| Goals and gating | live selections | at set moments the screen freezes on two choices that change the next scene | up/down, cross | first at the R.P.D. gate | - | `system_live_selection` | shown |
| Chance | creature behaviour | timing decides grabs and bites; the same route gives the same result (deterministic emulation) | - | - | - | none: no visible roll | described |
| Failure and recovery | death | at HP 0 Jill falls; zombies feed on her; YOU DIED, then the title | - | at HP 20 the bar zombies kill Jill in about 650 frames; YOU DIED follows about 350 later (timeline) | - | `gameover_zombies_feed`, `gameover_you_died` | shown |
| Saving and sessions | typewriter and memory card | save at a typewriter with an Ink Ribbon, slots listed five at a time (an arrow below slot 5); LOAD GAME from the title | cross | slot label = place name ("Warehouse") and save count | - | `save_typewriter`, `save_slots` | shown |
| Pacing and difficulty | HARD / EASY MODE | chosen at NEW GAME; EASY starts with an Assault Rifle and F. Aid Boxes | left/right, cross | - | ../playbook.md Boot sequence | `menu_mode`, `inventory_easy` | shown |

## 3. How the systems feed each other
Exploration gives gunpowder and ammunition -> the Reloading Tool turns powder into rounds -> rounds decide fights
-> fights cost health (Fine/Caution/Danger) -> healing items and saves (Ink Ribbons) are the buffer; the item box
lets Jill carry less and choose what to bring; Nemesis' scripted appearances break the routine.

## Open questions
- Dodge window in frames; Mercenaries mode and epilogues (need a cleared save); Carlos' section; the second and
  later live selections; Grave Digger (story-gated, not shown after a warp).
