# Sweet Home - design reference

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
Sweet Home (Capcom, Famicom, 1989) is a top-down horror role-playing game set in the abandoned mansion of the
painter Ichirou Mamiya (source: Wikipedia). Five film crew members (Kazuo, Akiko, Taguchi, Asuka, Emi) are
trapped inside by the ghost of Lady Mamiya after the intro (verified, checkpoint `start`). Each carries one
tool only they have: Kazuo the lighter, Akiko the first-aid kit, Taguchi the camera, Asuka the vacuum cleaner,
Emi the key (verified: tool slots in RAM and the item list; Asuka's vacuum clears glass shards, `s_glass`).
The player controls one character at a time, switches freely between them (field menu CHANGE) and forms teams
of up to three (TEAM UP) (verified, `s_team`; the limit of three is source). Exploration is real-time on room
maps; random encounters open a first-person battle screen with five commands: fight, pray (a gauge stopped
with A, paid with prayer points), item, run, call (summon a member not in the party) (verified,
`battle_maggots`). Each character carries their tool plus two items and one weapon (verified: item list layout).
A character who dies stays dead (source) after a short death scene (verified, `death_asuka`). Frescoes on the
walls open a close-up with their own menu (verified, `s_fresco1`). The game saves from the field menu at any
time (verified); GIVE UP erases the save and returns to the title (verified). Five endings depend on how many
survive the final fight with Lady Mamiya (source).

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
| Source | Used for |
|---|---|
| [Wikipedia](https://en.wikipedia.org/wiki/Sweet_Home_(video_game)) | release, plot, endings, permadeath, replacement items |
| [Data Crystal RAM map](https://datacrystal.tcrf.net/wiki/Sweet_Home/RAM_map) | item and room names |
| Source | URL | Used for |
|---|---|---|
