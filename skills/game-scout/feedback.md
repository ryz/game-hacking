---
skill: game-scout
---

# Open lessons - game-scout

Read this before working: lessons from single runs that are not in `skill.md` yet. A lesson that a second run
confirms, or that the owner states as a rule, is promoted into `skill.md` (or the document it names) and
removed here. Every run's full feedback, newest first: `feedback-log.md` (history, not required reading).
Tool wishes are not listed here: `docs/backlog.md`.

- **First-person games with position bytes:** map a level with a depth-first walker (poke, step, read the
  position back) before exploring by hand (Dungeon Master, 2026-11-20).
- **Chains that depend on a random world state** (wind, moons, a moving whirlpool): poke it to a fixed value
  in the macro and look at each checkpoint's frame (`tools/cachecheck.py` sheet) before building on it
  (Ultima III, 2026-11-19).
- **After `export`, load the save** with `sav:NAME` through the game's own Continue before reporting it
  (Phantasy Star, 2026-11-19: the first export held no cartridge RAM).
- **Record tables:** count the names shown against the items poked; nameless entries are skipped in lists
  (Wizardry III DOS, 2026-11-19).
- **Compressed text:** point an existing message square at each message number and read the screen before
  decoding the format (Wizardry III DOS, 2026-11-19).
- **Placed monsters or objects:** use a slot the game's lookups reach (index 0 can be skipped) and check with
  one attack (Ultima II, 2026-11-19).
- **Name keyboards:** check whether shift/case persists from one name to the next (Wizardry I NES, 2026-11-18).
- **Facts in a dispatch are "to be checked":** verify the stated start (year, place, working files) on screen
  before naming checkpoints after it (Ultima II, 2026-11-19).
- **Doors that ignore walking into them:** test "step onto the tile, release, press again" in one preview batch
  before trying Open/Seek or other doors (Sword of Vermilion, 2026-11-20, ~40 calls). An exit that does nothing
  before a story event: retry it after the event before searching elsewhere (same game, the south gate).
- **Dungeon games: load every level through the game's own level-change code** (a script around it) before
  writing warps; it doubles as the dump check (Bard's Tale III Apple II, 2026-11-21).
- **C64 chance-dependent chains:** if a `play.py` session rolls differently from a replay, reproduce it with
  `cachecheck.py` (a test checkpoint built on the cached parent) before switching to full routes: the coordinator
  could not reproduce it there (Wasteland, 2026-11-21).
- **Title screens with a moving background never settle:** `settle` runs to its limit and an attract demo can
  start; use fixed waits in `TITLE` and look at the checkpoint's frame (Resident Evil PS1, 2026-11-28).
- **Item tables:** poke each id into a slot whose name line is on screen and preview all ids on one cropped
  sheet; names are reliable, icons may be cached (Resident Evil PS1, 2026-11-28).
- **Random battles:** name a battle checkpoint only after the cachecheck sheet shows the enemy; the replay can
  roll a different one than the play.py session (Sweet Home, 2026-11-30).
- **Side-scrolling area games:** exits may be gated by height or flags; read the exit check in the code before
  trying positions by hand (River City Ransom, 2026-11-30: a ledge exit took three rounds).
- **DOS game stuck at a "put in the disk" prompt:** list the file names in the EXE's strings against the ZIP
  before trying keys; a missing data file (an empty roster) can be made in the boot macro at the DOS prompt with
  `if not exist F copy nul F`, never `type nul > F` (Questron II, 2026-11-30).
- **Map files that look packed or whose width "does not match":** read the header bytes for the width before
  writing that into the playbook (Questron II DOS, 2026-11-30: byte 0; the capture lost ~10 calls on it).
- **A value on screen that `find` cannot locate** (split or packed numbers): save in the game, then search memory
  for 16-byte chunks of the save file to find the state block (Ishar DOS, 2026-11-30: gold is thousands + units).
