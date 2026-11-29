# Resident Evil 3: Nemesis - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Explore fixed-camera rooms, collect items and ammunition, solve item puzzles to open the way, fight or avoid
creatures, and survive Nemesis encounters, where live selections branch the scene **(verified: live_selection_1;
source for the branching)**. Saves at typewriters with Ink Ribbons **(source)**.

## 2. Systems
Go through every group; write "none" where the game has nothing, do not drop the group.

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | walk, run, turn, quick 180-degree turn, aim, fire, dodge, act (doors, check, pick up), status screen, map, pause | tank controls; quick turn = down + run; dodge = aim or fire at the moment of an attack (source) | d-pad, square, R1, cross, circle, L2 | quick turn 180 degrees in ~20 frames (RAM) | ../playbook.md Controls | options_keyconfig, battle_alley_fire | described (verified on screen except dodge) |
| Characters and progression | Jill throughout, Carlos in one section (source) | no levels or statistics | - | HP 200 (RAM) | - | inventory_status | described |
| Resources and economy | ammunition, healing items, Ink Ribbons; ammunition made from Gun Powder A/B/C and their mixes with the Reloading Tool | no money (source) | status screen combine | 13 gunpowder kinds in the item list (verified: game text) | ../playbook.md Item ids | inventory_status | described |
| Conflict | real-time shooting, enemies grab and bite; HP shown only as Fine/Caution/Danger | aim locks on the nearest enemy (R1) | R1, cross | Hand Gun 15 rounds; bites 60 HP (RAM) | - | battle_alley_fire, battle_zombie_grab | shown (preview) |
| Opponents | zombies, dogs, crows, Hunters, large mutants, Nemesis who pursues Jill through the city | Nemesis appears at scripted points (source) | - | - | content.md | boss_nemesis_first, battle_* | shown (preview) |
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
