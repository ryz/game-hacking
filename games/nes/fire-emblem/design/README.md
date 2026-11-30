# fire-emblem - design reference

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
Turn-based tactical role-playing game on a square grid, seen from above **(verified)**. Prince Mars leads the
Aritian army through 25 chapters, each one map with an opening talk, a player phase and an enemy phase per turn,
and ends when Mars moves onto the enemy castle and takes the CASTLE command **(verified: chapter 1)**. Fights
cut to a side-view battle screen with a terrain window, attack, damage and experience messages **(verified)**.
Units have fixed classes, weapons wear out, fallen units are lost for good and the game ends when Mars falls
**(source: Wikipedia)**; "Mars fell" leads to a game-over talk **(verified)**. Money buys weapons in armories
(chapter 2 armory, verified) and items from vendors; arenas take wagers **(source)**. Saving: two battery files,
written only when a chapter is cleared ("Save your progress?"), plus a Suspend command **(verified)**. This
database shows the 2022 Polinym English retranslation, whose names follow the Japanese (Mars, Sheeda, Aritia,
Oguma, Gazack, Durhua) **(verified)**.

Chapters **(verified, ROM text read from the chapter title bars)**: 1 Mars Embarks, 2 Pirates of Garda,
3 Devil Mountain, 4 Battle in the Lea, 5 Warriors of Orleans, 6 Fire Emblem, 7 Trap of Lefcandy, 8 Port Town
Warren, 9 Perati Dragon, 10 Princess Minerva, 11 Knorda Market, 12 Pales, Akaneia, 13 Wooden Cavalry, 14 Gray
Land of Sorrow, 15 Land of Sorcery, 16 Battle of Aritia, 17 Starlord Mars, 18 The Sable Order, 19 Mamkute
Princess, 20 Black Knight Camus, 21 Clash at Macedonia, 22 Wyvern Knights, 23 The Dark Pontifex, 24 Mamkute
Kingdom, 25 The Chosen One. (Titles 7, 9, 13 and 18 checked on screen 2026-11-30: Trap of Lefcandy, Perati Dragon, Wooden Cavalry, The Sable Order.) Arena, armory, convoy, talk recruits, staves, magic, promotion and level-up: see [systems.md](systems.md) **(verified)**.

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
| Wikipedia | https://en.wikipedia.org/wiki/Fire_Emblem:_Shadow_Dragon_and_the_Blade_of_Light | release facts, permadeath, shops, arena |
| StanHash fe1 disassembly | https://github.com/StanHash/fe1 | unit record layout, map number, turn |
