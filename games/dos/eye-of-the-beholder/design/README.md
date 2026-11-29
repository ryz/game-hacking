# Eye of the Beholder (DOS) - design reference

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
A first-person dungeon crawler in real time on AD&D 2nd edition rules: a party of four made by the player
(race, sex, class or multi-class, alignment, face, rolled abilities; up to six with characters found below)
moves square by square through the 12 levels under Waterdeep, sewers, dwarven ruins, drow caverns and
Xanathar's lair **(source)**. Fights happen in the same view while monsters keep moving: the front two attack
with the weapon in hand, the rear two use ranged weapons and spells, all by right-clicking hands on the
portraits **(verified)**. Spells are memorized (mages) or prayed for (clerics, paladins) in Camp and come back by
resting **(verified)**. No automap: the player maps with the compass **(source; none in the menus, verified)**.
Puzzles are wall switches, pressure plates, keys, illusory walls and teleporters **(source; a wall switch
verified)**. One save slot, written from Camp **(verified)**. The game ships a pre-generated party in that
slot **(verified)**.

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
Rulebook, reference card and clue book (archive.org texts) and Wikipedia: links in `../playbook.md` Sources.
| Source | URL | Used for |
|---|---|---|
