# WinBack: Covert Operations - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. The same shots also appear in [systems.md](systems.md) and
[content.md](content.md); overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py n64/winback`.

Facts carry a confidence tag as everywhere in this folder. A judgement is written as **Observation:** with
the reason, never as a fact. No set exists yet (scout stage, 2026-12-08): Shots cells name planned ids.

## 1. Conventions
- **Input:** one controller per player. Menus: stick or D-pad moves a highlighted bar, A or Start confirms, B
  goes back; lists wrap around (verified on the mode menu, OPTION and Trial). Play uses the stick, A, B, Z, R,
  the four C buttons and Start; L is unused unless a code is active (verified for L; [systems.md](systems.md)).
- **Layout:** play fills the screen with three permanent elements at the bottom: magazine (a stack of
  cartridges) and weapon icon with a spare count at the left, LIFE bar at the right (verified, `start`).
  Menus are dark panels with a red title bar on top and teal list buttons at the left (verified).
- **Text:** capitals throughout; slanted white type for dialogue with the speaker's name in yellow above it
  (verified: Steve, Dan, Jake); embossed metal buttons in menus; the selected entry is brighter (verified).
- **Feedback:** the life bar turns from green to yellow as it empties (verified at about half); aiming shows a
  red laser dot, a green cross-hair on a targeted enemy (verified), a red cursor on destructible objects and a
  blue cursor on things A can use (game text). Scenes are letterboxed (verified).
- **State visibility:** always: rounds in the magazine, weapon, life. On the pause screen: play time, area
  name, map, weapons with counts, items, team status (verified).
- **Help and onboarding:** a full spoken-text tutorial mode (verified opening); each versus rule set has a
  bullet-point rule page (game text); OPTION > CONTROLLER draws the button layout (verified).

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Koei logo, Omega Force logo | transition | power-on -> intro film | credits | "KOEI PRESENTS", "Produced by Omega Force" (verified) | Start skips | - | `boot_koei`, `boot_omega_force` | - |
| Intro film | transition | logos -> title | sets the scene | the satellite over Earth, Jean-Luc in a corridor (verified) | Start skips | - | `intro_satellite` | - |
| Title | screen | film -> mode menu; idle -> attract demo | start | logo, portrait, PRESS START, copyright (verified) | Start; button codes | codes answer with a gunshot (source; no sound here) | `title_screen` | **Observation:** it times out after a few seconds, which leaves little time for a ten-button code. |
| Pak message | message | Start on the title -> mode menu | tells that settings were read | "SYSTEM DATA ON CONTROLLER PAK 1 HAS BEEN LOADED." (verified) | timed | - | - (one second) | - |
| Mode menu | menu | title -> each mode | choose a mode | three entries visible of TUTORIAL / STORY / VERSUS / OPTION, plus TRIAL / MAX POWER / SUDDEN DEATH when unlocked (verified) | up/down, A/Start, B | - | `menu_modes`, `menu_modes_unlocked` | **Observation:** only three entries show at a time, so OPTION and unlocked modes are out of sight until scrolled. |
| LOAD GAME / NEW GAME | menu | STORY when a story save exists (inferred) | continue or restart | two entries (seen only in an inconsistent Pak state) | A, B | "WINBACK GAME DATA NOT FOUND. INSERT ORIGINAL CONTROLLER PAK." with OK when nothing can be loaded (verified wording) | `save_file_list` | - |
| Briefing and landing scenes | transition | NEW GAME -> stage 1 | story setup | helicopter "OVER WESTHAM MOUNTAINS", briefing dialogue, landing, "GO INTO MISSION !" (verified) | Start skips each | - | `intro_briefing`, `intro_helicopter`, `intro_landing` | - |
| Play view | screen | stage start | the game | third-person view behind Jean-Luc (verified) | all play controls | see Conventions | `hud_stage1` | - |
| Magazine and weapon | hud element | play view | ammunition | one cartridge per round, weapon icon, spare count or infinity sign (verified) | - | empties per shot, refills on reload (verified) | `hud_stage1` | - |
| LIFE bar | hud element | play view | health | green bar, yellow when low (verified) | - | - | `hud_stage1` | - |
| Scene dialogue | message | scripted points | story | speaker name, up to three lines (verified) | A advances in the tutorial (verified); timed in films | - | `dialogue_steve_tutorial` | - |
| Pause menu | menu | Start in play | status and settings | MAP / WEAPON / ITEM / TEAM / CONFIG / EXIT; clock (verified) | up/down, A, B | - | `pause_menu_map` | - |
| MAP | screen | pause | orientation | yellow wireframe of the area, position with view cone, a red dot, area name (verified; meaning of the dot: open) | - | - | `pause_menu_map` | - |
| WEAPON | screen | pause | weapons carried | slots with counts, a turning model, name, caliber, capacity (verified) | up/down | - | `pause_weapon` | - |
| ITEM | screen | pause | items carried | empty slots at the start (verified); "USE?" prompt (game text) | up/down, A | "MEDICAL KIT IS NOT NEEDED AT THIS TIME." (game text) | `pause_item` | - |
| TEAM | screen | pause | who is alive | ten names with a status light, portrait, ALIVE, age, weight, height (verified) | up/down | - | `pause_team` | - |
| CONFIG | menu | pause | settings in play | CONTROLLER / SOUND / QUIT GAME / EXIT (verified); "QUIT GAME?" (game text) | A, B | - | - | - |
| Stage clear | screen | stage exit | score | time, damage, kills, lethal hits, bonuses, points (game text) | A | - | `stage_clear_results` | - |
| SAVE? and file list | prompt, list | stage clear or check point (not yet seen) | save progress | numbered files: stage, difficulty, time; NO DATA; OVERWRITE?; GAME SAVED. (game text) | A, B | "THE DATA CANNOT BE SAVED" exists in the text | `save_prompt`, `save_file_list` | - |
| Game over | menu | death | recover | RETRY / CONTINUE / QUIT (game text) | A | - | `gameover_retry_continue` | - |
| Trial stage select | menu | TRIAL | pick a stage | areas at the left, that area's stages with best points and time at the right, difficulty in the title bar (verified) | up/down, A, B | - | `menu_trial_stage_select` | - |
| VERSUS setup | menu | VERSUS > 2 / 3 / 4 PLAYER | set up a match | MODE, STAGE, TIME, CHARACTER (portraits), CONTROLLER, QUIT, START (verified) | up/down, A opens a value list | - | `menu_versus_setup` | - |
| Versus play | screen | START | the match | split screen, one view per player with its own magazine and LIFE (verified for 2 players) | play controls | - | `extra_versus_split_screen` | - |
| OPTION | menu | mode menu | settings | GAME CONFIG / SOUND / CONTROLLER / RECORD / CONTROLLER PAK / EXIT (verified) | A, B | - | `option_top` | - |
| GAME CONFIG | menu | OPTION | difficulty | STORY MODE with its value (verified) | A changes | - | `option_game_config` | - |
| SOUND | menu | OPTION | audio | BGM VOLUME and SE VOLUME bars, SOUND TYPE (verified) | left/right (inferred) | - | `option_sound` | - |
| CONTROLLER | menu | OPTION | controls per player | 1P-4P; SIGHT CTRL, SIGHT SPD, CAMERA CTRL, CAMERA PAN, BUTTON TYPE; a pad drawing labelled CAPTURE, RELOAD, FIRE (verified) | A changes | - | `option_controller` | - |
| RECORD | screen | OPTION | best results | EASY / NORMAL / HARD: total score, game time (verified, all zero) | B | - | `option_record` | - |
| CONTROLLER PAK | menu | OPTION | save or load settings and unlocks | LOAD / SAVE / EXIT, then a list of Pak 1-4 with CANCEL (verified) | A | returns to the menu after saving (verified); "CONTROLLER PAK ERROR" exists in the text | `option_controller_pak` | - |

## 3. Screen flow
```
power-on -> Koei -> Omega Force -> intro film -> TITLE (PRESS START) <-> attract demo
TITLE --Start--> [Pak message] -> MODE MENU
  TUTORIAL -> Steve's lessons -> training run -> duel -> mode menu
  STORY -> (LOAD GAME / NEW GAME when a save exists) -> briefing -> landing -> STAGE 1 ... 31 -> ending
            stage: play <-> PAUSE (MAP, WEAPON, ITEM, TEAM, CONFIG) ; death -> RETRY / CONTINUE / QUIT
            stage exit -> STAGE CLEAR -> SAVE? -> file list -> next stage            (game text)
  TRIAL (unlocked) -> area -> stage -> play
  MAX POWER, SUDDEN DEATH (unlocked) -> as STORY
  VERSUS -> 2 / 3 / 4 PLAYER -> setup -> match -> RESULT
  OPTION -> GAME CONFIG | SOUND | CONTROLLER | RECORD | CONTROLLER PAK
```
(verified down to the first level of each branch; deeper steps marked game text)

## 4. Elements in detail
Play view at `start` (verified): magazine stack bottom left, eight cartridges for the handgun, one removed per
shot; next to it the weapon icon and under it the spare count in green (an infinity sign for the handgun,
"30 x 0" style for the sub-machine gun: rounds in the clip, spare magazines). LIFE with its bar bottom right.
With R held a thin red laser line runs from the weapon to a red dot; on an enemy in view a green cross-hair
marks the target.

## Open questions
- The stage-clear, save and game-over screens as drawn (only their text is known).
- What the red dot on the MAP marks.
- How SOUND and CONTROLLER values are changed (left/right or A), and BUTTON TYPE B-D layouts.
- The versus RESULT screen and the rule pages.
