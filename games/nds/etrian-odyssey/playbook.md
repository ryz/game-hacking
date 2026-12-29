# Etrian Odyssey - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
At most 60 lines, kept current by every run: an agent reads this block, then only the sections its targets need.
- **Start:** `@labyrinth` (first dungeon steps) or `@town`; model `ds`; `rom/etrian-odyssey.nds` (vault)
- **Macros and checkpoints that matter:** chain `title` -> `guildname` -> `guild` -> `town` -> `mission` -> `labyrinth`; `TYPE_RYZ` types the name on the touch keyboard
- **Traps that cost calls:** the prologue poem after boot is skipped with A, not Start. The title menu preselects
  Load Game. Guild menu: Organize dismisses adventurers (blind A presses there delete the party); the party is
  set in Formation. `mash:a` in the guild lands in Register (keyboard) again.
- **State:** registered and played to the first dungeon steps with one Landsknecht; nothing captured, not scouted

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Etrian Odyssey (banner title; original title not checked) |
| Platform / model used | see `game.json` |
| Release (region, year) | North America; title screen says (C) ATLUS 2007 |
| Developer / publisher | publisher Atlus USA (banner); developer not checked |
| Genre | first-person dungeon RPG |
| Players / save system | battery save (64 KiB chip per the core's list), not tried yet |

## Boot sequence
Power-on to the title and to first control. Put the result in `game.json` "macros" (e.g. `TITLE`, `NEWGAME`)
and make `title` / `start` checkpoints from them.
- Intake probe: `work/intake/nds/etrian-odyssey/sheet.png` (frame every 60 frames, no input).
- Route to the title: `TITLE` = `w400,start,w60,a,w240` (Atlus logo, prologue poem, title menu) - verified
- Route to first gameplay: `NEWGAME` = `up,w30,a,w200,mash:a:2400,w120` (to the guild name) - verified; then the checkpoint chain

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Title | up / down, A | choose, confirm | verified |
| Labyrinth | up | one step forward | verified |
| Name entry | stylus | keys of the keyboard on the lower screen; Enter at 128,173 (guild) or 78,173 (adventurer) | verified |
| Guild, Radha Hall menus | B | back; on the top level moves the cursor to Leave | verified |
| Lower-screen map | X, L, R | party map, floor up, floor down (labels on the screen) | not tried |
| Menus | A / B | confirm / back | verified |

Input timing: (does the game drop presses shorter than N frames? need `wN` between menu presses? hold-to-run?)

## Game structure
Modes, menu tree, areas/levels/worlds in order, what unlocks what. Enough to plan a capture route.

## Shot plan
What this game needs in the database (see `docs/capture-guide.md`): the systems and screens that make it
distinctive. One line per planned shot id; the routes go into `shots.txt`.
- [ ] `title_screen` - title
- [ ] ...

## Strategy and walkthrough notes
How to progress quickly and safely: the critical path, dangerous spots, boss patterns, grinding needs, what to
buy. Keep it to what an agent needs to reach the shot targets.

## Naming
Main character: **ryz** (owner's rule); further party members condi, ebo, cubi, deddo, mnz. Name entry: touch
keyboard, `TYPE_RYZ` types "ryz" (key rows on the lower screen: qwerty y 85, asdf y 104, zxcv y 125).


## Shortcuts
Cataloguing beats fair play: completed saves, passwords, GameShark (`gs:`) and Game Genie (`rom:` variant)
codes, debug menus, level select, sound test, RAM pokes. Values that show on screen stay realistic.
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|

### Saves (rom/saves/etrian-odyssey/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|

## Emulation notes
Model choice (GB: DMG/CGB/SGB; NES and SNES: ntsc/pal) and why, RNG behaviour, lag, screens that never settle (animations), anything that
broke a route.

## Checkpoints
Named states are in `checkpoints.txt` (built from routes, never committed as files). Describe the important ones
here if their purpose is not obvious from the name.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|

## Open questions
