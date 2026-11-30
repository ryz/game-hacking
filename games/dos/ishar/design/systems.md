# Ishar: Legend of the Fortress - systems (game-design lens)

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
| Player verbs | Step movement, ACTION menu, ATTACK button, tavern and shop choices | Move a square at a time and turn 90 degrees; each member has ACTION (give item/money, kill, dismiss, recruit, cast spell, pick lock, orientation, first aid, map) and ATTACK | keypad, F keys, mouse | - | ../playbook.md Controls | menu_action, menu_action_spell, system_orientation | described (verified on screen) |
| Characters and progression | Fixed hero, hired companions | Aramir (Warrior) starts alone; companions with class, race, level, strength, constitution, agility, intelligence are hired in taverns | Recruit, vote | Kyrian: Ranger, level 1, STR 16, CON 19, AGI 12, INT 9 (verified) | - | system_recruit_card, inventory_sheet | described (shots planned, not captured) |
| Resources and economy | Gold per member; food and rest | Each member carries his own gold; meals 500 and rooms 900 in the Angarahn tavern, a save costs 1000 | Give money, Eat, Sleep | start gold 2000 (Aramir) (verified) | - | system_tavern_meal, system_tavern_room, save_fee, shop_wares | described (shots planned, not captured) |
| Conflict | Real-time melee | Enemies walk up and strike continuously; each ATTACK press swings once, the button must recover before the next swing (source: manual) | ATTACK (F2...) | 3 warriors beaten by about 8 swings (verified) | - | battle_warriors, battle_won | described (shots planned, not captured) |
| Opponents | (kinds, group rules, special attacks, behaviour, where they appear) | | | | | | |
| Items and equipment | (kinds, slots, restrictions, charges, identification) | | | | | | |
| Abilities and magic | (lists, costs, learning, restrictions) | | | | | | |
| World and navigation | (structure, movement, maps, travel, light, doors and locks, traps, secrets) | | | | | | |
| Goals and gating | (quests, keys, what opens what, optional content, endings) | | | | | | |
| Chance | (what is random, what is fixed, what the player can influence) | | | | | | |
| Failure and recovery | Party death | When the party dies Krogh's face over a crystal ball ends the game (verified: `gameover`); reload a save | Load | - | - | gameover_krogh | described (shots planned, not captured) |
| Saving and sessions | Paid saves | Disk menu: save (fee 1000 gold, named file), load by name, new game, exit | keypad 9 | 1000 gold (verified) | - | save_disk_menu, save_fee, save_name | described (shots planned, not captured) |
| Pacing and difficulty | (how it ramps, where it gates, what it asks of a new player) | | | | | | |

## 3. How the systems feed each other
The loops between systems (e.g. fights give experience and money, money buys training, training raises
statistics, statistics decide fights): a short list or a small diagram in text.

## Open questions
