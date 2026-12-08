# WinBack: Covert Operations - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. The rules behind the content are in [systems.md](systems.md), the screens it appears on in
[interface.md](interface.md). Notation: [README.md](README.md). Check: `python3 tools/lenses.py n64/winback`.
No set exists yet (scout stage, 2026-12-08): Shots cells name planned ids.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 4 areas, 31 stages (verified, Trial menu) | one sample per area planned | section 2 |
| Opponents | soldiers and named bosses (count open) | - | section 3 |
| Weapons | 5 plus handgun custom parts (verified 4; game text for the rest) | - | section 4 |
| Items | 8 kinds named in the game's text | - | section 5 |
| People | 10 team members (verified), enemy officers (source) | - | section 6 |
| Modes | tutorial, story, trial, max power, sudden death, versus with 6 rule sets (verified menus) | - | section 7 |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| OUTER GROUND | stages 1-3 (verified) | open yard under a grey sky: shipping containers, crates, a truck, low stone walls, corrugated fences (verified, `start`, `t_stage02`) | `env_outer_ground_yard`, `env_outer_ground_wall` |
| MAIN OFFICE | stages 4-13 (verified) | concrete interior with galleries and wooden crates (verified, opening scene of stage 4) | `env_office_hall`, `env_office_corridor` |
| FACTORY | stages 14-23 (verified) | industrial halls; the last stage is a rooftop heliport at dusk with an orange sky (verified, `t_stage23`) | `env_factory_floor`, `env_factory_heliport` |
| CONTROL CENTER | stages 24-31 (verified) | grey high-tech corridors with striped barriers, bright ceiling panels (verified, openings of stages 24 and 31) | `env_center_corridor`, `env_center_control_room` |
| Training facility | Tutorial (verified) | brown hall with an ELEVATORS sign and the S.C.A.T. emblem, then plain training rooms | `extra_tutorial_training` |
| Versus arenas | Versus (verified one) | walled concrete arena seen from above at the start of a match | `extra_versus_split_screen` |

## 3. Opponents
| Opponent | Where | Behaviour | Shots |
|---|---|---|---|
| Crying Lions soldier (camouflage) | from stage 1 (verified) | stands behind crates and fires over them (verified in the first scene) | `sys_lean_out_fire` |
| Bosses | later stages (source: Wikipedia) | named officers with unique weapons; names in the game's text include Deathmask and Cecile; the leader is Colonel Kenneth Coleman, the last boss Cecile (source) | `boss_*` |

## 4. Weapons
| Weapon | Ammunition | Notes | Status |
|---|---|---|---|
| HANDGUN | unlimited, clip of 8, .45ACP | carried from the start | verified (WEAPON screen) |
| Sub-machine gun ("A MACHINE GUN") | magazines, clip of 30 | in the second slot at the start; "the longest range" per Steve | slot verified; quote: game text |
| Shotgun ("A SHOT GUN") | shells | "if you want power"; Jean-Luc takes Steve's shotgun in a story scene | game text |
| HANDGUN WITH SILENCER | - | found later | game text |
| ROCKET LAUNCHER | - | found later; in hand from the start in Max Power | verified in Max Power |
| CUSTOM PARTS FOR HAND GUN | - | an upgrade pickup | game text |
Calibers named in the game's text: .380ACP, 12GA, 9mmx19, .45ACP.

## 5. Items
All from the game's text; none picked up yet.
| Item | Use |
|---|---|
| MEDICAL KIT | restores life; refused when not needed; using none earns a stage bonus |
| MAGAZINE, SHOTGUN SHELLS | ammunition; a carrying limit applies |
| AMMUNITION POUCH | "YOU CAN CARRY MORE AMMUNITION NOW." |
| KEY, CARD KEY | open locked doors |
| C4 EXPLOSIVES | placed and detonated by the player |
| BOMB DETECTOR | goes off near a bomb; five bombs are defused in one part of the mission |
| FLASHLIGHT | for a section where "THE POWER IS OUT" (inferred from the two lines) |

## 6. People
S.C.A.T. team as listed on the TEAM screen (verified): Jean (Jean-Luc Cougar, age 27, 172 lbs, 5'10"), Dan (gives
the briefing), Steve (the tutorial's instructor), Lisa, Jake, Mike, Tom, Law, Matt, Keith. Enemies: the Crying
Lions under Colonel Kenneth Coleman, with Cecile as his deputy (source: Wikipedia); Deathmask (game text).

## 7. Versus rule sets
From the game's own rule pages (game text); setup menu verified.
| Rule set | Goal |
|---|---|
| DEATH MATCH | shoot everyone else, pick up weapons lying around, be the last one standing |
| LETHAL TAG | hold the white cube: touching it gives command, shooting its holder takes it; points for hits and for evading while in command; 7 points win |
| CUBE HUNT | collect all 7 coloured cubes by touch; each hit taken loses one; colour-changing cubes are shot to stop them |
| QUICK DRAW | shoot 7 cubes in order as fast as possible, without auto-targeting |
| TEAM BATTLE | team death match: take out all 3 members of the other team |
| POINT MATCH | damage dealt scores points, bonus for a knock-out; first to the target wins (e.g. 10000 PTS) |
Also listed: DEATH MATCH 2 VS 2 and POINT MATCH 2 VS 2. Time limits 1, 2, 3, 5 minutes or none (verified).
Characters: 20 with everything unlocked (RAM); bosses become selectable as they are beaten (source).

## Open questions
- Stage by stage: goal, enemies, items, boss.
- Enemy families beyond the first soldier.
- The versus roster by name and the arenas.
