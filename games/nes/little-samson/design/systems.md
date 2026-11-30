# Little Samson - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
What the player does over and over, in three to five sentences, and what changes between loops.

## 2. Systems
Go through every group; write "none" where the game has nothing, do not drop the group.

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk, jump | Left/Right walk, A jumps **(verified)** | D-pad, A | | | system_samson_jump | described |
| Player verbs | Attack per hero | B: Samson bell, Kikira fire, Gamm punch **(verified)**, K.O. bomb **(source)** | B | | | system_samson_bell, system_kikira_fire, system_gamm_punch | described |
| Player verbs | Hover (Kikira) | A again in the air flaps and hovers briefly **(verified)** | A | | | system_kikira_fly | described |
| Player verbs | Climb (Samson, K.O.) | cling to walls and ceilings **(source)** | D-pad | | | | open |
| Characters and progression | Hero switch | Start screen: Left/Right picks a hero, Start confirms; shows all life bars and lives **(verified)** | Start, Left/Right | | | system_switch_menu | described |
| Characters and progression | Life bars | one per hero, 2 points per segment: Samson 8, Kikira 8, Gamm 16, K.O. 4 at the start **(RAM)**; crystal orbs lengthen **(source)** | | | | hud_bar | described |
| Failure and recovery | Lives, game over | shared lives (2 at a new game, 3 from a password **(verified)**); GAME OVER then CONTINUE / END **(verified)** | | | | gameover_screen, gameover_continue | described |
| Saving | Passwords | 4 symbols from 32; one per stage and difficulty; shown after each boss **(source)**, entered from the title **(verified)** | D-pad, A, B, Start | 21 rows, Easy and Normal | ../playbook.md | save_password_entry | described |
| Goals and gating | Stage select, then linear stages | four opening stages in any order, each with one hero; then linear stages with all **(verified screens; order source)** | | about 20 stages | ../playbook.md Game structure | map_stage_select | described |
| Characters and progression | (creation, classes, statistics, levels, abilities, ageing) | | | | | | |
| Resources and economy | (money, food, ammunition, time; sources and sinks, prices) | | | | | | |
| Conflict | (turn order, hit and damage rules, defences, status conditions, death, fleeing, bargaining) | | | | | | |
| Opponents | (kinds, group rules, special attacks, behaviour, where they appear) | | | | | | |
| Items and equipment | (kinds, slots, restrictions, charges, identification) | | | | | | |
| Abilities and magic | (lists, costs, learning, restrictions) | | | | | | |
| World and navigation | (structure, movement, maps, travel, light, doors and locks, traps, secrets) | | | | | | |
| Goals and gating | (quests, keys, what opens what, optional content, endings) | | | | | | |
| Chance | (what is random, what is fixed, what the player can influence) | | | | | | |
| Failure and recovery | (ways to lose, penalties, how to come back) | | | | | | |
| Saving and sessions | (where, when, what is kept, what is lost) | | | | | | |
| Pacing and difficulty | (how it ramps, where it gates, what it asks of a new player) | | | | | | |

## 3. How the systems feed each other
The loops between systems (e.g. fights give experience and money, money buys training, training raises
statistics, statistics decide fights): a short list or a small diagram in text.

## Open questions
