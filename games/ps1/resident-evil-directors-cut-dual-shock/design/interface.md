# Resident Evil: Director's Cut - Dual Shock Ver. - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact. Shot ids are those of the `main` set; ids with a number
(`22_no_time`) are in the `start` set.

## 1. Conventions
- **Input:** digital pad (the DualShock analog stick and vibration are not emulated here). Cross confirms,
  triangle cancels, start opens the status screen; the title menu also takes start and circle **(verified)**.
  The button layout is shown and changed on the Options CONFIG screen (presets A, B, C) **(verified screen;
  presets source, manual)**, `options_config`.
- **Layout:** 320x240 frames; field views letterboxed (black bars top and bottom); menus, the status screen,
  the item box and the save screen fill the frame **(verified)**.
- **Text:** white serif text in the lower black bar for messages ("It's locked.", "There is no time to check
  it."), a small arrow when another page follows **(verified)**, `system_lockpick`, `29_typewriter_hint`;
  item names in green inside questions ("Will you take the INK RIBBON?") **(verified)**, `inventory_pickup`;
  memory-card text in white capitals on the typewriter picture **(verified)**, `save_slots`.
- **Choices:** Yes / No on the right of the message line, a small triangle cursor **(verified)**,
  `save_typewriter`, `system_combine_prompt`.
- **Feedback:** no meters in the field; health only as the ECG on the status screen; injury shows in the
  character's walk **(source)**. Story scenes are voiced without subtitles **(verified)**.
- **State visibility:** health, ammunition and the equipped weapon need the status screen **(verified)**.
- **Help and onboarding:** none on screen beyond messages at objects ("You can save your progress with
  this.") **(verified)**, `29_typewriter_hint` (start set).

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Warning | screen | power-on -> logos | content warning | "explicit violence and gore" over the hall | nothing | timed | `boot_warning` | |
| Capcom logo | screen | warning -> intro | publisher | logo | nothing | timed | `boot_capcom` | |
| Title | screen | intro -> title menu | start | logo, PRESS ANY BUTTON | any button | falls into a demo when left | `title_screen` | |
| Title menu | menu | title -> mode menu, load, options | choose | NEW GAME, LOAD GAME, OPTION | up/down, cross | - | `menu_title` | |
| Mode menu | menu | NEW GAME -> character select | difficulty / version | ORIGINAL, BEGINNER, ARRANGE | up/down, cross | - | `menu_mode` | |
| Character select | menu | mode -> film | choose hero | S.T.A.R.S. ID card with photo, name, signature, number | left/right, cross | card slides | `menu_character_chris`, `menu_character_jill` | |
| Options | menu | OPTION -> title | button layout, sound, vibration | pad picture with each button's role | d-pad, cross | - | `options_config` | |
| Film and prologue | cutscene | character select -> opening | story | live-action film, then white text on black | any button skips the film | - | `cutscene_newspaper`, `cutscene_text` | |
| In-engine scene | cutscene | events | story | the room's own camera, voices; some scenes cut to rendered close-ups (the Tyrant in its tank) | none; the Tyrant scene waits for cross between lines | - | `cutscene_hall_team`, `cutscene_hall_wesker`, `cutscene_barry_shoots`, `cutscene_dogs_glass`, `cutscene_dogs_leap`, `cutscene_tyrant_wakes`, `cutscene_tyrant_glass`, `cutscene_tyrant_wesker`, `cutscene_wesker_dead` | **Observation:** no letterbox or marker tells a scene from play; only the missing control (start set `26_barry_search`) |
| Field view | screen | game | play | room from a fixed camera | movement, R1, cross, start | camera cuts; hits show only as blood sprays and the hurt animation, no numbers **(verified)** | `gameplay_dining_start`, `env_dining_long`, `battle_pistol_flash`, `battle_dog_bite` | |
| Door scene | transition | door -> next room | load the room | a door opening in the dark | none | ~6 s | `gameplay_door`, `gameplay_door_wooden`, `gameplay_door_green`, `gameplay_door_metal`, `gameplay_door_lab`, `gameplay_door_gate`, `gameplay_stairs_carpet`, `gameplay_stairs_lab` | **Observation:** hides the loading of the next room and builds tension |
| Message line | prompt | checking things | answer the action button | one or two lines of text, arrow for more | cross | - | `system_lockpick`, `system_door_locked`, `22_no_time` | |
| Pick-up prompt | prompt | cross at an item | take an item | status screen with the item's picture, "Will you take the X?" Yes / No | left/right, cross | - | `inventory_pickup` | |
| Status screen | screen | start -> field | items, health, map, files | message window, MAP/FILE/RADIO/EXIT, item grid, portrait, ECG, equipped box, item name | d-pad, cross, triangle | red frame cursor | `inventory_status_jill`, `inventory_status_chris` | the unlabelled button is RADIO (manual), empty until the radio is found |
| Item menu | menu | status item -> use / check / combine | act on an item | USE or EQUIP, CHECK, COMBN | up/down, cross | - | `inventory_equip`, `system_combine_menu` | |
| Combine prompt | prompt | COMBN -> second item | confirm a mix | "Will you mix the herbs?" Yes / No | cross | result replaces the first slot | `system_combine_prompt`, `system_combine_result` | |
| CHECK view | screen | item menu | inspect | 3D item, arrows | R1/L1 turn, R2/L2 zoom | - | `inventory_check_beretta` | |
| Equipped box | hud element | status screen | current weapon | weapon picture and rounds | - | - | `inventory_shotgun` | |
| Map | screen | status MAP | where am I | floor map, "Mansion 1F" | - | - | `map_mansion_1f` | |
| Files | screen | status FILE | read documents | binder FILE 1 | left/right | - | `system_files` | |
| ECG | hud element | status screen | health | line and word Fine / Caution / Danger, green / orange / red | - | colour changes | `hud_caution`, `hud_danger` | |
| Item box | screen | cross at a box | store and take items | scrolling box list (~Nothing~ for empty), the picked item's picture and count, the item grid | up/down, cross, triangle | - | `system_item_box`, `system_item_box_take` | |
| Typewriter | prompt | cross at a typewriter | offer to save | "Will you use the INK RIBBON?" Yes / No | cross | without a ribbon only the hint | `save_typewriter` | |
| Save / load screen | screen | typewriter, LOAD GAME | choose a slot | typewriter picture, MEMORY CARD 1, five slots, DO NOT SAVE / DO NOT LOAD | up/down, cross | CHECKING MEMORY CARD/S; THERE IS NO FILE | `save_slots`, `save_load_nofile` | slot text: character / save count / room |
| Game over | screen | health zero -> logos, title | end | the body in a spot of light, YOU DIED in dripping red | none | the killing blow and the collapse play first, then a white fade | `gameover_zombies_bite`, `gameover_zombies_body`, `gameover_death`, `gameover_you_died` | |

## 3. Screen flow
power-on -> BIOS logos -> warning -> Capcom -> intro film -> title (PRESS ANY BUTTON; idle -> demo)
-> title menu -> NEW GAME -> mode menu -> character select -> film (any button skips) -> prologue text ->
opening scene -> field. Field <-> status screen (start / triangle) -> item menu / map / files.
Field -> cross at a door -> door scene -> field; at an item -> pick-up prompt; at a typewriter -> Yes ->
save screen -> field; at an item box -> item box screen -> field. Death -> YOU DIED -> Capcom logo -> title.
Title menu -> LOAD GAME -> memory card 1 -> field; -> OPTION -> CONFIG / SOUND / VIBRATION / EXIT.

## 4. Elements in detail
Status screen (`inventory_status_jill`): top left a large message/picture window (map, file, 3D item, the item
offered for pick-up); top right four buttons MAP, FILE, RADIO (blank until a radio is carried, manual) and
EXIT; right the item grid in a blue panel (2 columns, 4 rows for Jill, 3 for Chris), counts in green; bottom
left the portrait, the ECG with its word, and the equipped-weapon box; below, the selected item's name
**(verified)**. The same frame is reused by the pick-up prompt and the item box **(verified)**.

## Open questions
- What the RADIO button looks like once the radio is carried (not reached).
