# The Legend of Zelda (NES) - design reference

How the game works, for game designers: rules, formulas, progression, data tables, and quirks, built up while
the game is researched and played. No RAM/ROM addresses here (those live in `../playbook.md`). Screenshots are
the evidence: link them (`../shots/main/<file>.png`; the file name of a shot is in the set's `index.md`).

## Notation and style (binding for every document in this folder)
- **Confidence tags** after the claim they cover:
  **(verified)** seen in play here (name the shot id or the route/checkpoint);
  **(source)** from the manual/FAQ/wiki, link in Sources below;
  **(RAM)** read from or tested through memory while playing (e.g. the HP formula from before/after values);
  **(inferred)** reasoned from observations with a gap;
  **(computed)** worked out here from a stated rule or table.
  A claim with no tag is not allowed.
- **Numbers:** decimal; random ranges in prose "a random number from 1 to 8"; dice `NdS+B`; percentages `5%`.
- **Names:** the game's own on-screen names (English release; give the original name in tables if the game is
  Japanese-only). Prose uses full names.
- **No engineering words** in prose (byte, flag, routine): say what it means in play.
- **Structure:** each document starts with an Overview a designer reads in two minutes, then numbered sections
  (`## 1. ...`); one home per rule (other documents link to it); each document ends with **Open questions**
  (what is not known, what was tried). Never fill a gap with a guess presented as fact.
- **Quirks and likely bugs** go in [findings.md](findings.md): a `##` heading, then `**Behavior:**`,
  `**Intended:**`, `**Confidence:**`, `**Impact:**`.

## Overview
Top-down action-adventure (Nintendo, Famicom Disk System 1986, NES 1987) **(source)**. Link explores an open
overworld of 16x8 screens that scroll one at a time (room 77 is the start, a sword cave beside it) **(verified:
`start`, `cave_sword`)** and nine underground dungeons called Levels, each a grid of single-screen rooms with
locked doors, keys, a map, a compass, a boss and a piece of the Triforce of Wisdom **(verified: `l1`, `l1_boss`;
source for the contents)**. The core loop: find a Level entrance on the overworld (some hidden behind bombable
walls, burnable bushes or the recorder's tune), fight through its rooms with the sword and B-button items, take
the item it holds and the Triforce piece from its boss; Level 9 (Death Mountain) opens only with all eight pieces
**(source)**. Health is hearts (3 at the start, up to 16 with heart containers) **(verified: 3 at `start`)**; rupees
buy items in caves **(source)**. Saving is on the battery: Save on the CONTINUE / SAVE / RETRY screen after a death
**(verified: `s_saved`)**. Finishing the game opens a harder Second Quest with new dungeon layouts, also started at
once by registering the name ZELDA **(verified: `q2_zelda`, `q2_file`; quest layouts source)**.

## Documents
| Document | Covers |
|---|---|
| [systems.md](systems.md) | game-design lens: index of every feature, system and mechanic, with rule, details and shots |
| [interface.md](interface.md) | UI/UX lens: conventions, inventory of every screen, menu, prompt and element, screen flow |
| [content.md](content.md) | content lens: a reasonable variety of environments, opponents, items, equipment, abilities, people |
| [findings.md](findings.md) | quirks, exploits, likely bugs |
<!-- Add one document per system, e.g. controls-and-feel.md (movement, physics, input), progression.md (levels,
     unlocks, difficulty curve), combat.md, characters.md (stats, leveling), items.md (+ an items table),
     enemies.md (+ table), economy.md (money, shops, prices), world.md (areas, map, secrets), modes.md. -->

## Sources
- Instruction manual (NES, NA) and Zelda Dungeon / Zelda Universe walkthroughs: see `../playbook.md` Sources.
- Fan disassembly aldonunez/zelda1-disassembly (game modes, level data): see `../playbook.md` Sources.
| Source | URL | Used for |
|---|---|---|
