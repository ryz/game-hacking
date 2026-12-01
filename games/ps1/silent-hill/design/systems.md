# Silent Hill - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids are from the set `main` (`../shots/main/index.md`) unless written `start:` (`../shots/start/index.md`).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Harry walks and runs through a fog-bound town seen from a following camera, examines and picks up whatever the
camera and his facing let him reach, and reads his state only on a separate item screen **(verified: opening to
the town)**. Story progress is gated by picking up the right objects (the cafe door stays shut for the story
until the knife and the map are taken) and by scripted scenes that take control away **(verified: `cutscene_radio`)**.
Creatures attack in real time; the player equips a weapon from the item ring and shoots with a held aim button
**(verified: `battle_air_screamer`, `battle_shot_down`)**. Maps found in the world are marked by Harry as he
learns where he must go **(verified: `map_marking`)**; notebooks save the game **(verified: start: `35_saved`)**.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk, run, turn (tank controls) | Up/down move along Harry's facing, left/right turn him on the spot; square held runs | d-pad, square | turn about 30-34 angle units of 4096 a frame (RAM) | playbook Controls | `env_bachman_fog`, `env_town_trees`, start: `16_chase` | shown |
| Player verbs | Examine / take / open | Cross while facing an object or door: a message, a Yes/No take prompt, or the door | cross | take prompts default to Yes (verified) | | `system_take_item`, `system_take_knife`, `system_take_radio`, start: `30_drink` | shown |
| Player verbs | Search view | L2 held turns the camera to look ahead of Harry | L2 | | | `gameplay_search_view` | shown |
| Player verbs | Aim and shoot | With a weapon equipped, R2 held aims at the nearest creature, cross fires | R2 + cross | handgun hits took 105-110 health from the Air Screamer (RAM) | | `battle_air_screamer` | shown |
| Player verbs | Sidestep | L1/R1 held step sideways | L1, R1 | | playbook Controls | none: verified in play, no picture shows it better than a walk | described |
| Player verbs | Pause | Start freezes the picture | start | | | none: the paused frame looks like play | described |
| Characters and progression | none | No levels or statistics; Harry only gains items | | | | none: the game has no such system | described |
| Resources and economy | Ammunition | The handgun holds 15 rounds; Reload from the Command menu | Command: Reload | 15 per magazine (verified) | | `inventory_handgun`, `inventory_equip` | shown |
| Resources and economy | Health items | Health drinks restore a little health; picked up in the world | item ring: Use | 2 in the cafe (verified) | | `inventory_drink`, `system_take_item` | shown |
| Conflict | Real-time combat | Creatures attack on their own; Harry must equip a weapon first (an unequipped Harry does not aim) | ring: Equip, R2, cross | Air Screamer 477.9 health, 8 handgun hits to kill (RAM) | | `battle_air_screamer`, `battle_shot_down`, `inventory_equip` | shown |
| Conflict | Health | No on-screen gauge; health 100 at start, the status portrait shows it | select | 100.0 at start; the Air Screamer took about 18 in the first fight (RAM) | | `inventory_drink` | shown |
| Opponents | Air Screamer | The first creature: crashes through the cafe window after the radio starts hissing, flies and dives | | see content.md | content.md | `cutscene_window_crash`, `battle_air_screamer` | shown |
| Opponents | Radio warning | The pocket radio hisses with static when creatures are near | none (automatic) | | | `cutscene_radio` | shown |
| Items and equipment | Item ring | Items sit on a ring; left/right turn it, cross opens the Command menu (Use, Equip, Reload) | select, left/right, cross | 8 slots at start (RAM) | | `inventory_drink`, `inventory_knife`, `inventory_flashlight`, `inventory_exit` | shown |
| Items and equipment | Weapons | Kitchen knife (melee) and Handgun; one equipped at a time | Command: Equip | | | `inventory_knife`, `inventory_handgun`, `inventory_equip` | shown |
| Items and equipment | Flashlight | One-touch on/off light worn in the chest pocket; the tips say aim is worse with it off | circle / item ring | | | `inventory_flashlight`, `gameover_tips` | shown |
| Abilities and magic | none | | | | | none: the game has no spells | described |
| World and navigation | Fog and darkness | The town is hidden in fog and snow; some places turn dark and only a light shows anything | | | | `env_town_road`, `env_dark_alley`, `gameplay_lighter` | shown |
| World and navigation | Paper maps | A map must be found for each area; without one Triangle only says so | triangle | Residential area map in the cafe (verified) | | `system_no_map`, `map_cafe`, start: `32_map` | shown |
| World and navigation | Map marking | Harry draws on his map what he learns (arrow "Cheryl", circles) | none (story) | | | `map_marking`, `map_marks` | shown |
| World and navigation | Doors and gates | Opened with cross while facing them; some only after a story step | cross | | playbook | `gameplay_alley_blood`, `cutscene_town_cafe` | shown |
| Goals and gating | Pickup gates | The cafe door starts the Air Screamer scene only once both the knife and the map are taken (source: decompilation; verified: door does nothing before) | | | playbook Strategy | `cutscene_radio` | shown |
| Goals and gating | Find Cheryl | The story goal stated from the first scene | | | | `cutscene_cheryl`, `cutscene_town_cafe` | shown |
| Chance | Creature movement | The Air Screamer's flight path varies with timing; three of six shots missed in one run (verified) | | | | `battle_air_screamer` | shown |
| Failure and recovery | Game over | Health at 0: GAME OVER, a tips screen, then the title with CONTINUE | | | | `gameover_screen`, `gameover_tips`, `menu_title_continue` | shown |
| Saving and sessions | Notebooks | An open notebook is a save point: cross, then pick a memory card slot and file | cross | one block per file (verified) | | start: `33_notebook`, start: `34_slot`, start: `35_saved` | shown |
| Saving and sessions | Continue | The title shows LOAD / CONTINUE once a card holds a save | start | | | `menu_title_continue` | shown |
| Pacing and difficulty | Difficulty | EASY / NORMAL / HARD chosen at a new game | up/down, start | | | `menu_difficulty` | shown |
| Pacing and difficulty | Scripted opening | Films and in-engine scenes take control away: a scripted death in the alley, then the cafe | | | | `cutscene_corpse`, `cutscene_cybil_film`, `dialogue_cybil` | shown |
| Pacing and difficulty | Extra options | A hidden options page (L1+L2+R1+R2 on Options): weapon control, blood colour, view, retreat turn, walk/run, aiming | L1+L2+R1+R2 | | | `options_extra` | shown |

## 3. How the systems feed each other
- Pickups gate the story (knife + map open the cafe scene), and the story hands out the tools (handgun from
  Cybil, radio after the fight).
- The radio warns of creatures; the equipped weapon and the light decide how well Harry fights them; damage
  lowers a health value the player sees only on the item screen; health drinks restore it.
- Losing all health ends at the title; only notebooks keep progress.

## Open questions
- Exact damage per creature attack and per weapon; health drink amount.
- Melee (knife) attack and the flashlight in the dark were not shot.
- Health shown on the status portrait at low health: pokes did not change the ring picture (see findings).
