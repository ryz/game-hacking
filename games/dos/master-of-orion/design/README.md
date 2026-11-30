# Master of Orion - design reference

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
Master of Orion is a turn-based 4X space strategy game (one turn = one game year, starting 2300) played on a
top-down galaxy map **(verified)**. The player is the emperor of one of ten races (Human, Mrrshan, Silicoid,
Sakkra, Psilon, Alkari, Klackon, Bulrathi, Meklar, Darlok) **(verified, race list)** and expands from a home
world by colonising stars, splitting each colony's production between five slider ratios (Ship, Defence,
Industry, Ecology, Technology) **(verified, start help overlay)**, researching six technology fields
(Computers, Construction, Force Fields, Planetology, Propulsion, Weapons) **(verified, Tech screen)**, designing
ships, and dealing with rival empires through diplomacy, espionage and tactical space combat **(verified:
Races, audience, combat screens)**. Victory comes by conquest or by election as Emperor of the Galaxy in the
High Council, which forms once two thirds of the planets are colonised (v1.3) **(source: README.TXT)**.
A game is set up as galaxy size (Small, Medium, Large, Huge), difficulty (Simple first) and number of
opponents **(verified)**; random events (plague, supernova, comet, pirates, rebellion, accidents, space
monsters) can be switched off **(source: README.TXT; event names: STARMAP.EXE text)**. Saves: six Load/Save
slots plus an automatic Continue file (F10 saves to it) **(verified for F10/Continue)**.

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
| README.TXT (v1.3, in the game folder) | in the dump | key controls, v1.3 rule changes, High Council threshold |
| STARMAP.EXE text | in the dump | event names, cheat words |
