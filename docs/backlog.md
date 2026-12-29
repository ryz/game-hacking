# Tool backlog - shared tooling

One list of tool work that agents asked for or that the coordinator planned, so a wish is written once instead
of in every feedback entry. Rule (2026-11-20): a wish asked for by a **second** run is built before the next
dispatch of that skill, or dropped here with the reason; agents do not write a private copy of a tool that is
on this list, they report the need. "Asked" counts runs; sources are in `skills/<name>/feedback-log.md`.

## Open
| Wish | Asked | Notes |
|---|---|---|
| `shoot.py` removes or names pictures in the work set whose id is no longer in the shot list (renumbered `start` sets) | 1 | Etrian Odyssey NDS capture 2026-12-29 |
| `rec:` clips with buttons held while recording (`rec:60:2@r`, or recording over the following tokens): lean, charge and hold actions cannot be clips today | 1 | WinBack N64 capture 2026-12-09 |
| N64 `sav:` takes a bare `.eep` / `.sra` / `.fla` / `.mpk` from another emulator (placed into the 296,960-byte save memory by size and the game's chip) | 1 | coordinator 2026-12-08 (N64 backend) |
| Driver clock kept in the savestates of the other libretro backends (N64 does it); matters only for games with a real-time clock | 1 | coordinator 2026-12-08 (observation, no game affected so far) |
| `play.py` warns when a movement input leaves the watched position unchanged (lost inputs after a room change, frozen character after a warp) | 1 | Legend of Zelda NES scout 2026-12-02 |
| `preview.py --thumb N`: sheet of all frames scaled 1/N with labels (surveys of 100+ warp routes) | 1 | Legend of Zelda NES capture 2026-12-02 (montage written by hand three times) |
| `shoot.py --verify` without the work set's pictures (deleted `work/shots/...`) says "no reference, use --published" instead of MISMATCH for every shot | 1 | coordinator 2026-12-02 (Silent Hill: 0/98 "mismatch" after deleting the work set; 98/98 with --published) |
| `preview.py --timeline` can hold a button across its frames (running in 3D games) | 1 | Silent Hill PS1 scout 2026-12-01 |
| `play.py find`/`dump`/`diff` over DOS extended memory (100000-400000) for DOS/4GW games | 1 | ShadowCaster scout 2026-12-01 (wrote `games/dos/shadowcaster/tools/scanram.py` etc.) |
| `play.py export` on DOS leaves out files byte-identical to files in the game ZIP (copies made by BOOT) | 1 | ShadowCaster scout 2026-12-01 |
| `play.py export` leaves no rows for its temporary names in `saves/README.md` | 1 | Amberstar DOS scout 2026-11-30 |
| Generic picture-driven aim bot in `tools/` (find a coloured box/marker in a screen region, steer toward it, fire), from `games/dos/mechwarrior/tools/combatbot.py` | 1 | MechWarrior DOS capture 2026-11-30; similar per-game bots: River City Ransom `fightbot.py`, Little Samson `bot.py` |
| `play.py export --only FILE[,FILE]`: keep only named files in a DOS save ZIP (games that write a save per turn) | 1 | Master of Orion DOS scout 2026-11-30 |
| `preview.py --cuts 10,20,30`: one long route shown at N cut points instead of one line per prefix | 1 | River City Ransom NES capture 2026-11-30 |
| `play.py checkpoint` (scratch) refuses a name already in the game's `checkpoints.txt` | 1 | Final Fantasy NES capture 2026-11-30 |
| `preview.py --timeline` keeps `freeze:` values held (split its long wait into steps) | 1 | Little Samson NES capture 2026-11-30 |
| `preview.py`/`emu.py` warn on `X,wN*K` right after a button token ("repeats only the wait: a macro?") | 1 | Fire Emblem NES scout 2026-11-30 |
| `preview.py` reads commented plan lines (`# id \| cat \| caption \| route`) from a set's `shots.txt` | 1 | Final Fantasy NES scout 2026-11-30 |
| `--peek` with indexed addresses (`04A2+[6179]`: base plus the value of another byte) | 1 | Sweet Home scout 2026-11-30 |
| `preview.py --crop`: show the crop box on an uncropped tile first (or give y relative to the picture, not the tile with its header): aiming a crop at a text line took two tries | 1 | Resident Evil PS1 scout 2026-11-28 |
| Resident Evil 2/3 room collision decoder (PS1 RDT): walkable grid and path search to a point, like the 2D games' walk tools; walking an office by probing cost ~15 calls | 1 | Resident Evil 3 PS1 capture 2026-11-29 |
| `preview.py`: a crop + scale montage of chosen `?` frames at native size (compare flash / no flash side by side); today agents build PIL montages by hand | 1 | Resident Evil PS1 capture round 2 2026-11-29 |
| `shoot.py SLUG start --renumber`: rewrite `NN_` ids in play order and rename the files; today renumbered ids plus `--prune` delete the renamed shots and the set is reshot (the capture guide promises a rename) | 1 | Ultima III DOS start set 2026-11-22 |
| `play.py peek` counts toward `call=`: helper scripts that peek inflate the budget counter (~5x); a peek that does not count, or a separate counter | 1 | Ultima I DOS start set 2026-11-22 |
| `tools/actors.py SLUG ROUTE --base ADDR --stride N --fields ...`: list a game's actor records (kind, x/y, energy) so per-game scratch scripts stop being rewritten | 1 | Alien vs Predator Jaguar capture round 2 2026-11-28 |
| Per-shot model in `shots.txt` (`model:ntsc-bios` route prefix honoured by `shoot.py`, `preview.py`, `--verify`), so a console boot-logo shot can join `main` | 1 | Alien vs Predator Jaguar capture 2026-11-28 |
| `cachecheck.py` exits 0 when every difference is "cold == hit" (exit 1 reads as a failure) | 1 | Darklands DOS capture 2026-11-30 |
| `cachecheck.py`: skip a scratch checkpoint whose parent no longer exists (warning) instead of stopping with "unknown checkpoint" | 1 | Alien vs Predator Jaguar scout 2026-11-27 |
| Amiga: exact savestate restore (PUAE). A loaded state gives the same frame but game RAM drifts (Dragonflight on A500/A500OG/A500ECS; 10 bytes of slow RAM already 60 frames into the Kickstart boot). Found: the core restores at beam line 0, hpos 0, while our states are saved about 3 lines after the vsync (VHPOSR in the CHIP chunk, ignored by `restore_custom`); `cia_reset` (run by `custom_reset` during a restore) zeroes `kblostsynccnt`; CIA `tol`, BLTX, REFPTR and an INTREQ bit also come back different. Tried 2026-11-22: keep `kblostsynccnt`, and put the beam back (by running chips: double-counts CIA timers; by moving the counters): neither changed the drift in the crack intro, the keyboard fix made the Kickstart boot worse. Shots are unaffected (checkpoints are always rebuilt through the same chain); live play may roll differently from a replay | 1 | Dragonflight scout 2026-11-22 |
| Research hosts for Amiga scouts: `thalion.exotica.org.uk` (Thalion manuals), `amiga.abime.net` (Hall of Light) not reachable from sessions | 1 | Dragonflight scout 2026-11-22 |
| Scout plan vs set list: `games/<platform>/<slug>/shots.txt` (scout plan) and `shots/main/shots.txt` duplicate each other and go stale; one source, or `shoot.py` warning when they differ | 1 | Wasteland capture 2026-11-22 |
| Shared module for series on one engine (Wizardry I-III on DOS and Apple II: `maps.py`, `roster.py`, `transfer.py`; survey / event scan / text scan for first-person RPGs: `scan.py`, `survey.py`, `eventscan`, `mapgrab`, `textscan`, `explore`; a position scan that retries a square with another wait when it lands in a fight; a per-step fight-free wait search for walks, `games/apple2/bards-tale-3/tools/safewalk.py`; top-down event-square survey from a RAM map: base, width, open values, Wasteland C64 `work/plan/wasteland/specials.py`) | 9 | 12 `maps.py`, 4 `roster.py`, 4 `transfer.py` live per game and differ by 30-60 lines. Needs the dumps to test against; do it at the next Wizardry or Might and Magic run |
| `tools/walk.py SLUG FROM TO`: walking routes (reachability + key list) from a map decoder named in `game.json`: first-person wall maps and top-down tile maps (walkable tiles) | 4 | Might and Magic II DOS start set (per-run BFS script); Ultima II DOS start set 2026-11-22 (BFS over MAPX20); Ultima III DOS start set 2026-11-22 (BFS over the town file); Ultima I DOS start set 2026-11-22 (`games/dos/ultima/tools/walk.py`, people from RAM). Build before the next game-capture dispatch: build before the next game-capture dispatch |
| `play.py text` / `preview.py --text` for graphics-mode text games (OCR of the game's 8x8 font, or the Z-machine's output stream) | 1 | Beyond Zork scout (640x200 graphics, no text to read) |
| `settle` / `snap`: ignore a blinking text cursor (or a per-game mask) so "NOT settled" means something in cursor-driven games | 2 | Beyond Zork scout and capture (every frame reported) |
| `shoot.py --verify --published --map OLD=NEW`: compare a restyled retake with the committed set through a colour map | 1 | Beyond Zork palette 6 retake (one-off script) |
| Notes field in a set's index (how a set was made, e.g. a display poke), shown in `index.md` | 1 | Beyond Zork palette 6 (note went into a `#` line in shots.txt) |
| DOS core: serialise keyboard/event timing in savestates, so a loaded state plus keys equals the flat replay (real-time games; today Quake needs flat checkpoints) | 1 | Quake scout |
| `"fmt": "f32"` RAM watch (float game state: Quake player entity) | 1 | Quake scout (`games/dos/quake/tools/qstate.py` reads floats meanwhile) |
| 3D map reader per engine (entities, brush boxes, floor heights, reachability) as the first exploration step for 3D games | 1 | Quake capture (`games/dos/quake/tools/ents.py` meanwhile) |
| 3D spot finder from the level data (player fits, floor, line of sight to a target) shared per engine | 1 | Quake main (`games/dos/quake/tools/qpos.py`); goes with the 3D map reader row |
| `preview.py --cycle "TOKS" N`: repeat a key group and log the peeks per step (fight scan; `games/dos/wolfenstein-3d/tools/fightscan.py` meanwhile) | 1 | Wolfenstein 3D capture |
| Z80 disassembler like `dis6502.py` | 1 | Phantasy Star part 2 |
| `sample` leaves the screen stale so `record` refuses; `record` taking leading tokens | 1 | Phantasy Star early game |
| `"fmt": "bcd-le"` RAM watch (`set:...:bcd` already writes it) | 1 | Ultima III scout |
| `intake.py` records a DOS ZIP's `dosbox*.conf` autoexec lines and cycles in `game.json` | 1 | Might and Magic II scout |
| `preview.py --repeat TOKENS N`: a sheet of the route after 1..N repetitions | 1 | Sword of Vermilion scout (one more step per line) |
| `preview.py --timeline` per route, not per call | 1 | Sword of Vermilion capture run 3 |
| Real-mode x86 disassembler for DOS EXEs (`tools/dis86.py SLUG FILE OFFSET`): MZ relocations, segment-aware display, xref of a DS offset | 2 | Populous DOS scout 2026-11-29 (world-name generator not decoded, ~10 calls); Darklands DOS scout 2026-11-30 (copy-protection check in an overlay EXE not found); due before the next DOS scout |
| `shoot.py --verify`/`--publish-only` take captions and categories from the work `shots.txt` when they differ from `index.json` (or warn); `preview.py --set` flags identical frames within an unshot plan | 1 | Wizardry II Apple II capture (second `recaption` pass; stairs-down = dark warp found only at shoot) |
| `lenses.py`: a row that names a whole sequence set (`seq-NAME`) covers all its steps | 1 | Bard's Tale III Apple II sequences |
| `cachecheck.py`: Apple II flashing text (flash phase not restored by a state load) counted as "frame differs" | 1 | Questron scout (`castle`) |
| `play.py`/`preview.py`: wait until the game is back at its input prompt (a key sent during a message wait only ends the wait) | 1 | Questron capture (swallowed keys, pokes during waits) |
| `dis68k.py`: hint when an address points inside an instruction or string (pointer searches off by a few bytes) | 1 | Sword of Vermilion capture run 3 |
| `set:ADDR=N:bcd` follows the platform's byte order (big-endian on md; today little-endian unless told) | 1 | Sword of Vermilion capture run 4 |
| Contact sheet labels when frame sizes are mixed (SNES hi-res rows) | 1 | Shin Megami Tensei run 1 |
| Macros used by published shots change those routes when edited: store expanded routes in `index.json`, or refuse the edit | 2 | today a rule in the emulator guide (new macro name) |
| `--model sgb` hangs on the SGB transfer screen (gbemu-cli handshake) | 1 | Pokémon Blue; capture in `dmg` |
| `play.py undo`: a route recorded after `undo` replayed differently | 1 | Wizardry II NES; needs a reproduction |
| DOSBox Pure prints its log to stderr (about 16 lines per shot: 3,600 for a 228-shot verify); silence it in the core patch or the driver | 1 | seen 2026-11-20; until then run `shoot.py ... 2>/dev/null` or filter for `reproduce\|MISMATCH\|check:` |
| DOS: CD images, installers, sound card choice | - | untested; expect work with the first game that needs each (mouse: tested 2026-11-29, Eye of the Beholder: 2 counts per pixel, dos.md) |
| Wizardry Empire: `floormap --list` per-door gating, connected parts, warp landings; `play.py --dir`; JP variant of `party.py`; emu.py `hold:keys:N`; census segment mode and attributes; `gbdis --rom`; `explore.py` change | 1 each | from the tracer, triage, design-writer and playtester logs (its own tools in `translation/tools/`) |

## Done
| Wish | Asked | Done |
|---|---|---|
| Sequence strip (`strip.png`) shows whole captions | 1 | 2026-12-09 (WinBack N64 capture: captions cut at 26 characters on 640-pixel tiles): wrapped to the tile's width (`shoot.wrap_label`) |
| `preview.py`: a per-route time limit; each route's line printed as it finishes | 1 | 2026-12-08 (WinBack N64 capture follow-up: one hanging route hid 17 results for 20 minutes): `--limit SECONDS` (default 1200; the route is killed and reported, the others go on), lines printed in list order as soon as they are ready (`emu.run_forked(..., limit, late)`) |
| `preview.py` runs `shoot.py`'s caption check on shot-list lines | 1 | 2026-12-08 (WinBack N64 capture follow-up: 13 captions over 80 characters found only at shoot): named before the routes run |
| `shoot.py` / `preview.py` silent about settling for routes that end with `!` | 1 | 2026-12-08 (WinBack N64 capture): `shoot.py` prints "as is (route ends with !)", `preview.py` nothing |
| `walk.py` says why nothing moves when the character is in cover or a scene is open | 1 | 2026-12-08 (WinBack N64 capture): stick mode prints "the stick moves nothing here ..." when no push of a `go` moved him |
| Float watches (`"fmt": "float"`) and float, big-endian positions in `walk.py`; a walker for analog-stick games | 1 | 2026-12-08 (WinBack N64 scout): `"fmt": "float"` in `play.py` status and `walk.py`; `walk.py` reads the platform's byte order and has `"mode": "stick"` (go and map) |
| MIPS disassembler for N64 games | 1 | 2026-12-08 built with the first N64 game: `tools/dismips.py` (own decoder; live RAM with `--route`, `--xref ADDR[:LEN]` through `lui` pairs and `jal`) |
| Shared walker for tile and tank-control games (models: Amberstar `walk.py`, Silent Hill `explore.py`, `nav.py`) | 4 | 2026-12-02 wish (A Link to the Past): `walk.py map` drops cells reached while a watched HP falls or the game moves the character (knockback), and liftable/cuttable bushes as passable with an action; 2026-12-02 `tools/walk.py` (`go`: closed-loop steering with measured turn rate, honest tokens; `map`: breadth-first survey, watch changes, `--act` save-data diffs, `--poke`; game.json "walk"; tests/test_walk.py; checked on Silent Hill: route replays to the same position and heading) |
| `preview.py --grid`: pixel rulers on the sheet so click coordinates can be read off it | 2 | 2026-11-30 `--grid N` (dotted every N, numbered every 5N, frame coordinates after --crop/--scale; Eye of the Beholder, Ishar DOS scout) |
| `play.py find` repeated with nothing run in between emptied the candidate set; `find list` | 2 | 2026-11-29 the same find with no input since is not narrowed again, `find list` reprints (Sword of Vermilion, Populous DOS scout) |
| `dis68k.py --route ROUTE ADDR [N]` / `--xref`: disassemble live RAM at the platform's addresses (Amiga chip RAM, Jaguar DRAM: compressed carts run from RAM) | 2 | 2026-11-27 (Dragonflight capture, Alien vs Predator Jaguar scout) |
| `play.py undo N` (stack of 10) | 3 | 2026-11-25 |
| `play.py checkpoint --scratch` (work/scratch/, publish refuses shots on them) and in-place replace | 3 | 2026-11-25 |
| `snap` warns about a long `wN` while values are frozen (`emu.long_waits_held`) | 3 | 2026-11-25 |
| Contact sheets in pages of 50 shots (`SHEET_PAGE`) | 2 | 2026-11-25 (Spear of Destiny, Bard's Tale III asks) |
| Arithmetic in macro arguments (`{y*32+x}`), e.g. a decimal warp `WARPXY:x:y:F` for square = y*32+x; today the hex is computed by hand | 1 | Eye of the Beholder capture 2026-11-29 |
| `preview.py --grid`: pixel ticks on the sheet (or tiles without the label) so click coordinates can be read off it | 2 | Eye of the Beholder scout 2026-11-29; Master of Orion DOS capture 2026-11-30 (council rows misread twice). Asked twice: build before the next mouse-game dispatch |
| `preview.py --timeline` prints `--peek` at every frame; `X ?` = `X,?` | 1 each | 2026-11-25 |
| `play.py dump` without a name (d1, d2 ...), output says keys are hex; `diff` without args prints usage | 1 each | 2026-11-25 |
| `preview.py --peek` at every `?` frame | 2 | 2026-11-25 (Wolfenstein 3D scout and capture) |
| `shoot.py --publish-only` / reindex take captions and categories from the set's shots.txt | 2 | 2026-11-25 `shoot.sync_list` (Wolfenstein 3D capture twice) |
| `cachecheck.py --show-diff`: the differing address ranges between flat and cached state | 2 | 2026-11-25 `cachecheck.py --show-diff N` (Sword of Vermilion, Wolfenstein 3D) |
| `lenses.py SLUG SET --work` (check the working set before publishing) | 2 | 2026-11-24 `tools/lenses.py --work` (Might and Magic 1 DOS fix-up, Quake main) |
| Boot check for a text game that waits for typing | 1 | 2026-11-24 `vault.py push --route` with `!` marks (Beyond Zork) |
| Shared previewer (parallel runs, shoot.py's settle, plan-file input, frames from a marker, paged timelines, text screens, checkpoint-only lines) | 6 | 2026-11-20 `tools/preview.py` |
| Duplicate check per batch and at snap | 4 | 2026-11-20 `shoot.py --only`, `play.py snap`, `preview.py --set` |
| Shared cold check of the checkpoint cache with a contact sheet | 4 | 2026-11-20 `tools/cachecheck.py` |
| Full verify too slow (15-35 minutes: every checkpoint from power-on, one process) | 6 | 2026-11-20 chained checkpoint builds, `shoot.py --jobs` |
| `play.py text` for the Apple II text screen, a 1x look | 3 | 2026-11-20 `Apple2.text()`, native pictures by default |
| `goto` after a macro edit used the old state | 3 | 2026-11-20 `goto` reloads `game.json`; the cache key follows the macro |
| "Shot = route + N more steps" (`snapafter`), typewriter and auto-advancing text | 4 | 2026-11-20 `preview.py --timeline` prints the exact route of every frame |
| Reordering a set (`--reorder`), `recaption` not reaching the game's `shots.txt`, `--publish-only` ordering by the game's list | 4 | 2026-11-20 the set's own `shots.txt` is the order and the record |
| Session clock for budgets | 3 | 2026-11-20 budgets in tool calls, `call=N` in the status line |
| Scout cannot run `shoot.py` | 3 | 2026-11-20 scouts write under `work/` and preview with `preview.py` |
| `play.py diff`: more than 80 rows, an address range (Apple II screen memory, Mega Drive tile maps) | 2 | 2026-11-20 `diff A [B] --range LO-HI --max N` |
| `preview.py --out` with a path doubled it; `--peek ADDR:0x10` refused | 1 | 2026-11-20 fixed (base name taken, hex lengths) |
| `tools/dis68k.py`: 68000 disassembler (boss and ending triggers on the Mega Drive) | 1 | 2026-11-20 built on capstone (owner: install it), with `--xref` |
| Earlier, by date | - | `tools/basicvars.py` and `set:...:msfloat` for Applesoft and C64 BASIC games (2026-12-02, asked twice: Phantasie, Questron), Apple II hi-res text reader `tools/hirestext.py` (2026-11-21, asked twice; 7-pixel fonts only), `dis6502.py --route` on live memory (2026-11-21, asked twice), Apple II `find`/`dump`/`diff` over aux and language card (2026-11-20, asked twice), `unsnap`/`recaption` (2026-11-17), hex and BCD watches, `dis6502.py`, `dump`/`diff`, macros with arguments, sheets in pages, `--prune`, stale PNGs removed at publish (2026-11-18), `do` rollback, `export` route from power-on (2026-11-19) |
