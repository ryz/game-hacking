# WinBack: Covert Operations - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. The same shots
also appear in [interface.md](interface.md) and [content.md](content.md); overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py n64/winback`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
Shots are ids of the set `main` (`../shots/main/index.md`) unless a set is named.

## 1. Core loop
Move to cover, look, lean out, shoot, drop back, reload; then advance to the next piece of cover (verified for
the first fight of stage 1: `sys_cover_wall`, `sys_lean_left`, `act_cover_muzzle_flash`, `act_handgun_hit`,
`act_enemy_down`; step by step in set `seq-cover`). A soldier who is hit
leaves his cover and runs to another, so the second and third volleys are fired at a moving target (verified,
set `start` shots `27_target_moves`, `29_third_volley`). Walking into the open ends quickly: a soldier in black
waits past the first crates: Jean-Luc's life went from full to nothing within three seconds of meeting him
(RAM; set `start` `32_soldier_ambush`, `33_killed`). Between fights: find the key, card key or switch that opens the way, avoid or switch off laser
traps, pick up magazines, shells and medical kits (game text). Some stages are a single fight against a boss
with its own bar (verified: stages 4, 12, 16, 26, 31). A stage ends with a score screen and the question
SAVE? (verified after the stage 4 boss: `stage_clear_results`, `save_prompt`); the mission clock keeps running
across stages and decides the ending (source: Wikipedia).

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Move | Runs where the stick points, relative to the camera, which swings behind him (verified) | stick | - | - | `env_outer_ground_yard`, `hud_stage1` | shown |
| Player verbs | Raise weapon and aim | Holding R raises the weapon with a laser sight; an enemy in view is marked with a green cross-hair; he stands still meanwhile (verified raise, sight and mark; standing still: source) | R + stick | - | - | `sys_aim_laser`, `tut_hold_weapon` | shown |
| Player verbs | Fire | A while R is held; an empty weapon reloads instead (verified both: the tutorial says so and the clip refills) | R + A | handgun clip 8 (verified); the muzzle flash shows on the 6th frame after A goes down, the spark on the target about 4 frames later (verified, frame by frame) | - | `tut_shoot`, `tut_auto_reload`, `act_cover_muzzle_flash`, `act_handgun_hit` | shown |
| Player verbs | Reload | B drops the magazine and loads a new one, also in cover and kneeling (verified) | B | with rounds left the clip reads 9 afterwards: eight and the one in the chamber (RAM) | - | `sys_reload`, `sys_reload_cover`, `tut_reload` | shown |
| Player verbs | Back to the wall | A near a wall or pillar puts his back flat to it with the weapon up at his chest, and the camera turns to show him from the front; the stick slides along it to the corner; C-Left / C-Right swing the camera; A leaves (verified by hand at the container of stage 1 and at pillars in stages 4 and 12) | A, stick, C-Left / C-Right | - | - | `tut_wall_lesson`, `sys_cover_wall`, `sys_cover_camera` | shown |
| Player verbs | Lean out | At a corner, holding R first marks the enemy while his back is still to the wall, then he steps out sideways and aims and the camera goes behind his shoulder; releasing returns (verified at a left and a right corner) | R, release | mark after about 6 frames, step out after about 16, back in cover about 25 after release (verified, frame by frame) | - | `sys_cover_target`, `sys_lean_left`, `sys_lean_right`, `act_lean_left_blast` | shown |
| Player verbs | Kneel in cover, low cover | Holding Z in cover kneels with his back to the wall, releasing stands. An object lower than he is (a crate) takes no wall pose: A does nothing there; Z crouches behind it and R stands him up to aim over it (verified; for the crate his position was forced) | Z, R | - | - | `sys_cover_crouch`, `sys_cover_low`, `sys_aim_over_low` | shown |
| Player verbs | Crouch and roll | Z crouches; A while moving forward in a crouch rolls (verified both) | Z, A | - | - | `sys_crouch`, `sys_roll` | shown |
| Player verbs | Hand-to-hand | A in front of an enemy kicks, behind him strikes with the gun butt (game text); from behind it kills at once (source) | A | - | - | - (not tried: needs an enemy within reach who does not strike first) | described |
| Player verbs | Change weapon | C-Up takes the next weapon carried: handgun, sub-machine gun, shotgun, rocket launcher in MAX POWER (verified) | C-Up | - | - | `act_smg_fire`, `act_shotgun_fire`, `act_rocket_aim` | shown |
| Player verbs | Camera | C-Left / C-Right pan; twice quickly returns behind him (pan verified; return: game text) | C-Left, C-Right | - | - | `env_outer_ground_yard` (after a pan) | shown |
| Player verbs | Lock on | C-Down locks the camera on an enemy in sight and marks him; C-Left / C-Right change target (lock verified; change: game text) | C-Down | - | - | `sys_lock_on` | shown |
| Player verbs | Use | A at a blue cursor opens doors, picks up items, works switches, climbs ladders (cursor verified in stages 15, 18, 19; the action: game text, A from a few steps away did nothing) | A | - | - | `sys_blue_cursor`, `env_factory_cage_lift`, `title_attract_demo` | shown |
| Player verbs | C4 | Set a charge and detonate it; a set charge can be picked up again (game text) | the control the tutorial names, A | - | - | - (no C4 carried in any stage start reached) | described |
| Player verbs | Pause | Start opens MAP / WEAPON / ITEM / TEAM / CONFIG / EXIT (verified) | Start | - | [interface.md](interface.md) | `pause_menu_map`, `pause_config` | shown |
| Characters and progression | Jean-Luc Cougar | The only playable story character; no statistics or levels (verified: TEAM screen shows age, weight, height only) | - | age 27 (verified) | - | `pause_team` | shown |
| Characters and progression | The team | Ten S.C.A.T. members each with a status on the TEAM screen: Jean-Luc ALIVE, the others MISSING at the start of stage 1 (verified) | - | 10 (verified) | [content.md](content.md) | `pause_team`, `pause_team_dan`, `pause_team_lisa` | shown |
| Resources and economy | Life | One bar; damage empties it and turns it yellow, then red; medical kits and some places restore it ("HEALTH RESTORED.") (bar verified; restore: game text) | - | 100 at full; one rifle hit took 16 (RAM) | - | `hud_stage1`, `act_under_fire` | shown |
| Resources and economy | Ammunition | Handgun unlimited; sub-machine gun magazines and shotgun shells are found; both weapons are listed from the start with nothing loaded (verified: "0/1", "0/8") | - | sub-machine gun clip 30, shotgun 8 shells (verified, MAX POWER HUD and WEAPON screen) | - | `pause_weapon`, `act_shotgun_fire` | shown |
| Resources and economy | Time | A mission clock on the pause screen, the stage-clear screen and each save file (verified); it selects the ending (source) | - | - | - | `pause_menu_map`, `stage_clear_results`, `save_load_file_list` | shown |
| Conflict | Damage | A body hit with the handgun takes 10 from a soldier's life, a sub-machine gun round 8, a shotgun blast 20 (RAM, first soldier of stage 1); a soldier's third volley killed him from 40, so some hits count far more (RAM; lethal hits are counted on the stage-clear screen) | aim | soldier life 35 to 70, first soldier 50 (RAM) | - | `act_handgun_hit`, `act_enemy_hit_flash`, `act_enemy_down` | shown |
| Conflict | Cover under fire | What he stands behind stops fire: the stage 12 boss's grenades burst on both edges of his pillar and his life stays full; leaning out exposes him: in the stage 4 lobby his shot and the boss's shotgun blast landed together (verified, RAM) | - | behind the pillar life stays 100 while the blasts burn on both sides; leaning out: life 100 to 92, BOSS bar 130 to 115 (RAM) | - | `act_cover_explosions`, `act_cover_boss_fires`, `act_cover_trade_fire` | shown |
| Conflict | Hit zones | Limb, body and head hits differ; marked blue, green and red (source: Wikipedia) | aim | - | - | - (hit colour not isolated in a frame) | described |
| Conflict | Destructible objects | A red cursor when aiming means the object can be destroyed; some explode (game text) | aim, fire | - | - | - (none met) | described |
| Opponents | Soldiers | Crying Lions soldiers take cover behind crates, lean out to fire, run to new cover when hit, and close in (verified) | - | - | [content.md](content.md) | `sys_cover_wall`, `enemy_soldier_crates_stage17`, `enemy_soldier_stairs_stage22`, `enemy_masked_pair_stage27` | shown |
| Opponents | Bosses | One named opponent with a BOSS bar at the top left; the stage ends when the bar is empty (verified, stage 4) | - | bar 130, a handgun hit takes 15 (RAM, stage 4) | [content.md](content.md) | `boss_stage04_shotgun`, `boss_stage12_hall`, `boss_stage12_target`, `boss_stage16_flames`, `boss_stage16_target`, `boss_stage26`, `boss_stage31_target` | shown |
| Items and equipment | Weapons | Handgun, sub-machine gun, shotgun, rocket launcher (verified in hand); silenced handgun, custom parts for the handgun (game text) | C-Up | handgun .45ACP capacity 8 (verified) | [content.md](content.md) | `pause_weapon`, `act_rocket_blast`, `extra_max_power_rocket_launcher` | shown |
| Items and equipment | Tools and keys | Medical kit, flashlight, C4 explosives, bomb detector, key, card key, ammunition pouch (game text); the ITEM screen is empty at the start (verified) | A to pick up; ITEM screen | - | [content.md](content.md) | `pause_item`, `env_office_courtyard` (a white case lies on the grass) | shown |
| Abilities and magic | none | - | - | - | - | - | - |
| World and navigation | Areas and stages | 31 stages in four areas; a stage is a stretch of a larger map, and several stages share one (verified: Trial menu; RAM) | - | 3 + 10 + 10 + 8 stages (verified) | [content.md](content.md) | `menu_trial_stage_select` | shown |
| World and navigation | Map | Pause MAP shows the area as a wireframe with his position, view cone and a red dot (verified; the dot lies where the next stage begins (RAM, stage 1), so it marks the way on (inferred)) | Start | - | - | `pause_menu_map`, `map_factory_area`, `pause_map_after_load` | shown |
| World and navigation | Doors, locks, elevators | Locked doors need a key or card key; card readers sit beside doors; some open from the other side only; elevators may be out of order (readers verified; rest: game text) | A | - | - | `env_office_corridor_shutter`, `env_office_door_stage13`, `env_center_steel_room` | shown |
| World and navigation | Laser traps | Touching a beam kills; go around or destroy the control panel (game text) | - | - | - | - (none reached) | described |
| World and navigation | Hidden rooms | Six numbered hidden rooms (game text: "HIDDEN ROOM #1" to "#6") | - | 6 (game text) | - | - (not found) | open |
| Goals and gating | Mission | Reach the control room and stop the satellite; on the way defuse five bombs (game text; goal: source) | - | 5 bombs (game text) | - | `intro_gulf_satellite`, `intro_take_back` | shown |
| Goals and gating | Stage exit | A stage ends at a fixed place or with its boss; in stage 1 the place was not found (see [findings.md](findings.md)); stage 31 has two boss fights in a row before its results (verified with forced fights) | - | - | - | `stage_clear_results`, `stage_clear_stage31` | shown |
| Goals and gating | Endings | Three, by the time taken (source: Wikipedia) | - | 3 | - | - (not reached) | open |
| Goals and gating | Unlocks | Finishing the game opens Trial, Max Power, Sudden Death and hidden versus characters (game text: "YOU MAY NOW USE ..."); the same by button codes on the title (verified) | - | three rows of ten roster boxes with all unlocked, two of them "?" (verified) | `../playbook.md` Shortcuts | `menu_modes_unlocked`, `versus_character_select` | shown |
| Chance | none seen | The first fight played out the same in every run (verified); nothing random is documented | - | - | - | - (nothing to show) | open |
| Failure and recovery | Death | Life gone: a short scene, "OPERATION WINBACK ABORTED...", then CONTINUE? with a countdown from 20; Start restarts the stage, letting it run out returns to the title (verified) | Start | 20 counts (verified) | - | `gameover_death_scene`, `gameover_aborted`, `gameover_continue` | shown |
| Saving and sessions | Story save | After the stage-clear screen: SAVE? YES / NO, then FILE SELECT with ten numbered files on the Pak (stage, difficulty, time); the next stage begins after the write; STORY then offers LOAD GAME / NEW GAME (verified) | A | 10 files; 9 Pak pages for everything (verified) | - | `save_prompt`, `save_file_list`, `menu_story_load_new`, `save_load_file_list` | shown |
| Saving and sessions | System data | Options, records and unlocks; loaded when Start is pressed on the title; saved by hand in OPTION > CONTROLLER PAK (verified) | - | - | - | `option_controller_pak`, `option_pak_load_select` | shown |
| Pacing and difficulty | Difficulty | STORY MODE EASY / NORMAL / HARD in OPTION > GAME CONFIG, records kept per setting (verified menus; effect unknown) | - | - | - | `option_game_config`, `option_record` | shown |
| Pacing and difficulty | Scoring | Per stage: points for little damage taken (300 with none), for enemies killed and lethal hits, 100 each for no damage, handgun only and no medical kit; stage points add to the total (verified, one screen; how damage lowers the 300: open) | - | 0 damage 300, 1 kill 166, bonuses 100 each, total 766 (verified) | - | `stage_clear_results` | shown |
| Pacing and difficulty | Tutorial | Steve teaches each verb in order and waits until it has been done: hold, shoot, reload, wall (verified so far); then more lessons, a training run and a duel with him (game text) | - | - | - | `dialogue_steve_tutorial`, `tut_hold_weapon`, `tut_shoot`, `tut_reload`, `tut_wall_lesson`, `extra_tutorial_training` | shown |
| Modes | Trial | Any stage alone, with best points and time per stage; its clear screen totals TOTAL BEST POINTS instead of TOTAL POINTS (verified, seen in a preview; no shot of the Trial form) | - | - | - | `menu_trial_stage_select` | shown |
| Modes | Max Power | The story with every weapon from the start and no ammunition count (verified: infinity signs on the WEAPON screen) | - | - | - | `extra_max_power_rocket_launcher`, `act_rocket_aim`, `act_rocket_blast` | shown |
| Modes | Sudden Death | One hit kills either side (source); entry verified, effect not | - | - | - | - (looks like the normal start) | open |
| Modes | Code extras | Button codes on the title: L restores life in play; Big Head mode (both verified) | codes | - | `../playbook.md` Shortcuts | `extra_big_head` | shown |
| Modes | Versus | Two to four players, split screen; DEATH MATCH, LETHAL TAG, CUBE HUNT, QUICK DRAW, TEAM BATTLE with a rule page each (verified); POINT MATCH (game text) | - | time 1 / 2 / 3 / 5 minutes or no limit (verified) | [content.md](content.md) | `versus_players`, `menu_versus_setup`, `versus_mode_death_match`, `versus_mode_lethal_tag`, `versus_mode_cube_hunt`, `versus_time`, `extra_versus_split_screen`, `extra_versus_three_players` | shown |

## 3. How the systems feed each other
- Cover decides fights: standing in the open with the weapon up means standing still under fire, so the map's
  walls and crates are the real resource (verified: `act_under_fire` in the open against `act_cover_explosions`
  behind a pillar).
- Speed against safety: the clock rewards moving on, the score rewards no damage and no medical kits, the
  handgun-only bonus rewards leaving the stronger weapons unused (verified bonuses, `stage_clear_results`).
- Pickups extend reach: magazines and shells let the stronger weapons be used, the pouch raises the cap (game text).
- Saving is tied to progress: it is offered only between stages, so a death costs the stage (verified:
  CONTINUE? restarts stage 1 from its first moment).

## 4. The first minutes, in play order (set `start`)
What a new player meets from power-on, played without aids on a Controller Pak that holds only the game's
empty note. Shots are ids of the set `start` (`../shots/start/index.md`). The set ends at the first death:
stage 1 was not cleared in the capture run, so the first save is not in it (the save screens are in `main`:
`stage_clear_results`, `save_prompt`, `save_file_list`).
| Step | What happens | Shots |
|---|---|---|
| Power-on | two logos and a film that Start skips (verified) | `01_koei`, `02_omega_force`, `03_intro_satellite` |
| Title | PRESS START; the Pak's settings are read; the mode menu opens on STORY (verified) | `04_title`, `05_pak_message`, `06_mode_menu` |
| Briefing | with no save on the Pak, STORY starts at once: helicopter, Dan's briefing, the team, Jake on the satellite, the jump over the fence (verified) | `07_briefing_helicopter`, `08_briefing_dan`, `09_briefing_team`, `10_briefing_jake`, `11_landing` |
| First control | Jean-Luc stands in the yard with a handgun and full life; nothing attacks, so the verbs can be tried: camera, weapon up, reload, crouch (verified) | `12_first_control`, `13_look_left`, `14_weapon_up`, `15_reload`, `16_crouch` |
| Pause | the map, the weapon, no items, the team (verified) | `17_pause_map`, `18_pause_weapon`, `19_pause_item`, `20_pause_team` |
| First enemy | running forward starts a scene: a soldier behind crates; the game itself puts Jean-Luc's back to the container, which teaches cover without a word (verified) | `21_run_forward`, `22_enemy_scene`, `23_back_to_container` |
| First fight | slide to the corner, lean out with R, fire, let go to drop back; the soldier falls to the fifth hit, here after three volleys of two (verified) | `24_slide_to_corner`, `25_lean_out`, `26_first_shot`, `27_target_moves`, `28_back_in_cover`, `29_third_volley`, `30_soldier_killed` |
| First death | leaving cover and walking on, a soldier in black appears at arm's length and Jean-Luc is dead within seconds (verified) | `31_leaving_cover`, `32_soldier_ambush`, `33_killed` |
| Game over | OPERATION WINBACK ABORTED, CONTINUE? with its countdown; Start puts him back at the start of the stage (verified) | `34_operation_aborted`, `35_continue`, `36_restart` |

**Observation:** the first three minutes hold no text tutorial inside the story; the lesson is the scripted
scene and the punishment for walking on in the open. The separate TUTORIAL mode carries the explanations.

## Open questions
- Damage per hit zone; what makes a hit lethal.
- Where stage 1 ends and what the other stage exits look like.
- What starts the ending: after the forced STAGE-31 CLEAR and SAVE? the screen stays black while Jean-Luc can
  still be moved (see [findings.md](findings.md)); how a mission's speed picks one of the three endings.
- What the three difficulty settings and Sudden Death change.
- Which stages hold bombs and hidden rooms; the bosses' names.
