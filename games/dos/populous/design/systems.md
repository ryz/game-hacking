# Populous (DOS) - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py populous`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
Shot files: `M:` = `../shots/main/`, `S:` = `../shots/start/` (names as in each set's `index.md`).

## 1. Core loop
The player is a god who never commands people directly. They shape the land with the pointer (left click
raises a corner of the close-up map by one step, right click lowers it) so that their walkers find flat ground;
walkers settle there and the settlement grows with the flat area around it, from a hut to a castle **(verified,
start set 07-14, `town`, `fast1`)**. Settlements breed new walkers, who leave to settle further, and the size of
the population fills the manna bar; manna buys Divine Interventions that reshape the world or hurt the Evil
deity's people **(source; manna rising with time and population: RAM)**. A world ends when one side has no
walkers and no settlements left: Game Won or Game Lost, then the next world of the Conquest chain
**(verified: M: populous_dos_eu_ending_ending_game_won.png, populous_dos_eu_ending_ending_conquered.png)**.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Raise land | left click on the close-up raises the corner under the pointer one step; neighbours follow so no step exceeds one | left click (mouse1) | costs a little manna per click (406 -> 343 for 4 clicks, RAM) | playbook Controls | M: populous_dos_eu_system_system_raise_land.png; S: populous_dos_eu_07_system_raise_coast.start.png, populous_dos_eu_12_system_raise_by_huts.start.png | shown |
| Player verbs | Lower land | right click lowers the corner one step; land lowered below sea level becomes sea | right click (mouse2) | - | playbook Controls | none: a lowered corner looks like any slope at native size | described (verified in play by the scout) |
| Player verbs | Move the view | click on the Book of Worlds to centre the close-up there; arrow icons scroll it; F1-F8 jump to the map cursor, shield, knight, battle, papal magnet, leader, small settlement, settlement | click, F-keys | close-up 8x8 squares of a 64x64 world (source) | interface.md 4 | S: populous_dos_eu_11_map_book_view.start.png, populous_dos_eu_09_gameplay_zoom_settlement.start.png, populous_dos_eu_10_gameplay_zoom_leader.start.png; M: populous_dos_eu_gameplay_gameplay_desert_start.png | shown |
| Player verbs | Papal magnet | `p` then a click places the ankh; the leader and (with the behaviour icon) all walkers go there | `p` + click | about 0 manna, first on the bar (source) | content.md 5 | M: populous_dos_eu_system_system_papal_magnet.png | shown |
| Player verbs | Behaviour modes | four icons (or shift+F1-F4): settle, go to papal magnet, gather then settle, fight then settle | icons, shift+F1-F4 | - | manual (README Sources) | none: the effect needs minutes of play and is not visible in one frame | described (source) |
| Player verbs | Query shield | the `?` icon turns the pointer into a shield; a click on a walker or settlement fills the shield panel | `?` icon, click | - | interface.md 4 | none: one click test filled nothing (playbook Open) | open |
| Player verbs | Game speed | holding alt+s makes the game run much faster; shift+s slower | alt+s held | one hold of 200 frames turned 4 minutes of PC-vs-PC play from huts into castles (verified `fast1`) | playbook | M: populous_dos_eu_gameplay_gameplay_first_towns.png (built at top speed) | shown |
| Player verbs | Pause, music, effects | `z` pauses; F10/shift+F10 music and effects; icons bottom right | keys, icons | - | playbook Controls | none: no visible change in tests | described (source) |
| Characters and progression | Walkers and settlements | a walker on flat land settles; a settlement's size follows the flat land around it: hut, larger houses, tower, castle (5x5 flat, source); full settlements send out new walkers | land shaping | castle needs 5x5 flat squares (source) | content.md 6 | S: populous_dos_eu_08_gameplay_first_huts.start.png, populous_dos_eu_14_gameplay_three_settlements.start.png; M: populous_dos_eu_gameplay_gameplay_first_towns.png, populous_dos_eu_gameplay_gameplay_castles.png, populous_dos_eu_gameplay_gameplay_castles_late.png | shown |
| Characters and progression | Leader and knight | one walker carries the ankh (leader); Knight turns him into a knight who attacks the nearest enemy settlement | `k` | knight ~7500 manna (scout, RAM) | content.md 6 | S: populous_dos_eu_10_gameplay_zoom_leader.start.png; knight: none, see Open questions | shown (leader); described (knight) |
| Resources and economy | Manna | one number per deity, 0 to 65535, rises with population, spent on interventions; shown only as a marker on the bar of eight icons | - | flood costs about 40000 (60000 -> 20008, RAM); earthquake ~2500, swamp ~5000, volcano ~10000 (scout, RAM) | findings.md | M: populous_dos_eu_hud_hud_play_screen.png | shown |
| Conflict | Battles | walkers of both sides that meet fight; a walker entering an enemy settlement fights its owner; tallied as Battles Won | - | Genesis PC-vs-PC: 446 won against 654 (verified) | - | M: populous_dos_eu_gameplay_gameplay_walkers_castles.png, populous_dos_eu_ending_ending_game_won.png | shown (tally); the fight itself not caught |
| Conflict | Earthquake | breaks up the land of the close-up into uneven steps | `q` | ~2500 manna | content.md 5 | M: populous_dos_eu_system_system_earthquake.png | shown |
| Conflict | Swamp | turns flat squares round the close-up centre into swamp; walkers that step in drown; bottomless or shallow per world | `s` | ~5000 manna | content.md 5 | M: populous_dos_eu_system_system_swamp.png | shown |
| Conflict | Volcano | raises a rocky mound at the close-up centre, covered with rocks | `v` | ~10000 manna | content.md 5 | M: populous_dos_eu_system_system_volcano.png | shown |
| Conflict | Flood | raises the sea one step over the whole world; on worlds where water is fatal every walker in the water dies | `f` | ~40000 manna: needs more than 32767, so it never fires early (findings.md) | findings.md | M: populous_dos_eu_system_system_flood.png, populous_dos_eu_gameover_gameover_flood.png | shown |
| Conflict | Armageddon | both papal magnets move to the world centre, everyone leaves home and marches there; the final battle decides the world | `w` | must be ticked in Options for Good first; given 65000 manna (findings.md) | findings.md | M: populous_dos_eu_system_system_armageddon.png, populous_dos_eu_gameover_gameover_armageddon.png | shown |
| Opponents | Evil deity | the computer plays the other side with its own manna and powers; reactions, rating and allowed powers per world (World to Conquer) and per Options for Evil | Options for Evil | Genesis: reactions very slow, rating very poor, no powers (verified) | content.md 3 | M: populous_dos_eu_menu_menu_world_to_conquer.png, populous_dos_eu_options_options_evil.png | shown |
| Items and equipment | none | the game has no items | - | - | - | - | none |
| Abilities and magic | Divine Interventions | eight powers on the manna bar in rising cost: raise land, papal magnet, earthquake, swamp, knight, volcano, flood, armageddon; each world allows a subset per side | keys or bar | above | content.md 5 | rows above | shown |
| World and navigation | Worlds and landscapes | 64x64 worlds; landscape sets change look and rules (Grassy Plains, Desert, Snow and Ice, Rock and Lava; Promised Lands: Bit Plains, Wild West, Blockland, Silly World) | Paint Map `=` / `-` | 9 entries in WORLD.DAT | content.md 2 | M: populous_dos_eu_gameplay_env_paint_grass.png ... populous_dos_eu_gameplay_env_paint_silly.png | shown |
| World and navigation | Paint Map | Custom games only: edit the world, change its landscape, place people, trees, rocks | Game Setup > Paint Map, keys F1-F9 | - | interface.md | M: env_paint shots | shown (landscape change); tools described (source) |
| Goals and gating | Conquest chain | a world is won by destroying all enemy walkers and settlements; the next world's name (a password) is announced: Genesis -> Hurtoutord | - | 5 world names known (playbook) | content.md 2 | M: populous_dos_eu_ending_ending_conquered.png, populous_dos_eu_menu_menu_world_hurtoutord.png, populous_dos_eu_menu_menu_world_desert.png | shown |
| Goals and gating | Custom game | free play on a chosen world with chosen options and powers | Game Setup, Game Options | - | interface.md | M: populous_dos_eu_options_options_game.png, populous_dos_eu_ending_ending_custom_won.png | shown |
| Goals and gating | Tutorial | a practice world from the title (F1), starts paused | F1 | - | - | M: populous_dos_eu_gameplay_gameplay_tutorial.png | shown |
| Chance | Walker movement and battles | where walkers wander and who wins a fight is not set by the player; the same inputs give the same game here (fixed seed) | - | - | - | - | described |
| Failure and recovery | Game Lost | when the Good side has no walkers and settlements, or on Surrender; the table offers TRY IT AGAIN | Game Setup > Surrender | lost tables: score 500 (surrender, flood), 5030 (armageddon) | findings.md | M: populous_dos_eu_gameover_gameover_surrender.png, populous_dos_eu_gameover_gameover_flood.png, populous_dos_eu_gameover_gameover_armageddon.png | shown |
| Failure and recovery | Restart / next map | Game Setup: Restart this Map, Move to Next Map | Game Setup | on Genesis both gave the same fresh map (verified preview) | findings.md | M: populous_dos_eu_menu_menu_game_setup.png | shown (menu) |
| Saving and sessions | Save and load | any time through Game Setup, to a named .GAM file on any drive | Game Setup, file name | - | interface.md | M: populous_dos_eu_save_save_dialog.png, populous_dos_eu_save_load_dialog.png; S: populous_dos_eu_16_save_save_dialog.start.png, populous_dos_eu_17_save_save_name.start.png, populous_dos_eu_18_gameplay_saved_play.start.png | shown |
| Pacing and difficulty | Per-world settings | each world sets the opponent's reactions and rating, building rule, swamps, water, and both sides' powers; Options for Good/Evil set aggression and rate | World to Conquer; Options | Genesis: everything easy, water fatal (verified) | content.md 2 | M: populous_dos_eu_menu_menu_world_to_conquer.png, populous_dos_eu_options_options_good.png | shown |
| Pacing and difficulty | Computer helps | Game Setup PC vs PC lets the computer play the Good side as well | Game Setup | Genesis won by the computer in about 18 minutes at top speed (verified `won`) | - | M: populous_dos_eu_ending_ending_game_won.png | shown |

## 3. How the systems feed each other
- Land shaping -> flat land -> settlements grow -> more walkers and more manna -> interventions.
- Walkers leave full settlements -> meet enemies -> battles -> settlements change hands.
- Manna -> earthquake / swamp / volcano break the enemy's flat land -> his settlements shrink -> less enemy manna.
- Flood and armageddon end the slow loop: flood kills on fatal-water worlds, armageddon forces one final battle.
- A won world -> the next world name -> harder settings (reactions, rating, his powers).

## Open questions
- Knight: `k` with ~21700 manna on the developed Genesis gave no visible knight and the manna was not spent
  (scout saw it spend ~7500 at the start): maybe there was no leader then.
- Query shield: no filled shield seen.
- Score: every Genesis table read 500 (won by the computer, lost by surrender, lost by flood); custom won
  148650, armageddon lost 5030. How the score is made is not known.
- Exact manna costs of papal magnet, knight and armageddon; the manna gained per walker.
