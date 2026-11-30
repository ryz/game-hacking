# Amberstar - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** mouse and numeric keypad. Every panel is a 3x3 block of icons laid out like the keypad, so `1`-`9`
  press the icon in the same place (verified: `hud_actions`). A right click over the panel swaps the movement
  icons for the action icons (verified). Targets (people, squares, monsters) are picked with the pointer, which
  changes shape for the job: mouth, eye, sword (verified: `system_look_outdoors`, `battle_target`). Yes/No
  questions use thumbs up/down; Enter answers No (verified: `save_prompt`).
- **Layout:** 320x200. Top: six portrait slots with LP bars. Left: the view (2D map, 3D view, picture) with the
  place name above. Right: two info boxes and the icon panel (verified: `env_twinlake_street`). Screens such as
  equipment, shops and the camp replace the whole lower part but keep the portrait row (verified:
  `inventory_equipment`, `shop_horse`, `system_camp`).
- **Text:** one capitals font; titles in yellow, names in yellow, body text in white on grey (verified).
- **Feedback:** messages appear in a framed popup over the view and wait for a click or key (verified:
  `system_listen`, `dialogue_beggar`); battle messages run in the line under the view (verified: `battle_hit`).
- **State visibility:** LP bars always visible; gold, rations, LP, EP and weight only on the character page
  (verified: `inventory_equipment`). The time of day is not shown on the main screen (verified).
- **Help:** none in game; keys and icons are explained in the manual (source).

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Character maker | screen | MAKECHAR.EXE -> DOS | make the hero | attributes, abilities, portrait, gold, rations | portrait, name, dice, sex, OK | values change at once | `menu_makechar`, `menu_makechar_ryz` | separate program |
| Logo, painting, title | transition | AMBER.EXE -> game | intro | Thalion logo, painting, title stone with credits | any key during the credits | - | `boot_thalion`, `cutscene_painting`, `title_screen` | logo and painting cannot be skipped |
| Story text | message | title -> graveyard | prologue | picture of the grave and the text | key | - | `cutscene_story` | - |
| 2D map view | screen | game | move in wilderness and interiors | top-down map, place name | movement icons | blocked squares do nothing | `gameplay_graveyard`, `gameplay_tavern`, `env_lyramion_grass` | - |
| 3D view | screen | town and labyrinth doors | move in towns and dungeons | first-person view, sky or ceiling | movement icons | black without light | `env_twinlake_street`, `gameplay_dark_sewers` | - |
| Movement panel | hud element | default panel | walk, turn, wait | arrows, Zzz | keypad, clicks | - | `gameplay_graveyard`, `env_twinlake_street` | 2D and 3D sets differ |
| Action panel | hud element | right click | eye, ear, mouth, magic, camp, horse, map, figures, disc | greyed icons when not usable | keypad, clicks | - | `hud_actions` | - |
| Popup message | message | events, ear, mouth | tell | framed text over the view | click / key | - | `system_listen`, `system_speak` | - |
| Conversation | message | mouth + click on a person | talk | speaker and quote | click | - | `dialogue_beggar` | - |
| Character page | screen | F1-F6 | equipment and status | body slots, 12 backpack slots, LP, EP, gold, rations, weight | drag items, icons | - | `inventory_equipment` | - |
| Automap | screen | map icon | orientation | squares seen and a legend | EXIT | - | `map_automap` | - |
| Formation | screen | figures icon | battle positions | portraits on a grid | click, EXIT | - | `system_formation` | - |
| Camp | screen | tent icon outdoors | rest, learn spells | night picture, items, icons | icons, EXIT | - | `system_camp` | - |
| Shop | screen | shop door | buy and sell | trader picture, gold, ware slots | icons, EXIT | closed out of hours | `shop_horse` | - |
| Disc options | menu | disc icon | save, load, music, quit | icons | keypad | - | `save_disc_options` | - |
| Save question | prompt | save icon | confirm | "Do you really want to save the game?" | thumbs up / down | Enter = No | `save_prompt` | Enter answering No is easy to miss |
| Attack or flee | prompt | monsters reach the party | start a fight | question, sword and flee icons | click | - | `battle_prompt` | - |
| Battle screen | screen | attack | fight | monsters in 3D, 6x5 grid, message line, battle icons | icons, cell clicks, OK | each event waits for a click | `battle_screen`, `battle_attack_whom`, `battle_target`, `battle_goblin_missed`, `battle_goblin_moves`, `battle_hit`, `battle_round2` | - |
| Death text | screen | all members dead | end | skull portrait, death picture, text | load, quit | - | `gameover` | - |
| Place pictures | screen | tomb, houses, guilds | top-down interiors | - | movement | - | `gameplay_tomb`, `env_house_family`, `env_house_shandra`, `env_swampstation`, `env_guild_black_wizards` | - |

## 3. Screen flow
- Power-on -> DOSBox menu -> MAKECHAR.EXE (character maker) -> DOS -> AMBER.EXE -> logo -> painting -> title
  and credits -> key -> story text -> 2D/3D map view.
- Map view -> right click -> action panel -> (eye | ear | mouth | magic | camp | horse | map | figures | disc).
- Map view -> F1 -> character page -> EXIT. Disc -> save -> question -> thumbs up.
- Monsters reach the party -> attack or flee -> battle screen -> rounds -> back to the map, or death text.

## 4. Elements in detail
- **Battle screen** (`battle_screen`): left the monsters drawn in the 3D view, right the 6x5 grid (top rows
  monsters, bottom rows party, the active member marked green), the message line below the view, icons:
  flee, OK, move, fast/slow, attack (sword), parry (shield), magic (verified; source: manual).
- **Character page** (`inventory_equipment`): body figure with slots, 12 backpack slots, portrait with race, sex,
  age, EP, LP, gold, rations, weapon and armour values, weight bar (verified).

## Open questions
- The lock screen of doors and the shop's buy/sell lists (shops closed in the time played).
