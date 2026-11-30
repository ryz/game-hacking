# Star Control II - design reference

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
Star Control II is a space adventure seen from above: the player commands the flagship of the human
survivors of a lost war, returns to an Earth enslaved under an Ur-Quan slave shield, and rebuilds an alliance
against the Ur-Quan Hierarchy **(source: manual)**. The loop is fly - scan - land - mine - trade - talk: the
flagship flies through star systems and the red HyperSpace between 502 stars **(verified: star table)**,
scans planets and sends a lander to pick up minerals **(verified: Mercury)**, sells them at the Earth
Starbase for Resource Units that buy ship modules and escort ships **(source)**, and meets alien races in
branching conversations **(verified: Hayes, Ur-Quan drone, Slylandro probe)** that end in diplomacy or
real-time ship combat **(verified: Slylandro probe)**. The same combat is a separate two-player game, Super
Melee, with 25 ship types and team files **(verified: MELEE.COM)**. Saving is free: ten slots from the Game
menu **(verified)**. The opening (Hayes, Radioactives, the Moon base) is a short tutorial chain
**(verified up to the Moon base)**; after it the galaxy is open.

Systems to document (start points for the capture run): flight and navigation (system views, HyperSpace,
Starmap with fuel range and autopilot), planet scanning (mineral, energy, biological) and lander (deposits,
hazards, life-forms), economy (RU, elements and their values 1-25 per unit **(verified: cargo screen)**, fuel,
crew), flagship outfitting (module slots: weapons fire forward / spread / sides / back by slot position
**(source: manual addendum)**), conversations, combat and Super Melee.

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
| Star Control 2 Manual and addendum (scan) | https://archive.org/details/starcontrol2manual | story, modes, menu orders, weapon positions |
| Play here (scout 2026-11-30) | `../playbook.md`, `../checkpoints.txt` | verified claims |
