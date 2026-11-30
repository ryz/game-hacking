# fire-emblem - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. The same shots
also appear in [interface.md](interface.md), which looks at the screens themselves, and in
[content.md](content.md), which shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/fire-emblem`.
Shot ids are from the `main` set (`../shots/main/index.md`) unless marked "start" (`../shots/start/index.md`).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Each chapter is one map. On the player phase the player moves every unit once (move, then act: attack, visit,
talk, use a staff or item, or wait); then the enemy phase plays all enemy units; the turn counter rises
**(verified: start set, turns 1-4)**. Fights cut to a side-view battle screen; hits give experience, 100 EXP
gives a level **(verified: `system_levelup`)**. The chapter ends when Mars moves onto the boss castle and takes
CASTLE; the game saves, the next chapter opens with a talk scene **(verified: `system_castle_command`,
`save_prompt`)**. Between loops the army grows (recruits by talk or by script), units level and promote, money
from villages buys weapons, and losses are permanent.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Select and move | A on a unit shows its window; the cursor then moves only inside the unit's reachable squares; A on a square moves there and opens the command menu (verified) | D-pad, A, B | movement 5-10 squares by class (RAM: Mars 7, cavaliers 9, Jeigan 10, archer 5) | [interface.md](interface.md) | `gameplay_command_attack`, `inventory_unit_window`, start `13_command_menu` | shown |
| Player verbs | Attack | Attack, choose a weapon, choose a target (D-pad cycles), the battle runs by itself (verified) | A | | section 3 | `gameplay_command_attack`, `battle_weapon_select`, `battle_attack` | shown |
| Player verbs | Standby | ends the unit's action without acting (verified) | A | | | `gameplay_command_attack` | shown |
| Player verbs | Visit | a unit on a village gate visits: the elder talks and may give money (verified: 10000G in chapter 1) | A | 10000G | | start `21_visit_command`, `23_village_gold` | shown |
| Player verbs | Talk | a unit next to a particular enemy may talk; the right pair recruits him (Sheeda and Navarre, chapter 3) (verified) | A | | section 4 | `system_talk_command`, `dialogue_talk_sheeda`, `dialogue_recruit_navarre` | shown |
| Player verbs | Castle (seize) | Mars on the boss castle gate clears the chapter (verified chapter 1) | A | | | `system_castle_command`, `system_next_story` | shown |
| Player verbs | Item: use, equip, discard | the Item command lists the four items; one chosen offers Use / Discard (items) or Equip / Discard (weapons) (verified) | A | 4 item slots per unit (RAM) | | `inventory_item_list`, `system_item_use`, `system_discard` | shown |
| Player verbs | Staff | a cleric next to a wounded unit chooses Staff, the staff and the target (verified) | A | Live healed 9 HP (verified) | | `system_staff_command`, `battle_heal_chant`, `battle_heal_done` | shown |
| Player verbs | Arena | a unit on the arena building fights an arena opponent for a prize (verified) | A, Yes/No | prize 1060G offered to level 1 Mars (verified) | section 5 | `system_arena_command`, `minigame_arena_wager`, `minigame_arena_fight` | shown |
| Player verbs | Convoy, armory | shop buildings: an armory sells weapons; in chapters 4 and 8 the building offers Convoy, the storage keeper (verified) | A | armory: Iron sword 320G, Steel sword 550G, Hand axe 450G (verified) | section 5 | `shop_armory`, `system_convoy_command`, `system_convoy_open` | shown |
| Player verbs | Map menu | List, Storage, Funds, Suspend, Switch, End turn (verified) | A on an empty square or a unit that has moved, Select | | [interface.md](interface.md) | `menu_map`, `inventory_list`, `inventory_storage`, `system_funds` | shown |
| Player verbs | End turn | hands over to the enemy phase (verified) | map menu | enemy phase about 1800-3500 frames in chapter 1 (verified) | | start `24_end_turn`, `gameplay_enemy_phase` | shown |
| Characters and progression | Classes | fixed per character; 24 classes from Social knight to Earth dragon (RAM: class names read through the unit window) | none | see [content.md](content.md) | | `extra_attract_class`, `inventory_unit_status` | shown |
| Characters and progression | Statistics | strength, skill, weapon level, speed, luck, defense, movement, resistance, HP, EXP (verified) | none | Abel level 1: 6/7/6/7/2/7/9/0, HP 18 | | `inventory_unit_status` | shown |
| Characters and progression | Experience | each fight gives EXP; a hit without a kill gives little, a kill more (verified: 11 EXP for one hit on a thief, 40 for killing it, 24 for a pirate) | none | 100 EXP = one level (RAM: 95 + 40 gave level 10) | | `battle_exp`, start `20_thief_fell` | shown |
| Characters and progression | Level up | each statistic rises by 1 by chance; the gains are listed one per line (verified: weapon level, speed, luck, max HP) | A | | | `system_levelup` | shown |
| Characters and progression | Promotion | a class item used on a level 10 unit changes the class (Knight crest: Social knight to Paladin) with a lightning scene (verified at level 10; lower levels not tested) | Item, Use | | | `system_promotion`, `system_promotion_done` | shown |
| Characters and progression | Recruiting | some enemies join when the right unit talks to them; others join by script (Oguma and 3 men in chapter 2, Julian and Lena in chapter 3, Caesar in chapter 8) (verified) | Talk | | | `dialogue_ch2_oguma`, `dialogue_recruit_navarre` | shown |
| Resources and economy | Gold | shown x10 on Funds; villages give it, armories take it (verified) | none | start 2000G; chapter 1 village +10000G (verified) | | `system_funds`, start `23_village_gold` | shown |
| Resources and economy | Weapon uses | every weapon and staff has uses; one is spent per hit (RAM: Javelin 22 to 21, Iron lance 42 to 41) | none | Iron lance 42, Javelin 22, Rapier 28 (verified) | | `inventory_unit_window` | shown |
| Resources and economy | Storage | the convoy holds 40 items (verified: "40 slots open") | map menu, convoy building | 40 | | `inventory_storage`, `system_convoy_open` | shown |
| Conflict | Phases | player phase then enemy phase, each unit acts once (verified) | End turn | | | `gameplay_enemy_phase`, start `25_enemy_phase` | shown |
| Conflict | Battle round | attack, counterattack by the defender if in range, then a follow-up by the faster side (verified: Abel speed 11 vs thief 9 gets "Abel's follow-up!") | none | | | `battle_attack`, `battle_follow_up`, start `18_thief_counter` | shown |
| Conflict | Terrain | the battle screen shows each side's terrain and its avoid bonus (verified) | where to stand | plain 5%, forest 15%, town 0%, sky 0% (verified) | | `battle_terrain`, start `31_gordon_arrow`, start `28_enemy_attack` | shown |
| Conflict | Range | lances, swords and axes hit adjacent; bows hit at two squares (verified: Gordon); javelins at one or two (source) | | | | start `31_gordon_arrow` | shown |
| Conflict | Magic | tomes are cast ("Fire chanted!") and damage regardless of the caster's strength (inferred) | Attack with a tome | Fire: 5 damage to a thief (verified) | | `battle_magic_fire`, `battle_magic_damage` | shown |
| Conflict | Death | a unit at 0 HP "fell" and is removed for good (verified for enemies; permanent for the player's units: source Wikipedia) | none | | | start `20_thief_fell`, `gameover_mars_fell` | shown |
| Opponents | Enemy army | each chapter has a fixed roster; bosses stand on or by the castle (verified chapter 1: Gazack by Talis castle) | none | chapter 1: 13 pirates and hunters, 1 thief, boss Gazack level 5 HP 24 (RAM) | [content.md](content.md) | `boss_gazack`, `env_ch1_start` | shown |
| Opponents | Enemy behaviour | thieves head for villages; pirates walk on water; most castle guards stay put until a unit is near (verified chapter 1, turns 1-4) | none | | | start `25_enemy_phase` | shown |
| Opponents | Dragons | Mamkute turn into dragons in battle and breathe fire (verified: Mediuth) | none | Mediuth LV20 HP 45; breath 23 damage to level 1 Mars (verified) | | `boss_medeus_transform`, `boss_medeus_breath` | shown |
| Items and equipment | Items | weapons, tomes, staves, rings and stat boosters, keys, promotion items, orbs, the Fire Emblem (RAM: 91 item names read) | Item | | [content.md](content.md) | `inventory_item_list` | shown |
| Abilities and magic | Staves | Live heals, Relive, Recover, Warp, Reserve, MShield and others (RAM: names); only clerics, bishops and similar use them (inferred) | Staff | | | `battle_heal_chant` | shown |
| World and navigation | Chapter maps | 25 maps, scrolling top-down grids with plains, forests, mountains, rivers, bridges, sea, sand, castle interiors (verified) | cursor | map up to 31 wide (RAM) | [content.md](content.md) | `env_ch3`, `env_ch15`, `env_ch25` | shown |
| World and navigation | Buildings | villages (Visit), shop buildings (armory, convoy), arenas, houses (no command), the castle gate (Castle) (verified) | move onto | | | `system_arena_command`, `system_convoy_command`, start `21_visit_command` | shown |
| Goals and gating | Chapter goal | seize the castle; the boss need not be beaten in rule terms, but stands on or next to the gate (inferred) | Castle | | | `system_castle_command` | shown |
| Goals and gating | Final chapter | chapter 25, The Chosen One: Gato greets Mars; Mediuth waits on his throne (verified) | | | | `dialogue_ch25_intro`, `boss_medeus_human` | shown |
| Chance | Hit, damage, level gains | hits can miss ("No damage dealt" is also shown when a hit does 0); level gains are rolled per statistic (verified) | none | | | `boss_medeus_attack`, `system_levelup` | shown |
| Failure and recovery | Mars falls | game over when Mars falls; without a save the game says to start over from the beginning (verified) | none | | | `gameover_mars_fell`, `gameover_no_save` | shown |
| Saving and sessions | Chapter save | after the clear: "Save your progress?" Yes saves to the file (two files) (verified) | Yes / No | | | `save_prompt`, `save_done`, `menu_load_file1` | shown |
| Saving and sessions | Suspend | the map menu Suspend asks to hold RESET while turning the power off; the state is kept (source: manual convention; message verified) | map menu | | | `save_suspend` | shown |
| Pacing and difficulty | Ramp | chapter 1 is level 1 pirates; chapter 25 has level 10 to 20 dragons, generals and heroes (RAM) | | | | `env_ch1_start`, `env_ch25` | shown |
| Pacing and difficulty | Settings | Switch: sound, animation (battle scenes on/off), timer (verified menu; effects not tested) | map menu | | | `options_switch` | shown |

## 3. How the systems feed each other
- Fights give EXP -> levels raise statistics -> promotion items at level 10 change the class (stronger caps,
  new weapons: Paladin).
- Villages give gold -> armories turn it into weapons; the arena turns a strong unit's turn into gold (or its
  death).
- Weapons wear out per hit -> money and the convoy keep the army armed.
- Talk recruits enemies -> a bigger army -> but every unit lost stays lost, so risk is weighed against gain.
- Terrain avoid bonuses -> where to wait for the enemy phase (forests for the defenders).

## Open questions
- Exact hit, damage and critical formulas (battle work area 0304 in RAM, not decoded).
- Vendors (item shops) and secret shops: no vendor building found in chapters 2, 4, 8 and 11 (shop buildings
  there are armories or convoy).
- Arena: the wager rule (1060G offered to level 1 Mars) and what a win pays were not played out.
- Promotion below level 10, other promotion items (Hero proof, Orion bolt, Bishop ring, Dragon whip) not tried.
- Mamkute units of the player: the dragon stone path gave only a discard message.
