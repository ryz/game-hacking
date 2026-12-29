# Emulator use - the general rules

Platform specifics (models, memory layout, cheat formats, screenshot format, limits) are in one file per system:
[Game Boy / Game Boy Color](gb.md), [NES / Famicom](nes.md), [SNES / Super Famicom](snes.md), [Master System / Mark III](sms.md), [Mega Drive / Genesis](md.md), [DOS](dos.md), [Apple II](apple2.md), [Amiga](amiga.md), [Commodore 64](c64.md), [PlayStation](ps1.md), [Atari Jaguar](jaguar.md), [Nintendo 64](n64.md) and [Nintendo DS](nds.md). Read this file and the one for your game's
platform.

How agents drive games here, for any game. Game-specific facts (controls, routes, RAM) go into
`games/<platform>/<slug>/playbook.md`, never into this file. Paths are relative to the repo root.

## Setup (once per container)
```sh
sh tools/setup_emu.sh                         # all emulators (~9 min); one platform is enough: `gb` 9 s, `nes` 57 s, `snes` 53 s, `sms` 11 s, `md` (same core as `sms`) 15 s, `dos` 32 s, `apple2` 78 s, `amiga` 90 s, `c64` 21 s, `ps1` 3 min, `jaguar` 41 s, `n64` 80 s, `nds` 20 s
python3 tools/intake.py /path/to/game.gbc     # registers the ROM -> games/<platform>/<slug>/, rom/<slug>.gbc (or .gb, .nes)
#   + --slug might-and-magic-2 --region jp|na|eu  short game name without the platform, and where the dump was
#     released (a translated Japanese ROM is jp); both go into every shot file name (docs/capture-guide.md)
#   + --patch en.bps [--patch fix.ips:headered]  owner-supplied patches, always applied (tools/patch.py: IPS/BPS/UPS)
```
Containers are wiped between sessions: ROMs (`rom/`), states and caches (`work/`) are gone next time, routes and
playbooks (committed) are not. That is why every state is defined by a route.

## The model: routes, not states
- Emulation is **deterministic**: fixed seed (1), fixed boot ROM, turbo mode. The same route from power-on
  always gives the same frames. A route is the permanent record; a savestate is only a cache of it.
- **Checkpoints** (`games/<platform>/<slug>/checkpoints.txt`, `name | description | route`) name the important points
  (title, first control, each world, each boss). Routes can start from another checkpoint (`@world2,...`).
  They are built on demand and cached per exact ROM in `work/cache/`. A checkpoint that starts from another is
  built from that one's state, so a chain is played once however many links it has; `tools/cachecheck.py SLUG`
  proves that every cached state equals a replay from power-on (run it after building or editing a chain).
- Every capture keeps its full route, so `tools/shoot.py --verify` can prove it reproduces.
- **RNG follows frame timing.** Different waits change encounters, drops and rolls. If a shot depends on luck,
  try `wN` variations before the deciding input and keep the one that works; it stays reproducible.
- **One-time squares clear their flags as they fire** (forced fights, traps): dump a level's map before stepping
  on its arrival square, or patch out the write-back (Bard's Tale Apple II, 2026-11-21).

## Tokens (comma-separated; full list in `tools/emu.py`)
| Token | Effect | Use for |
|---|---|---|
| `a` `b` `start` `select` `up` `down` `left` `right` (SNES also `x` `y` `l` `r`) | press 8 frames, then wait 40 | menus, dialogue |
| `b+a` | press together | combos |
| `select>a` | hold the first 4 frames, then both | held-modifier shortcuts |
| `right:30` `a+right:60` | hold N frames, release, no wait. No frame runs between two tokens, so `r+a:5,r+a:1` is the same press as `r+a:6` (the button is never seen released) | walking, running, charging, jump height |
| `a*5` `right:16*4` | repeat one token (`b,w60*6` repeats only the wait: put a repeated group in a macro) | repeated menu steps, walking tile by tile |
| `w60` | wait 60 frames (1 s) | fades, animations, enemy movement |
| `mash:a:600` | tap A every 8 frames for 600 frames | skipping text and intros |
| `settle` | run until two frames 10 apart are identical (max 300) | before a capture |
| `!` | last token: capture as is, no settle | auto-advancing messages, mid-animation; end checkpoints on animated encounter/battle screens with `!` or a fixed wait, never `settle` (it runs its 300 frames and the fight can start meanwhile; cachecheck still says "reproduces"; Might and Magic II Apple II, 2026-11-20); the same on screens where the game passes turns while idle (Questron overworld: reproduced warm, not cold) |
| `change` / `change:N` | run until the picture differs from the one at the start of the token, then N more frames (error if nothing changes within 4x the settle limit) | after a key on screens that never settle (blinking cursor, animation) and in games that buffer keys: `key,change:20,key` instead of a guessed wait |
| `touch:60:40` `touch:60:40:30` `drag:X1:Y1:X2:Y2:N` | Nintendo DS stylus, pixels of the lower screen: tap like a button, held 30 frames, drawn in N frames ([nds.md](nds.md)) | keyboards, map drawing |
| `rec:240:2` | last token of a shot: record 240 frames as a GIF clip (every 2nd kept); elsewhere a wait | clips (`play.py record`) |
| `poke:C0A2=09` | write RAM bytes once | shortcuts (recorded in the route) |
| `set:C0B0=8973:2` | write a decimal value (N bytes; `:bcd`, `:be`, `:le`; default: the CPU's byte order, big-endian on the Mega Drive) | money, score, EXP |
| `gs:0109A2C0` | RAM cheat code, held for the rest of the route (GameShark on Game Boy, Pro Action Replay on SNES; not on NES) | infinite health/lives, codes from the web |
| `freeze:C0A2=09` / `unfreeze` | hold a raw value / drop all held values (re-applied after each token and each `settle` step, not inside one `wN`: in fights use `w10*N`, never one long wait) | same, own addresses |
| `rom:NAME` | route prefix: patched ROM (Game Genie, IPS, bytes) | level select, debug menu, invincibility |
| `sav:NAME` | route prefix: power on with a battery save | late-game saves from the web |
| `NAME`, `NAME*3` | macro from `game.json` "macros" (repeatable) | `TITLE`, `NEWGAME`, `MENU` |
| `@name` | first token: start from a checkpoint | everything after the boot |

Press timing is per game (`game.json` "press": hold/wait). Symptoms of wrong timing: a press does nothing (the
game polls slowly or ignores presses during a transition -> add `w30` before it or raise `hold`), two presses act
as one (edge-triggered input -> keep the release wait), a menu skips an entry (key repeat -> shorter hold,
e.g. `down:4,w30` in a macro).
**Sets:** remove a shot with `play.py unsnap ID`, never by deleting its PNG (a stale id breaks `--publish-only`).
The order of a set is the order of its working `shots.txt`: move lines there, then `shoot.py SLUG SET --publish-only`
(or `--verify`) rewrites the index and the sheets.
End checkpoint routes that close a menu with a short wait (`w30`): some games drop the first presses after a menu
change, and the next macro then lands in the wrong menu.

**Routes and RNG:** the route `play.py` records (with its `settle` steps) is the reproducible one; the same keys
typed into `emu.py` without those steps can meet a different encounter. Copy routes from `play.py route`.

**Story gates:** before tracing code, step onto every entry of the game's event-square table with the party in
the right area (Megami Tensei II: the "blocked" ending was an ordinary boss-and-item chain); also try losing on
purpose. **Picking a frame of typing text:** `play.py sample "a,w20" 12` tiles 12 steps and goes back; then `do!`
the tokens that many times.

**Typewriter text:** a press while a page is still typing is not reliably counted. Use one press per page with a
fixed wait long enough for the page to finish (`a,w150`), not `a*N` or `mash`, wherever the count matters (naming
routes, choices after dialogue), and prefer fixed waits to `settle` there. `settle` can stop on a pause mid-page:
look at the screenshot before `play.py checkpoint`, or the state may be a page behind. `play.py peek ADDR LEN`
takes LEN in decimal (or `0x800`).

## Two loops: batches for capture, play.py for exploring
Looking is the expensive part: every screenshot read costs far more than the command that made it. So:
- **Known ground (most of a capture): work in batches.** Write the candidates as lines of a plan file in
  shot-list format (`id | category | caption | route`, or just `name | route`), preview them all at once, fix
  what the sheet shows, then shoot them. One call and one look for 10-30 routes instead of one of each per route.
  ```sh
  python3 tools/preview.py SLUG work/plan/town.txt --set main    # every line played as shoot.py plays it, 4 at a
                                                                 # time -> work/preview/<platform>/<slug>/town.png
  python3 tools/preview.py SLUG -r "fight | @cave,up*3" --timeline 12:40   # 12 more frames, 40 apart: pick the
                                                                 # message frame; frame +K is `ROUTE,w40*(K/40),!`
  python3 tools/preview.py SLUG work/plan/menus.txt --text       # text screens as text (DOS text modes, Apple II
                                                                 # text page): captions without opening a picture
  cat work/plan/town.txt >> work/shots/<platform>/<slug>/main/shots.txt
  python3 tools/shoot.py SLUG main --only id,id,id               # shoots them; says at once if one repeats a picture
  ```
  The preview frame is the frame the shot will have (same checkpoint cache, same final `settle`), and the line
  says `settled` or not, `= shot ID` when the set already has that picture, and the `--peek ADDR:LEN` bytes.
  A `?` inside a route takes an extra frame there. Lines appear as the routes finish; a route that has not
  come back after `--limit` seconds (default 1200) is killed and reported, the others go on; a shot-list
  caption over 80 characters is named at once. Details: `python3 tools/preview.py -h`. Pixel coordinates
  (mouse clicks, crops) come from the native frames in `work/preview/<platform>/<slug>/NAME/<label>.png`, not
  from the sheet: its tiles have a 14-pixel label above them (Eye of the Beholder scout, 2026-11-29).
- **Unknown ground: explore with `play.py`** in small steps (below), then write what you found as a macro, a
  checkpoint or plan lines and go back to batches.
- **`play.py` settles between calls; a route does not.** Keys that worked as separate `play.py` calls can fail
  as one route (a cursor move right after a menu-opening press is dropped): put `settle` or a wait where the
  calls were split (Sword of Vermilion scout and capture, 2026-11-20).
- **Pictures are native size.** An enlarged picture costs several times more to look at and shows nothing more.
  Only when small text cannot be read: `play.py shot --scale 2`, `preview.py --scale 2`, or `--crop` to the
  part that matters. Read text screens as text (`play.py text`, `preview.py --text`) wherever the platform has them.
- **Budgets are counted in calls.** `play.py` prints `call=N` with every status line; the dispatch names the limit.

## The exploring loop (play.py)
```sh
python3 tools/play.py start SLUG [--route @checkpoint]
python3 tools/play.py do "TITLE"                 # play; prints screenshot path + PC + RAM watches
python3 tools/play.py checkpoint title "Title screen, settled"
python3 tools/play.py do "start,w60,a"           # small steps: 1-10 tokens, then LOOK at the screenshot
python3 tools/play.py undo                       # one step back if it went wrong
python3 tools/play.py snap menu_main menu "Main menu: New game / Continue / Options"
python3 tools/play.py recaption menu_main "Main menu"   # fix a caption; `unsnap ID` removes a shot (no replay)
python3 tools/play.py stop
```
1. **Look at every screenshot** (Read the PNG) before the next input while the ground is unknown. Never chain
   long blind sequences in an unknown game; once a sequence is known, put it in a macro or checkpoint and stop
   looking at its steps. Where the RAM watch already answers the question (position, HP, a flag), read the
   status line instead of the picture.
2. **Checkpoint every milestone** (new area, before a boss, after a menu was reached). Cheap, and other agents
   reuse them.
3. **Snap as you go**: when the screen is worth having, `snap` it now; do not plan to come back. `snap` says
   when the set already has the same picture under another id.
4. After `goto` or `undo` the screen still shows an old frame: `snap` refuses until a `do` has run (`do settle`).
   `game.json` edits (macros, watches) are picked up by the next `do`, no restart needed.
   `undo [N]` goes back N steps (`do`, `do!`, `record`; 10 kept). Exploration stops that should not be
   committed: `checkpoint NAME "desc" --scratch` (work/scratch/, usable as `@NAME` in this container;
   `shoot.py --publish` refuses shots built on them, and a committed checkpoint cannot start from one).
   A checkpoint saved again under its name keeps its place in checkpoints.txt.
5. Parallel work: `--name N` gives an independent session (one emulator each).
6. **Never mash into a prompt.** `mash:a:N` happily types A's into a name-entry keyboard or picks a menu entry.
   Mash in short blocks (`mash:a:150,settle`) and look at the screenshot before a naming or Yes/No prompt.
7. **Settle stops on blank frames.** A fully white or black frame (mid-fade) counts as stable. After transitions
   (title START, doors, cutscene cuts) add `w60` before `settle`. Do not change `settle` itself: routes depend
   on its exact behaviour.
8. `do` settles after the tokens (the wait is recorded as `settle` in the route). Screens that never settle
   (animated backgrounds, blinking cursors, moving enemies) report "still changing": that is normal in action
   games; use `do!` and exact `wN` to pick the frame you want.

Pick animation frames with `preview.py --timeline` (it prints the exact route of each frame) or with `do!` +
`wN` in `play.py`, not with `emu.py` montages: a frame found with emu.py may not appear at the same `wN` in a
shot (seen with the Safari rock). `w40*3` and `w120` are not the same route in every game: copy the route as printed.

Walking by position (`tools/walk.py`, 2026-12-02): once a game has position (and, for tank controls, heading)
watches, set up `game.json` "walk" (`python3 tools/walk.py -h`) and let the tool steer instead of guessing presses:
`walk.py SLUG go @cp "go X Z; face A; t cross,w60"` prints the honest tokens it played (real turns, measured turn
rate, swallowed presses retried longer); `walk.py SLUG map @cp [--act] [--poke]` surveys an area breadth-first
(ASCII map, where watched values change, where the action button changes the save data, a route per cell).

One-shot runs with a screenshot per token (good for finding timings): `python3 tools/emu.py SLUG --seq "@title,a,w10,a" --out work/x`
-> `work/x/NN_token.png`, `sheet.png`, `log.txt` (PC per token, the full route).

## Cataloguing, not playing fair (owner's rule, 2026-11-15)
The goal is a complete, good-looking catalogue, not an honest playthrough. Skip, cheat, hack RAM and patch the
ROM whenever it is faster than playing. Prefer, in this order, whatever reaches the target soonest:
1. **What others already made:** completed saves (GameFAQs "Saves" section on many game pages), password lists,
   GameShark/Game Genie code lists (GameFAQs "Cheats", gamehacking.org), debug menus and level selects (TCRF).
   Downloaded saves go to `rom/saves/<slug>/NAME.sav` (gitignored: `rom/`), loaded with the `sav:NAME` route
   prefix; record URL, SHA-1 and what the save contains in the playbook Shortcuts table so it can be fetched again.
   A save made for another revision or emulator may not load: check the in-game file screen.
2. **Codes:** held RAM values (`gs:` on Game Boy, `freeze:` everywhere), Game Genie codes in a `rom:` variant (game.json
   `"rom_variants": {"gg": {"gg": ["ABC-DEF-GHI"]}}`), IPS hacks (e.g. a debug-menu patch) the same way
   (`"ips": ["rom/patches/x.ips"]`; patches are not committed either).
3. **RAM:** stage/level number, position, items, flags (see below).
   First-person dungeons: the current floor is often a plain 16x16 or 32x32 block in RAM; dump it and search the ROM
   for it to find the stored maps (floor maps for design/). Top-down maps likewise: look for a byte grid of the map's
   size (the width is often in zero page), compare it with one screenshot to learn which values block, then plan
   paths by search (Wasteland C64: a scout lost about 20 calls to a dead end the grid showed at once). Decode the exit/warp table early: writing the game's own
   pending-transition variables warps more cleanly than position pokes (Dungeon Magic). Controls not obvious after a few tries: find the joypad
   read (`LDA $4016` on NES) with `tools/dis6502.py SLUG BANK ADDR` before guessing combinations.
   Overworld warps: look for the game's entrance table (x, y, map triples) in the ROM and a screen that redraws the
   map (opening and closing the menu): scroll poke + redraw + one step is a clean warp (Final Fantasy NES, 2026-11-30).
   Password games: find the entry buffer with `find`, then disassemble its reader: the check usually compares
   against a ROM table that gives every password at once (Little Samson, 2026-11-30; web lists were wrong).
   Games that save only at fixed points: find the save-file layout and its checksum early; poking the level/chapter
   into the save (fixing the sum) is a level select that keeps the party (Eye of the Beholder DOS 2026-11-29, Fire
   Emblem NES 2026-11-30).
   Put the game's warp recipe into game.json as a macro with arguments (`"WARP": "poke:...={0},..."`, token
   `WARP:04:0A:08`) so every event or floor shot is one token; five capture runs hand-built a helper for this.
   After leaving a shop or building, start a new `do` before poking the position (the exit can overwrite it).
   Decode which floor/section owns a square before trusting a position scan: events can fire by position on squares
   of other floors (Megami Tensei: the round-1 "8F map" mixed floors).
   Event scripts may encode facing differently from the RAM facing byte: try all four approaches to an event square
   before calling it gated (Might and Magic). Once the position bytes are known, scan the floor by poking the party next to each square
   and stepping in (finds NPCs, shops, doors) before exploring by hand (Megami Tensei capture, 2026-11-18).
4. **Playing** only for what cannot be reached otherwise, or where the play itself is the shot.

**Realistic values.** Whatever is set by cheating must look like a plausible save, not like a cheat: below the cap
and not round, varied between stats and characters, consistent with the progress shown. Money capped at 9999 ->
`8973`, not `9999`; lives 3-7, not 99; a level-30 party has HP in the level-30 range, each member different;
one or two items short of a full inventory. Pick the numbers yourself, write them as `set:`/`poke:` tokens (so
they stay reproducible) and vary them between games. Infinite health/lives via `gs:` is fine because it does not
show; a frozen value that does show on screen also follows this rule.

**Names.** If the game lets you name the main character, the name is **ryz** (owner's rule). Further party
members, if the game asks for names too: condi, ebo, cubi, deddo, mnz (the owner's standard party, in that
order). Pets, rivals, towns, files: keep the game's default or suggested name.

## Saves for the owner (owner's rule, 2026-11-15)
The owner wants to jump into a game at any milestone and take screenshots by hand, so agents leave saves behind:
1. At every milestone (after naming, each town/badge/world, before the final boss, the end) **save in the game**
   (its own Save menu, or the save point) and check the "saved" message.
2. `python3 tools/play.py export NAME "what it contains"` writes the battery save to
   `games/<platform>/<slug>/saves/NAME.sav` and adds a row (contents, route, SHA-1, date) to `saves/README.md`. Add
   `--state` for an emulator savestate of that exact moment (useful where the game saves only at fixed points;
   it loads only in the emulator named in the platform file).
3. Names say where you are: `01_start`, `02_pewter_badge1`, `08_before_elite_four` (sortable).
The `.sav` loads in any emulator (copy it next to the ROM as `<rom name>.sav`) and in routes as `sav:NAME`.
Values in an exported save follow the realistic-values rule: it is what the owner will see. Only saves made here
are committed; downloaded ones stay in `rom/saves/`.

## RAM: find it once, write it down
Most shortcuts come from a few addresses: lives, health, money, level/stage, position, timer, inventory.
1. Look in the playbook and its sources first (Data Crystal RAM maps, TCRF, cheat-code lists: a RAM code names
   the address directly; formats per platform in [gb.md](gb.md), [nes.md](nes.md) and [snes.md](snes.md)).
2. Otherwise search: `find reset`, change the value in game (lose a life), `find "new == old - 1"`, repeat with
   `find "new == old"` while nothing changes, until 1-3 candidates remain (`find list` shows the last result again; every find narrows); confirm with `poke` and a screenshot.
   16-bit values: add `--wide`.
   If the search runs dry (one of the test steps did not do what you thought, e.g. walked into a wall): dump RAM
   before and after one confirmed step (`peek` a block, or a small script over the backend) and diff the dumps.
3. Record it in `game.json` "ram" (`"lives": {"addr": "C0A2", "size": 1}`: shown by every `do`; `"fmt": "hex"` to print it as hex
   (use it for coordinates, ids and flags that the playbook writes in hex; a decimal watch read as hex sent one
   capture run to the wrong map square), `"fmt": "bcd"`
   for packed-BCD values such as money, `"be"` / `"le"` for the byte order, default the CPU's: big-endian on the Mega Drive) and the playbook RAM map.
- A value on screen that `find` cannot locate (split or packed numbers): save in the game, then search memory for
  16-byte chunks of the save file; the match is the state block, and its offsets give the RAM map (MechWarrior,
  Ishar; both DOS, 2026-11-30).
- Map files: before writing a width into the playbook, read the header bytes and check one known position;
  the storage may be column-major (cell = x*H + y; an autocorrelation peak over the file shows the stride), and
  a game with several map files may stream them as sections joined edge to edge, so the position is local to
  a section (Questron II: width in byte 0; Ishar: six 54x90 column-major sections; both DOS, 2026-11-30).
- A position poke does not redraw the map: the old background stays until the screen scrolls. For a clean warp
  poke during a map transition (door, stairs, town entry), or leave and re-enter the map before the shot.
- A story event that will not fire: decode the script text next to the event in the ROM, then test the nearby
  flag bits one at a time from a checkpoint (one `emu.py` run per bit) before exploring further. A flag set by a
  poke stays in the route and is noted in the playbook.
- Pokes are part of the route and fine anywhere; values that show on screen follow the realistic-values rule.
- Rolls (loot, traps, steals, rare answers): find the game's random number state early (the generator routine
  from the code, or a value that changes only when something is rolled) and poke it right before the key that
  decides; a small simulator of the generator finds the state for each wanted outcome. Poke after any prompt
  that waits, not before it: idle loops may roll every frame (Ultima I-III DOS, 2026-11-19).
- Many games draw a status value only when it changes in play (Ultima I's Hits/Food/Exp./Coin panel, Wizardry
  II's HP and status until a menu change). After a poke, look at the frame: if the display is stale, let the
  game redraw it (open and close a menu, pass a turn), or save in the game and start the route from that save
  (`sav:`), or poke before a program switch.
- A table of records (party members, inventory slots): check the spacing on the second and the last record,
  not only the first, and after writing a macro that pokes every record read all of them back on screen
  before a shot uses it (Might and Magic 1 DOS: records 0x80 apart were taken as 0x7F; the macros hit a
  neighbouring value for members 2-6 through two capture rounds, seen only when the ending total changed).
- A macro used by published shots is never edited (the routes would change silently): add the corrected one
  under a new name and move the shots. The same goes for a checkpoint whose route uses the old macro.
- First-person RPGs with plain wireframe or tiled views (Wizardry): corridor views on different floors can be
  pixel-identical. `preview.py --set SET`, `snap` and `shoot.py --only` name the shot that already has the
  picture: retake or drop it then, not at the final verify.
- Screens drawn by the emulator front end (DOSBox Pure's start menu and its "press any key to return to start
  menu" line after a program quits) are not the game: do not snap them.
- After editing a macro that checkpoints use (before anything is published), the checkpoints' routes change and
  `goto`, `preview.py` and `shoot.py` rebuild them from the new macro; states of the old route stay unused in
  the cache. `python3 tools/cachecheck.py SLUG` afterwards shows each checkpoint's frame on one sheet.

## Hangs and dead ends
- There is no generic hang detector. If several inputs change nothing: check `status` (PC moving?), wait 300
  frames, try Start/B. A PC stuck in one tight loop with no screen change across inputs is a hang: report the
  route, PC and bank.
- Mouse-driven games: when clicks on a list or a screen element do nothing, read the game's click-zone routine
  (the event wait that turns pointer x/y into a zone index) before trying more positions: drawn elements and
  click zones can differ (Dragonflight 2026-11-22: list zones 16 pixels above the lines, three rounds lost).
- A softlock or a lost fight: `undo`, or `goto` the last checkpoint. Never grind: poke, use a code or a save.
- Battery saves live in the savestate (SRAM included). In-game save/load screens are worth a shot (`save`).
- Games without a battery (passwords): make a "save" by poking the state you want and asking the game for its
  password; put the password and the tokens that type it into a macro (example: `games/nes/dragon-quest/tools/pw.py`).

## Speed
`do` ~0.5-2 s; a cached checkpoint loads instantly; `shoot.py` replays ~1-5 s per shot, four shots at a time
(`--jobs N`). Long routes: make checkpoints so replays start late; chain them (`@before,...`) so an empty cache
is rebuilt in one pass. Run a full `--verify` of a big set in the background and keep working.
Enlarged copies of a set (for a document, for the owner): `python3 tools/x3.py games/<platform>/<slug>/shots/main`
writes `3x/` next to the originals; it is ignored by git (owner's rule 2026-11-20: native pictures only).

## Web research from the container
- Use WebSearch/WebFetch. The environment allows: gamefaqs.gamespot.com, tcrf.net, datacrystal.tcrf.net,
  strategywiki.org, en.wikipedia.org, gamehacking.org, doc.kodewerx.org, archive.org (owner approved 2026-11-15).
  Another host: ask the coordinator; it cannot be added from inside an agent.
  archive.org file downloads redirect to a per-file `dnNNNN.*.archive.org` host that is not allowed: item
  pages and metadata work, downloads do not (Bard's Tale scout, 2026-11-21); say so in the report.
- A site that refuses automated access (403, captcha) is skipped and noted as unavailable in the playbook
  Sources; never work around bot protection.
- Binary downloads (saves, patches) with `curl -L -o rom/saves/<slug>/NAME.sav URL` where the site serves the file
  directly; otherwise note the URL for the owner to fetch.
