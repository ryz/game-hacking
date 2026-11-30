# Amberstar - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
The hero (and up to five companions) walks the world of Lyramion in a top-down view and its towns and
dungeons in a first-person 3D view or top-down interiors, talks to people for clues, fights groups of
monsters on a tactical grid, and spends gold on equipment, horses and training **(verified: `env_lyramion_grass`,
`env_twinlake_street`, `battle_screen`, `dialogue_beggar`; source: manual)**. The goal is the thirteen pieces of
the Amberstar **(source: Wikipedia)**. Time runs on a clock: shops keep hours and some events (ghosts at
midnight) depend on it **(verified: `dialogue_beggar`; RAM: clock)**.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Movement 2D | one square per key, 8 directions, `Zzz` waits 5 minutes | arrows / keypad | each step 5 minutes of game time (RAM) | interface.md | `gameplay_graveyard`, `env_lyramion_grass` | shown |
| Player verbs | Movement 3D | forward/back, turn 90, strafe, turn round | keypad | - | interface.md | `env_twinlake_street`, `env_town_crystal` | shown |
| Player verbs | Look (eye) | pointer becomes an eye, click a square to examine it | action icon | - | - | `system_look_outdoors` | shown |
| Player verbs | Listen (ear) | reports sounds near the party | action icon | "You hear nothing!" | - | `system_listen` | shown |
| Player verbs | Speak (mouth) | click an adjacent person to talk; alone it says "Talking to yourself is a sign of madness!" | action icon, click | - | - | `system_speak`, `dialogue_beggar` | shown |
| Player verbs | Doors and locks | a locked door opens a lock screen with use-item, pick, force and look icons | icons | - | - | none: the lock screen route was not stable in a set (playbook) | described |
| Characters and progression | Hero creation | separate program: dice roll all attributes, abilities, gold and rations; name, sex, portrait | dice, name, OK | 4 rolls on the route: STR 57, DEX 60, LP 4, 76 gold (verified) | - | `menu_makechar`, `menu_makechar_ryz` | shown |
| Characters and progression | Attributes and abilities | 8 attributes (STR INT DEX SPE CON CHA LUC MAG) with maxima, 10 abilities in percent (ATT PAR SWI LIS F-T D-T P-L SEA RHS U-M) | - | maxima 60 (LUC 100) at start | - | `menu_makechar` | shown |
| Characters and progression | Experience | EP shown on the character page, NONE at start | - | - | - | `inventory_equipment` | shown |
| Characters and progression | Companions | up to five join (six portrait slots); asked through the dialogue icon "ask to join" | dialogue | - | (source: manual) | none: no companion reached in budget | described |
| Resources and economy | Gold and rations | carried per character; rations feed the party when camping | - | ryz: 76 gold, 4 rations (verified) | - | `inventory_equipment` | shown |
| Resources and economy | Weight | each character carries a weight limit | - | ryz 3 of 57 kg (verified) | - | `inventory_equipment` | shown |
| Resources and economy | Shops and opening hours | traders keep hours; out of hours a sleepy man sends the party away | walk in | game starts at 16:05 on day 15 (RAM) | playbook | `shop_horse` | shown |
| Conflict | Encounter start | monsters that reach the party ask "Do you want to attack or flee?" | sword / flee icon | - | - | `battle_prompt` | shown |
| Conflict | Tactical grid | 6x5 grid: monsters enter at the top, party at the bottom; melee only against adjacent monsters | click cells | - | (source: manual) | `battle_screen`, `battle_attack_whom`, `battle_target` | shown |
| Conflict | Rounds | actions are set for every member, OK runs the round; each event is a message that waits for a click; actions are kept for the next round | OK | - | - | `battle_goblin_missed`, `battle_goblin_moves`, `battle_round2` | shown |
| Conflict | Hits and damage | an attack can miss, hit for no damage, or hit for a number of LP | - | goblins have 25 LP (RAM); ryz with 30 weapon damage hit for 9 (RAM) | - | `battle_hit` | shown |
| Conflict | Fleeing and parry | parry is the default stance; only the back row can flee | icons | - | (source: manual) | `battle_screen` | shown |
| Opponents | Monster groups | groups of the same kind move on the grid ("changes location") | - | four goblins at the Old Villa | content.md | `battle_screen`, `battle_goblin_moves` | shown |
| Items and equipment | Equipment slots | body figure with head, neck, hands, body, feet slots and 12 backpack slots | click | ryz: weapon 3, armour 2 (verified) | - | `inventory_equipment` | shown |
| Abilities and magic | Magic | stars icon; spells cast from the party's spell lists | action icon | ryz has no spells (greyed) | (source: manual) | `hud_actions` | described |
| World and navigation | Two views | wilderness and interiors top-down, towns and labyrinths in 3D | - | - | content.md | `env_lyramion_twinlake`, `env_twinlake_street`, `env_house_shandra` | shown |
| World and navigation | Light | without light the 3D view stays black | torch / spell (source) | - | - | `gameplay_dark_sewers`, `battle_prompt` | shown |
| World and navigation | Automap | records the squares seen, with a legend of walls, doors, exits, treasure, merchants, teleporters | map icon | - | - | `map_automap` | shown |
| World and navigation | Water | walking into deep water drains LP: a lone hero drowns | - | dead within about 10 squares with 4 LP (verified) | - | `gameover` | shown |
| World and navigation | Horse | bought at the horse merchant, faster travel outdoors | horse icon | - | (source) | `shop_horse` | described |
| Goals and gating | Amberstar pieces | 13 pieces, the first from Sir Marillion's ghost (source: walkthrough snippet) | - | - | - | `gameplay_tomb` | described |
| Goals and gating | Clues | people give hints about times and places | speak | - | - | `dialogue_beggar` | shown |
| Chance | Dice | character rolls, hits and damage are random | - | - | - | `menu_makechar_ryz`, `battle_goblin_missed` | shown |
| Failure and recovery | Death | when all members are dead the death text ends the game: load or quit | load / quit icons | - | - | `gameover` | shown |
| Saving and sessions | Save anywhere | disc icon: save and load (one slot), quit, music | disc icons, thumbs-up | - | - | `save_disc_options`, `save_prompt` | shown |
| Pacing and difficulty | Lone start | the hero starts alone with 4 LP: any fight is deadly without companions | - | - | - | `inventory_equipment`, `battle_screen` | shown |
| Pacing and difficulty | Camp | tent icon outdoors: sleep 8 hours to heal about a tenth of LP and SP (source: manual) | camp icon | not allowed in towns | - | `system_camp` | shown |
| Player verbs | Formation | choose the members' places for the next battles | figures icon | - | - | `system_formation` | shown |

## 3. How the systems feed each other
- Fights give experience and gold; gold buys equipment, horses and training; companions (dialogue) make fights
  survivable (source: manual).
- The clock decides which shops are open and which events happen (verified: `dialogue_beggar`; RAM).
- Light decides what the 3D view and the automap show (verified: `gameplay_dark_sewers`).

## Open questions
- A won fight: a goblin killed by a poked hit (LP 0) stayed on the grid in the next round; rewards not seen.
- Companions: who joins in Twinlake and on which condition.
- Shops open: the hours of the Twinlake shops; spell lists and costs.
