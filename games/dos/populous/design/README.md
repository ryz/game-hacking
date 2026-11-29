# Populous (DOS) - design reference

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
Populous is a real-time "god game" seen from an isometric close-up of an 8x8 patch of a 64x64 world, with the
whole world drawn in the Book of Worlds above it **(source)**. The player is the Good deity: they never command
people directly but raise and lower land (left / right click on the close-up) so that their walkers find flat
ground, settle and grow from tents to castles; population produces manna, and manna buys Divine Interventions
(papal magnet, earthquake, swamp, knight, volcano, flood, armageddon) that are used against the Evil deity's
people, who are run by the computer **(source; raising, lowering, earthquake, swamp, knight, volcano, papal
magnet verified)**. A world is won when all Evil walkers and settlements are gone **(source)**.
Modes: Tutorial, Conquest (a chain of named worlds starting at GENESIS, each name a password; the next world
depends on the result) and Custom (Game Setup: game options, Paint Map, landscape choice, two players by
serial link) **(source; the three title choices, Game Setup and Paint Map verified)**. Four landscapes of
the original (Grassy Plains, Desert, Snow and Ice, Rock and Lava) plus, in this install, the five of the
Promised Lands data disk (Bit Plains, Wild West, Blockland, Silly World, Revolution Francaise) in Paint Map
**(verified, checkpoint `paint`)**. Games are saved to and loaded from .GAM files through Game Setup
**(verified, save `01_start`)**.

Flood fires above 32767 manna (cost about 40000) and Armageddon only once ticked in Options for Good
**(RAM, verified: findings.md)**; a world is won when one side is wiped out, and Genesis leads to HURTOUTORD
**(verified, shots `ending_game_won`, `ending_conquered`)**. Details per lens: systems.md, interface.md, content.md.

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
| Populous manual (scan, OCR text), archive.org | https://archive.org/stream/populousmanual/Populous-Manual_djvu.txt | screen layout, icon names, modes, population, win/loss |
| Populous IBM/Tandy reference card, archive.org | https://archive.org/stream/populousmanual/Populous-ReferenceCard-PC_djvu.txt | PC keys, menus, TRANS.EXE, saving |
