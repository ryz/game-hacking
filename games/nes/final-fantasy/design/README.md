# Final Fantasy (NES) - design reference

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
A turn-based fantasy role-playing game for one player: a party of four "Light Warriors", each given one of six
classes and a four-letter name at the start (verified, `start` checkpoint), walks a top-down world of towns,
castles and dungeons and fights random encounters in a side-view battle screen with a command menu (FIGHT,
MAGIC, DRINK, ITEM, RUN) (verified). Progress is a chain of quests: rescue the princess from Garland, gain a
ship, a canoe and an airship, relight four orbs by defeating four fiends (Lich, Kary, Kraken, Tiamat), then
travel 2000 years into the past to defeat Chaos (source). Magic is bought spell by spell in shops and cast from
per-level charges (verified: magic shops, MAGIC screen with charges per level); a class change halfway through
promotes every class (source; promoted sprites verified by memory). Saving happens only at inns and with
Tent/Cabin/House on the overworld (Inn verified, others source). Distinctive: free choice of party
composition, vehicles that open the world in stages, a hidden 15-puzzle aboard the ship (verified).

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
| playbook | ../playbook.md | sources of the scout run (Data Crystal RAM and world map pages, ROM tables) |
