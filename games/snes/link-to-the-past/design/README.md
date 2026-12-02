# The Legend of Zelda: A Link to the Past - design reference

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
A top-down action-adventure: Link walks an open overworld, fights with sword and items in real time, and clears
dungeons for the item each one holds and the prize at its end **(source)**. The core loop is explore, find the
item that opens the next way, clear the dungeon, collect its prize and a heart container **(source)**.
Distinctive: two parallel overworlds, the Light World and the Dark World, linked by the Magic Mirror and portals;
Link turns into a bunny in the Dark World without the Moon Pearl **(source)**.
Structure: a rainy-night prologue in Hyrule Castle (the uncle's sword, Zelda's rescue, the Sanctuary;
verified from the start to the sword and at the Sanctuary), three Light World dungeons for the pendants, the
Master Sword, Agahnim in the castle tower, seven Dark World dungeons for the crystals, Ganon's Tower and Ganon
**(source)**; all twelve dungeon entrances seen **(verified)**, checkpoints `eastern` ... `gt`.
Saving: three battery files; the player saves by Select -> Save and Quit at any time after receiving the sword,
and the game saves on death; Continue offers ryz's House, the Sanctuary and later the Mountain Cave as start
points **(verified)**. Health is counted in hearts, magic in a meter, money in rupees **(verified)**; four Pieces
of Heart make one more heart **(source)**.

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
| zelda3 decompilation | https://github.com/snesrev/zelda3 | save rules, start points, progress steps |
| Wikipedia | https://en.wikipedia.org/wiki/The_Legend_of_Zelda:_A_Link_to_the_Past | structure, story outline |
