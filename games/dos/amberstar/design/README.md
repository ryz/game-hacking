# Amberstar - design reference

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
Amberstar (Thalion, 1992) is a party role-playing game set on the world Lyramion: the hero must gather the
thirteen pieces of the Amberstar to stop the demon Tarbos from being freed **(source: Wikipedia)**. The hero is
made before play in a separate character maker (dice for the attributes, name, portrait, sex) **(verified:
checkpoint `makechar`)**; up to five more adventurers join along the way (six portrait slots at the top of
every screen) **(verified: start; source: manual)**. The world switches between a top-down 2D view (wilderness,
the graveyard, building interiors such as the tavern) and a first-person 3D view (the City of Twinlake,
labyrinths) **(verified: `start`, `twinlake`, `tavern`)**. Every screen has a 3x3 icon panel on the right that
mirrors the numeric keypad: movement in one mode, actions (look, listen, speak, magic, horse, camp, map,
formation, disc options) in the other, swapped with the right mouse button **(verified; source: manual)**.
Combat is turn-based on a separate battle screen with front and back rows **(source: manual)**. Shops keep
opening hours (a closed shop sends the party back to the street) **(verified: walker in Twinlake)**. Saving: a
single save game through the Disc icon, anywhere **(verified: save 01_twinlake)**.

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
| Amberstar manual (OCR text, archive.org item vgmuseum_miscgame_amberstar-manual) | https://archive.org/details/vgmuseum_miscgame_amberstar-manual | controls, icons, races, classes, spells, camp, battle, save |
| Wikipedia: Amberstar | https://en.wikipedia.org/wiki/Amberstar | release, credits, plot |
