# WinBack: Covert Operations - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. The same shots
also appear in [interface.md](interface.md) and [content.md](content.md); overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py n64/winback`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
No set exists yet (scout stage, 2026-12-08): every row is `described` and its Shots cell names the planned id.

## 1. Core loop
Move to cover, look, lean out, shoot, drop back, reload; then advance to the next piece of cover (verified for
the first fight of stage 1). Between fights: find the key, card key or switch that opens the way, avoid or
switch off laser traps, pick up magazines, shells and medical kits (game text). A stage ends at its exit with
a score screen and a chance to save (game text); the mission clock keeps running across stages and decides
the ending (source: Wikipedia).

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Move | Runs where the stick points, relative to the camera, which swings behind him (verified, `start`) | stick | - | - | `env_outer_ground_yard` | described |
| Player verbs | Raise weapon and aim | Holding R raises the weapon with a laser sight; the stick aims; he stands still meanwhile (verified raise and sight; standing still: source) | R + stick | - | - | `sys_aim_laser` | described |
| Player verbs | Fire | A while R is held; an empty weapon reloads instead (verified fire; reload rule: game text) | R + A | handgun clip 8 (verified) | - | `sys_fire_lock_on` | described |
| Player verbs | Reload | B drops the magazine and loads a new one (verified) | B | - | - | `sys_reload` | described |
| Player verbs | Back to the wall | A near a wall puts his back to it; the stick slides along it; A leaves (game text; sliding verified) | A, stick | - | - | `sys_wall_cover` | described |
| Player verbs | Lean out | At a corner, holding R steps out and aims; releasing returns, unless he stepped out too far (verified; "too far": game text) | R, release | - | - | `sys_lean_out_fire` | described |
| Player verbs | Crouch and roll | Z crouches; A while moving forward in a crouch rolls (crouch verified; roll: game text) | Z, A | - | - | `sys_crouch`, `sys_roll` | described |
| Player verbs | Hand-to-hand | A in front of an enemy kicks, behind him strikes with the gun butt (game text); from behind it kills at once (source) | A | - | - | `sys_melee_kick` | described |
| Player verbs | Change weapon | C-Up takes the next weapon carried (verified) | C-Up | - | - | action shots per weapon | described |
| Player verbs | Camera | C-Left / C-Right pan; twice quickly returns behind him (pan verified; return: game text) | C-Left, C-Right | - | - | - (camera only) | described |
| Player verbs | Lock on | C-Down locks the camera on an enemy in sight; C-Left / C-Right change target (game text) | C-Down | - | - | `sys_fire_lock_on` | described |
| Player verbs | Use | A at a blue cursor opens doors, picks up items, works switches, climbs ladders (game text) | A | - | - | `sys_door_blue_cursor` | described |
| Player verbs | C4 | Set a charge and detonate it; a set charge can be picked up again (game text) | the control the tutorial names, A | - | - | `sys_c4_set` | described |
| Player verbs | Pause | Start opens MAP / WEAPON / ITEM / TEAM / CONFIG (verified) | Start | - | [interface.md](interface.md) | `pause_menu_map` | described |
| Characters and progression | Jean-Luc Cougar | The only playable story character; no statistics or levels (verified: TEAM screen shows age, weight, height only) | - | age 27 (verified) | - | `pause_team` | described |
| Characters and progression | The team | Ten S.C.A.T. members each with a status line (ALIVE) on the TEAM screen; some die depending on the pace (status verified; deaths: source) | - | 10 (verified) | [content.md](content.md) | `pause_team` | described |
| Resources and economy | Life | One bar; damage empties it; medical kits and some places restore it ("HEALTH RESTORED.") (bar verified; restore: game text) | - | 100 at full (RAM) | - | `hud_stage1` | described |
| Resources and economy | Ammunition | Handgun unlimited; sub-machine gun magazines and shotgun shells are found; an ammunition pouch raises what can be carried (handgun verified on the HUD; rest: game text) | - | sub-machine gun clip 30 (RAM) | - | `pause_weapon` | described |
| Resources and economy | Time | A mission clock shown on the pause screen (verified); it selects the ending (source) | - | - | - | `pause_menu_map` | described |
| Conflict | Hit zones | Limb, body and head hits differ; marked blue, green and red (source: Wikipedia) | aim | - | - | `sys_hit_colours` | described |
| Conflict | Destructible objects | A red cursor when aiming means the object can be destroyed; some explode (game text) | aim, fire | - | - | - | described |
| Opponents | Soldiers | Crying Lions soldiers behind cover; the first stands behind crates in stage 1 (verified) | - | - | [content.md](content.md) | `sys_lean_out_fire` | described |
| Opponents | Bosses | Named officers of the Crying Lions, each with a unique weapon (source: Wikipedia) | - | - | [content.md](content.md) | `boss_*` | open |
| Items and equipment | Weapons | Handgun, sub-machine gun, shotgun, silenced handgun, rocket launcher; custom parts for the handgun (verified: first three on the WEAPON screen, rocket launcher in Max Power; others: game text) | C-Up | handgun .45ACP capacity 8 (verified) | [content.md](content.md) | `pause_weapon` | described |
| Items and equipment | Tools and keys | Medical kit, flashlight, C4 explosives, bomb detector, key, card key, ammunition pouch (game text) | A to pick up; ITEM screen | - | [content.md](content.md) | `pause_item` | described |
| Abilities and magic | none | - | - | - | - | - | - |
| World and navigation | Areas and stages | 31 stages in four areas; a stage is a stretch of a larger map (verified: Trial menu; several stages share a map (RAM)) | - | 3 + 10 + 10 + 8 stages (verified) | [content.md](content.md) | `menu_trial_stage_select` | described |
| World and navigation | Map | Pause MAP shows the area as a wireframe with his position and view cone (verified) | Start | - | - | `pause_menu_map` | described |
| World and navigation | Doors, locks, elevators | Locked doors need a key or card key; some open from the other side only; elevators may be out of order (game text) | A | - | - | `sys_door_blue_cursor` | described |
| World and navigation | Laser traps | Touching a beam kills; go around or destroy the control panel (game text) | - | - | - | `sys_laser_trap` | described |
| World and navigation | Hidden rooms | Six numbered hidden rooms (game text: "HIDDEN ROOM #1" to "#6") | - | 6 (game text) | - | - | open |
| Goals and gating | Mission | Reach the control room and stop the satellite; on the way defuse five bombs (game text; goal: source) | - | 5 bombs (game text) | - | - | described |
| Goals and gating | Endings | Three, by the time taken (source: Wikipedia) | - | 3 | - | `ending_*` if reachable | open |
| Goals and gating | Unlocks | Finishing the game opens Trial, Max Power, Sudden Death and hidden versus characters (game text: "YOU MAY NOW USE ..."); the same by button codes on the title (verified) | - | 20 versus characters with all unlocked (RAM) | `../playbook.md` Shortcuts | `menu_modes_unlocked` | described |
| Chance | none seen | The first fight played out the same in every run (verified); nothing random is documented | - | - | - | - | open |
| Failure and recovery | Death | Life gone or a laser trap: RETRY / CONTINUE / QUIT (game text) | - | - | - | `gameover_retry_continue` | described |
| Saving and sessions | Story save | "SAVE?" with a numbered file list (stage, difficulty, time), "OVERWRITE?", "GAME SAVED." (game text); where it is offered is not yet seen | - | 9 Pak pages for everything (verified) | - | `save_prompt`, `save_file_list` | open |
| Saving and sessions | System data | Options, records and unlocks; loaded when Start is pressed on the title; saved by hand in OPTION > CONTROLLER PAK (verified) | - | - | - | `option_controller_pak` | described |
| Pacing and difficulty | Difficulty | STORY MODE EASY / NORMAL / HARD in OPTION > GAME CONFIG, records kept per setting (verified menus; effect unknown) | - | - | - | `option_game_config`, `option_record` | described |
| Pacing and difficulty | Scoring | Per stage: damage taken, enemies killed, lethal hits, bonuses for no damage, handgun only, no medical kit (game text) | - | - | - | `stage_clear_results` | described |
| Pacing and difficulty | Tutorial | Steve teaches each verb in order, then a training run and a duel with him (opening verified; lessons: game text) | - | - | - | `dialogue_steve_tutorial` | described |
| Modes | Trial | Any stage alone, with best points and time per stage (verified menu) | - | - | - | `menu_trial_stage_select` | described |
| Modes | Max Power | The story with every weapon from the start (verified: rocket launcher at the start); unlimited ammunition (source) | - | - | - | `extra_max_power_rocket_launcher` | described |
| Modes | Sudden Death | One hit kills either side (source); entry verified, effect not | - | - | - | - | open |
| Modes | Code extras | Button codes on the title: L restores life in play; Big Head mode (both verified) | codes | - | `../playbook.md` Shortcuts | - (cheat extras; `extra_big_head` if wanted) | described |
| Modes | Versus | Two to four players, split screen; DEATH MATCH, LETHAL TAG, CUBE HUNT, QUICK DRAW, TEAM BATTLE, POINT MATCH (setup menu and split screen verified; rules: game text, see [content.md](content.md)) | - | time 1 / 2 / 3 / 5 minutes or no limit (verified) | [content.md](content.md) | `menu_versus_setup`, `extra_versus_split_screen` | described |

## 3. How the systems feed each other
- Cover decides fights: standing in the open with the weapon up means standing still under fire, so the map's
  walls and crates are the real resource (inferred from the verified controls and the source's rule).
- Speed against safety: the clock rewards moving on, the score rewards no damage and no medical kits, the
  handgun-only bonus rewards leaving the stronger weapons unused (game text; how much each is worth: open).
- Pickups extend reach: magazines and shells let the stronger weapons be used, the pouch raises the cap (game text).

## Open questions
- Damage numbers per weapon and hit zone; enemy life.
- Where saving is offered and what a save keeps.
- What the three difficulty settings and Sudden Death change.
- Which stages hold bosses, bombs, hidden rooms.
