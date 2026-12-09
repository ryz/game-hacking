# WinBack: Covert Operations - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. The same shots also appear in [systems.md](systems.md) and
[content.md](content.md); overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py n64/winback`.

Facts carry a confidence tag as everywhere in this folder. A judgement is written as **Observation:** with
the reason, never as a fact. Shots are ids of the set `main` (`../shots/main/index.md`).

## 1. Conventions
- **Input:** one controller per player. Menus: stick or D-pad moves a highlighted bar, A or Start confirms, B
  goes back; lists wrap around (verified on the mode menu, OPTION and Trial). Play uses the stick, A, B, Z, R,
  the four C buttons and Start; L is unused unless a code is active (verified for L; [systems.md](systems.md)).
- **Layout:** play fills the screen with three permanent elements at the bottom: magazine (a stack of
  cartridges) and weapon icon with a spare count at the left, LIFE bar at the right (verified, `hud_stage1`).
  A boss adds a BOSS bar at the top left (verified, `boss_stage12_hall`). Menus are dark panels with a red
  title bar on top and teal list buttons (verified, `option_top`).
- **Text:** capitals throughout; slanted white type for dialogue with the speaker's name in yellow above it
  (verified: Steve, Dan, Jake, Lisa, Lila, Cecile); button names in the tutorial are drawn as coloured button
  icons inside the sentence (verified, `tut_shoot`); embossed metal buttons in menus; the selected entry is
  brighter (verified).
- **Camera:** behind Jean-Luc while he runs or aims. When he takes cover it turns to face him, so the player
  sees past him to both sides of what he hides behind (verified, `sys_cover_wall`, `act_cover_boss_fires`,
  `act_cover_explosions`); C-Left / C-Right swing it along the wall (verified, `sys_cover_camera`); when he
  leans out it returns behind his shoulder (verified, `sys_lean_left`, `sys_lean_right`).
- **Feedback:** the life bar turns from green to yellow and red as it empties (verified, `act_under_fire`);
  aiming shows a red laser dot (`sys_aim_laser`), a green cross-hair on a targeted enemy (`sys_cover_target`),
  a spark where a shot lands (`act_handgun_hit`), a red cursor on destructible objects (game text) and blue
  corner brackets on things A can use (verified, `sys_blue_cursor`). Scenes are letterboxed and hide the HUD
  (verified, `cutscene_lila_stage4`).
- **State visibility:** always: rounds in the magazine, weapon, life. On the pause screen: play time, area
  name, map, weapons with counts, items, team status (verified).
- **Help and onboarding:** a full spoken-text tutorial mode that waits for each action (verified, four
  lessons); each versus rule set has a bullet-point rule page beside the list (verified,
  `versus_mode_death_match`); the CONTROLLER screen draws the button layout (verified, `option_controller`).

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Koei logo, Omega Force logo | transition | power-on -> intro film | credits | "KOEI PRESENTS", "Produced by Omega Force" (verified) | Start skips | - | `boot_koei`, `boot_omega_force` | - |
| Intro film | transition | logos -> title | sets the scene | the satellite over Earth (verified) | Start skips | - | `intro_satellite` | - |
| Title | screen | film -> mode menu; idle -> attract demo | start | logo, portrait, PRESS START, copyright (verified) | Start; button codes | codes answer with a gunshot (source; no sound here) | `title_screen` | **Observation:** it times out after a few seconds, which leaves little time for a ten-button code. |
| Attract demo | transition | idle title -> title | shows play | recorded stage play with the HUD (verified) | Start returns | - | `title_attract_demo` | - |
| Pak message | message | Start on the title -> mode menu | tells that settings were read | "SYSTEM DATA ON CONTROLLER PAK 1 HAS BEEN LOADED." over the dimmed title (verified) | timed | without a Pak: "YOU CANNOT SAVE DATA WITHOUT A CONTROLLER PAK. START GAME WITHOUT CONTROLLER PAK ANYWAY? YES / NO" (verified by the coordinator) | set `start`: `05_pak_message` (the no-Pak prompt needs another controller setup: no shot) | - |
| Mode menu | menu | title -> each mode | choose a mode | three entries visible of TUTORIAL / STORY / VERSUS / OPTION, plus TRIAL / MAX POWER / SUDDEN DEATH when unlocked (verified) | up/down, A/Start, B | - | `menu_modes`, `menu_modes_unlocked` | **Observation:** only three entries show at a time, so OPTION and unlocked modes are out of sight until scrolled. |
| LOAD GAME / NEW GAME | menu | STORY when a story save exists | continue or restart | two entries in place of the mode list (verified) | A, B | "WINBACK GAME DATA NOT FOUND. INSERT ORIGINAL CONTROLLER PAK." with OK when nothing can be loaded (verified wording, scout) | `menu_story_load_new` | - |
| FILE SELECT (load) | list | LOAD GAME -> the saved stage | pick a file | CONTROLLER PAK 1, ten rows: number, STAGE, difficulty, clock; empty rows NO DATA (verified) | up/down, A, B | - | `save_load_file_list` | - |
| Briefing and landing scenes | transition | NEW GAME -> stage 1 | story setup | helicopter "OVER WESTHAM MOUNTAINS", the team, briefing dialogue, the jump over the fence (verified); "GO INTO MISSION !" (verified in a preview) | Start skips each | - | `intro_helicopter`, `intro_scat_team`, `intro_briefing`, `intro_gulf_satellite`, `intro_take_back`, `intro_landing` | - |
| Play view | screen | stage start | the game | third-person view behind Jean-Luc (verified) | all play controls | see Conventions | `hud_stage1`, `env_outer_ground_yard` | - |
| Rocket launcher view | screen | R with the rocket launcher | aim the launcher | first-person view over the tube, red dot (verified) | stick, A | a yellow blast and smoke fill the view (verified) | `act_rocket_aim`, `act_rocket_blast` | - |
| Magazine and weapon | hud element | play view | ammunition | one cartridge per round, weapon icon, spare count or infinity sign; red shells for the shotgun, four tubes for the rocket launcher (verified) | - | empties per shot, refills on reload (verified) | `hud_stage1`, `sys_reload`, `act_shotgun_fire` | - |
| LIFE bar | hud element | play view | health | green bar, yellow and red when low (verified) | - | - | `hud_stage1`, `act_under_fire` | - |
| BOSS bar | hud element | boss stages | the boss's health | label BOSS and a yellow bar at the top left (verified) | - | shortens with each hit (verified in a preview) | `boss_stage04_shotgun`, `boss_stage26` | - |
| Target marks | hud element | R held, or C-Down | who is aimed at | green cross-hair with a small bar above the enemy (verified) | - | - | `sys_cover_target`, `sys_lean_right`, `sys_lock_on`, `enemy_soldier_crates_stage17` | - |
| Blue cursor | hud element | near usable things | what A will act on | four blue corner brackets (verified) | A | - | `sys_blue_cursor`, `env_factory_catwalk`, `env_factory_cage_lift` | - |
| Scene dialogue | message | scripted points | story | speaker name, up to three lines (verified) | A advances in the tutorial (verified); timed in films | - | `dialogue_steve_tutorial`, `dialogue_lisa_stage8`, `cutscene_cecile_stage30`, `cutscene_dan_stage31`, `cutscene_advisor_stage30` | - |
| Tutorial lesson line | message | Tutorial | says what to press | Steve's line with button icons; stays until the action is done, then praise (verified) | the named button | "THAT'S GOOD, JEAN-LUC. YOU'RE DOING WELL." (verified) | `tut_hold_weapon`, `tut_shoot`, `tut_reload`, `tut_auto_reload`, `tut_wall_lesson` | - |
| Pause menu | menu | Start in play | status and settings | MAP / WEAPON / ITEM / TEAM / CONFIG / EXIT; clock (verified) | up/down, A, B | - | `pause_menu_map` | - |
| MAP | screen | pause | orientation | yellow wireframe of the area, position with view cone, a red dot, area name (verified) | - | - | `pause_menu_map`, `map_factory_area`, `pause_map_after_load` | **Observation:** each stage draws only its own stretch of the area, so the map is small at the start of a stage. |
| WEAPON | screen | pause | weapons carried | slots with counts, a turning model, name, caliber, capacity (verified) | up/down | - | `pause_weapon` | - |
| ITEM | screen | pause | items carried | empty slots at the start (verified); "USE?" prompt (game text) | up/down, A | "MEDICAL KIT IS NOT NEEDED AT THIS TIME." (game text) | `pause_item` | - |
| TEAM | screen | pause | who is alive | ten names with a status light, portrait, ALIVE or MISSING, age, weight, height (verified) | up/down | - | `pause_team`, `pause_team_dan`, `pause_team_lisa` | - |
| CONFIG | menu | pause | settings in play | CONTROLLER / SOUND / QUIT GAME / EXIT; QUIT GAME asks YES / NO with NO preselected (verified) | A, B | - | `pause_config`, `pause_quit_game` | - |
| Stage clear | screen | end of a stage | score | STAGE-NN CLEAR and the difficulty, clock, TOTAL DAMAGE, ENEMIES KILLED, LETHAL HITS with points, three bonuses, STAGE POINTS, TOTAL POINTS over the S.C.A.T. emblem (verified); in Trial the last line reads TOTAL BEST POINTS and no SAVE? follows (verified) | A | - | `stage_clear_results`, `stage_clear_stage31`, `stage_clear_trial` | - |
| SAVE? | prompt | stage clear -> file list or next stage | save progress | a small YES / NO box over the results, YES preselected (verified) | up/down, A | - | `save_prompt` | - |
| FILE SELECT (save) | list | SAVE? YES -> next stage | pick a file | CONTROLLER PAK 1, ten numbered rows, NO DATA when empty (verified); OVERWRITE? for a used row (game text) | up/down, A, B | the screen goes black for some seconds while writing, then the next stage's scene starts (verified); "GAME SAVED." exists in the text but was not shown here | `save_file_list` | **Observation:** nothing on screen confirms the write. |
| Death and game over | transition, prompt | life gone -> stage restart or title | recover | a scene of Jean-Luc down, red "OPERATION WINBACK ABORTED...", blue CONTINUE? with an orange countdown (verified); RETRY / CONTINUE / QUIT (game text, not seen) | Start continues | the count runs 20 to 00, then the title (verified) | `gameover_death_scene`, `gameover_aborted`, `gameover_continue` | - |
| Trial stage select | menu | TRIAL | pick a stage | areas at the left, that area's stages with best points and time at the right, difficulty in the title bar (verified); a cleared stage's row shows its points and time, "STAGE-04 766PTS. 00:02:38" (verified) | up/down, A, B | - | `menu_trial_stage_select`, `menu_trial_record` | - |
| Player count | menu | VERSUS | how many play | 2 PLAYER / 3 PLAYER / 4 PLAYER in place of the mode list (verified) | up/down, A, B | - | `versus_players` | - |
| VERSUS setup | menu | player count -> match | set up a match | MODE, STAGE, TIME with their values, CHARACTER, portraits of the players, CONTROLLER, QUIT, START (verified) | up/down, A opens a value list | - | `menu_versus_setup` | - |
| MODE list | list | VERSUS setup | choose the rules | five rule sets (two-player list) with the rules of the highlighted one below (verified) | up/down, A | - | `versus_mode_death_match`, `versus_mode_lethal_tag`, `versus_mode_cube_hunt` | - |
| STAGE list | list | VERSUS setup | choose the arena | RANDOM, GROUND-1/2, OFFICE-1/2, FACTORY-1/2/3, CENTER with a turning model of the arena, a "?" for RANDOM (verified) | up/down, A | - | `versus_stage_random`, `versus_stage_ground1` | - |
| TIME list | list | VERSUS setup | match length | 1 / 2 / 3 / 5 MIN / NO LIMIT as a drop-down beside the entry (verified) | up/down, A | - | `versus_time` | - |
| CHARACTER | screen | VERSUS setup | pick a fighter | two large figures with name plates over team emblems, a grid of portraits with 1P and 2P markers, "?" boxes at the corners (verified) | stick, A | the figure and emblem change with the cursor (verified: Leon over a lion emblem) | `versus_character_select`, `versus_character_leon` | - |
| Versus play | screen | START | the match | split screen, one view per player with its own magazine and LIFE; with three players the fourth quarter shows the arena (verified) | play controls | - | `extra_versus_split_screen`, `extra_versus_three_players` | - |
| OPTION | menu | mode menu | settings | GAME CONFIG / SOUND / CONTROLLER / RECORD / CONTROLLER PAK / EXIT (verified) | A, B | - | `option_top` | - |
| GAME CONFIG | menu | OPTION | difficulty | STORY MODE with its value (verified) | A changes | - | `option_game_config` | - |
| SOUND | menu | OPTION, pause CONFIG | audio | BGM VOLUME and SE VOLUME bars, SOUND TYPE (verified) | left/right (inferred) | - | `option_sound` | - |
| CONTROLLER | menu | OPTION, pause CONFIG | controls per player | 1P-4P; SIGHT CTRL, SIGHT SPD, CAMERA CTRL, CAMERA PAN, BUTTON TYPE; a pad drawing labelled CAPTURE, RELOAD, FIRE (verified) | A changes | - | `option_controller` | - |
| RECORD | screen | OPTION | best results | EASY / NORMAL / HARD: total score, game time (verified, all zero) | B | - | `option_record` | - |
| CONTROLLER PAK | menu | OPTION | save or load settings and unlocks | LOAD / SAVE / EXIT, then a list of Pak 1-4 with CANCEL (verified) | A | returns to the menu after saving (verified); "CONTROLLER PAK ERROR" exists in the text | `option_controller_pak`, `option_pak_load_select` | - |

## 3. Screen flow
```
power-on -> Koei -> Omega Force -> intro film -> TITLE (PRESS START) <-> attract demo
TITLE --Start--> [Pak message] -> MODE MENU
  TUTORIAL -> Steve's lessons -> training run -> duel -> mode menu
  STORY -> (LOAD GAME -> FILE SELECT | NEW GAME when a save exists) -> briefing -> landing -> STAGE 1 ... 31
            stage: play <-> PAUSE (MAP, WEAPON, ITEM, TEAM, CONFIG)
            death -> scene -> OPERATION WINBACK ABORTED -> CONTINUE? 20..00 --Start--> stage again | title
            stage end -> STAGE CLEAR -> SAVE? -> FILE SELECT -> next stage
  TRIAL (unlocked) -> area -> stage -> play -> STAGE CLEAR (best points)
  MAX POWER, SUDDEN DEATH (unlocked) -> as STORY
  VERSUS -> 2 / 3 / 4 PLAYER -> setup (MODE, STAGE, TIME, CHARACTER, CONTROLLER) -> match -> RESULT
  OPTION -> GAME CONFIG | SOUND | CONTROLLER | RECORD | CONTROLLER PAK
```
(verified except the tutorial's later parts, the ending and the versus RESULT screen)

The same flow as a new player meets it, in play order, is the set `start` (`../shots/start/index.md`): title
`04_title`, Pak message `05_pak_message`, mode menu `06_mode_menu`, first control `12_first_control`, the four
pause screens `17_pause_map`, `18_pause_weapon`, `19_pause_item`, `20_pause_team`, target marks `25_lean_out`,
and the game-over chain `34_operation_aborted`, `35_continue`, `36_restart`.

## 4. Elements in detail
Play view at the start of stage 1 (verified, `hud_stage1`): magazine stack bottom left, eight cartridges for
the handgun, one removed per shot; next to it the weapon icon and under it the spare count in green (an
infinity sign for the handgun). LIFE with its bar bottom right. With R held a thin red laser line runs from
the weapon to a red dot; on an enemy in view a green cross-hair marks the target (`sys_cover_target`). A shot shows as a yellow flash
at the muzzle for a frame or two, then grey smoke (`act_cover_muzzle_flash`, `act_shotgun_fire`,
`act_cover_trade_fire`).

Stage clear (verified, `stage_clear_results`): title bar "STAGE-04 CLEAR -NORMAL-", the clock in large teal
digits, a POINT column at the right; three counted lines (TOTAL DAMAGE, ENEMIES KILLED, LETHAL HITS), three
bonus lines, then STAGE POINTS and TOTAL POINTS in large orange digits. The SAVE? box opens in the middle of
it and covers part of the bonus lines (`save_prompt`).

## Open questions
- RETRY / CONTINUE / QUIT, OVERWRITE? and GAME SAVED. as drawn (only their text is known).
- The ending, the credits and the MISSION COMPLETE screen with TOTAL SCORE and GAME TIME (game text): not reached.
- How SOUND and CONTROLLER values are changed (left/right or A), and BUTTON TYPE B-D layouts.
- The versus RESULT screen; the QUICK DRAW, TEAM BATTLE and POINT MATCH rule pages.
