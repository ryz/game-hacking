# sweet-home - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/sweet-home`.
Shots are named by id in backticks; the file names are in `../shots/main/index.md` (set `main`) and
`../shots/start/index.md` (set `start`, the honest opening).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Five film-crew members trapped in the Mamiya mansion explore it room by room from a top-down view, alone or
in teams of up to three, switching between them at will (verified, `menu_change`). Each carries one tool no one
else has, and the mansion's obstacles each need one of them: glass shards the vacuum, ropes the lighter, frescoes
the camera, poison the first-aid kit, locked doors the key (verified for vacuum, lighter, camera, first-aid kit:
`system_vacuum_used`, `system_rope_burning`, `system_camera_photo`, `system_medkit_cured`). Rooms with
encounter zones throw first-person battles at whoever walks there (verified, `battle_menu`); a member who dies
stays dead (verified, `system_death_message`). Frescoes and notes carry the hints that lead from room to room
(verified, `system_camera_photo`), until Lady Mamiya is faced (source: Wikipedia).

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk | D-pad moves the selected character one 16-pixel square at a time; doorways allow only up/down | D-pad | about 1 pixel per frame (RAM) | playbook Controls | `env_entrance`, `env_main_hall_stairs` | shown |
| Player verbs | Change (こうたい) | pick which of the five to control; the view jumps to that member's room | A, menu | 5 members | [interface.md](interface.md) | `menu_change`, `14_change_list` | shown |
| Player verbs | Team up (なかま) | an adjacent member joins the controlled one; teams of up to three walk and fight together | A, menu | max 3 (source) | | `system_team_up` | shown |
| Player verbs | Talk (はなす) | speak with an adjacent member or person; "だれもいない" when nobody is there | A, menu | | | `menu_talk` | shown |
| Player verbs | Look (しらべる) | examine the square in front: frescoes, notes, items; "なにもないか..." when empty | A, menu | | | `menu_look`, `dialogue_fresco_look` | shown |
| Player verbs | Use / trade an item | the item list offers use (つかう) or trade (こうかん, hand it to a team-mate) | A, menu | 2 item slots + tool + weapon (RAM) | | `menu_items`, `menu_item_use` | shown (trade described) |
| Player verbs | Pause | Start shows "ストップ!" | Start | | | `menu_pause` | shown |
| Characters and progression | Five fixed characters | Kazuo (lighter, 150 HP), Akiko (first-aid kit, 100), Taguchi (camera, 120), Asuka (vacuum, 100), Emi (key, 100) | | start HP 150/100/120/100/100 (verified) | [content.md](content.md) | `hud_hp_list`, `12_hp_list` | shown |
| Characters and progression | Experience | defeated enemies give experience points to the fighter | | maggots: 6 points (verified) | | `battle_win` | shown |
| Characters and progression | Levels | experience raises level, HP and prayer points (source: Data Crystal level table) | | | | none: no level-up reached in budget | described |
| Resources and economy | Hit points | shown in the HP list (B) and in battle; damage is permanent until healed | | zombie claw: 68-70 per hit (verified) | | `hud_hp_list`, `battle_enemy_attack` | shown |
| Resources and economy | Prayer points (こころ) | praying in battle costs prayer points | | 15/15 at start, cost 2 per prayer (RAM) | | `battle_pray_gauge` | shown |
| Resources and economy | Healing items | tonics restore HP (source); no shops or money | | | | none: no tonic picked up | described |
| Conflict | Random encounters | rooms with encounter zones count steps down to a battle | | 30 steps at start (RAM) | playbook RAM map | `battle_zombie` | shown |
| Conflict | Battle commands | fight, pray, tool, run, call, chosen each round for the controlled member | A, menu | | [interface.md](interface.md) | `battle_menu`, `battle_fight`, `battle_tool`, `battle_call`, `battle_run` | shown |
| Conflict | Fight | unarmed attacks do almost nothing; weapons raise damage (source) | A | Asuka unarmed: 1 point (verified) | | `battle_fight` | shown |
| Conflict | Pray (こころ) | a bar sweeps 0-4; stopping it with A sets the strength of the prayer attack | A (timing) | stopped low: 1 point (verified) | | `battle_pray_gauge`, `battle_pray_result` | shown |
| Conflict | Run (にげる) | fleeing can fail; the zombie's gaze cursed Asuka as she tried | A | | | `battle_run` | shown |
| Conflict | Call (よぶ) | summons a member who is elsewhere into the fight (source) | A | | | `battle_call` | shown (list only) |
| Conflict | Status conditions | poison, curse, freeze, fear, sand trap, death (source: Data Crystal); poison is announced in the field | | | | `system_poisoned`, `battle_run` | shown |
| Conflict | Permanent death | at 0 HP a member is pulled into a wall, dies for good, and control passes to another | | | [findings.md](findings.md) | `system_hit_flash`, `system_death_scene`, `system_death_message`, `system_death_change` | shown |
| Opponents | Monster roster | 24 ordinary enemy types plus Lady Mamiya in two phases (verified by forcing each) | | | [content.md](content.md) | `battle_wisp` ... `battle_madman` | shown |
| Opponents | Bosses | Lady Mamiya taunts in her bedroom and fights in two forms | | | | `boss_mamiya_bedroom`, `boss_lady_mamiya`, `boss_lady_mamiya_transformed` | shown |
| Items and equipment | Personal tools | each member's tool works only for its owner and opens one kind of obstacle | menu Use | 5 tools | [content.md](content.md) | `system_vacuum_used`, `system_lighter_used`, `system_camera_tool`, `system_medkit_used`, `system_key_nothing` | shown |
| Items and equipment | Carried items and weapons | two item slots and one weapon per member; items solve puzzles (boards, ropes, keys) | | 2 + 1 slots (RAM) | | `menu_items` | shown (empty slots) |
| Abilities and magic | Prayer | see Pray; the only "magic" | | | | `battle_pray_gauge` | shown |
| World and navigation | Rooms and doors | about 75 rooms on ground floor, upper floor, basement, gardens and lakes; doors link them | | 79 room numbers (Data Crystal) | [content.md](content.md) | `env_fountain_room`, `env_west_lake`, `env_dungeon` | shown |
| World and navigation | Separated party | members left behind stay in their room; the view follows the selected one | | | | `menu_change`, `system_death_change` | shown |
| World and navigation | Obstacles | glass shards, ropes, rubble, floor gaps, locked doors block squares until the right tool or item is used | | | | `16_vacuum_menu`, `system_rope_burning`, `env_main_hall_stairs` | shown |
| World and navigation | Room events | some rooms speak or attack on entry (voice in the ice room, Lady Mamiya in her bedroom) | | | | `dialogue_ice_voice`, `boss_mamiya_bedroom` | shown |
| Goals and gating | Hints | frescoes (look, photograph) and notes tell what to do next | | frescoes come in sets of three (verified) | | `system_camera_photo`, `system_fresco_closeup` | shown |
| Goals and gating | Escape and endings | defeat Lady Mamiya; the ending depends on how many survive (source: Wikipedia) | | 5 endings (source) | | none: final area not reached | described |
| Chance | Encounters and damage | which monster appears and how hard it hits vary (verified: zombie 68 and 70) | | | | `battle_enemy_attack` | shown |
| Failure and recovery | Death and replacement items | the dead stay dead; items appear that stand in for a dead member's tool (source) | | | | `system_death_message` | shown (replacement items described) |
| Failure and recovery | Game over | when all are dead (source); not reached by poking HP | | | | none: see Open questions | open |
| Saving and sessions | Save anywhere | SAVE in the field menu writes the one battery save; then "continue playing?" | A, menu | 1 slot | | `menu_save`, `save_continue`, `25_save_prompt`, `26_saved` | shown |
| Saving and sessions | Give up | GIVE UP erases the save after two confirmations and returns to the title | A, menu | | | `menu_giveup` | shown |
| Pacing and difficulty | Early danger | a single zombie hit takes 70 of Asuka's 100 HP: fights are deadly from the first room | | (verified) | | `battle_enemy_attack` | shown |

## 3. How the systems feed each other
- Tools -> obstacles -> new rooms -> items and hints (frescoes) -> more rooms (verified for the first rooms).
- Rooms with encounter zones -> battles -> experience and lost HP -> healing items and the first-aid kit.
- Death -> a tool owner lost -> replacement items needed -> longer route (source).
- Teams -> stronger fights and shared turns, but members left alone elsewhere (source).

## Open questions
- Game over and the endings: not reached (all-dead poke did not trigger it).
- Emi's key on a locked door: the two doors tried said "nothing happened".
- Level-up screen, tonic use, trade between members, CALL bringing someone in.
