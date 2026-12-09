# WinBack: Covert Operations - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route), **source** (web, not yet checked) or
**ROM text** (plain text read from the cartridge, not yet seen on screen). Never delete a fact that turned out
wrong: strike it and say what is true.

## Read first
- **Start:** `python3 tools/play.py start n64/winback --route @start` (story stage 1, first control) or
  `--route @trial` (stage select). Model `ntsc` (640x480 video output); exploring is four times cheaper to look
  at with `preview.py --model ntsc-raw` (320x240 tiles, its own cache). `rom/winback.z64` must be there.
- **Two checkpoint chains, both starting from a committed save** (`saves/00_note.sav`, `saves/01_unlocked.sav`):
  - honest chain (Pak holds only the game's empty note): `title` -> `modes` -> `start`, `tutorial`.
    Use it for the `start` set.
  - unlocked chain (Trial, Max Power, Sudden Death, all versus characters): `u_title` -> `u_modes` -> `trial`
    -> `t_stage02/04/14/23/24/31`, `maxpower`. Use it for everything late. `t_stage02`, `t_stage14` and
    `t_stage23` stand in control; `t_stage04`, `t_stage24`, `t_stage31` stand in their opening scenes.
    From the capture run: `t_boss04` (stage 4 boss fight, in control), `s4_clear` (story-form STAGE-04 CLEAR
    results), `s5_saved` (stage 5 opening right after saving file 01), `tut_wall` (tutorial, fourth lesson),
    `s1_continue` (CONTINUE? at 20), `s_kill1` (honest chain: first soldier of stage 1 shot dead from cover).
  - a third start: `sav:02_stage05` (story save in file 01): `sav:02_stage05,TITLE,start,w180,a,w200` is LOAD
    GAME / NEW GAME; `a,w200` the file list; `a,w400,start,w300,start,w300` stage 5 in control.
- **Level select = Trial mode.** Any of the 31 stages: `@trial,down*A,a,w150,down*S,a,w400` (A = area 0-3:
  GROUND, OFFICE, FACTORY, CENTER; S = place in that area's list; leave out `down*0`; `up` in the stage list
  wraps to the area's last stage). Many stages open with a scene: `start,w300` skips it; stage 4 has three
  (`start,w600,start,w300,start,w300`). Every stage from 2 to 31 was entered this way in the capture run.
- **Macros:** `TITLE`, `NEWGAME` (from the mode menu: Story, both opening scenes skipped), `TUTORIAL`, `PAUSE`,
  `CODE_TRIAL` / `CODE_CHARS` / `CODE_MAXPOWER` / `CODE_SUDDEN` / `CODE_LRECOVER` / `CODE_BIGHEAD` (the game's button codes, typed
  on PRESS START), `TRIAL` (code + menu entry, from a title without the unlocked save).
- **Fighting:** hold `r` (weapon up, laser sight, auto-target on an enemy in view), tap `a` while holding:
  `r:30,r+a:8,r:16,r+a:8,r:20`. `r+a` pressed together from rest does nothing. In cover at a corner the same
  tokens lean out, fire and return. `gs:8017AABB0064` = full life every frame (does not show while full).
  Macro `SHOT` = `r+a:8,r:16`. Honest first kill of stage 1: `@start,up:300,w60,left:120`, then three times
  `r:40,SHOT,SHOT,r:10,w40` (checkpoint `s_kill1`; the soldier has 50 life, a handgun body hit takes 10).
- **Helper `tools/bot.py`** (this game's folder): `python3 games/n64/winback/tools/bot.py ROUTE "CMD; CMD"
  [--png OUT] [--model M]` plays in one process and prints a `ROUTE ...` line for the shot file. Commands:
  `t TOKENS`; `st` (life and position of the first six characters); `look N [D] [TOKS]` (puts Jean-Luc D units
  from character N, facing him; N = 0: the first one alive); `kill N [D]` (the same, sets that character's
  life to 1 and fires); `fire N [R] [TOKS]` (honest volleys, prints the target's life). Not honest except
  `t`, `st`, `fire`: for the main set only. `tools/bfs.py` (breadth-first walk with in-process states) did not
  get past 27 cells in stage 1: not a usable mapper yet.
- **Traps that cost calls:**
  - **The Controller Pak is part of every checkpoint** (backend fixed 2026-12-08 by the coordinator, savestate
    format 2: the scout met savestates without the Pak and worked around it with `sav:` prefixes; that
    workaround is no longer needed, the two chains simply keep their `sav:` starts). The game writes its note
    to the Pak the moment Start is pressed on the title. After an in-game save, `play.py export NN_name "..."`
    for the owner as usual; a checkpoint made after the save holds it, and `undo` / `goto` take it back.
  - Without a Pak (`ntsc-nopak`) Start on the title asks "YOU CANNOT SAVE DATA WITHOUT A CONTROLLER PAK. START
    GAME WITHOUT CONTROLLER PAK ANYWAY? YES / NO" (verified by the coordinator: `preview.py n64/winback --model
    ntsc-nopak-raw -r "x | TITLE,start ?,w180,a,w60"`); A = YES leads to the mode menu. A shot for the set
    (category `system`), reachable only with that model: its own small set or a `rom_variants`-style note.
  - The title lasts only about 270 frames, then the attract demo runs; `title` stands 120 frames in. Codes are
    typed with 4-frame presses (`dup:4,w6`); the default press (8 + 40) is too slow for a ten-key code.
  - The codes' directions are the D-pad (`dup` ...), and the last step is two buttons pressed in the same
    frame (`cdown+start:8`), not hold-then-press.
  - Gameplay never settles (camera sway, idle animation): end routes with `!` or a fixed wait; `settle` runs
    its 300 frames.
  - Speed is about 90 frames per second in menus, slower in 3D: a cold `@start` costs about 20 s. Keep
    checkpoints close to the target.
  - Running forward from `start` for about 200 frames triggers the first scripted scene (an enemy behind the
    crates; Jean-Luc is put against the container by the game).
  - After that scene he stands in wall cover: `walk.py` stops short until `a,w30` takes him off the wall, and
    its first leg after that is still unreliable. In cover the first `cup` is swallowed (two = sub-machine
    gun, three = shotgun, four = rocket launcher).
  - Setting a character's life to 0 does not kill him: set it to 1 and land a hit. Enemy position pokes do
    not hold (he walks back): move Jean-Luc instead. A boss dies by the BOSS bar `801BE483`, not by his life.
  - Stage 1's exit was not found in about 60 calls (Strategy): do not try to clear stage 1 honestly without
    a walkthrough. Walking on past the first container after the first kill is death within three seconds.
  - A stage's number cannot be changed by a poke at CONTINUE? or before `NEWGAME` (the stage loaded stays 1).
  - The mission clock was not found in RAM (four candidates had no effect): a time on the results screen is
    made by waiting (`w10*850` = 2 min 38 s in `s4_clear`).
- **Walking to a point:** `python3 tools/walk.py n64/winback go @cp "go X Z; go X Z"` prints honest stick tokens
  (game.json "walk", stick mode; verified by the coordinator in stages 1 and 14: arrives within about 25 units
  in open space, stops and says so at a wall or when a scripted scene moves him). `x` and `z` show as numbers in
  every status line. `walk.py n64/winback map @cp` surveys the reachable area from eight stick directions per
  cell. Position pokes (both floats) remain the fast way for the main set. game.json "walk" was changed in the
  capture run to `steps` 40 and `cell` 250 (the survey reached only 4 and 15 cells either way).
- **RAM:** life `8017AABB` (0-100), handgun clip `8017AAB7`, SMG clip `8017AA9F`, weapon in hand `8017AAA8`,
  map id `8016A390`, position floats X `80179350` / Z `80179358` (poke both to move), unlock word `8015D410`.
  Characters are records 0x1980 apart (Jean-Luc first; enemy k: life `8017AABB + k*1980`), facing float at
  `801793B4` with copies `80179460` / `80179464` (poke all three), stage number `80158761` (0-based), BOSS
  bar `801BE483`, Trial bit 0x10 of `8016A40E`. Watches `e1life`..`e4life`, `e1x`/`e1z`.. are in every status.
- **State:** captured 2026-12-08: `main` 147 shots (13 added in a follow-up: stage 31's two fights and scenes,
  STAGE-31 CLEAR, the Trial results; the ending itself was not reached, see Strategy "Stage 31"; 14 cover,
  lean and firing shots added 2026-12-09 and `sys_lean_out_fire` removed), `start` 36 shots, `seq-cover` 7
  steps, all verified and published. Cover: Controls, rows "Cover". Saving
  works on this backend: the story save `02_stage05` was written by the game and loads through STORY > LOAD
  GAME. Open: stage 1 was not cleared by play (exit not found), so `start` ends at the first death and
  CONTINUE?, and the stage-clear and SAVE? shots of `main` come from Trial stage 4 with the Trial bit cleared
  (Strategy). Not captured: melee, C4, laser trap, item pickup and medical kit, a door being opened, the
  coloured hit marks, the silenced handgun, RETRY / CONTINUE / QUIT, OVERWRITE?, the ending and
  credits, the no-Pak prompt (needs model `ntsc-nopak`: its own set), a versus match with a
  second player moving (ports 2-4 have no controller) and the versus RESULT screen.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | WinBack: Covert Operations / WinBack (Japan), Operation: WinBack (Europe) (source: Wikipedia) |
| Platform / model used | Nintendo 64, `ntsc` (see `game.json`); header title "WIN BACK", game code NWDE, version 0 |
| Release (region, year) | North America, 19 October 1999 (Japan 23 September 1999, Europe 7 July 2000) (source: Wikipedia) |
| Developer / publisher | Omega Force (Koei) / Koei (verified: boot logos "KOEI PRESENTS", "Produced by Omega Force") |
| Genre | third-person cover shooter with light stealth and puzzle elements |
| Players / save system | 1 (story, tutorial, trial); 2-4 versus. Controller Pak, one note "WIN BACK" of 9 pages (verified: note table of `saves/00_note.sav`); no cartridge save |
| Dump | CRC32 64c817c5, SHA-1 in `game.json`; not matched against a No-Intro list here (sites refused access) |

## Boot sequence
- Intake probe: `work/intake/n64/winback/sheet.png` (Koei logo to frame 200, Omega Force logo to 400, black to
  760, then the intro film: satellite in space, Jean-Luc in a corridor).
- `TITLE` = `w600,start,w120,start,w120`: the first Start (during the black pause) and the second (in the film)
  skip to the title: logo, "PRESS START", "LICENSED BY NINTENDO (C) 1999 KOEI CO., LTD." (verified, checkpoint
  `title`). No `settle`: the title times out into the attract demo about 150 frames later (verified:
  `@title,w450` shows a demo of stage play; the picture is already fading at `w150`).
- Start on the title: the message "SYSTEM DATA ON CONTROLLER PAK 1 HAS BEEN LOADED." for about a second, then
  the mode menu TUTORIAL / STORY / VERSUS / OPTION, cursor on STORY (verified, checkpoint `modes` =
  `@title,start,w180`). On the very first power-on with an empty Pak the same press creates the game's note.
- `NEWGAME` = `a,w480,start,w400,start,w300` from `modes`: A on STORY starts a new game at once when the Pak has
  no story save (verified). Briefing film ("OVER WESTHAM MOUNTAINS", helicopter, S.C.A.T. briefing by Dan),
  skipped by the first Start; landing scene, skipped by the second; "GO INTO MISSION !"; control about 240
  frames later (verified, checkpoint `start`). There is no difficulty prompt: difficulty is OPTION > GAME
  CONFIG > STORY MODE (EASY / NORMAL / HARD, default NORMAL) (verified, the menu; the effect not tested).
- `TUTORIAL` = `up,a,w400,a,w200,a,w200,a,w200,a,w200` from `modes`: loads the training room, Steve's four
  welcome pages, one A each (verified, checkpoint `tutorial`).

## Controls
Button type A (default; OPTION > CONTROLLER offers TYPE A-D, not tried).
| Context | Button | Action | Status |
|---|---|---|---|
| Title | Start | open the mode menu | verified |
| Menus | stick or D-pad up/down | move the cursor (lists wrap) | verified (`modes`, option, trial menus) |
| Menus | A or Start | confirm | verified (`modes`) |
| Menus | B | back (mode menu -> PRESS START; submenu -> parent) | verified |
| Play | stick | move, relative to the camera; the camera swings behind him. Full tilt runs; `up40` moves too (speed difference not measured) | verified (`@start,up:60`) |
| Play | R (hold) | weapon up with laser sight; the stick then aims; an enemy in view is targeted (green cross-hair) | verified (`@start,r:30`; cover test) |
| Play | A while holding R | fire. Empty weapon: reloads instead (ROM text) | verified (clip 8 -> 7: `@start,r:30,r+a:8,r:20`) |
| Play | B | reload | verified (`@start,b`: magazine drops) |
| Play | Z | crouch while held (released: he stands up) | verified (`@start,z:30`; in cover `@start,up:300,w60,z:30,w20`) |
| Cover | A near a wall or pillar | back flat to it, weapon up at the chest; the camera turns to show him from the front. A again leaves it (`a,w30`). Takes cover: the container walls of stage 1, the square pillars of the stage 4 lobby and the stage 12 hall. Does not: the low wooden crate of stage 1 (A there changes `8017AAB9` to 05 and nothing else). The first scene of stage 1 puts him in cover without A | verified by hand: `@start,up:300,w60,a,w30,a,w30` (off and on again), `@t_boss04,up:40,a,w30`, stage 12 start + `a,w20` |
| Cover | stick left / right | slides along the wall and stops at its corner: `left:120` from the scene's spot = the container's left corner; lobby pillar `right:80` = its right edge | verified |
| Cover | R (hold) at a corner | frames 6-12: the enemy is marked, his back still to the wall; 16-18: he steps out in profile; from about 20 the camera is behind him. Release: back in cover after about 25 frames. Left and right corners work alike | verified (`...,left:120,r:12` / `r:12,r:2,r:2` / `r:40`; lobby `right:80,w20,r:10,r:6,r:6`) |
| Cover | A while leaning (R held) | fires only once he is fully out: `r:40,r+a:8` is safe, `r:10,r:6,r:6,r:8,r+a:8` worked, `r+a:3` right after `r:20` did not. The muzzle flash is on the 6th frame of `r+a` (handgun, sub-machine gun, shotgun: `r+a:5,r+a:1`), the spark on the target about 4 frames later | verified, frame by frame |
| Cover | Z (hold) | kneels with his back to the wall; `z+r` at a corner leans out kneeling. Behind a low crate (no wall pose there): Z crouches behind it, releasing Z and holding R aims over the top | verified (`@start,up:300,w60,left:120,z:30`; crate: position poke, see `sys_cover_low`) |
| Cover | B | reloads in place, also kneeling (`z:20,z+b:2`, keep Z for 15 frames for the picture); clip 5 -> 1 -> 9 | verified |
| Cover | C-Left / C-Right | swing the camera along the wall (`cleft:20,w20`; `cright:40` the other way) | verified |
| Play | A, moving forward in a crouch | forward roll | verified (`@start,z:10,z+up:20,z+up+a:6,z+up:8`, shot `sys_roll`) |
| Play | A in front of / behind an enemy | kick / gun-butt strike (from behind: instant kill, source Wikipedia) | ROM text |
| Play | A at a blue cursor | open doors, pick up items, switches, ladders | cursor verified (shot `sys_blue_cursor`, stage 15); A on it not tried |
| Play | C-Up | next weapon (handgun -> sub-machine gun -> shotgun -> rocket launcher in Max Power) | verified (`@start,cup`); in wall cover the first press is swallowed |
| Cover | enemies | the first soldier of stage 1 does not fire at the container while Jean-Luc waits behind it (420 frames watched). The stage 4 boss walks into the open and fires 30-90 frames after `@t_boss04,up:40,a,w30,right:80`; the stage 12 boss's explosives burst on the pillar about 70-100 frames after the stage start (`a,w20` there, then wait) | verified |
| Play | C-Left / C-Right | pan the camera; twice quickly: back behind him; with a locked target: next enemy | pan verified (`@start,cleft:30`); rest ROM text |
| Play | C-Down | lock the camera on an enemy in sight | verified (`@start,up:300,w60,left:120,cdown,w20`, shot `sys_lock_on`); with no enemy it does nothing |
| Play | button the tutorial draws as icon 11 + "DOWN" | set and detonate C4 | ROM text; which control it is (probably D-pad down) not tried |
| Play | L | nothing; with the L-recovery code: restores life to full | verified both |
| Play | Start | pause menu: MAP / WEAPON / ITEM / TEAM / CONFIG / EXIT | verified |

Input timing: the default press (hold 8, wait 40) works in every menu and in play. Menu presses right after a
screen opens were never lost in these routes. Codes on the title need faster presses (Read first).

## Game structure
- **Mode menu** (verified): TUTORIAL, STORY, VERSUS, OPTION; with unlocks TUTORIAL, TRIAL, MAX POWER, SUDDEN
  DEATH, STORY, VERSUS, OPTION (cursor starts on STORY; the list wraps).
- **Story:** Jean-Luc Cougar of the S.C.A.T. team retakes the GULF satellite's control complex from the
  "Crying Lions" (source: Wikipedia). 31 stages in four areas (verified, Trial menu): OUTER GROUND 1-3, MAIN
  OFFICE 4-13, FACTORY 14-23, CONTROL CENTER 24-31. Several stages share a map (map id 0 for stages 1 and 2, 3
  for stage 4, 7 for 13, 9 for 14, 0x10 for 23, 0x12 for 24, 0x15 for 31). STORY with a story save on the Pak
  offers LOAD GAME / NEW GAME (verified with `sav:02_stage05`: LOAD GAME opens FILE SELECT, ten rows, "01
  STAGE-05 NORMAL 00:02:38", the rest NO DATA; A loads stage 5 with its opening scenes).
- **Bosses** (verified by the BOSS bar): stages 4, 12, 16, 26, 31. Stage 4's bar starts at 130 and loses 15
  per handgun hit; Lila speaks before that fight.
- **Death** (verified, stage 1): a scene of Jean-Luc down, "OPERATION WINBACK ABORTED...", then CONTINUE? with
  a countdown from 20; Start restarts the stage from its beginning, the count running out returns to the
  title. RETRY / CONTINUE / QUIT (ROM text) was not seen.
- **Stage end** (verified for the results, SAVE? YES / NO and the file list with NO DATA rows, in the story
  form of stage 4: `s4_clear`; the rest ROM text; "GAME SAVED." did not appear: the screen goes black for
  some seconds and the next stage's scene starts): "STAGE-NN CLEAR", time, TOTAL DAMAGE, ENEMIES KILLED, LETHAL HITS, bonuses NO
  DAMAGE / HANDGUN ONLY / NO MEDICAL KIT, STAGE POINTS, TOTAL POINTS; "CHECK POINT", "SAVE?", a file list
  "NN: STAGE-NN <difficulty> hh:mm:ss" with "NO DATA" slots, "OVERWRITE?", "GAME SAVED.". After death: RETRY /
  CONTINUE / QUIT. Mission end: "MISSION COMPLETE", TOTAL SCORE, GAME TIME, and the unlock lines "YOU MAY NOW
  USE TRIAL MODE! / HIDDEN CHARACTERS! / MAX POWER MODE! / SUDDEN DEATH MODE!".
- **Endings:** three, by how fast the control room is reached (source: Wikipedia).
- **Trial** (verified): stage select "TRIAL -NORMAL-", per stage best points and time ("----PTS. --:--:--").
- **Max Power** (verified: `maxpower`): the story with every weapon from the start (rocket launcher in hand
  after three C-Up) and, per the sources, unlimited ammunition. **Sudden Death** (source): everyone dies from
  one hit; started here once, looks like the normal start.
- **Versus** (verified menus, 2 and 4 PLAYER): MODE (DEATH MATCH, LETHAL TAG, CUBE HUNT, QUICK DRAW, TEAM
  BATTLE, POINT MATCH and 2 VS 2 forms: ROM text with one rule page each), STAGE (RANDOM ...), TIME (1 / 2 / 3 /
  5 MIN / NO LIMIT), POINT (10000 PTS ...), CHARACTER, CONTROLLER, START. A 2 PLAYER death match starts with
  a split screen; player 2 has no controller here.
- **Option** (verified): GAME CONFIG (STORY MODE difficulty), SOUND (BGM VOLUME, SE VOLUME, SOUND TYPE STEREO /
  MONO / HEAD PHONE), CONTROLLER (per player: SIGHT CTRL, SIGHT SPD, CAMERA CTRL, CAMERA PAN, BUTTON TYPE with
  a diagram), RECORD (EASY / NORMAL / HARD: total score, game time), CONTROLLER PAK (LOAD / SAVE of the system
  data, Pak 1-4).
- **Pause menu** (verified at `start`): MAP (area wireframe, position marker with view cone, play time, area
  name), WEAPON (handgun, sub-machine gun, shotgun slots with counts; name, caliber, capacity), ITEM, TEAM (ten
  members with ALIVE status and a profile), CONFIG (CONTROLLER / SOUND / QUIT GAME / EXIT), EXIT.

## Shot plan
Main set: 121 shots captured 2026-12-08 (ids in `shots/main/index.md`). Reach: H = honest chain, T = Trial
checkpoints, U = unlocked chain. Ticked = in the set; unticked = still to do, with the reason.
- [x] boot (2): `boot_koei`, `boot_omega_force`
- [x] title (2): `title_screen`, `title_attract_demo`
- [x] cutscene: `intro_satellite`, `intro_helicopter`, `intro_scat_team`, `intro_briefing`,
  `intro_gulf_satellite`, `intro_take_back`, `intro_landing`; stage openings `cutscene_*` of stages 4, 11, 13,
  15, 24, 30 (three), 31; stage 31 (forced fights): `cutscene_dan_falls_stage31`,
  `cutscene_dan_why_stage31`, `cutscene_dan_saroczian_stage31`, `cutscene_dan_last_words_stage31`,
  `cutscene_too_late_stage31`, `cutscene_cecile_falls_stage31`, and Cecile's other entrance (story flag forced):
  `cutscene_cecile_found_stage31`, `cutscene_cecile_space_junk_stage31`, `cutscene_cecile_ruin_stage31`
- [x] menu: `menu_modes`, `menu_modes_unlocked`, `menu_trial_stage_select`, `menu_versus_setup`,
  `versus_players`, `versus_mode_*` (three rule pages), `versus_stage_*`, `versus_time`, `versus_character_*`,
  `menu_story_load_new`, `pause_quit_game`, `menu_trial_record` (the stage list with a record)
- [x] options (6): `option_top`, `option_game_config`, `option_sound`, `option_controller`, `option_record`,
  `pause_config`
- [x] save (5): `option_controller_pak`, `option_pak_load_select`, `save_prompt`, `save_file_list`,
  `save_load_file_list` (the stage-clear ones through Trial stage 4 with the Trial bit cleared)
- [x] hud (1): `hud_stage1`
- [x] inventory: `pause_weapon`, `pause_item` (empty), `pause_team`, `pause_team_dan`, `pause_team_lisa`
- [x] system: `sys_aim_laser`, `sys_lock_on`, `sys_crouch`, `sys_roll`, `sys_reload`,
  cover (2026-12-09; `sys_lean_out_fire` removed, its job done by these): `sys_cover_wall`, `sys_cover_camera`,
  `sys_cover_target`, `sys_lean_left`, `sys_cover_crouch`, `sys_reload_cover`, `sys_cover_low`,
  `sys_aim_over_low` (stage 1; the two at the low crate with a forced position), `sys_lean_right` (stage 4),
  `sys_blue_cursor`, the tutorial lessons `tut_*`, `stage_clear_results`, `stage_clear_stage31`,
  `stage_clear_trial` (Trial form: TOTAL BEST POINTS)
- [ ] system, not captured: `sys_melee_kick`, `sys_laser_trap`, `sys_c4_set`, `sys_medical_kit`,
  `sys_hit_colours`, a door being opened, an item picked up (none of these is near a stage start; they need
  a way through a stage)
- [x] gameplay: `env_*` views from stages 1-3, 5-11, 13, 14, 17-25, 27-30; `act_cover_muzzle_flash`,
  `act_handgun_hit`, `act_enemy_hit_flash`, `act_enemy_down`, `act_under_fire`, `act_smg_fire`,
  `act_shotgun_fire` (these three rerouted 2026-12-09 to the frames with the muzzle flash or the hit spark),
  `act_cover_boss_fires`, `act_cover_trade_fire` (stage 4), `act_cover_explosions`, `act_lean_left_blast` (stage 12),
  `act_rocket_aim`, `act_rocket_blast`, `enemy_*` (stages 17, 22, 27)
- [ ] gameplay, not captured: the silenced handgun (not in Max Power's hand at the start)
- [x] dialogue: `dialogue_steve_tutorial`, `tut_hold_weapon`, `dialogue_lisa_stage8`
- [x] boss (9): stages 4, 12 (two), 16 (two), 26, 31 (Dan: `boss_stage31_target`; Cecile: `boss_stage31_cecile`)
- [x] map (3): `pause_menu_map`, `map_factory_area`, `pause_map_after_load`
- [x] gameover (3): `gameover_death_scene`, `gameover_aborted`, `gameover_continue`
- [ ] gameover, not captured: RETRY / CONTINUE / QUIT (not met: death in stage 1 goes to CONTINUE?)
- [x] extra: `extra_max_power_rocket_launcher`, `extra_big_head`, `extra_tutorial_training`,
  `extra_versus_split_screen`, `extra_versus_three_players`
- [ ] ending, credits: not reached. The forced clear of stage 31 (both fights) ends in STAGE-31 CLEAR, SAVE?
  and then a black screen; what was tried is in Strategy "Stage 31". Next step: read the stage's script.
- [ ] the no-Pak prompt: needs model `ntsc-nopak`, so its own set
Set `start` (36 shots, honest chain): logos, film, title, Pak message, mode menu, briefing, landing, first
control, the verbs, the pause screens, the first scene, cover, three volleys, the first kill, leaving cover,
the soldier in black, death, OPERATION WINBACK ABORTED, CONTINUE?, restart. It ends there: stage 1 was not
cleared by play. To extend it: find the exit (Strategy), then stage clear, SAVE?, file list.
Set `seq-cover` (7 steps, honest chain from `start`): off the wall with A, back to it with A, slide left, at
the corner, lean out with R, fire, back in cover. Stills only: a clip records without input, and the lean
needs R held.

## Strategy and walkthrough notes
- Stage 1 (verified so far): from the start run forward (`up:300`): a scene shows an enemy behind crates and
  puts Jean-Luc against the blue container. `left:120` slides to the container's corner; `r:40` leans out with
  the target marked; `r+a:8,r:20` per shot. ~~Six handgun shots were fired in the test; whether the enemy died
  was not confirmed.~~ True: five body hits kill him (life 50, 10 per hit); `s_kill1` does it with three
  volleys of two.
- Stage 1 geography (verified by position, not a full map): start at (3300, 9400), facing -z (north on the
  pause map; the map draws 70.7 units per raw pixel). A truck blocks the east at x about 3682 for z 8960 to
  9360; the south wall is at z about 9545; the way north runs west of the crates (x about 2450, z 8600 down to
  7950). The map's red dot is at about (5650, 5450); stage 2 begins at (5570, 4860). Walking through the gate
  at (5650, 5450) after position pokes did not end the stage, and no exit trigger was found: the stage may
  need its enemies killed or a switch first. After the first kill, going on past the container meets a
  soldier in black at arm's length: life 100 to 0 in about three seconds (set `start`, `32_soldier_ambush`).
- Bosses: the BOSS bar is `801BE483`. `poke:801BE483=01` and one hit ends the fight. With the Trial bit
  cleared first (`poke:8016A40E=01`) the stage ends in the story's form: results with TOTAL POINTS, SAVE?,
  FILE SELECT, and the next stage starts as a story stage (checkpoints `s4_clear`, `s5_saved`; save
  `02_stage05`). This is how a story save of any boss stage can be made without playing the story.
- Stage 31 (follow-up run, all on Trial stage 31 with `poke:8016A40E=01`): the boss at the world-map screens is
  Dan. `poke:801BE483=01` and three handgun shots: the bar went from 1 to 0xFB (it wrapped below zero) and
  the scene still started (checkpoint `e31_clear`). Dan's scene lasts about 11,700 frames (Start skips it);
  then Cecile attacks in the same room with a full bar (slot 1, about (2106, 2928), height 300; Dan's body is
  slot 2). The same method on her (`e31_cecile`): "IMPOSSIBLE! I... I AM INVINCIBLE!", about 1000 frames
  later STAGE-31 CLEAR, which waits for a button, then SAVE? and the file list as after stage 4.
  **After that the screen stays black for good** (24,000 frames watched): the stage byte is 1F, the section
  stays 3E, Jean-Luc still moves (his x and z change with `up:60`), Start shows nothing. Tried without effect:
  answering YES or NO; `poke:8010DD31=FF` before the answer; clearing the Trial bit at the Trial menu or
  during loading; values 10-2F in `8011FCA4` on the black screen; `poke:80138226=3F/50/3D/40` before or
  after the answer; clearing flag 3F; story flags `80158763` = 02..80 (one bit each).
  `poke:80158763=01` at the start of the second fight changes the script: the shots at Cecile are followed by
  her entrance scene in another version ("THE GULF SATELLITE IS ALREADY A PILE OF SPACE JUNK ... THIRD
  BLAST"; checkpoint `e31_end3`), then the fight starts; about 7000 frames after the checkpoint the picture
  turned to frozen noise (not followed up; the route had poked a character during a scene).
  Where the ending is not: it is no section of the section table (sections 3F and 4B give an empty dark
  room, 50 is the Secretary and Kenneth scene, 51 the tutorial, 00 the briefing; loaded by `gs:8116A4EA00SS` +
  `gs:8116A39000MM` before choosing a Trial stage, which runs the section's script on the wrong map).
  Staff names are script text in the ROM (0x924B34 "Project Director" ..., 0x92501F "PROJECT WIN BACK STAFF"),
  loaded by the script interpreter (`8009A354`, `8009A564`: text blocks from ROM 0x9264B0); MISSION COMPLETE
  is screen 0x14 of the screen dispatcher `800E2AFC` and is opened only from the file-select code at
  `800DE16C` in the code seen. Next step: find the script of section 3E and read what follows Cecile's
  death in it.
- Damage measured on Normal: handgun 10 per body hit, sub-machine gun 8 per round, shotgun 20 per blast; a
  soldier's hit on Jean-Luc 16.
- Life: `gs:8017AABB0064` for the whole route, or `poke:8017AABB=..` once. The bar turns yellow near half.
- Handgun ammunition is unlimited (HUD shows the infinity sign); magazines for the sub-machine gun and shells
  for the shotgun are picked up (ROM text). `gs:8017AA9F001E` keeps the sub-machine gun's clip full.
- Laser traps kill at a touch: walk around or shoot the control box (ROM text). Locked doors need "A KEY" /
  "A CARD KEY"; bombs are defused in a five-bomb section; C4 opens some ways (ROM text).
- Position pokes (`poke:80179350=<X float>`, `poke:80179358=<Z float>`, big-endian IEEE) move him at once; the
  map marker follows. Not tested through walls or across trigger lines.
- For late content use Trial stages, not story progress; story-only screens (stage clear with SAVE?, team
  events) need the story.

## Naming
The game asks for no name (save files are numbered slots). Nothing to enter.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Stage select (Trial mode) | on PRESS START: D-pad Up, Down, Down, Right x3, Left x4, then C-Down + Start together = `CODE_TRIAL`; adds TRIAL to the mode menu | code lists (GameFAQs, GamesRadar via search); sequence table in the ROM at 0xE8FFC | verified (`@title,TRIAL` -> stage select) |
| All versus characters | same directions, then C-Up + Start = `CODE_CHARS` | same; ROM 0xE900C | verified (unlock word becomes 000FFFFF: 20 characters) |
| Max Power mode | L, C-Right, C-Left, C-Right, C-Left, C-Down, C-Up, C-Down, C-Up, L + Start = `CODE_MAXPOWER` | same (lists disagree on the name; the ROM order settles it) | verified (`maxpower`: rocket launcher at the start) |
| Sudden Death mode | C-Left, C-Right, C-Left, C-Right, C-Up, C-Down, C-Up, C-Down, L + Start = `CODE_SUDDEN` | same | verified (menu entry appears); effect not tested |
| L button restores life | L, C-Up+C-Left, C-Down+C-Right, C-Left+C-Right, C-Up+C-Down, C-Left+C-Right, L + Start = `CODE_LRECOVER` | TCRF (page refused; summary via search), ROM debug name "L BUTTON RECOVERY" | verified (`@title,CODE_LRECOVER,w150,NEWGAME,poke:8017AABB=20,w30,l,w30`: life 32 -> 100) |
| Big Head | R, L, R, L, R, R, R, L, Start = `CODE_BIGHEAD` | ROM table; TCRF summary names a Big Head code | verified (`@title,CODE_BIGHEAD,w150,NEWGAME`: Jean-Luc with a huge head) |
| Several codes in one visit | after a code the menu opens: `b,w60` returns to PRESS START for the next one | - | verified (four codes, `8015D410` = A00FFFFF 00000001) |
| Everything unlocked from power-on | route prefix `sav:01_unlocked` (committed save, made with the codes and OPTION > CONTROLLER PAK > SAVE) | made here | verified (`u_modes`) |
| Unlocks by poke | `poke:8015D410=A00FFFFF,poke:8015D414=00000001` on the open mode menu | from the codes' effect | failed in this form: the menu keeps its four entries (its list is built when it opens); use the codes or `sav:01_unlocked` |
| Full life | `gs:8017AABB0064` (GameShark "Infinite Health P1") | code lists via search (almarsguides, cheatcc) | verified (value 32 hex shows a half bar) |
| Sub-machine gun ammunition | `gs:8017AA9F001E` | same | address verified (30 -> 26 while firing); code not run |
| Handgun clip | `gs:8017AAB70009` | same | address verified (8 -> 7 per shot; a full clip is 8, so use `...0008`) |
| All characters (GameShark) | `gs:8115D412FFFF` + `gs:8115D4100003` | same | address verified; the game's own code sets 000FFFFF, two characters more |
| Unused versus map | `gs:8116A3900021` + `gs:8116A4EA004A`, then enter a versus stage | same | not tried (`8016A390` is the map id: verified) |
| Difficulty | OPTION > GAME CONFIG > STORY MODE | menu | seen, not changed |

### Saves
Made here, committed in `saves/` (see its README): `00_note` (the game's empty note: honest chain) and
`01_unlocked` (system data with every unlock: unlocked chain). No downloaded saves: GameFAQs refused access, so
its Saves section was not seen.
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| `02_stage05` (made here, committed) | story file 01: STAGE-05 NORMAL 00:02:38, on the unlocked system data; made through Trial stage 4 with the Trial bit cleared, not played from stage 1 | - | see `saves/README.md` | verified: loads through STORY > LOAD GAME (`pause_map_after_load`) |
| none downloaded | | https://gamefaqs.gamespot.com/n64/199307-winback-covert-operations/saves (for the owner: needs a browser) | | not fetched |

## RAM map (for `game.json` "ram" watches and pokes)
Big-endian. Player 1 unless said.
| Address | Size | Meaning | How found |
|---|---|---|---|
| `8017AABB` | 1 | life, 0-100 (64 hex full) | GameShark list; poke 2F shows a yellow half bar |
| `8017AAB7` | 1 | handgun rounds in the clip (8 at the start; 1 while the reload plays; 9 after a reload with rounds left) | GameShark list; firing |
| `8017AA9F` | 1 | sub-machine gun rounds in the clip (30 full) | GameShark list; firing |
| `8017AAA8` | 1 | weapon in hand: 0 handgun, 1 sub-machine gun, 3 rocket launcher (2 presumably shotgun) | changes with C-Up |
| `8017AAB8` | 1 | 1 standing, 2 moving | watched |
| `8017AAB9` | 1 | stance in or near cover; not a clean flag, check the picture. 00 standing free, and also in the cover pose at the stage 1 container (from the first scene, and after A by hand), at the stage 12 start and crouched behind the low crate; 02 sliding along a wall, and at the lobby pillar's edge (also while leaning there); 04 pressed to a pillar by walking into it (stage 12, `up:30`); 05 after A at the low crate (no pose results); 07 at a corner of the container or the stage 12 pillar, also while leaning out and firing; 08 kneeling in the open after a hit; 09 back to the stage 4 lobby pillar after pressing A (seen at other walls too) | watched in previews 2026-12-09 (`work/plan/n64/winback/cov/`) |
| `8017AAB1` | 1 | 4 while the weapon is up | watched |
| `80179350` / `80179354` / `80179358` | 4 each | player X / Y / Z, floats (start of stage 1: 3300, 0, 9400); copies at +0C; poking X and Z moves him | idle / moved comparison (`work/scout/winback/posfind.py`), poke read back |
| `801793B4`, `80179460`, `80179464` | 4 each | facing, float in radians: atan2(dx, dz); pi at the start of stage 1 (facing -z). Poke all three | RAM comparison while turning (`work/wb/facefind.py`) |
| `80179350 + k*1980` ... | - | character records, 0x1980 apart: k = 0 Jean-Luc, k = 1.. enemies and others in the stage. Life at `8017AABB + k*1980` (first enemy `8017C43B`), X `8017ACD0`, Z `8017ACD8` for k = 1 | life found by shooting; positions by the same offsets |
| `80158904` | 22 each | enemy placement table of the stage: x, y, z as 16-bit values, life at +0D, an area word | RAM dump against the records |
| `801BED70` | 24 each | a second per-enemy table (meaning open) | same |
| `80158760` / `80158761` | 1 each | difficulty / stage number, 0-based | Trial stages compared |
| `8016A40E` | 1 | mode bits: 11 hex in Trial, 01 in the story. Clearing bit 10 hex in a Trial stage makes its end the story's (results with SAVE?) | the stage-clear code at `800E33xx` (calls the results screen `800DE3F8`) |
| `801BE483` | 1 | BOSS bar (130 at stage 4; 15 per handgun hit); the boss dies when a hit lands at 1 | RAM comparison over hits (`work/wb/bosshp2.py`) |
| `8011FCA4` | 4 | ~~front-end state (title, menus)~~ True: the transition state of the menu screens opened by the dispatcher `800E2AFC` (2B opening, 1C/1D/20/23 closing); poking it during play does nothing | code at `800E295C` |
| `80138225` / `80138226` | 1 each | section in play (0-51 hex; stage 31 is 3E) / section asked for next (FF none) | code at `8009CA54`, `8009CB48` |
| `8016A4EA` | 2 | section as the loader uses it; with `8016A390` (map) forced by `gs:` codes while a Trial stage loads, that section's script runs | GameShark list ("unused versus map"); tried |
| `8010D5A0` | 82 | map id of each section (00 00 01 02 03 03 07 07 ...; 3C-3E are 15 14 15; 40-4B are 17-22) | code at `8009CA80` |
| `8010D5F4` | 31 | first section of each stage, 0-based (00 01 03 04 05 07 0A 0E 12 13 15 18 19 1C 1E 20 21 23 25 27 28 2B 2C 2E 2F 32 33 35 39 3A 3E); after a stage clear the next section is this table's entry for the new stage number | RAM at the stage 4 results (section 04 -> 05) |
| `80137A14` | 16 | event flags 00-3F and 62-7F, one bit each (flag n: word n/32, bit n%32); cleared at every stage change except 3F | getter `80099330`, setter `800993AC`, `8009CAD8` |
| `80158763` | 1 | story flags 80-87, kept through the game and in the save block (`80158760` difficulty, `61` stage, `62` life); bit 0 switches stage 31 to the "third blast" scenes | same; tried |
| `8011CAD0` | 24 x 4 | jump table of the screen dispatcher `800E2AFC` (screen id in a0): 0D stage clear (`800E3394`), 14 MISSION COMPLETE (`800E347C`, draws through `800DF0AC`) | disassembly |
| `8020A800` | - | enemy behaviour table of map 0 | pointer from the records |
| `8016A390` | 2 | map id (0 stages 1-2, 3 stage 4, 7 stage 13, 9 stage 14, 10 hex stage 23, 12 hex stage 24, 15 hex stage 31; 1 in the attract demo and the tutorial) | GameShark list; Trial stages |
| `8015D408`-`8015D417` | 16 | system data as saved to the Pak: options (`01 01 01 00 60 60 00 00`), unlock word `8015D410` (bits 0-19 versus characters, bit 29 Trial, bit 31 Sudden Death), `8015D414` bit 0 Max Power | codes; `saves/01_unlocked.sav` Pak page 5 |
| `8010DC7C` | 4 | 1 after the L-recovery code | code handler at `8008F0C8` |
| `8010DCC8` | 1 | codes completed on this title visit, one bit per sequence (0 L recovery, 1 all characters, 2 Trial, 3 Max Power, 4 Sudden Death, 5 Big Head); cleared when the menu opens | code at `80090F28`-`80091078` |
| `8010DCB0` | 6 x 4 | pointers to the six button sequences (16-bit button words, zero-ended; ROM 0xE8FFC-0xE907F) | same |
| `8010DBE8` | 1 | title state (0A PRESS START, 09 attract demo, 0B menu) | same |
| `80134718` | 2 | buttons held, as the code checker reads them | same |
Code: the cartridge's boot segment is loaded at ROM offset + 80024C00 (ROM 0xE9080 = `8010DC80`).

## Emulation notes
- **Savestates lack the save memory (backend problem, reported 2026-12-08).** The core's savestate holds the
  machine but not the Controller Pak (nor EEPROM, SRAM, FlashRAM). WinBack creates its note the moment Start is
  pressed on PRESS START, so on a blank Pak every state made after that press continued differently in a
  fresh process: A on STORY gave LOAD GAME / NEW GAME and LOAD said "WINBACK GAME DATA NOT FOUND. INSERT
  ORIGINAL CONTROLLER PAK", while the same keys replayed from power-on start a new game at once.
  `tools/cachecheck.py` reported `modes: cold DIFFERS from flat (save)` and `start: ... (frame, memory, save)`.
  Proof: `work/scout/winback/pakprobe2.py` (the same state continued in a fresh process differs; with the
  first process's save memory copied in, it is identical).
  What this playbook does about it: checkpoints start from `sav:00_note` / `sav:01_unlocked`, saves that
  already hold everything the game has written at those points, so a fresh process has the same Pak;
  cachecheck then passes. The rule for later saves is in Read first. Once the backend stores the save memory
  in its states the prefixes can go (the frames are the same).
  **Fixed 2026-12-08 (coordinator):** N64 savestates now hold the save memory (`docs/emulator/n64.md`);
  `pakprobe2.py` gives the same frame, RAM and save memory in all three cases.
- **A state made while an effect with noise is on screen continues with other pixels (backend problem,
  reported 2026-12-08).** `t_stage04` first ended 300 frames after Start, inside the opening scene with Lila;
  `cachecheck` said `cold DIFFERS from flat (frame, memory)`. `work/scout/winback/stateprobe.py` shows the
  cause: the state's RAM equals the run's, but 60 frames after loading 52 words differ, all in the two frame
  buffers (`800168C8` ... `803F4C24`), a few pixels in a picture that looks the same; 600 frames later both runs
  are identical again, and a state made 600 frames into the scene shows no difference. Game logic is not
  affected. Likely the renderer's random numbers (dither or noise) are not in the state. For shots: a frame
  taken right after loading such a checkpoint can differ in a few pixels from a replay from power-on; end
  checkpoints outside scenes with flicker or sparks, and trust `cachecheck`.
  **Fixed 2026-12-08 (coordinator):** the renderer's and the RSP's state are in the savestate now;
  `stateprobe.py` with the 300-frame state gives 0 differing words and the same frame. Checkpoints may end
  anywhere.
- ~~With the `ntsc-nopak` model A on STORY did nothing for 480 frames (`TITLE,start,w180,a`): not followed up;~~
  the game has text for "PLEASE INSERT CONTROLLER PAK CAPABLE OF SAVING GAME DATA". True (coordinator,
  2026-12-08): without a Pak, Start on the title opens a YES / NO prompt ("YOU CANNOT SAVE DATA WITHOUT A
  CONTROLLER PAK. START GAME WITHOUT CONTROLLER PAK ANYWAY?"); the `a` answered it and the mode menu appeared
  240 frames later. The game's behaviour, not the backend's.
- Picture: the default model gives 640x480 with the video filters (soft, as on a television); `-raw` gives
  320x240, sharp and dithered. The scout looked at `-raw` sheets only; which one the sets use is the owner's
  choice (`docs/emulator/n64.md`).
- Nothing in play settles; menus settle. No RNG dependence was noticed: the first scene and the enemy's
  position were the same in every run.
- Follow-up run, two reports (2026-12-08), both settled by the coordinator the same day:
  - **A route that never came back** (line `a01` of `work/plan/n64/winback/fl/`: stage 31 with
    `poke:80158763=01` placed before the first fight's forced end). Cause: with that flag the game hands its
    graphics microcode a list on which the RSP waits for the RDP for good (it polls DPC_CURRENT, which never
    moves); the core ran that task forever inside one frame. Fixed in the backend (`docs/emulator/n64.md`): the
    route now finishes, and from about 100 frames into the second `w600` the picture is frozen (Jean-Luc from
    behind in the control room) while frames go on. So this poke placement hangs the game's drawing: do not use
    it. Whether a console hangs the same way is not known.
  - **"Two models, two pictures"**: not a model difference. The two routes compared were not the same: `cec2`
    pokes the height `80179354=43960000` (300, Cecile's level), `o60` pokes `00000000`. The `cec2` route played
    from power-on under `ntsc` and `ntsc-raw` leaves identical RAM (0 differing words of 2 million) and the same
    scene (`work/coord/modelprobe.py`).
- Apart from the hanging route nothing misbehaved in about 60 routes: logos, film, 3D stages from all
  four areas, split screen, menus and text drew correctly; buttons, stick tilts, pokes, `gs:` codes, RAM
  search by comparison and the MIPS disassembler worked; no crash, no hang.

## Checkpoints
Routes are in `checkpoints.txt`. `title`, `modes`, `start`, `tutorial`: honest chain on `sav:00_note`.
`u_title`, `u_modes`, `trial`, `t_stage02`, `t_stage04`, `t_stage14`, `t_stage23`, `t_stage24`, `t_stage31`,
`maxpower`: unlocked chain on `sav:01_unlocked`. The `t_stage04/14/24/31` routes press Start once on the
opening scene and wait. Stage 14 is then in control; stages 4 (Lila talking, also 600 frames after the
Start), 24 (soldiers running through a hall) and 31 (Dan at the world-map screens) are still in their scenes
on the cachecheck sheet of 2026-12-08. They are entry points for the capture run, which finds each stage's
first frame of control and saves it as a new checkpoint.
Follow-up run (2026-12-08): `e31_clear` (Dan falls), `e31_cecile` (Cecile falls; results follow), `e31_end3`
(Cecile's other entrance; see Strategy "Stage 31"). All three hold pokes.
Added by the capture run (2026-12-08): `tut_wall`, `t_boss04` (use this for stage 4; `t_stage04b` is an
earlier attempt that still stands in Lila's scene and is kept only because routes are not deleted),
`s1_continue`, `s4_clear` and `s5_saved` (their route holds the pokes of the story-form clear and writes
the save), `s_kill1` (honest chain). The published `start` set uses only `sav:00_note` routes and `s_kill1`.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| The cartridge's own text (plain ASCII) | ROM 0xF4090, 0xF6E80-0xF7F00, 0x92E200-0x930E00 | menus, messages, item names, versus rules, tutorial lessons (controls) | 2026-12-08 |
| Wikipedia, "WinBack" | https://en.wikipedia.org/wiki/WinBack | release dates, developer, plot, endings, melee and hit colours | 2026-12-08 |
| Web search summaries of code lists (GameFAQs cheats page, GamesRadar, almarsguides, cheatcc, gamerevolution) | search only | button codes, GameShark codes | 2026-12-08 |
| The Cutting Room Floor | https://tcrf.net/WinBack:_Covert_Operations_(Nintendo_64) | refused (403); search summary: Big Head and Recover Health codes, entered on PRESS START | 2026-12-08 |
| GameFAQs FAQs | https://gamefaqs.gamespot.com/n64/199307-winback-covert-operations/faqs | refused (403); guides by hailjh, DomM64, a boss guide by Spybreak001 exist | 2026-12-08 |
| StrategyWiki | https://strategywiki.org/wiki/WinBack:_Covert_Operations | refused (403) | 2026-12-08 |
| gamehacking.org | https://gamehacking.org | refused (403) | 2026-12-08 |
| Instruction manual (text PDF) | https://archive.org/download/Nintendo64Manuals_201812/WinBack%20-%20Covert%20Operations%20%28USA%29_text.pdf | not readable: the download host `dn*.archive.org` is outside the session's allowed domains | 2026-12-08 |
| almarsguides.com, gamerevolution.com | - | outside the session's allowed domains | 2026-12-08 |

## Open questions
- ~~Whether a story save written to the Pak loads again through LOAD GAME.~~ It does (`02_stage05`). Still
  open: whether every stage clear offers SAVE? or only some ("CHECK POINT" in the ROM text).
- The way through stage 1 (what opens its exit) and the stage exits in general. Bosses are in stages 4, 12,
  16, 26, 31; which name (Deathmask, Cecile, Colonel Coleman per Wikipedia) belongs to which is open.
- Melee, C4 (which control "icon 11 down" is), items and medical kits: the tutorial teaches them in order
  after the wall lesson (`tut_wall`); its later lessons were not played.
- The mission clock's address; what killed Jean-Luc so fast behind the first container.
- What Sudden Death and the three difficulty settings change in numbers.
- ~~Whether Trial shows the stage-clear results.~~ It does, with TOTAL BEST POINTS, and the stage list then
  shows the record (`stage_clear_trial`, `menu_trial_record`); whether the record is written to the Pak was
  not checked.
- What starts the ending after stage 31 (Strategy "Stage 31").
- Button types B-D and the SIGHT / CAMERA settings.
