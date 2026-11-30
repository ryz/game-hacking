# River City Ransom - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface. The same shots also
appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows the
variety of what fills the game; overlap is intended. Notation: [README.md](README.md).
Check: `python3 tools/lenses.py nes/river-city-ransom`. Shots by id; (start) = the `start` set.

## 1. Conventions
- **Input:** NES pad. Start confirms on the boot menus and opens/closes the pause menu; A confirms in lists and
  shops, B leaves a shop; D-pad moves cursors (verified). Presses while a menu slides in or a message types are
  lost (verified).
- **Layout:** play screens have a top bar (name and Stamina bar, or money after Select) and a black message area
  of two lines at the bottom, used by banners, speech and shop text (verified: `13_sticksville` (start),
  `boss_turk`). Shops, Belongings, Status and Password replace the view with a teal panel (verified).
- **Text:** one proportional-looking font, upper and lower case; speakers in capitals followed by a quoted line
  (`BENNY: "..."`); gang members in mixed case (`Ralph:`) (verified: `boss_benny_beaten`, `10_ralph` (start)).
  Help headings in green (verified: `menu_help`).
- **Feedback:** messages type out letter by letter; a down arrow asks for a press (verified: `system_eat_donut`).
  Purchases ask "Is this what you would like?" YES/NO (verified: `16_confirm` (start)).
- **State visibility:** Stamina always visible as a bar; money only with Select or in a shop header (Alex's and
  Ryan's money side by side); values only on Status (verified).
- **Help and onboarding:** a Help page in the pause menu explains Belongings, Levels and Status; controls are
  only in the manual (verified: `menu_help`).

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Technos logo | transition | power-on -> mode select | publisher | "TECHNOS JAPAN CORP. PRESENTS" | - | - | `boot_technos`, `01_power_on` (start) | - |
| Mode select | menu | logo -> options | 1P or 2P, the two heroes shown | 1P PLAY / 2P PLAY | Up/Down, Start | - | `menu_mode`, `02_mode_select` (start) | A does nothing here (verified). |
| Message speed and skill level | menu | mode select -> letter; pause menu Level | settings | Slow/Normal/Fast, Novice/Advanced | D-pad, Start | - | `options_speed_level`, `03_options` (start) | - |
| Slick's letter | screen | options -> title | story set-up | the ransom letter | Start | - | `cutscene_letter`, `04_letter` (start) | - |
| Title | screen | letter -> play | title | logo, copyright | Start | - | `title_screen`, `05_title` (start) | The title comes after the menus, not before. |
| Play view | screen | title, areas, shops | the game | street, Alex, students, coins, weapons | pad | hits, knock-downs | `start_crosstown`, `06_crosstown` (start), `env_sherman_park` | - |
| Stamina bar / money | hud element | play | health or money | ALEX + bar, or "$ 20.00" | Select toggles | bar shrinks on hits | `hud_money`, `07_money` (start) | Bar colour changes with the area palette (verified: `env_field`). |
| Area banner | message | entering an area | where am I | "* Sticksville * The FRAT GUYS' turf!" | - | timed | `13_sticksville` (start) | - |
| Speech line | message | bosses, students, Roxy, Cyndi | story, taunts, leads | `NAME: "text"` | - | timed | `boss_moose`, `dialogue_roxy`, `barf_message` | Play goes on while bosses talk (inferred: students move in `boss_turk`). |
| Shop screen | screen | shop door -> street (B) | buy | shop picture and name, list with prices, both players' money | Up/Down, A, B | "What can I get you today?" | `15_cafe` (start), `shop_cafe`, `shop_sauna` | - |
| Purchase confirm | prompt | shop list | avoid a wrong buy | YES / NO | Left/Right, A | - | `16_confirm` (start) | - |
| Purchase result | message | confirm -> "Anything else?" | report | "ALEX drank the Coffee.", value gains one per page | A | - | `17_drank`, `18_will_power`, `19_stamina`, `20_anything_else` (start), `shop_book_bought` | Gains are reported one value per page. |
| Sub-menu (Sushi Bar) | list | shop list | a second list | Egg ... Prawn, Main Menu | A | - | `shop_sushi_menu` | - |
| Pause menu | menu | Start in play | the five pages | BELONGINGS PASSWORD / LEVEL STATUS HELP | D-pad, A, Start | - | `menu_pause`, `22_pause` (start) | - |
| Belongings | list | pause menu | carried items, Alex and Ryan in two columns | item names, `#` before books | D-pad, A | - | `inventory_belongings`, `inventory_belongings_items`, `24_belongings` (start) | - |
| Belonging use | prompt | Belongings | what to do with the item | USE / EXIT / THROW AWAY | Left/Right, A | "ALEX ate the Donut." | `menu_belonging_use`, `system_eat_donut`, `system_read_book`, `system_book_effect` | - |
| Status | screen | pause menu | values | ten values for Alex and Ryan side by side | B/Start | - | `inventory_status`, `23_status` (start), `extra_mshin_status` | - |
| Help | screen | pause menu | explains three pages | green headings, text | Start | - | `menu_help`, `26_help` (start) | - |
| Password | screen | pause menu | write down / enter progress | both passwords, a 6-row grid, AHEAD BACK ERASE SWAP END | D-pad, A | wrong passwords refused (source) | `save_password`, `27_password` (start) | - |
| Wrong password | message | Password END | refuses a bad password | "Wrong password." | - | stays on the grid | `save_wrong_password` | - |
| Ending text and staff roll | screen | Simon beaten | closing | ending line, staff names on black, THE END | - | timed | `ending_simon`, `credits_programmer`, `credits_director`, `ending_the_end` | - |
| Knock-out message | message | Stamina 0 or a fall | failure | "ALEX has lost all of his power." | - | - | `gameover_ko` | - |
| Rescue scene | message | classroom | ending of the rescue | Cyndi's and Alex's lines | - | - | `ending_cyndi`, `ending_ciao` | - |

## 3. Screen flow
- Power-on -> Technos logo -> mode select -> message speed / skill level -> Slick's letter -> title -> play.
- Play -> (Start) pause menu -> Belongings -> USE/EXIT/THROW AWAY | Password | Level | Status | Help.
- Play -> (Up at an open door) shop -> list -> YES/NO -> result pages -> "Anything else?" -> (B) street.
- Play -> (Stamina 0) knock-out message -> last mall.

## 4. Elements in detail
- **Play view:** top bar at y 8-24 (name, bar or money), the street in the middle, the two-line message area at
  the bottom (verified: `env_crosstown`, `boss_benny_beaten`).
- **Shop screen:** money header (Alex left, Ryan right), picture of the shop with keeper and Alex at upper
  left, the shop name under it, the price list in a framed box at right, the prompt line at the bottom
  (verified: `shop_chez_walles`).

## Open questions
- The 2P screens (a second pad is not supported by the emulator here).
