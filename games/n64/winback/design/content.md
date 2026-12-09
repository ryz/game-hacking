# WinBack: Covert Operations - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. The rules behind the content are in [systems.md](systems.md), the screens it appears on in
[interface.md](interface.md). Notation: [README.md](README.md). Check: `python3 tools/lenses.py n64/winback`.
Shots are ids of the set `main` (`../shots/main/index.md`). Stages after the first were entered through
Trial's stage select (unlocked system data), not reached by playing: what a stage holds beyond its first
room is not known here.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 4 areas, 31 stages (verified, Trial menu) | 30 views from 24 stages, the training room, 2 versus arenas | section 2 |
| Opponents | soldiers in several uniforms, 5 boss stages (4, 12, 16, 26, 31: verified by the BOSS bar) | 3 soldier types, 6 bosses (stage 31 has two fights) | section 3 |
| Weapons | 5 plus handgun custom parts (verified 4; game text for the rest) | 4 in use | section 4 |
| Items | 8 kinds named in the game's text | none picked up | section 5 |
| People | 10 team members (verified), enemy officers (source) | 8 by name | section 6 |
| Modes | tutorial, story, trial, max power, sudden death, versus with 6 rule sets (verified menus) | all but sudden death in play | section 7 |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| OUTER GROUND | stages 1-3 (verified) | open yard under a grey sky: shipping containers, crates, a truck, low stone walls, corrugated fences, a concrete perimeter wall (verified) | `env_outer_ground_yard`, `env_outer_ground_wall`, `env_outer_ground_stage3` |
| MAIN OFFICE: lobby and halls | stages 4, 12 (verified) | boss rooms: a lobby with wooden crates, a pillared hall with a steel door (verified) | `boss_stage04_shotgun`, `sys_lean_right`, `boss_stage12_hall`, `act_cover_explosions` |
| MAIN OFFICE: corridors and rooms | stages 5-8, 10, 13 (verified) | dark corridors, a storage room, a shutter with a card reader, a locker room, a double door with a card reader (verified) | `env_office_corridor_dark`, `env_office_storage`, `env_office_corridor_shutter`, `env_office_room_stage8`, `env_office_lockers`, `env_office_door_stage13` |
| MAIN OFFICE: outdoors | stages 9, 11 (verified) | a rooftop with skylights; a courtyard with a pond, grass and crates (verified) | `env_office_roof`, `cutscene_courtyard_stage11`, `env_office_courtyard` |
| FACTORY AREA: yards | stages 14, 17, 21 (verified) | yards between buildings, containers, an orange dusk sky in the later stages (verified) | `env_factory_yard`, `env_factory_wall_yard`, `env_factory_dusk` |
| FACTORY AREA: interiors | stages 15, 18-20, 22 (verified) | conveyor belts carrying crates, red and blue railings on galleries, a cage lift, a dark warehouse (verified) | `cutscene_conveyor_stage15`, `env_factory_catwalk`, `env_factory_cage_lift`, `env_factory_warehouse`, `env_factory_gallery` |
| FACTORY AREA: heliport | stage 23 (verified) | rooftop heliport at dusk (verified) | `env_factory_heliport` |
| CONTROL CENTER | stages 24-31 (verified) | grey high-tech halls with hazard-striped machinery, pipe corridors, bright ceiling panels, control rooms with consoles, a steel room with a wall terminal, an office with a starred blue carpet, a room of world-map screens (verified) | `env_center_hall`, `env_center_corridor`, `env_center_light_hall`, `env_center_control_room`, `env_center_steel_room`, `env_center_office_stage30`, `boss_stage31_target` |
| Training facility | Tutorial (verified) | brown hall with an ELEVATORS sign and the S.C.A.T. emblem, then plain training rooms | `dialogue_steve_tutorial`, `extra_tutorial_training` |
| Versus arenas | Versus: GROUND-1/2, OFFICE-1/2, FACTORY-1/2/3, CENTER (verified list; two seen in play) | walled arenas, shown as turning models in the STAGE list | `versus_stage_ground1`, `extra_versus_split_screen`, `extra_versus_three_players` |

The pause MAP names the area and draws the current stretch: `pause_menu_map` (OUTER GROUND),
`map_factory_area`, `pause_map_after_load` (MAIN OFFICE, stage 5).
The first yard in play order is the set `start` (`../shots/start/index.md`): `12_first_control`,
`13_look_left`, `21_run_forward`, `31_leaving_cover`; the briefing's people: `08_briefing_dan`,
`09_briefing_team`, `10_briefing_jake`; the first soldier: `22_enemy_scene`, `30_soldier_killed`.

## 3. Opponents
| Opponent | Where | Behaviour | Shots |
|---|---|---|---|
| Soldier in camouflage | from stage 1 (verified) | stands behind crates and fires over them; 50 life on Normal, five handgun body hits (verified, RAM) | `sys_cover_wall`, `sys_cover_target`, `act_handgun_hit`, `act_enemy_hit_flash`, `act_enemy_down` |
| Soldier in black | stage 1, behind the first containers (verified) | comes to close range and kills in seconds (verified once: life 100 to 0 in about three seconds; how is not established) | set `start`: `32_soldier_ambush` |
| Factory soldiers | stages 17, 22 (verified) | hold positions behind crates and below stairs (verified) | `env_factory_wall_yard`, `enemy_soldier_crates_stage17`, `enemy_soldier_stairs_stage22` |
| Masked soldiers | stage 27 (verified) | come in pairs to arm's length (verified) | `env_center_light_hall`, `enemy_masked_pair_stage27` |
| Boss, stage 4 | MAIN OFFICE lobby (verified) | carries a shotgun, closes in and fires at the pillar Jean-Luc stands behind; BOSS bar 130, 15 per handgun hit; his blast took 8 (verified, RAM) | `boss_stage04_shotgun`, `act_cover_boss_fires`, `act_cover_trade_fire` |
| Boss, stage 12 | pillared hall (verified) | keeps his distance at the far door and throws explosives that burst on the pillars (verified) | `boss_stage12_hall`, `boss_stage12_target`, `act_cover_explosions`, `act_lean_left_blast` |
| Boss, stage 16 | FACTORY (verified) | in orange with a heavy weapon; bursts of flame (verified) | `boss_stage16_flames`, `boss_stage16_target` |
| Boss, stage 26 | CONTROL CENTER (verified) | fires from a doorway (verified) | `boss_stage26` |
| Dan, stage 31, first fight | room of world-map screens (verified) | the team's own leader, behind a crate (verified: the scene that follows the fight names him; the fight itself was ended by a memory change, not played). Beaten, he lies wounded and explains himself: half Saroczian, a former Navy SEAL (verified) | `boss_stage31_target`, `cutscene_dan_falls_stage31`, `cutscene_dan_saroczian_stage31` |
| Cecile, stage 31, second fight | the same control room, right after Dan's scene (verified) | in a red coat behind consoles and crates, far across the room, BOSS bar full again (verified); falls with "Impossible! I... I am invincible!" (verified, fight ended by a memory change). Whether she is the last opponent of the game is not verified: the ending was not reached | `boss_stage31_cecile`, `cutscene_cecile_falls_stage31` |

Names in the game's text and the source (Wikipedia): the Crying Lions under Colonel Kenneth Coleman,
Cecile, Deathmask, Lila (speaks before the stage 4 fight: verified, `cutscene_lila_stage4`). Stage 31
holds Dan and then Cecile (verified by their scenes); which names belong to stages 4, 12, 16 and 26 is not
established here beyond Lila's scene before stage 4.

## 4. Weapons
| Weapon | Ammunition | Notes | Status | Shots |
|---|---|---|---|---|
| HANDGUN | unlimited, clip of 8, .45ACP | carried from the start; 10 per body hit | verified (WEAPON screen, RAM) | `pause_weapon`, `sys_aim_laser`, `act_cover_muzzle_flash`, `act_handgun_hit` |
| Sub-machine gun ("A MACHINE GUN") | magazines | second slot; "the longest range" per Steve; 8 per round | verified in Max Power (RAM); quote: game text | `act_smg_fire` |
| Shotgun ("A SHOT GUN") | shells, drawn as red cartridges | third slot; "if you want power"; 20 per blast | verified in Max Power (RAM) | `act_shotgun_fire` |
| ROCKET LAUNCHER | four tubes | first-person aim; in hand from the start in Max Power | verified in Max Power | `extra_max_power_rocket_launcher`, `act_rocket_aim`, `act_rocket_blast` |
| HANDGUN WITH SILENCER | - | found later | game text | - |
| CUSTOM PARTS FOR HAND GUN | - | an upgrade pickup | game text | - |
Calibers named in the game's text: .380ACP, 12GA, 9mmx19, .45ACP.

## 5. Items
All from the game's text; none picked up. The ITEM screen is empty at the start (`pause_item`).
| Item | Use |
|---|---|
| MEDICAL KIT | restores life; refused when not needed; using none earns a stage bonus |
| MAGAZINE, SHOTGUN SHELLS | ammunition; a carrying limit applies |
| AMMUNITION POUCH | "YOU CAN CARRY MORE AMMUNITION NOW." |
| KEY, CARD KEY | open locked doors (card readers are seen at doors: `env_office_corridor_shutter`, `env_office_door_stage13`) |
| C4 EXPLOSIVES | placed and detonated by the player |
| BOMB DETECTOR | goes off near a bomb; five bombs are defused in one part of the mission |
| FLASHLIGHT | for a section where "THE POWER IS OUT" (inferred from the two lines) |

## 6. People
| Person | Role | Shots |
|---|---|---|
| Jean-Luc Cougar | the player; age 27, 172 lbs, 5'10" (verified, TEAM screen) | `pause_team`, `hud_stage1` |
| Dan (Danniel Stewart) | team leader, gives the briefing; MISSING during the mission; in stage 31 he turns out to be on the other side, fights Jean-Luc and dies explaining why (verified) | `intro_briefing`, `pause_team_dan`, `cutscene_dan_stage31`, `cutscene_dan_why_stage31`, `cutscene_dan_last_words_stage31`, `cutscene_too_late_stage31` |
| Jake | explains the GULF satellite in the briefing (verified) | `intro_gulf_satellite`, `intro_take_back` |
| Steve | the tutorial's instructor (verified) | `dialogue_steve_tutorial`, `tut_shoot` |
| Lisa (Lisa Roberts) | MISSING at the start; meets Jean-Luc in stage 8 (verified) | `pause_team_lisa`, `dialogue_lisa_stage8` |
| Mike, Tom, Law, Matt, Keith | the rest of the team on the TEAM screen (verified); team members meet Jean-Luc at the start of stage 13 | `intro_scat_team`, `cutscene_team_stage13` |
| Lila | enemy officer, speaks before the stage 4 fight (verified) | `cutscene_lila_stage4` |
| Cecile | enemy officer, speaks in stage 30 and fights in stage 31 (verified). In a second version of her stage 31 entrance she says the satellite is already "space junk" after its third blast (verified; shown here by setting a story marker in memory, so when the game itself picks this version is inferred: a slow mission) | `cutscene_cecile_stage30`, `cutscene_stage30_red_coat`, `cutscene_cecile_found_stage31`, `cutscene_cecile_space_junk_stage31`, `cutscene_cecile_ruin_stage31` |
| The advisor and the Secretary | a government scene in stage 30 (verified) | `cutscene_advisor_stage30` |
| Soldiers of the Crying Lions | the garrison (verified; name: source) | `cutscene_center_stage24` |

## 7. Modes and versus rule sets
| Mode | What it is | Shots |
|---|---|---|
| TUTORIAL | Steve's lessons, each waiting for the action | `tut_hold_weapon`, `tut_reload`, `tut_wall_lesson` |
| STORY | the mission, stages 1-31 | `hud_stage1` |
| TRIAL (unlocked) | any stage alone, for points | `menu_trial_stage_select` |
| MAX POWER (unlocked) | the story with every weapon in hand | `extra_max_power_rocket_launcher` |
| SUDDEN DEATH (unlocked) | listed in the mode menu (verified); not played | `menu_modes_unlocked` |
| VERSUS | 2 to 4 players, split screen | `extra_versus_split_screen`, `extra_versus_three_players` |
| Button codes | Big Head (verified) | `extra_big_head` |

Versus rule sets from the game's own rule pages (verified for the first three, game text for the rest):
| Rule set | Goal | Shots |
|---|---|---|
| DEATH MATCH | shoot everyone else, pick up weapons lying around, be the last one standing | `versus_mode_death_match` |
| LETHAL TAG | hold the white cube: touching it gives command, shooting its holder takes it; 7 points win | `versus_mode_lethal_tag` |
| CUBE HUNT | collect all 7 coloured cubes by touch; each hit taken loses one | `versus_mode_cube_hunt` |
| QUICK DRAW | shoot 7 cubes in order as fast as possible, without auto-targeting | - |
| TEAM BATTLE | team death match: take out all 3 members of the other team | - |
| POINT MATCH | damage dealt scores points, bonus for a knock-out; first to the target wins | - |
Time limits 1, 2, 3, 5 minutes or none (verified, `versus_time`). Characters: the grid with everything
unlocked (`versus_character_select`); Leon is one of the unlockable fighters (verified,
`versus_character_leon`); bosses become selectable as they are beaten (source).

## Open questions
- Stage by stage: goal, enemies, items, boss names.
- The ending and the credits (staff names are in the cartridge's text: game text); what follows Cecile's fall in real play.
- Items and the two late weapons as picked up.
- The versus roster by name.
