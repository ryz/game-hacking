# The Legend of Zelda: A Link to the Past - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** SNES pad. A = action/confirm and next text page, B = sword (and types letters), Y = item, X = map,
  Start = item menu (and ends name entry), Select = save menu, L/R unused **(verified)**. Menus: D-pad cursor,
  A confirms; no cancel needed in the two-line save menu **(verified)** (`menu_save`).
- **Layout:** 256x224; the HUD strip across the top (magic meter at left, item box, rupee/bomb/arrow/key counts,
  LIFE hearts at right) stays over every play screen **(verified)** (`hud_dungeon`). Text boxes open in the lower
  or upper third with a gold border **(verified)** (`dialogue_uncle`, `dialogue_ganon`).
- **Text:** white proportional font on blue, typed letter by letter; the hero's name is inserted **(verified)**
  (`18_uncle_wounded`). Menu titles in boxed capitals (PLAYER SELECT, REGISTER YOUR NAME) **(verified)**.
- **Feedback:** item pickup holds the item over ryz's head with a message (`13_lamp`); damage flashes ryz and
  knocks him back (`battle_soldier_hit`); death turns the screen red (`gameover_dying`) **(verified)**.
- **State visibility:** life, magic, money, bombs, arrows, keys and the chosen item always on screen; abilities,
  pendants/crystals and equipment only on the Start menu **(verified)** (`menu_items`).
- **Help and onboarding:** taught in dialogue (the uncle explains the spin attack, `19_uncle_sword`; the Lamp
  message says what it does, `13_lamp`) **(verified)**; no help screen.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Nintendo Presents, Triforce, copyright | transition | power-on -> title | boot | logo, Triforce | nothing (Start ignored) | - | `boot_nintendo`, `cutscene_triforce`, `01_nintendo`, `02_triforce` | |
| Title screen | screen | boot -> Player Select or the attract story | title | Master Sword, logo, castle | Start | - | `title_screen`, `03_title` | |
| Attract story | transition | title (idle) -> title | backstory | scroll with text and pictures | Start | - | `cutscene_legend` | |
| Player Select | menu | title -> name entry / game / copy / erase | pick a file | 3 files with name, hearts; Copy and Erase | Up/Down, A | - | `menu_player_select`, `04_player_select`, `07_file_named`, `28_saved` | |
| Register Your Name | prompt | empty file -> Player Select | name the hero | scrolling keyboard under a fixed crosshair | D-pad, A/B/Y type, Start ends | - | `menu_register_name`, `05_register_name`, `06_name_typed` | **Observation:** lowercase sits to the right of uppercase behind two blank columns: easy to miss. |
| Intro telepathy | message | new game -> first control | story set-up | Zelda's text over the dark house | A pages | - | `cutscene_zelda_telepathy`, `08_zelda_help`, `09_zelda_dungeon`, `10_uncle_leaves` | |
| Play view | screen | file -> all | the game | the world, ryz, HUD | all buttons | - | `11_first_control`, `env_lw_house_day` | |
| HUD | hud element | play view | status | magic meter, item box, rupees, bombs, arrows, keys (in dungeons), LIFE | - | counts roll up after a change **(verified)** | `hud_dungeon` | |
| Text box | message | talk, chest, story -> play | dialogue | 3 lines, gold frame | A next page | - | `dialogue_uncle`, `dialogue_priest`, `17_zelda_calls`, `20_uncle_last` | |
| Item get | message | chest -> play | new item | item raised over ryz, text | A | - | `13_lamp`, `12_chest` | |
| Item menu (Start) | menu | play -> play | choose the Y item, view status | ITEM grid, item name, pendants/crystals, DO abilities, EQUIPMENT | D-pad, Start | selected item ringed **(verified)** | `menu_items`, `menu_item_select` | |
| Select menu | menu | play -> play or Triforce intro | save | Continue Game / Save and Quit | Up/Down, A | - | `menu_save`, `27_select_menu` | |
| Start location | menu | Continue (progress 2+) -> play | where to start | House / Sanctuary / Mountain Cave | Up/Down, A | - | `menu_start_location` | |
| World map | screen | X outdoors -> play | where am I | mode-7 tilted map, ryz's marker | X | - | `map_lw`, `map_dw` | |
| Dungeon map | screen | X in a dungeon -> play | floors | floor list, floor plan (blank without the dungeon map) | Up/Down, X | - | `map_dungeon_eastern` | |
| Shop counter | screen | shop door -> play | buy | goods with prices under them, shopkeeper | walk, A | - | `shop_kakariko`, `shop_potion`, `shop_dark_world` | |
| Game Over | menu | zero hearts -> file reload or title | continue choice | GAME OVER, three choices | Up/Down, A | red screen and fall first | `gameover_dying`, `gameover_menu` | |
| Mirror warp | transition | Y with the mirror -> other world | change world | white wash, portal sparkle | - | - | `system_mirror_flash`, `system_mirror_warp`, `system_mirror_portal` | |
| Medallion effects | transition | Y with a medallion | screen-wide magic | full-screen flash, fire or lightning | - | - | `item_ether_freeze`, `item_bombos`, `item_quake` | |

## 3. Screen flow
- power-on -> Nintendo -> Triforce -> title (-> attract story -> title)
- title -> Player Select -> (empty file) Register Your Name -> Player Select -> intro telepathy -> play
- play <-> Start item menu; play <-> X map; play -> Select menu -> Save and Quit -> Triforce intro -> title
- play -> door -> interior play view -> door -> play; play -> zero hearts -> Game Over -> file reload / title
- title -> Player Select -> file (progress 2+) -> start-location menu -> play

## 4. Elements in detail
Play view HUD, left to right **(verified)** (`hud_dungeon`, `env_lw_house_day`): green magic meter in a white
frame; the item box with the Y item; rupee count (3 digits); bomb count; arrow count; small keys (only inside a
dungeon, `hud_dungeon`); "- LIFE -" with up to 20 hearts in two rows, half hearts shown.
Item menu (`menu_items`): top-left ITEM grid of 20 slots in 4 rows; top-right the chosen item's name and below
it the pendants or crystals panel; bottom-left the DO panel (LIFT, READ, TALK, PULL, RUN, SWIM with icons);
bottom-right EQUIPMENT (sword, shield, tunic, pearl/boots/gloves/flippers icons, heart pieces).

## Open questions
- Copy Player and Erase Player screens, the bottle sub-menu and the Book/flute screens were not shot.
