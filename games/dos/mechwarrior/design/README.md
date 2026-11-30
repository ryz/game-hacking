# MechWarrior - design reference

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
MechWarrior (Dynamix/Activision, 1989) puts the player in command of a mercenary company, the Blazing Aces, led by
G. Braver, the exiled heir Gideon Braver Vandenburg **(verified** `inventory_unit_status`; **source** Wikipedia). Between battles the game
is a menu-driven strategy layer on each planet: Mech Complex (review, repair, rearm, buy and sell BattleMechs), the
ruling house's office (mercenary contracts with pay and salvage terms), the bar (rumours, hiring pilots) and travel
across the Inner Sphere of the five houses **(verified** checkpoints `mechbay`, `contract1`, `bar`, `starmap`**)**. Contracts lead
to first-person 3D combat in the mech's cockpit, with throttle, turning, jump jets, single or all-weapon fire and
heat **(verified** `mission1`**)**, followed by a debriefing with damage, salvage and payment **(verified** `debrief_fail`**)**.
Time passes with jumps and missions; the story gives five years to find the Dark Wing mercenaries who killed the
Vandenburg family and stole the Chalice of Herne **(verified** intro text; **source** Wikipedia, ROM text**)**. Saving: 12 named
slots from the Options icon, any time on a planet **(verified)**.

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
