# Etrian Odyssey - design reference

How the game works, for game designers: rules, formulas, progression, data tables, and quirks, built up while
the game is researched and played. No RAM/ROM addresses here (those live in `../playbook.md`). Screenshots are
the evidence: link them (`../shots/main/<file>.png`; the file name of a shot is in the set's `index.md`).

## Notation and style (binding for every document in this folder)
- **Confidence tags** after the claim they cover:
  **(verified)** seen in play here (name the shot id or the route/checkpoint);
  **(source)** from the manual/FAQ/wiki, link in Sources below;
  **(RAM)** read from or tested through memory while playing (e.g. the HP formula from before/after values);
  **(inferred)** reasoned from observations with a gap;
  **(computed)** worked out here from a stated rule or table;
  **(data)** read from the cartridge's own tables (`data/README.md` says what was checked against play).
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
Etrian Odyssey is a first-person dungeon RPG for the Nintendo DS: a guild of self-made adventurers explores the
Yggdrasil Labyrinth, a forest that goes down 30 floors, square by square and in turns **(verified)**. What sets it
apart is the lower screen: the game does not map the forest, the player draws the map with the stylus (walls,
floors, icons, memos), and the first mission is exactly that **(verified)**. Around the forest stands one town of menus:
inn, apothecary, shop, pub, guild and Radha Hall, which gives the missions **(verified)**.
The loop is: walk until resources run low, return, sell what monsters left, sleep, save, go one step deeper
**(verified)** for the first trip. Characters grow by one skill point per level in a skill tree per class **(verified)**.
Strong visible monsters (F.O.E.s) walk the floors when the party moves **(source)**; 312 placements are on the cartridge
**(data)**. The Labyrinth has 6 strata of 5 floors, 9 classes, two of them locked at first **(verified)** list.
Saving: one save, at the inn **(verified)**.

## Documents
| Document | Covers |
|---|---|
| [systems.md](systems.md) | game-design lens: index of every feature, system and mechanic, with rule, details and shots |
| [interface.md](interface.md) | UI/UX lens: conventions, inventory of every screen, menu, prompt and element, screen flow |
| [content.md](content.md) | content lens: a reasonable variety of environments, opponents, items, equipment, abilities, people |
| [findings.md](findings.md) | quirks, exploits, likely bugs |
| [combat.md](combat.md) | combat rules: participants, openings, orders, turn order, rows, boost, damage, escape |
| [town.md](town.md) | the town: services, prices, respec and retirement |
| [time.md](time.md) | the clock: how it runs, what midnight and the hour change |
| [gathering.md](gathering.md) | Chop, Mine, Take: who, where, daily uses, chances |
| [party.md](party.md) | roster and party: registering, formation, rows, reserve, dismissal |
| [progression.md](progression.md) | entering, leaving and jumping in the Labyrinth, shortcuts, gates |
| [data/README.md](data/README.md) | all floors, encounters, F.O.E.s, enemies, items, equipment and gathering points as tables, with what was checked |
| [maps/floors.txt](maps/floors.txt) | the 30 floors as text maps with stairs, boxes, zones; drawn maps `maps/bNNf.png` |

## Sources
| Source | URL | Used for |
|---|---|---|
| The cartridge | - | data tables |
| Wikipedia | https://en.wikipedia.org/wiki/Etrian_Odyssey_(video_game) | release facts, F.O.E. behaviour |
