# Resident Evil 3: Nemesis - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
Shot ids are those of the `main` set; the `start` set repeats the opening screens in play order.
- **Input:** digital pad; cross confirms and acts, triangle cancels, circle opens the status screen, L2 the map,
  start pauses, select opens GAME CONFIG (verified: `options_config`, `options_keyconfig`). Lists move with the
  d-pad; Yes / No prompts put the cursor on Yes. The first cross after a typing message can be swallowed: a
  second press is needed (verified while taking the Ink Ribbon). **(verified)**
- **Layout:** 320x240; the field view is full screen with no HUD at all; menus (status, item box) are framed
  panels with Jill's portrait, the ECG, the equipped weapon and a 2-column item grid on the right. Films and
  scripted scenes are letterboxed. **(verified)**
- **Text:** a serif typewriter-style font; item names in green inside sentences ("the Ink Ribbon"); messages
  type out letter by letter in the bottom band (`dialogue_ladder`, start set 30_typewriter). **(verified)**
- **Feedback:** condition word and ECG colour (Fine green, Caution orange, Danger red); blood sprays on hits;
  door scenes cover room loads. **(verified)**
- **State visibility:** health only through the status screen ECG and Jill's posture; ammunition only on the
  status screen (the count under each weapon). **(verified: `inventory_status`, `gameplay_hurt`)**
- **Help and onboarding:** Game Inst. A and B items in the start inventory explain the controls (source: item
  names); no tutorial screens. **Observation:** the dodge is never explained on screen.

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Violence warning, Capcom logo | screen | power-on -> title | legal / brand | warning text over a street, logo | - | timed | `boot_warning`, `boot_capcom` | - |
| Title menu | menu | boot -> NEW GAME / LOAD GAME / GAME CONFIG | start | logo, three entries | left/right, cross | idle ~1500 frames -> attract demo | `title_screen` | cursor starts on LOAD GAME |
| Mode select | menu | NEW GAME -> opening films | difficulty | HARD MODE / EASY MODE | left/right, cross | labels fade between choices | `menu_mode` | - |
| GAME CONFIG and KEY CONFIG | menu | title or select -> back | options | key config, vibration, sound, monitor adjust | d-pad, cross | - | `options_config`, `options_keyconfig` | - |
| Opening films and captions | transition | mode -> first control | story | FMV, white caption text | select skips | - | `cutscene_raccoon`, `cutscene_umbrella`, `cutscene_jill_face`, `cutscene_last_escape` | - |
| Field view | screen | main loop | play | fixed-camera room, no HUD | all field buttons | - | `gameplay_start`, `env_warehouse_office` | - |
| Door scene | transition | door -> next room | hide the load | a 3D door opening in black | none | ~300 frames | `gameplay_door` | - |
| Message band | message | check, pick up | information | typed text at the bottom | cross | - | `dialogue_ladder` | - |
| Yes / No prompt | prompt | ladder, item, ribbon | confirm | question, cursor on Yes | left/right, cross | - | `dialogue_ladder`, `save_typewriter` | - |
| Status screen | screen | circle -> EXIT / FILE / MAP | items, health | portrait, condition + ECG, EQUIP, item grid, name line | d-pad, cross, triangle | condition colour | `inventory_status`, `inventory_easy`, `inventory_caution`, `inventory_danger` | - |
| Item command list | menu | item in the grid | act on an item | USE / COMBINE / CHECK | up/down, cross | result shows in the grid | `system_combine_menu`, `system_combine_pick`, `system_reloading_tool` | - |
| FILE | list | status screen | read files | a 5x3 grid of file slots | d-pad, cross | EMPTY slots | `inventory_file` | - |
| Map | screen | L2 or status MAP | orientation | area name, rooms | - | - | `map_police` | - |
| Item box | screen | cross at a box | storage | ITEM BOX list (5 visible, scrolls) + Jill's grid | d-pad, cross | swaps items | `system_item_box`, `system_item_box_take` | - |
| Typewriter save | screen | typewriter + Ink Ribbon | save | Memory card 1, slots by place name | up/down, cross | "Saving data... Do not pull out the cards." | `save_slots` | - |
| Live selection | prompt | scripted moments | branch | two sentences over a white flash | up/down, cross | timed | `system_live_selection` | - |
| Game over | screen | HP 0 | failure | YOU DIED in dripping red letters | - | back to the title | `gameover_you_died` | - |

## 3. Screen flow
power-on -> warning -> Capcom -> intro film -> title (NEW GAME -> HARD/EASY -> opening films -> field; LOAD GAME
-> memory card -> field; GAME CONFIG) -> field <-> status (FILE, MAP, item commands) / map / pause / GAME CONFIG;
field -> door scene -> field; typewriter -> save; HP 0 -> YOU DIED -> title.

## 4. Elements in detail
Status screen (`inventory_status`): top left JILL and her portrait; next to it "condition" with the word (Fine /
Caution / Danger) and the ECG in the same colour; EQUIP shows the weapon and its rounds; right column EXIT, FILE,
MAP above the item grid (two columns, ammunition count in green or the slot's count); the bottom band names the
selected item. The R.P.D. badge closes the column.

## Open questions
- Pause screen and the in-game GAME CONFIG were not shot separately (same screen as from the title).
