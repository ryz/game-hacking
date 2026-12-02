# Questron - design reference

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
Questron is a single-character fantasy role-playing game seen from above: the serf RYZ walks a 110 by 110 square
land, enters walled towns to buy weapons, armour, food, transport, magic and hit points, gambles and robs, and
fights the monsters that step up beside him one at a time (verified: start, Geraldtown, Black Knight fight).
Progress is by rank, granted by the wizard Mesron in the Castle once hit points, weapons and armour pass his tests
(source: the game's program, town rank test). A second land, the Land of Evil, lies across the sea to the north
with three first-person wire-frame dungeons; the last, Mantor's Mountain, is 17 levels deep and leads to Mantor's
castle, where Mantor must be killed with magic powder and his Book of Magic used to destroy a death machine
(verified: reaching the dungeons and the castle with pokes; the rest source: program). The game saves one
character at a time to the character disk with END (verified). Modes: overworld, town, castle, cathedral,
dungeon, gambling tables (source: program names TOWN DRIVER, CASTLE DRIVER, CATHEDRAL DRIVER, MAZE DRIVER,
GAMBLING ROUTINES).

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
| Source | URL | Used for |
|---|---|---|
| The game's Applesoft programs, listed with `../tools/basic.py` | - | rules, tables, prices, messages (tag: source, "program") |
| Atari Game Manual: Questron (Internet Archive) | https://archive.org/details/agm_Questron | story, places, monster families |
