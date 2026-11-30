# River City Ransom - design reference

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
River City Ransom is a side-view beat-'em-up with role-playing growth (verified: `start`, `pw_max`). Alex (and
Ryan in 2-player mode) walks east through a chain of connected city areas, each the turf of a named gang, fights
the students who appear with punches, kicks, jumps and picked-up weapons, and collects the coins they drop
(verified: Cross Town High, Sticksville; source: manual). There are no experience levels: money is spent in
malls on food (which heals and raises the ten status values) and on books (which raise status values or teach
one of six techniques) (verified: Metro Bakery menu, books read through Belongings with `poke`). Gang bosses
guard some passages; the goal is to reach River City High, rescue Ryan's girlfriend and beat Slick (source:
intro letter on screen, verified; area list: BillyWM RAM notes). Progress is kept by a 33-character password
shown at any time in the pause menu; it stores status values, money, belongings, learned techniques and which
bosses are beaten, not the place (verified: password decoded from RAM after the MShin password; RAM). Being
knocked out costs half the money and returns the player to the last mall (source; KO message verified in area 05).
Options: 1P or 2P (two players at once), message speed, skill level Novice/Advanced (verified).

Systems started from research (see `../playbook.md` for the evidence):
- **Status values:** Punch, Kick, Weapon, Throwing, Agility, Defense, Strength, Will Power, Stamina (current
  health) and Max Power (maximum health); the first eight run 0-63, Stamina and Max Power to 127; a new game
  starts at 15 each and 63/63 (verified: Status screen at `start` and `pw_max`).
- **Techniques (6):** Stone Hands, Dragon Feet, Grand Slam, Acro Circus, Javelin Man, Fatal Steps, each taught
  by a book of that name; reading shows "Acquired a technique called ..." (verified: books poked into
  Belongings and read).
- **Other books** raise one status value when read: Scandal Rag, Comic Times, Mystic Seer, Nuclear Spy, Indian
  Lore, Excalibur, Zeus' Wand, Isis Scroll and more (verified: names on the Belongings screen; effect RAM).
- **Food:** bought in shops, eaten on the spot or taken "to go" into Belongings (8 slots) (verified: Metro
  Bakery: Donut .80, Muffin .90, Bagel .90, Honey Bun .90, Croissant 1.00; to-go: source).
- **Money** $0.00-$999.99, shown with Select instead of the health bar (verified).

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
| BillyWM, River City Ransom RAM map / ROM notes | https://github.com/BillyWM/FCEUX-Lua-Script-Collection | area list and map, status values |
| Bisqwit, rcrpass.cc | https://github.com/bisqwit/password_codecs/blob/master/rcrpass.cc | password contents |
| Data Crystal | https://datacrystal.tcrf.net/wiki/River_City_Ransom | hardware, links, hidden password note |
