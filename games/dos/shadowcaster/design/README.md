# ShadowCaster - design reference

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
ShadowCaster is a real-time first-person action role-playing game on a modified Wolfenstein 3D engine (id
Software engine licensed to Raven) **(source)**. The player is Kirt, last of a shape-shifting people, who gains
six metaforms by touching obelisks: Maorin (six-limbed cat warrior), Caun (small healer and spell-caster), Opsis
(floating eye, ranged spells), Kahpa (frog-man, breathes under water), Ssair (flying fire dragon) and Grost (stone
giant) **(source; all seven seen in play: checkpoint `allforms`)**. Each form has its own Life and score, attacks
and up to six abilities; Power is shared, spent to morph, to stay morphed and on most abilities, and only the human
form regains it naturally **(source)**. The core loop: explore levels in real time with mouse (or keyboard)
movement, fight with hands, kicks, claws and form abilities, pick items up into eight inventory boxes, use them by
putting them into a hand, and pick the form that suits the next obstacle (water, lava, darkness, walls) **(source)**.
Levels: 24 in the floppy release (Garden Ruins, Flooded Palace, Misty Ruins, Dark Temple, a hub "Temple of the Dark
God" revisited five times, Castle, Mines, Spider Den, water caverns, Lava Tunnels, Maze of Madness, River of Blood,
Veste's Lair), two more in the CD version **(source)**. Saving: four save slots with a thumbnail and an eight-line
comment, from the Option Screen at any time **(verified: checkpoint `saved`)**; five difficulty levels, Wimp to
Hero, which scale the score **(source; the five names verified on the difficulty screen)**.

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
| ShadowCaster Player's Guide (manual scan text) | https://archive.org/details/manual_Shadowcaster | story, interface, controls, forms |
| ShadowCaster Reference Card | https://archive.org/details/shadow-caster-reference | keys, form abilities |
| ShadowCaster Cluebook (ORIGIN, Melissa Mead) | https://archive.org/details/Shadowcaster_Cluebook | level list and numbers, monster stats, hints |
| Wikipedia: ShadowCaster | https://en.wikipedia.org/wiki/ShadowCaster | release dates, engine, CD additions |
