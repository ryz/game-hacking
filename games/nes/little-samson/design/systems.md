# Little Samson - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/little-samson`.
Shots are named by id (set `main` unless a `start` id is given; file names in `../shots/<set>/index.md`).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
The player runs a side-scrolling stage from left to right (and up shafts), defeating or avoiding enemies with the
active hero's attack, and switches between four heroes whose movement and attack suit different obstacles. Each
stage ends at a boss whose life bar appears top right; beating it shows a four-symbol password for the next stage
**(verified: `boss_green_warlord_beast`, `save_password_shown`)**. The four opening stages are played one hero at a
time in any order from a stage select **(verified: `start` set `09_stage_select` ... `23_stage_select_again`)**;
afterwards the stages are linear with all four heroes **(verified by password starts; order source)**.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk, jump | Left/Right walk, A jumps; Samson jumps highest **(verified; height source)** | D-pad, A | | | `system_samson_jump` | shown |
| Player verbs | Attack per hero | B: Samson throws a bell, Kikira breathes a fireball, Gamm punches, K.O. drops a bomb that bursts a moment later **(verified)** | B | bomb bursts about 60 frames after the press **(verified: `system_ko_bomb`)** | | `system_samson_bell`, `system_kikira_fire`, `system_gamm_punch`, `system_ko_bomb` | shown |
| Player verbs | Charged fire (Kikira) | holding B makes Kikira glow; on release a larger fireball flies **(verified)** | hold B | about 90 frames held in the shot | | `system_kikira_charge`, `system_kikira_charged_fire` | shown |
| Player verbs | Hover (Kikira) | A again in the air flaps the wings and keeps Kikira aloft; her stage is crossed mostly in the air **(verified)** | A | | | `system_kikira_fly`, `start` `13_fire_worms`, `14_worm_stacks` | shown |
| Player verbs | Wall climbing (Samson, K.O.) | Samson grabs a wall on contact and climbs a shaft by jumping again and again against it (short A presses while holding toward the wall) **(verified)**; K.O. climbs too **(source)** | A + direction | 14-frame jumps (source: TAS forum) climb about 200 pixels in 8 jumps **(verified)** | | `system_samson_climb`, `start` `26_wall_jump` | shown |
| Player verbs | Hero choice in later stages | any hero can run any stage from the switch screen **(verified)** | Start | | | `gameplay_l0c_gamm`, `gameplay_l09_ko` | shown |
| Player verbs | Spike walking (Gamm) | Gamm stands on spikes without damage **(verified)** | | | | `system_gamm_spikes` | shown |
| Characters and progression | Four heroes, switch | Start opens the switch screen: life bars labelled L D G M, P = lives; Left/Right picks, Start confirms; the new hero appears in place **(verified)** | Start, Left/Right | | | `system_switch_menu`, `system_switch_kikira`, `system_switch_gamm`, `system_switch_ko` | shown |
| Characters and progression | Party grows | an opening stage is played by its hero alone; at its end the hero meets Samson before the castle **(verified: Kikira)**; password starts have all four **(verified)** | | | | `start` `22_meets_samson`, `system_switch_menu` | shown |
| Characters and progression | Life bars | one bar per hero, 2 points per segment: at a new game Samson 8, Kikira 8, Gamm 16, K.O. 4 **(RAM)**; from a late password Samson has 20 **(RAM)**; bars grow during the game **(source: crystal orb)** | | see left | | `hud_boss_bars`, `system_switch_menu` | shown |
| Resources and economy | none | no money, score or ammunition; attacks are unlimited **(verified)** | | | | none: nothing to show | described |
| Conflict | Contact damage | enemies and their shots take life on touch; the hero blinks and cannot be hurt for a moment **(verified: `start` `12_lava_pits` life drop, RAM)** | | Kikira lost 2 points to a worm **(RAM)** | | `start` `14_worm_stacks` | shown |
| Opponents | Stage enemies | slugs, blue shell creatures in shafts, whirlwinds and pink worm stacks in the sky **(verified)** | | | content.md | `start` `25_samson_shaft`, `27_shell`, `16_whirlwind` | shown |
| Opponents | Bosses with a life bar | the boss's bar appears top right as it fills; one hit takes part of it; at zero many bosses change into a second form, some with a second bar **(verified)** | | green warlord 32 points, winged boss 40 then 64, others 48-72 **(RAM)** | content.md | `boss_green_warlord`, `boss_green_warlord_beast`, `gameplay_l07_run`, `boss_l1a`, `boss_l1a_beast`, `boss_yellow_winged`, `boss_bone_dragon`, `hud_boss_bars` | shown |
| Items and equipment | Pick-ups | items lie on the stage: a heart was seen on Kikira's fortress **(verified)**; bells, crystal orbs, potions and 1-ups exist **(source: Wikipedia)** | touch | Kikira's life read 6 before the heart and 12 after the stage **(RAM)** | | `start` `19_heart` | shown |
| Abilities and magic | none | no spells; each hero's single attack is its ability (rows above) | | | | none: covered by the attack rows | described |
| World and navigation | Stages | side-scrolling stages, some turning into vertical shafts; about 25 stages: 4 opening stages, a crab pit, 17 numbered stages, then the final hall **(verified by warp and passwords)** | | | ../playbook.md | `env_samson_start`, `env_l06`, `env_l12`, `env_final` | shown |
| World and navigation | Hazards | lava pits, fang-lined pits, spikes, bottomless drops **(verified)** | | | | `start` `12_lava_pits`, `env_l05`, `env_l15`, `env_l0d` | shown |
| Goals and gating | Opening stage select | four opening stages, any order; a cleared stage returns to the select **(verified)** | Up/Down, Start | | | `map_stage_select`, `map_stage_select_ko`, `start` `23_stage_select_again` | shown |
| Goals and gating | Stage clear | an opening stage ends with a short scene at the heroes' castle **(verified: Kikira)**; a boss stage ends with the password **(verified)** | | | | `start` `21_castle_dusk`, `save_password_shown` | shown |
| Goals and gating | Skull castle and final hall | a cutscene raises the skull castle before the last stages; the throne hall with a pink-robed figure ends the game; her fight pushes the hero back **(verified screens)** | | | | `cutscene_skull_castle`, `env_final`, `boss_final` | shown |
| Goals and gating | Difficulty | EASY or NORMAL at a new game; Easy has no passwords past level 11 and does not reach the true end **(source; table verified)** | Up/Down, Start | | | `menu_difficulty`, `start` `08_normal` | shown |
| Chance | Enemy timing | bosses teleport and throw at changing moments; small changes of input timing change the fight **(verified)** | | | | `boss_green_warlord` | shown |
| Failure and recovery | Lives, game over | a life is lost when a bar empties or in a pit; shared lives (2 at a new game, 3 from a password **(verified)**); at none GAME OVER, then CONTINUE / END **(verified)** | Up/Down, Start | | | `gameover_screen`, `gameover_continue` | shown |
| Saving and sessions | Passwords | after each boss a 4-symbol password (32 symbols) is shown; entered from PASSWORD on the title menu; it restores the stage with all heroes and 3 lives **(verified)** | D-pad, A, B, Start | 21 table rows Easy + Normal | ../playbook.md | `save_password_shown`, `save_password_entry`, `save_password_empty` | shown |
| Pacing and difficulty | Ramp | opening stages teach one hero each; later stages mix hazards that need different heroes (Gamm's spikes, Samson's shafts) **(inferred)** | | | | `system_gamm_spikes`, `system_samson_climb` | described |

## 3. How the systems feed each other
- Opening stages -> heroes join -> the switch screen gives four tools -> each stage's obstacles call for one of them.
- Boss beaten -> password -> the next session starts at that stage with all heroes and 3 lives.
- Pick-ups (hearts, crystal orbs) -> longer or refilled bars -> more room for mistakes before a life is lost.

## Open questions
- Exact effect of each pick-up (heart, bell, crystal orb, potion, 1-up): only the heart was seen.
- Damage per enemy and per boss attack; how the second boss forms' life is stored (the bar did not follow the
  first-form value).
- The ending after the final hall (not reached).
