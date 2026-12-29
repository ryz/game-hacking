---
skill: game-scout
---

# Open lessons - game-scout

Read this before working: lessons from single runs that are not in `skill.md` yet. A lesson that a second run
confirms, or that the owner states as a rule, is promoted into `skill.md` (or the document it names) and
removed here. Every run's full feedback, newest first: `feedback-log.md` (history, not required reading).
Tool wishes are not listed here: `docs/backlog.md`.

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
- **Real-time 3D combat with no enemy in sight:** stop hand-searching after about 20 calls; write down the
  object-table leads for the capture run and move on (MechWarrior DOS, 2026-11-30: ~40 calls, no enemy).
- **Warps poked inside a sub-area** (cave, shop, building) can leave the character frozen: warp from plain field
  play (Legend of Zelda, 2026-12-02).
- **Checkpoints right after a door or scene change:** end them only once the character stands still (a few steps on);
  menu buttons are ignored during scripted walks (A Link to the Past, 2026-12-02).
- **The same keys behave differently from a checkpoint and from power-on:** run `tools/cachecheck.py SLUG` at once
  before theorising about the game; it names the layer (frame, memory, save) that differs (WinBack N64,
  2026-12-08: about 15 calls spent on title timing before the savestate was suspected).
- **Never chain an edit script with commit and push in one shell block:** a script that stops on a failed match
  has already written its earlier files (WinBack N64, 2026-12-08: a half-applied playbook edit was pushed).
- **Plain text in the ROM is a source:** when the manual and the FAQ sites are blocked, dump the cartridge's
  ASCII strings first (tutorial, menus, messages, rule texts); search for the button-mask sequence of one known
  code to find the code table (WinBack N64, 2026-12-08).
- **Discs and cartridges with a file system:** list the files before researching; named tables replace blocked FAQ
  sites, and searching their bytes in RAM gives warp and stat addresses (Etrian Odyssey NDS, 2026-12-29).
- **A new export helper:** run every command it offers and compare two records of each with the screen; index
  shifts by one were found twice (Etrian Odyssey NDS, 2026-12-29).
