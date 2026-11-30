# Star Control II - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/star-control-2.zip` (or `python3 tools/vault.py pull dos/star-control-2`); model `svga-7800`.
  The game is started from the DOS command line as `STARCON2.COM /s:silent` (the COM is a crack loader that
  makes the Star Map Trivia Quiz accept any answer; `/s:silent` = no sound device, see Emulation notes).
  Macros: `BOOT` (command line), `TITLE`, `QUIZ`, `MENU`, `NEWGAME` (captain **ryz**, flagship **Nomad**, ends
  flying in Sol); Super Melee: `MBOOT`, `MMENU` (`MELEE.COM /s:silent`).
- **Checkpoints that matter:** `start` (Sol, first control), `earth` (Earth view, Starbase), `hayes` / `hayes_rad`
  / `hayes_transfer` (Commander Hayes talks), `earth_orbit`, `mercury_orbit` -> `mercury_lander` ->
  `mercury_rad` (one real lander trip), `moon_orbit` / `moon_lander`, `hyperspace`, `starmap`,
  `encounter_zfp` -> `combat_probe` (Slylandro probe), `epsilon_gruis` (Spathi home system), `melee_menu` ->
  `melee_teams` -> `melee_battle`, `saved_start` (slot 01 written). All 26 pass `cachecheck` (2026-11-30).
- **Warps (the fast way everywhere):**
  - Inside a star system: `IP:X:Y` (macro; signed 16-bit, negative = 65536+v) moves the flagship. In the
    inner (Sun) view the Sun is 0:0, about 18.7 units per pixel; in a planet view the planet is 0:0, ~147
    units per pixel. The ship only enters a planet/orbit when it *moves* into it: put it a little below and
    add `up:10`..`up:40` (see `earth`, `earth_rad`, `mercury_orbit`). `IP:20000:0` leaves a planet view.
    Sol, from `start`: `IP:0:0,w100` = inner view; Mercury `IP:393:112`, Earth `IP:64788:598` (or
    `IP:64788:1000,up:40` when standing still), Pluto (outer view) `IP:54439:2600,up:20`; in the Earth view
    Starbase `IP:60391:65242,up:5`, Earth orbit `IP:0:0,up:10`, Luna `IP:64213:7400,up:30`.
  - HyperSpace: `HW:X:Y` writes the position (X = x*160, Y = (9999 - y*10)*16). `python3
    games/dos/star-control-2/tools/stars.py NAME` prints the token for any of the 502 stars; its `below`
    token + `up:60` from `@hyperspace` flies into the star (Epsilon Gruis verified). `encounter_zfp` is a
    warp to Alpha Tucanae that met a Slylandro probe on the way.
- **Traps that cost calls:**
  - **The first key after a cached checkpoint or after Enter in many menus is dropped.** Start every route
    that continues a checkpoint with `K` (= `kp5,w10`, a harmless key) and put `K` after Enter before the
    next cursor key (Super Melee settings, Manifest). Flat routes do not drop it, so `K` keeps both equal.
  - Orbit and lander screens never settle (rotating planet): use fixed waits; the mineral scan needs ~400
    frames before its EXIT SCAN accepts Enter.
  - A position poke right after a conversation can be ignored: leave the planet view and come back
    (`IP:20000:0,w200`, then the planet's IP) before poking again (`hayes_transfer` route).
  - Hayes does not take Radioactives in the *first* talk; he does on the second visit.
  - `K` (kp5) is **not** harmless everywhere: when the load did not drop it, it acts like Enter (report pages,
    orbit menu -> DISPATCH). After a report the orbit menu keeps the DISPATCH highlight; after a plain lander
    return it is the main orbit menu (SCAN highlighted): leave orbit with `K,w60,space,w60,up,w30,enter,w200`
    (`s_earth`). Build long chains flat from one proven checkpoint rather than many short links (moon chain).
- **Moon base (solved 2026-11-30):** land with the cross on the energy dot: `moon_report` =
  `@moon_orbit,K,enter,w60,down,enter,w400,enter,w60,down,down,enter,w60,right:108,w5,up:40,w5,enter,w500,left:24,w5,up:20,w100`
  -> REPORT FROM SURFACE (4 pages, Enter each), lander lifts off itself (`moon_done`), Hayes: "We found the base,
  but it was abandoned" (`hayes_moon`) -> Ilwrath Avenger hails and attacks (`ilwrath_talk`, `ilwrath_combat`).
  The Starbase opens only after that fight (source); it was **not won** here (see Strategy notes).
- **Combat keys (full game) = Super Melee player 1:** `m`/`,` turn, `.` thrust, `/` fire (ion bolt from the nose),
  `n` special. `freeze:2bf8c=28` (raw hex) keeps the Nomad alive in combat.
- **State (2026-11-30, capture):** sets `main` (62) and `start` (35) published; 36 checkpoints; saves
  `01_start`, `02_after_hayes`. Open: Ilwrath fight -> Starbase (Outfit/Shipyard), more aliens in talk
  (Spathi, Zoq-Fot-Pik, Melnorme, Syreen, Arilou), bio-scan creatures on a surface, QuasiSpace.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Star Control II (title screen subtitle: The Ur-Quan Masters) |
| Platform / model used | DOS, see `game.json` (`svga-7800`) |
| Release (region, year) | US; 1992 floppy release, files dated 1996-12-24 (a re-release folder) plus a `run.bat` menu and the Russ Mellon / "Law & Order Party" crack loaders `STARCON2.COM` / `MELEE.COM` (strings in the COM) |
| Developer / publisher | Toys for Bob (Paul Reiche III, Fred Ford) / Accolade |
| Genre | space adventure: exploration, mining, alien diplomacy, real-time ship combat (Super Melee) |
| Players / save system | 1 player (Super Melee 1-2 players); in-game Save/Load anywhere from the Game menu, 10 slots (`SAVEGAME.01`...) |

## Boot sequence
- Intake probe: `work/intake/dos/star-control-2/sheet.png`. The DOSBox Pure start menu lists CHOICE.EXE,
  RUN.BAT, KEYS.EXE, MELEE.COM, MELEE.EXE, STARCON2.COM, STARCON2.EXE, then Go to Command Line
  (**verified**). The vault boot check's `down*6` is **STARCON2.EXE** (uncracked: it asks the quiz and
  typed letters did not show; not used).
- `BOOT` = `w120,down*7,enter,w120,type:cd starcon2\\starcon2\n,w30,type:starcon2 /s:silent\n` (Go to
  Command Line; the game folder is `StarCon2\starcon2`; `starcon2` runs the .COM first) **verified**.
- `TITLE` = `BOOT,w900` (STAR CONTROL II logo after the Accolade logo; `BOOT,w1200` adds THE UR-QUAN MASTERS).
  Any key during the intro skips it to the quiz. Unskipped, the intro story runs: title, credits, text over a
  starfield from ~`BOOT,w2200`, the Vela II underground city painting at `BOOT,w4200` (**verified**, frames in
  `shots.txt`).
- `QUIZ` = `BOOT,w600,space,w300` (Star Map Trivia Quiz, e.g. "Name the orange dwarf at 215.6 : 044.0").
  With the crack any answer passes, even an empty Enter (**verified**). The real answer is the star's
  constellation name (manual); `tools/stars.tsv` has all names and coordinates.
- `MENU` = `QUIZ,enter,w300`: Start New Game / Load Saved Game / Quit Game (**verified**).
- `NEWGAME` = `MENU,enter,w300` -> the game starts at once in Sol (outer view) with the Settings > NAMES menu
  open ("Enter a name": CAPTAIN / FLAGSHIP / EXIT MENU); `enter,w40,enter,w40,type:ryz\n` names the captain,
  `down,enter,w40,type:Nomad\n` the ship; `space` x3 backs out to the flagship menu, `down,enter` = NAVIGATE.
  There is no separate intro or prologue after New Game (**verified**).
- Super Melee: `MBOOT` (`melee /s:silent`) goes straight to the quiz (no intro); `MMENU` = `MBOOT,w900,space,
  w300,enter,w300` -> SUPER-MELEE screen, empty teams, menu MELEE / LOAD / SAVE / EDIT / SETTINGS / QUIT GAME
  (**verified**). The full game's menus have no Super Melee entry; `run.bat` choice 2 runs MELEE.COM.

## Controls
| Context | Key | Action | Status |
|---|---|---|---|
| Menus | arrows | move highlight | verified |
| | Enter | select | verified |
| | Space | back to the previous menu; in navigation opens the flagship menu (STARMAP / MANIFEST / GAME / NAVIGATE) | verified |
| | F1 | pause | source (manual addendum) |
| Interplanetary / HyperSpace | Up | thrust | verified |
| | Left / Right | rotate (16 directions, about 6 frames per step on the first press) | verified |
| Planet orbit | menu | SCAN -> MINERAL / ENERGY / BIOLOGICAL / DISPATCH / EXIT MENU | verified |
| Lander target | arrows | move the landing cross on the map (`right:100,up:40` ~ +51, -21 px); Enter lands | verified |
| Lander | Up / Left / Right | thrust (must hold to move) / rotate; minerals are picked up by driving over them | verified |
| | Enter | stun blast at life-forms | source |
| | Space | return to the flagship (cargo is unloaded) | verified |
| Starmap | Insert / Delete | zoom in / out; Enter sets autopilot target, Space engages | source |
| Conversation | Up/Down, Enter | pick a reply | verified |
| | Space | repeat the alien's last phrase | source (addendum) |
| Combat (full game) | Up / `.` / `4` | thrust (all three moved the Nomad the same way against the probe) | verified (thrust) |
| | `/` fire, `n` special, `m` / `,` turn (Super Melee player-1 keys) | `/` fires the ion bolt from the nose (`ilwrath_combat` timeline); ARM / DEF OFFLINE is the cyborg status line, ARM turns ACTIVE while firing | verified (fire, turn) |
| Super Melee | KEYS.EXE shows Player 1: Special `n`, Left `m`, Right `,`, Thrust `.`, Fire `/`; Player 2: `1`..`5` in the same order | verified (KEYS.EXE text screen) |
| Save name | type, Enter | save slot description | verified |

Input timing: default press (hold 8, wait 40) works; the dropped-first-key rule (Read first) is the only trap.

## Game structure
- Start: Sol, year 2155. Earth is under an Ur-Quan slave shield; the orbital Starbase (Commander Hayes) is out
  of power. Critical path start (verified up to the Moon): talk to Hayes -> fetch Radioactives (the one Mercury
  trip here brought 13 Base metals; the Radioactives were poked; where real ones lie is not checked) -> second talk: Hayes takes them
  and asks you to "neutralize" the Hierarchy base on the Moon -> Moon base -> Starbase operational (Outfit
  Starship, Shipyard: build escort ships, buy modules, sell minerals for RU) (source: UQM wiki knowledge,
  not verified).
- Modes (verified): interplanetary system views (outer, inner, planet), planet orbit (scan, lander), lander
  surface, HyperSpace (red; stars are entered by flying into them), Starmap, encounters (segue screen:
  CONVERSE / ATTACK! / GAME) -> conversation or combat (fleet selection grid, then real-time combat with a
  zoomed arena and status panels), Super Melee (separate program).
- Flagship menu (verified): STARMAP, MANIFEST (CARGO / DEVICE / ROSTER / EXIT MENU), GAME (SAVE GAME /
  LOAD GAME / SETTINGS / QUIT GAME / EXIT MENU), NAVIGATE. SETTINGS: MUSIC / SOUND / COMBAT (+RESOLVE /
  -RESOLVE / CYBORG) / READING / NAMES / EXIT MENU. QUIT GAME asks NO, PLAY! / YES, QUIT! / NEW GAME.
- 502 stars (table in `tools/stars.tsv`); notable systems (from the table): Sol 175.2:145.0, Procyon
  74.2:226.8, Epsilon Gruis 241.6:368.7 (Spathi), Alpha Tucanae 400.0:543.7 (Zoq-Fot-Pik, source),
  Betelgeuse 412.5:377.0, Arcturus 964.5:579.1.

## Start set (2026-11-30)
Played honestly from power-on: quiz answered with the right constellation (`type:Ptolemae` for the orange dwarf
at 215.6 : 044.0, Delta Ptolemae), names typed, only the in-system flights are position shortcuts (`IP`). With
this timing the Mercury lander did **not** come back (crew 50 -> 42, empty hold): kept as it happened. The set
ends with the first save, slot 01 "After Hayes" (`saves/02_after_hayes.sav`). Lines: `shots/start/shots.txt`.

## Shot plan
Lines with routes are in `shots.txt` (36, all previewed on one sheet 2026-11-30). Categories: boot 1, title 2,
extra 1 (quiz), menu 5 (main, naming, game menu, melee x2), cutscene 4, gameplay 10 (Sol outer/inner, Earth,
Earth orbit, Mercury orbit, lander, Luna, HyperSpace, Epsilon Gruis), system 3 (scan data, mineral scan,
landing site), dialogue 4 (Hayes x2, Ur-Quan drone, Slylandro probe), inventory 1 (cargo), map 1 (starmap),
battle 3 (encounter, fleet select, combat), save 2, minigame 1 (melee battle).
**Capture 2026-11-30:** main 62 shots, start 35 (`shots/main`, `shots/start`), both verified from a clean cache.
Done: moon base (energy/bio scan, landing site, report), Hayes after the base, Ilwrath hail/combat/destruction
(game over), Ur-Quan encounter and talk, Manifest/Roster/Settings/Quit menus, Starmap zoom and target, Super
Melee edit/ship list/settings/second battle frame, environment views of four more systems.
Still to route (next agent):
- [ ] Starbase menu, Outfit Starship (modules, fuel, landers), Shipyard (escorts, crew) - needs the Moon base
  task solved (or the game-state flag found).
- [ ] More aliens: Spathi (Fwiffo at Pluto, source: appears in Sol; not seen at Pluto at game start), Zoq-Fot-Pik
  at Alpha Tucanae, Arilou, Ilwrath ...: warp with `stars.py` into their systems/spheres.
- [ ] Biological scan + life-form stun, lander hazards (earthquake rings seen once on Mercury, `a` variant), a
  lander loss; energy scan (Luna `@moon_orbit,K,enter,w60,down,enter,w400`).
- [ ] Combat with fire/special, explosion, victory/defeat; ship status screen (MANIFEST > ROSTER, DEVICE).
- [ ] Super Melee: EDIT (ship roster of all 25 ships), the ship pick grid with humans, more battles (load other
  .MLE teams), victory screen; Settings COMBAT CYBORG mode in the full game.
- [ ] Game over (flagship destroyed), Starmap zoom, autopilot.

## Strategy and walkthrough notes
- Do not play fair: fuel `set:2bf88=V:4` (fuel x100), RU `set:2bf84=V:4`, crew `set:2bf8c=V:2`, elements
  `set:2bffe+2*i=V:2` (i = Common 0, Corrosive 1, Base metal 2, Noble 3, Rare earth 4, Precious 5,
  Radioactive 6, Exotic 7) and keep the total (`2bf8e`) consistent. The HUD fuel/crew update on the next
  redraw (open a menu). Keep values realistic (fuel 10 at start; 31.5 after a poke looked fine).
- Hayes: first talk any answers -> leave -> come back with Radioactives: "We are ready to transfer
  radioactives" (enter); 23 more Enter presses (w700 each) run his story and the Moon base request
  (`hayes_transfer` -> `moon_orbit` route).
- ~~Moon base: driving up from `moon_lander` reaches it~~ (scout): wrong, the scout's landing was a few pixels
  west of the dot and `up:36` drove past. Solved 2026-11-30: route in Read first (`moon_report`). The lander
  view of this DOS version is the small lower-right window; the base is a grey building with red stripes, a
  red robot bulldozer drives nearby. Lander position 31002 = y (down +), 31004 = x; both are read-only copies.
- Ilwrath fight (after `hayes_moon`): about 25 calls spent. Found: `/` fires, `m` turns, freezing 2bf8c keeps
  the Nomad alive (2bf8c is the flagship's live combat crew), spraying `m:4,slash:4,w4` x300 under the freeze
  did not kill the Ilwrath, which keeps its distance once hit. Not found: the Ilwrath's crew byte (`find` on
  22 -> falling values gave only coordinates; element records near 32790 / 327e8, stride 0x58, hold facing and
  positions). Next: search for its crew as a word, or the battery (16) next to it, after a known hit.
- Encounters: in Alpha Tucanae two green Ur-Quan Dreadnoughts wait at planet II: `urquan_encounter` (fly
  `right:8,up:200` from the system entry). Spathi at Epsilon Gruis orbit the planet; flying or warping next to
  them did not trigger contact in 4 tries.
- Encounters in HyperSpace happen during warps (Slylandro probe near Alpha Tucanae); ATTACK! -> Enter on the
  Nomad starts combat; CONVERSE gives the dialogue tree.

## Naming
Captain **ryz**, flagship **Nomad** (scout's choice). Name entry: CAPTAIN/FLAGSHIP items, Enter opens the field,
type, Enter. Captain shows as typed (lowercase `ryz`), the ship name in capitals (NOMAD) (verified).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Skip copy protection | `STARCON2.COM` / `MELEE.COM` crack loaders accept any quiz answer | ROM files | verified |
| Quiz answers | `tools/stars.tsv` (star at coordinates -> constellation) | RAM table | table verified (Sol, Epsilon Gruis, Alpha Tucanae match the manual/UQM) |
| System warp | `IP:X:Y` | RAM | verified |
| HyperSpace warp | `HW:X:Y`, `tools/stars.py` | RAM | verified |
| Resources | pokes in Strategy notes | RAM | verified (RU, fuel, crew, cargo on screen) |
| Debug menu / cheat keys | none found (TCRF and StrategyWiki refused automated access) | - | open |

### Saves (rom/saves/star-control-2/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| (none downloaded) | GameFAQs refused automated access | - | - | - |
Own save: `games/dos/star-control-2/saves/01_start.sav` (slot 01 "Sol start": new game, ryz / Nomad); loads
through Load Saved Game (`sav:01_start,MENU,K,down,w30,enter,w200,enter,w400`, verified). The save also
rewrites `DEFGRP.DAT` and `RANDGRP.DAT`.

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 2BF84 | 4 | Resource Units (RU) | poke 4321 -> cargo screen showed 4321 RU |
| 2BF88 | 4 | fuel x100 (1000 = 10) | value 1000 at start; poke 3150 -> FUEL 31 |
| 2BF8C | 2 | crew (50) | poke 47 -> CREW 47; drops by 12 while the lander is out; in combat the live flagship crew (freeze keeps the Nomad alive) |
| 2BF8E | 2 | total element mass in the hold (Free = 500 - this) | 0 -> 13 after a lander trip |
| 2BFA9 / 2BFB4 / 2BFBC | 11 / 8 / 16 | drive slots, turning-jet slots, module slots (0x14/0x15/0x16 = empty; 01 thruster, 02 jets, 03 crew pod, 04 storage, 05 fuel tank, 09 gun) | start values match the flagship picture (inferred) |
| 2BFCC / 2BFD0 | 4 / 4 | HyperSpace position: x*160 / (9999 - y*10)*16 | diff while flying; poke = warp |
| 2BFD8 / 2BFDA | 2 / 2 | position inside a star system (signed, view-relative) | diff; poke = warp |
| 2BFDC | 2+2 | ship screen x / y (read only) | diff |
| 2BFFE | 8x2 | elements in the hold, Common..Exotic | 13 Base metals at 2C002 after Mercury |
| 2BFEE / 2BFF0 | 2 | lander's load while on the surface | 0 -> 4 on a pickup |
| 2C01A / 2C038 | text | flagship name / captain name | text search |
| 31002 | 2+2 | lander position on the planet (read) | diff |
| 53FE0 | 502x8 | star table: x*10, y*10, type, Greek prefix, name index | search for Sol 1752,1450 |

## Emulation notes
- Model `svga-7800`; speed looks right (intro text pace, ship speeds). States load cleanly; all checkpoints
  reproduce (`cachecheck`, 2026-11-30).
- Sound: started with `/s:silent` (manual: "If you want NO sound, use the code SILENT"), following
  `docs/emulator/dos.md` for real-time games. Whether the crack COM passes the switch on was not checked by
  ear; cachecheck is clean either way. Music/sound settings in the game menu say what the game thinks.
- After a state load the first key press is lost on some screens (orbit menu, Super Melee); the flat route
  takes it. `K` (kp5) before the first real key makes both agree (tested on `mercury_orbit`).
- Screens: 320x200 throughout; animated (planet rotation, stars) - use `!` or fixed waits.
- The Super Melee checkpoint routes are long and messy (recorded with dropped presses); they reproduce, do
  not "clean" them without a preview.

## Checkpoints
See `checkpoints.txt` (36; added 2026-11-30: `moon_report`, `moon_done`, `hayes_moon`, `ilwrath_talk`, `ilwrath_combat`, `urquan_encounter`, start-set chain `s_start` -> `s_mercury` -> `s_lander` -> `s_back` -> `s_earth` -> `s_hayes` -> `s_talked`). Chains: `start` -> `earth` -> `hayes`; `start` -> `mercury_orbit` ->
`mercury_lander` -> `mercury_rad` -> `earth_rad` -> `hayes_rad` -> `earth_talked` -> `hayes_transfer` ->
`moon_orbit` -> `moon_lander`; `start` -> `hyperspace` -> `encounter_zfp` -> `combat_probe`, `starmap`,
`epsilon_gruis`; `start` -> `pluto`, `saved_start`; `melee_menu` -> `melee_teams` -> `melee_battle`.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Star Control 2 Manual (scan, OCR text) | https://archive.org/details/starcontrol2manual | menu/lander/starmap controls, quiz rules, sound switches `/s:` | 2026-11-30 |
| Manual addendum / reference card (same item) | https://archive.org/details/starcontrol2manual | F1 pause, Space repeats alien phrase, menu orders, weapon slot positions, combat segue | 2026-11-30 |
| ROM files: STARCON2.COM strings, KEYS.EXE screen | (local) | crack, 133 star names, Super Melee keys | 2026-11-30 |
| GameFAQs, StrategyWiki, TCRF | gamefaqs.gamespot.com / strategywiki.org / tcrf.net | refused automated access (403) | 2026-11-30 |
| cyberly.org walkthrough | not reachable from the container | - | 2026-11-30 |

## Open questions
- Moon base task: what completes it (see Strategy notes); then the Starbase screens.
- Where Fwiffo (Spathi) appears: not at Pluto at game start.
- Combat fire/special keys in the full game; whether the weapons come online after the Starbase outfit.
- Game-state (story flag) block: not located; would give a Starbase shortcut.
- Whether `/s:silent` reaches STARCON2.EXE through the crack loader.
