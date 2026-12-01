# Silent Hill - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids are from the set `main` unless written `start:`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** digital pad. Cross confirms, examines and advances text; triangle leaves menus; select opens the
  item screen, triangle the map, start pauses or confirms on the title **(verified)**. Yes/No prompts start on
  Yes **(verified: `system_take_item`)**.
- **Layout:** the field fills the 320x240 frame with no permanent HUD **(verified: `env_cafe`)**; the item screen
  and the maps use a tall 320x480 interlaced picture **(verified: `inventory_drink`, `map_cafe`)**. Messages
  appear as white serif text over the bottom of the picture.
- **Text:** white text; item names in green inside prompts; Yes in red when selected **(verified:
  `system_take_knife`)**. Dialogue and Harry's thoughts are typed letter by letter **(verified)**.
- **Feedback:** taking an item shows a picture of it with its name and Yes/No; maps are shown behind the prompt
  **(verified: start: `32_map`)**. Saves report "New save" with play time and save count **(verified: start: `35_saved`)**.
- **State visibility:** health is not shown in the field; the item screen's portrait and its background colour
  stand for it **(source; verified only at full health)**. Ammunition shows as Stock on the ring.
- **Help and onboarding:** none in play; the game over screen is followed by a TIPS page **(verified:
  `gameover_tips`)**.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Boot logos | transition | power-on -> film | publishers, content warning | Sony, warning text, KONAMI, KCET | start skips the film | | `boot_warning`, `boot_konami`, `boot_kcet`, start: `01_sony` | |
| Opening film | transition | logos -> title | story mood | FMV | start skips | | `cutscene_intro_graveyard`, `cutscene_intro_harry`, `cutscene_intro_girl` | |
| Title menu | menu | film -> difficulty / options / load | start or continue | START, OPTION (+ LOAD, CONTINUE with a save) | up/down, start | | `title_screen`, `menu_title_continue` | **Observation:** the cursor is shown only as quotes around the entry; easy to miss |
| Difficulty | menu | title -> film | choose EASY/NORMAL/HARD | three entries | up/down, start | | `menu_difficulty` | |
| Options | menu | title or item screen -> back | settings | Exit, Brightness, Controller Config, Screen Position, Vibration, Auto Load, Sound, BGM, SE | up/down, left/right | bars for volumes | `options_main` (the same screen opens from the item screen's Option) | |
| Extra options | menu | Options + L1+L2+R1+R2 | hidden settings | Weapon Control, Blood Color, View Control, Retreat Turn, Walk/Run Control, Auto Aiming | left/right | blue arrows on the selected value | `options_extra` | **Observation:** reachable only by a button chord the screen never mentions |
| Field view | screen | game | play | Harry, the place, no HUD | all field controls | | `env_bachman_fog`, `env_garage_lot`, `env_town_cafe`, `env_town_shops` | |
| Search view | screen | field, L2 held | look ahead | camera behind Harry | release L2 | | `gameplay_search_view` | |
| Message | message | examine / scenes | thoughts, dialogue | white text at the bottom | cross | typed text | `system_no_map`, `dialogue_cybil`, `cutscene_town_cafe` | |
| Take prompt | prompt | cross at an item | pick up | item picture, "There is a X. Take it?", Yes/No | up/down, cross | | `system_take_item`, `system_take_knife`, `system_take_radio` | |
| Item screen (ring) | screen | select -> field | items, equipment, status | Status / Equipment / Command tabs, portrait, ring, No., Name, Stock, description, Option / Exit / Map | left/right turn the ring, up/down rows, cross | | `inventory_drink`, `inventory_handgun`, `inventory_knife`, `inventory_flashlight`, `inventory_exit` | |
| Command menu | menu | item screen, cross | act on an item | Use, or Equip / Reload | up/down, cross | | `inventory_equip` | |
| Map | screen | triangle or item screen Map | navigation | paper map, red marks drawn by Harry | triangle leaves | "I don't have the map for this place." without one | `map_cafe`, `map_marks`, `map_marking`, `system_no_map` | |
| Save screen | menu | notebook | save | SLOT1/SLOT2, files, free blocks, play time | cross, triangle | "MEMORY CARD is not inserted" for an empty slot | start: `34_slot`, start: `35_saved` | |
| Combat view | screen | creature attack | fight | fixed high camera, muzzle flash | R2, cross | | `battle_air_screamer`, `battle_shot_down` | **Observation:** the cafe fight camera is far away; the creature is small on screen |
| Game over | screen | health 0 -> tips -> title | failure | GAME OVER, then TIPS text | none (timed) | | `gameover_screen`, `gameover_tips` | |
| Cutscene (in engine) | transition | story triggers | story | letterboxed engine scenes with subtitles | cross on some lines | | `cutscene_jeep`, `cutscene_cheryl`, `cutscene_corpse`, `cutscene_radio`, `cutscene_window_crash`, `cutscene_cybil_film` | |
| Dialogue scene | message | cafe | conversation | camera cuts, subtitles | cross per line | | `dialogue_cybil`, `dialogue_cybil_gun` | |

## 3. Screen flow
- power-on -> logos -> opening film -> title -> (OPTION -> Options -> Extra options) / START -> difficulty ->
  Jeep scene -> field.
- field -> select -> item screen (-> Command menu, -> Option -> Options, -> Map) -> field.
- field -> triangle -> map -> field.
- field -> cross at a notebook -> message -> save screen -> field.
- health 0 -> GAME OVER -> TIPS -> title (LOAD / CONTINUE / START / OPTION).

## 4. Elements in detail
**Item screen** (`inventory_handgun`): top row of tabs Status, Equipment, Command; Harry's portrait at the top
left; the ring in the middle with arrows; below it No., Name, Stock and a two-line description; bottom row
Option, Exit, Map **(verified)**. The Command box on the top right lists Use, or Equip and Reload for a gun
**(verified: `inventory_equip`)**.

## Open questions
- The Status tab (health portrait colours) and Controller Config were not opened in a shot.
