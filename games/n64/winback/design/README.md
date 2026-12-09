# WinBack: Covert Operations - design reference

How the game works, for game designers: rules, formulas, progression, data tables, and quirks, built up while
the game is researched and played. No RAM/ROM addresses here (those live in `../playbook.md`). Screenshots are
the evidence: link them (`../shots/main/<file>.png`; the file name of a shot is in the set's `index.md`).

## Notation and style (binding for every document in this folder)
- **Confidence tags** after the claim they cover:
  **(verified)** seen in play here (name the shot id or the route/checkpoint);
  **(source)** from the manual/FAQ/wiki, link in Sources below;
  **(game text)** read from the cartridge's own text, not yet seen on screen;
  **(RAM)** read from or tested through memory while playing (e.g. the HP formula from before/after values);
  **(inferred)** reasoned from observations with a gap;
  **(computed)** worked out here from a stated rule or table.
  A claim with no tag is not allowed.
- **Numbers:** decimal; random ranges in prose "a random number from 1 to 8"; dice `NdS+B`; percentages `5%`.
- **Names:** the game's own on-screen names (English release). Prose uses full names.
- **No engineering words** in prose (byte, flag, routine): say what it means in play.
- **Structure:** each document starts with an Overview a designer reads in two minutes, then numbered sections
  (`## 1. ...`); one home per rule (other documents link to it); each document ends with **Open questions**
  (what is not known, what was tried). Never fill a gap with a guess presented as fact.
- **Quirks and likely bugs** go in [findings.md](findings.md): a `##` heading, then `**Behavior:**`,
  `**Intended:**`, `**Confidence:**`, `**Impact:**`.

State: scouted on 2026-12-08, captured the same day: sets `main` (121 shots) and `start` (36 shots) exist and
the three lens documents name their shot ids. Stage 1 was not cleared by play in the capture run; later
stages were entered through Trial's stage select, so rules of the later game (keys, laser traps, bombs, C4,
items) are still **(game text)** or **(source)**.

## Overview
WinBack: Covert Operations is a third-person shooter built around cover: the player runs Jean-Luc Cougar up to
a wall or crate, puts his back to it, leans out around the corner with the weapon raised, fires, and drops
back (verified, `sys_cover_wall`, `sys_lean_left`; set `seq-cover`). He cannot move while the weapon is up
(source: Wikipedia), so every fight is a choice of position first and aim second. The story is one mission in
31 stages across four areas of a military complex (OUTER GROUND, MAIN OFFICE, FACTORY, CONTROL CENTER)
(verified, Trial menu), played against the clock: how fast the control room is reached decides which of
three endings plays (source: Wikipedia). Between fights there are locked doors with keys and card keys, laser
traps that kill at a touch, bombs to defuse and C4 charges to place (game text). Each cleared stage is scored
(damage taken, enemies killed, lethal hits, bonuses for no damage, handgun only and no medical kit) (verified,
`stage_clear_results`). Progress is saved to a Controller Pak (verified: the game creates its 9-page note on the title).
Besides the story there are a tutorial taught by the instructor Steve (verified, checkpoint `tutorial`), a
split-screen versus mode for two to four players with six rule sets (verified menus; rules: game text), and
three modes unlocked by finishing the game or by button codes: Trial (stage select with records), Max Power
and Sudden Death (verified, checkpoints `trial`, `maxpower`).

## Documents
| Document | Covers |
|---|---|
| [systems.md](systems.md) | game-design lens: index of every feature, system and mechanic, with rule, details and shots |
| [interface.md](interface.md) | UI/UX lens: conventions, inventory of every screen, menu, prompt and element, screen flow |
| [content.md](content.md) | content lens: areas and stages, weapons, items, people, versus rule sets |
| [findings.md](findings.md) | quirks, exploits, likely bugs |

Documents the capture run should add once it has the material: `combat.md` (cover, aiming, hit zones, weapon
numbers), `stages.md` (the 31 stages: map, goal, enemies, items, boss), `versus.md` (six rule sets, characters).

## Sources
| Source | URL | Used for |
|---|---|---|
| The game's own text (tutorial lessons, messages, menus, versus rule pages) | cartridge, see `../playbook.md` Sources | controls, items, stage-end screens, versus rules |
| Wikipedia, "WinBack" | https://en.wikipedia.org/wiki/WinBack | release, plot, endings, hit colours, melee rule |
| Code lists found by web search (GameFAQs, GamesRadar and others; the pages themselves refused access) | see `../playbook.md` Sources | unlock conditions and button codes |
