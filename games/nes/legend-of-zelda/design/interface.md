# legend-of-zelda - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** one controller. Field: D-pad walks, A sword, B the chosen item, Start the subscreen, Select pauses
  **(verified)**. Menus: Select moves the heart cursor, Start confirms (Select screen, CONTINUE screen);
  the register screen uses the D-pad for the letter cursor and A to type **(verified)**. No cancel key.
  Controller 2 Up+A opens the save screen **(source; not available here)**.
- **Layout:** 256 x 240. The top 64 lines are always the HUD (minimap or LEVEL-n, rupees/keys/bombs, B and A
  boxes, LIFE hearts); the rest is one screen of the world **(verified: `hud_overworld`)**. The subscreen slides
  down over the field and pushes the HUD to the bottom **(verified: `inventory_subscreen`)**.
- **Text:** one capitals font, white; red for headings (LIFE, INVENTORY, CAUTION, director lines) and blue/green
  for credits **(verified)**. Cave text types itself letter by letter above the speaker **(verified)**.
- **Feedback:** hits flash the target; Link flashes and is knocked back when hurt **(verified: `20_zora`)**;
  pickups are held over Link's head with a jingle **(verified: `gameplay_sword`, `system_triforce`)**; money counts
  down in steps **(verified: `shop_buy`)**. Low health beeps **(source)**.
- **State visibility:** hearts, rupees, keys, bombs, the two equipped items and the position (minimap) are
  always on screen **(verified)**; the full inventory and the Triforce need the subscreen.
- **Help and onboarding:** the story crawl and the treasure list in attract mode, the old man's first line,
  and hint caves **(verified)**; everything else is in the manual **(source)**.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Title | screen | power-on -> Select screen (Start), story (wait) | identity | logo, waterfall, PUSH START BUTTON | Start | - | `title_screen`, `01_title` | - |
| Story crawl | screen | title (wait) -> treasure list | background story | Ganon, the Triforce of Wisdom in 8 units | Start | - | `cutscene_story`, `02_story` | - |
| Treasure list (ALL OF TREASURES) | screen | story -> title | names and pictures of the items | scrolling list, two columns | Start | - | `attract_treasures`, `attract_treasures_late`, `03_treasures` | **Observation:** the only in-game item glossary |
| Select screen | menu | title -> register, game, elimination | file choice | three files: name, deaths, hearts; REGISTER YOUR NAME, ELIMINATION MODE | Select, Start | sword icon for Second Quest files **(verified)** | `menu_select_empty`, `menu_select`, `menu_q2_select` | - |
| Register your name | prompt | Select screen -> Select screen | name a file | letter grid, three file rows, REGISTER / END | D-pad, A, Select, Start | - | `menu_register`, `menu_q2_register`, `06_register_ryz` | - |
| Field view | screen | Select screen -> caves, Levels, subscreen | play | one screen of the world below the HUD | D-pad, A, B, Start, Select | enemies arrive in smoke | `gameplay_start`, `env_ow_coast` | - |
| HUD | hud element | always in play | state | minimap or LEVEL-n, rupees, keys, bombs, B and A boxes, LIFE | - | hearts empty in halves | `hud_overworld`, `env_l1_first_room` | - |
| Subscreen (INVENTORY) | menu | Start -> field | choose the B item; see items, map, Triforce | B box, item rows, Triforce (overworld) or MAP/COMPASS and the Level map | D-pad, Start | - | `inventory_subscreen`, `inventory_level1` | - |
| Cave message | message | entering a cave | gift, offer, hint | one or two lines over a person and two fires | walk | - | `dialogue_sword`, `dialogue_grave_hint` | **Observation:** the text has no box and no prompt to close |
| Shop | list | cave | buy | three wares and prices, rupee sign | walk onto one | the rest vanishes after a buy | `shop_items`, `shop_buy` | - |
| Price list for hints | list | cave | pay for a hint | -10 -30 -50 | walk onto one | - | `dialogue_pay_hint` | - |
| Dungeon hint | message | Level room | boss and secret hints | one line | - | - | `dialogue_l4_hint`, `dialogue_l5_hint` | - |
| Item held up | transition | pickup | reward | Link with the item over his head | - | jingle | `gameplay_sword`, `11_sword`, `system_triforce` | - |
| Death sequence | transition | 0 hearts -> GAME OVER | failure | red screen, spinning Link, grey Link on black | - | - | `26_dying`, `27_fall` | - |
| GAME OVER | message | death -> CONTINUE screen | failure | GAME OVER | - | - | `28_game_over_text` | - |
| CONTINUE / SAVE / RETRY | menu | GAME OVER -> field, Select screen | continue or save | three choices and the CAUTION box about RESET | Select, Start | - | `gameover_continue`, `29_continue`, `30_choose_save` | **Observation:** down does nothing here; only Select moves the heart |
| Ending text | screen | Zelda reached -> staff roll | reward | thanks text, Link and Zelda with the Triforce | - | screen flashes | `ending_rescue`, `ending_peace` | - |
| Staff roll | screen | ending -> another quest | credits | staff names (aliases) | - | - | `credits_staff` | - |
| Another quest | screen | staff roll -> Second Quest | next mode | ANOTHER QUEST WILL START FROM HERE. | Start | - | `ending_another_quest` | - |

## 3. Screen flow
- Power-on -> title -> (wait) story crawl -> treasure list -> title
- Title -> Start -> Select screen
  - REGISTER YOUR NAME -> register screen -> Select screen
  - ELIMINATION MODE -> erase a file -> Select screen
  - a file -> field (start screen) <-> subscreen (Start)
    - field <-> caves, Levels (walk in / out), screens scroll at the edges
    - 0 hearts -> death sequence -> GAME OVER -> CONTINUE (field) / SAVE (Select screen) / RETRY
    - Level 9, Zelda -> ending -> staff roll -> another quest -> Second Quest file

## 4. Elements in detail
**HUD (field):** top left a grey minimap with a green dot for Link (overworld) or LEVEL-n with the Level's rooms
in blue and the Triforce marked red when the compass is held; rupee, key and bomb counters ("X87", "X2", "X5");
the B box (chosen item) and the A box (sword); -LIFE- with up to 16 hearts in two rows **(verified:
`hud_overworld`, `env_l1_first_room`)**.
**Subscreen:** INVENTORY header, the B box with "USE B BUTTON FOR THIS", a framed row of items picked with the
D-pad, then the Triforce outline with the pieces held (overworld) or MAP, COMPASS and the Level's map (Level)
**(verified: `inventory_subscreen`, `inventory_level1`)**.

## Open questions
- Controller-2 save screen and the low-health beep not seen (one controller, no audio checked).
