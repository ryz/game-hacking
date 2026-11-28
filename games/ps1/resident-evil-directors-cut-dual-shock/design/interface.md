# Resident Evil: Director's Cut - Dual Shock Ver. - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
Started by the scout 2026-11-28; shot ids are the planned ones in `../shots.txt`.
- **Input:** digital pad (the DualShock analog stick and vibration are not emulated here). Cross confirms, triangle
  cancels, start opens the status screen; the title menu also takes start and circle **(verified)**. The
  button layout is shown and changed on the Options CONFIG screen **(verified)**, `options_config`.
- **Layout:** 320x240 frames; field views letterboxed (black bars top and bottom); menus and the status screen
  fill the frame **(verified)**.
- **Text:** white serif text for item names and story text, centred lines that type out letter by letter in the
  prologue **(verified)**, `cutscene_text`; green text for memory-card messages **(verified)**, `save_load_nofile`.
- **Feedback:** no on-screen meters in the field; health only as an ECG on the status screen **(verified)**.
  Story scenes are voiced without subtitles in the opening **(verified)**.
- **State visibility:** health, ammunition and the equipped weapon need the status screen **(verified)**.
- **Help and onboarding:** none on screen found yet; the controls are on the CONFIG screen.

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Warning | screen | power-on -> logos | content warning | "explicit violence and gore" over the hall | nothing | timed | `boot_warning` | |
| Title | screen | intro -> title menu | start | logo, PRESS ANY BUTTON | any button | falls into a demo when left | `title_screen` | |
| Title menu | menu | title -> mode menu, load, options | choose | NEW GAME, LOAD GAME, OPTION | up/down, cross | - | `menu_title` | |
| Mode menu | menu | NEW GAME -> character select | difficulty / version | ORIGINAL, BEGINNER, ARRANGE | up/down, cross | - | `menu_mode` | |
| Character select | menu | mode -> film | choose hero | S.T.A.R.S. ID card with photo, name, signature, number | left/right, cross | card slides | `menu_character_chris`, `menu_character_jill` | |
| Options | menu | OPTION -> title | button layout, sound, vibration | pad picture with each button's role | d-pad, cross | - | `options_config` | |
| Load | screen | LOAD GAME -> title / game | load from memory card 1 | typewriter, card messages | - | "THERE IS NO FILE" | `save_load_nofile` | |
| Field view | screen | game | play | room from a fixed camera | movement, R1, cross, start | camera cuts | `gameplay_dining_start`, `env_dining_long` | |
| Status screen | screen | start -> field | items, health, map, files | message window, MAP/FILE/-/EXIT, item grid, portrait, ECG, equipped box, item name | d-pad, cross, triangle | red frame cursor | `inventory_status_jill` | |
| Item menu | menu | status item -> equip / check / combine | act on an item | EQUIP, CHECK, COMBN | up/down, cross | - | `inventory_equip` | |
| CHECK view | screen | item menu | inspect | 3D item, arrows | R1/L1 turn, R2/L2 zoom | - | `inventory_check_beretta` | |
| Map | screen | status MAP | where am I | floor map, "Mansion 1F" | - | - | `map_mansion_1f` | |
| Files | screen | status FILE | read documents | binder FILE 1 | left/right | - | `system_files` | |
| ECG | hud element | status screen | health | line and word Fine / Danger, colour | - | colour changes | `hud_danger` | |

## 3. Screen flow
power-on -> BIOS logos -> warning -> Capcom -> intro film -> title (PRESS ANY BUTTON; idle -> demo)
-> title menu -> NEW GAME -> mode menu -> character select -> film (any button skips) -> prologue text ->
opening scene -> field. Field <-> status screen (start / triangle) -> item menu / map / files.
Title menu -> LOAD GAME -> memory card 1; -> OPTION -> CONFIG / SOUND / VIBRATION / EXIT.

## 4. Elements in detail
Status screen (`inventory_status_jill`): top left a large message/picture window (map, file, 3D item); top
right four buttons MAP, FILE, an unlabelled one and EXIT; right the item grid in a blue panel (2 columns, 4 rows
for Jill, 3 for Chris), counts in green; bottom left the portrait, the ECG with its word, and the equipped-weapon
box; below, the selected item's name **(verified)**.

## Open questions
- What the unlabelled third button of the status screen does (nothing at the start).
- The save screen at a typewriter (needs an Ink Ribbon).
