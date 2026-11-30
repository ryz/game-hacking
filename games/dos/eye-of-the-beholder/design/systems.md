# eye-of-the-beholder - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/eye-of-the-beholder`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
Shot ids are those of the `main` set (`../shots/main/index.md`); the `start` set shows the same early steps in
play order (see [interface.md](interface.md), screen flow).

## 1. Core loop
The party of four walks the sewer grid square by square in a first-person view, in real time: monsters walk
toward the party and strike while the player acts **(verified, `battle_kobold_attack`)**. The player fights by
right-clicking the weapon hands of the front rank and the spell books and holy symbols of the casters
**(verified, `battle_hit`, `battle_magic_missile`)**, picks up and uses what lies on the floor **(verified,
`item_rock_taken`)**, opens doors with wall switches and buttons **(verified, `gameplay_door_open`,
`system_button_door`)**, and retreats to Camp to rest, regain spells and save **(verified, `menu_camp`,
`system_rest`)**. Kills give experience, experience gives levels **(verified, `system_levelup`)**; each level
deeper brings harder monsters (kobolds and leeches on level 1, skeletons and zombies on level 2, kuo-toa on
level 3) **(verified)**.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Move and turn | One square per step, four facings; forward, back, sidestep left/right, turn left/right; walls refuse with "You can't go that way." | keypad 7 8 9 4 5 6, cursor up, arrow buttons | - | playbook Controls | `env_l1_corridor_east`, `battle_kobold` (message) | shown |
| Player verbs | Attack with a hand | Right-click a weapon hand of a front-rank character: one swing, the damage or MISS is printed on the hand, the hand greys while it recovers | right-click hand | RYZ (long sword) hit a kobold for 3 **(verified)** | - | `battle_hit`, `battle_zombie_hit` | shown |
| Player verbs | Cast a spell | Right-click a spell book (mage) or holy symbol (cleric): a menu of memorized spells by level; click one; healing asks for a target portrait | right-click, click | - | interface.md | `battle_spell_menu`, `battle_cleric_menu`, `battle_magic_missile`, `battle_cure_target`, `battle_cure_done` | shown |
| Player verbs | Take, carry and throw items | Clicking an item on the floor puts it on the mouse pointer ("Rock taken."); clicking into the upper view throws it; `g` takes from the floor too | click, `g` | - | - | `item_rock_taken`, `item_rock_thrown` | shown |
| Player verbs | Drop and pick up items | An item on the pointer is dropped by clicking the floor at the bottom of the view (left or right half: (45,114), (130,114)); clicking it there again takes it back ("Iron rations taken."); a click higher on the floor keeps it on the pointer **(verified)** | click | - | interface.md | `item_on_pointer`, `item_dropped`, `item_picked_up` | shown |
| Player verbs | Use the wall | Click a wall switch or button in the view: levers and buttons open doors | click | lever click zone is its upper part **(verified)** | findings.md | `gameplay_lever`, `gameplay_door_open`, `system_button_door` | shown |
| Player verbs | Turn undead | A cleric turns undead; the message "EBO uses the power to turn undead!" appeared as zombies came into view, with no input | none seen | - | findings.md | `battle_zombie`, `battle_zombies_two` | shown |
| Player verbs | Camp | Camp menu: rest, memorize, pray, scribe scrolls, preferences, game options | `c`, CAMP button | - | interface.md | `menu_camp` | shown |
| Player verbs | Swap characters, eat food, use items (`u`), manipulate (`m`) | Rulebook: swap by clicking two name bars; food dropped on the food bar of the equipment screen | - | - | - | none: not tried in this run (no food found; `m`/`u` did nothing for the scout) | described |
| Characters and progression | Character generation | Per box: race and sex (12 choices), class (by race, multi-classes for non-humans), alignment (9, limited by class), face, rolled abilities (Reroll / Modify / Faces / Keep), name | click, cursor, Enter, typing | Paladin: Lawful Good only **(verified)** | playbook Party creation | `menu_chargen`, `system_race`, `system_class`, `system_alignment`, `system_faces`, `system_modify`, `system_faces_more`, `system_party_done` | shown |
| Characters and progression | Abilities | STR INT WIS DEX CON CHA, armor class, HP, level per class on the character info page | - | RYZ 15 9 12 11 9 9, HP 21 **(verified)** | playbook | `inventory_ryz_info`, `inventory_ebo_info`, `inventory_cubi_info` | shown |
| Characters and progression | Experience and levels | Every kill gives experience to the party; a level is announced in the message area ("RYZ has gained a level of experience.") | - | new characters 5000 EXP; one kobold gave RYZ 3 EXP **(RAM)**; fighter level 4 at 8000 (8001 shown as level 4) **(verified)**; multi-class splits EXP (EBO 2500/2500) **(verified)** | - | `system_levelup`, `inventory_levelup`, `inventory_ebo_info` | shown |
| Characters and progression | Party size | Four made at the start; up to six with characters found below (rulebook); Drop Character refuses below four | - | 4-6 | - | `system_drop_prompt` | shown |
| Resources and economy | Food | Each character has a FOOD bar on the equipment screen; rations refill it **(source: rulebook)** | - | - | - | `inventory_ryz` | described |
| Resources and economy | Money, shops | none: no money and no shops in the game **(source: rulebook)** | - | - | - | none: the game has none | described |
| Conflict | Real-time combat | Monsters act on their own clock; standing still is not safe | - | a kobold hit RYZ for 3 at once **(verified)**; a skeleton hit for 4, a kuo-toa for 5 and 6 **(verified)** | - | `battle_kobold_attack`, `battle_skeleton_hit`, `battle_kuotoa` | shown |
| Conflict | Ranks | Slots 1-2 are the front rank and can melee; 3-4 the rear, safe from melee while the front stands | - | rear rank was not hit in melee while the front lived **(verified)** | playbook | `hud_adventure` | shown |
| Conflict | Unconscious and dead | At 0 HP a portrait greys (unconscious); further damage kills (a skull) | - | - | - | `battle_knocked_out`, `battle_dead` | shown |
| Opponents | Monsters by level | Each level has its own monster kinds; they walk toward the party and fight in the view | - | see content.md | content.md | `battle_kobold`, `battle_leech`, `battle_skeletons`, `battle_zombie`, `battle_kuotoa_pair` | shown |
| Items and equipment | Equipment screen | Body slots around a figure, a backpack column on the left, HP and FOOD bars **(verified)** | click to pick up and place | - | interface.md | `inventory_ryz`, `inventory_condi`, `inventory_cubi` | shown |
| Abilities and magic | Mage spells | Memorized from the spell book in Camp into slots per level; cast once each; regained by resting | Camp > Memorize Spells | CUBI (mage 3): 2 first-level slots **(verified)** | - | `system_memorize`, `battle_spell_menu`, `battle_magic_missile` | shown |
| Abilities and magic | Cleric spells | Prayed for in Camp (paladins and clerics); same slots and rest rule | Camp > Pray for Spells | EBO (cleric 3): 2 first-level slots **(verified)** | - | `system_pray_pick`, `system_pray`, `battle_cleric_menu`, `battle_cure_done` | shown |
| Abilities and magic | Scribe scrolls | Mages copy mage scrolls into the book; without one: "You don't have any scrolls to be scribed." | Camp > Scribe Scrolls | - | - | `system_scribe` | shown |
| World and navigation | Levels | 12 levels of 32x32 squares; ladders link them | - | 12 **(source)**, 32x32 **(verified, map files)** | playbook | `env_l1_ladder`, `env_l2_corridor`, `env_l3_corridor` | shown |
| World and navigation | Orientation | No automap; a compass shows the facing | - | - | - | `hud_adventure` | shown |
| World and navigation | Doors and locks | Doors open with switches and buttons; some walls hold keyholes for keys | click | - | - | `gameplay_door_bones`, `gameplay_door_open`, `env_l2_door_button`, `env_l3_lock` | shown |
| Goals and gating | Story goal | Find the evil under Waterdeep (intro); the way back caves in | - | - | - | `cutscene_lords`, `gameplay_first_view` | shown |
| Goals and gating | Puzzles | Pressure plates, buttons, keys, illusory walls, teleporters (cluebook) | - | - | - | none: only the button and lever were found in this run | described |
| Chance | Ability rolls | Abilities are rolled; Reroll draws new ones, Modify sets them by hand | Reroll, Modify | - | - | `system_faces`, `system_modify` | shown |
| Chance | Hit rolls | A swing can miss ("MISS" on the hand) | - | - | - | `battle_zombie_hit` | shown |
| Failure and recovery | Game over | When all four are down: "All of your party has been defeated..." | - | - | - | `gameover_defeat` | shown |
| Failure and recovery | Healing | Cure Light Wounds on a chosen character; resting restores HP and spells | - | - | - | `battle_cure_done`, `system_rest` | shown |
| Saving and sessions | One save slot | Camp > Game Options > Save Game, asks "Are you sure...?"; Load Game; the shipped slot holds a pre-generated party | click | 1 slot **(verified)** | playbook | `menu_game_options`, `save_prompt`, `system_quit_prompt`, `extra_premade` | shown |
| Saving and sessions | Preferences | Tunes, sounds, bar graphs, mouse on/off | click to toggle | - | - | `options_prefs`, `options_tunes_off` | shown |
| Pacing and difficulty | Ramp by depth | Level 1: kobolds, leeches; level 2: skeletons with axes behind a button door, zombies; level 3: kuo-toa in pairs **(verified)** | - | - | content.md | `battle_kuotoa_pair` | shown |

## 3. How the systems feed each other
- Fights -> experience -> levels -> more HP and spell slots -> deeper levels.
- Spells are spent in fights -> Camp (rest) restores them and HP -> real-time monsters make resting a risk
  (rulebook: rest can be interrupted).
- Floor items (rocks, rations, scrolls) -> thrown, eaten, scribed into the spell book.
- Wall switches and buttons -> doors -> new areas and the monsters behind them (`system_button_door`).

## Open questions
- The level-1 ladder at (1,5) did not take the party down when stepped on after a warp; the cluebook puzzle
  (item on a plate + button) may gate it.
- Food consumption rate, the XP value of each monster, rest interruption.
