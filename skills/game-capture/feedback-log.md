---
skill: game-capture
---

# Feedback log - game-capture

History: every run\'s feedback in full. Agents read `feedback.md` (open lessons) instead; the coordinator files
new entries here at the top.

Running log for this skill, newest first. Status: `open`, `logged`, `promoted YYYY-MM-DD`, `superseded`.
Never delete entries.

### 2026-12-29 - Etrian Odyssey (NDS, USA), set start
- Task: capture the `start` set: power-on to the first save, played honestly with ryz, condi, ebo, cubi, deddo.
- Worked: a checkpoint after each place in town; `preview.py` with `?` after every A shows a whole conversation on
  one sheet; the shot list written by a small script, so inserting a shot renumbers all ids and the lens tables.
- Friction: menus with one-time explanations and "now available" boxes shift every later key: the skill points took
  about ten rounds. Two key counts were one off because a preview was read from the wrong frame. Long chains rebuild
  slowly (several minutes for the last checkpoints), and `cachecheck` and `shoot.py` side by side slow each other.
  Renumbered ids left old pictures in the work folder.
- Proposed rule change: menus: one screen per call on the first visit, batch only what was seen once.
- Status: open (lesson), backlog (old pictures)

### 2026-12-09 - WinBack: Covert Operations (N64), third run: cover, leaning, shooting
- Task: the owner asked for better shots of being in cover, leaning out and shooting (the four existing ones were
  one container corner from one camera, Jean-Luc from behind, no back-to-the-wall pose). 14 new shots in `main`
  (147), three rerouted to their muzzle-flash or hit frames, `sys_lean_out_fire` removed, new sequence set
  `seq-cover` (7 steps on the honest chain). About 31 of 80 calls.
- Worked: preview routes with `?` marks one or two frames apart plus `--peek` (life, clip, boss bar) found the
  exact frames (target mark, profile lean, flash, spark) in a handful of calls; `--model ntsc --crop` around the
  character with `--cols 6` showed an animation at full resolution on one sheet; once frames were known, lines
  went straight into the working `shots.txt` and `shoot.py --only` served as preview and native-size look;
  boss rooms through Trial gave large enemies that attack cover within 30 to 100 frames.
- Friction: `rec:` clips record with no input, so an action that needs a held button cannot be a clip; the
  strip of a sequence set cut captions at 26 characters; the docs did not say whether adjacent tokens with the
  same buttons are one press; `8017AAB9` looked like a cover flag and is not one.
- Proposed rule change: tool wishes: `rec:` that holds buttons while recording, strip captions wrapped; docs:
  adjacent hold tokens; lesson: for "show the action" shots in a 3D game first find what the camera does in each
  state with one marked route, then pick frames (the first 20 or so frames after a state change often have the
  only front or profile view).
- Corrected: none in the pictures (coordinator looked at all 17 new or rerouted shots and the strip at native
  size; both sets replayed from an empty cache, result in `docs/progress-log.md`). The strip was rebuilt with
  whole captions after the tool fix.
- Status: strip captions wrapped 2026-12-09 (`shoot.wrap_label`); token sentence added to
  `docs/emulator/README.md` 2026-12-09; `rec:` with held buttons -> backlog; lesson -> open lessons, together
  with the coordinator's reading of the owner's request (a game's signature action needs its own readable
  shots); logged.

### 2026-12-08 - WinBack: Covert Operations (N64), follow-up: ending and credits
- Task: add ending and credits to `main`, the Trial form of the results if cheap, fix three stale lines (90 calls).
- Worked: long `?`-mark timelines from a hand-written checkpoint showed within two previews that the "ending" of
  the first run was a mid-stage scene (stage 31 has two fights: Dan, then Cecile); a RAM dump kept as a binary
  file allowed searches for text, jump tables and callers offline without spending calls; running suspect
  routes one per process under `timeout` found the route that hung.
- Friction: `preview.py` prints nothing until every route is done, so one hanging route hid the results of the
  17 others (two workers ran 20 minutes); the 80-character caption limit is reported only by `shoot.py`, after
  the preview was accepted (one reshoot of 14 ids); the first report had named a scene "the ending" from one
  sheet without watching what followed. The ending was not reached: after the forced STAGE-31 CLEAR and SAVE?
  the screen stays black (24,000 frames), 52 of 90 calls used plus about 17 `dismips.py` calls.
- Proposed rule change: lesson: do not call a scene an ending until the frames after it show credits or a return
  to the title; tool wishes: `preview.py` with a per-route time limit that prints each route's line as it
  finishes, and `preview.py` running `shoot.py`'s caption check on shot-list lines.
- Corrected: the first entry's "(stage 31) ending" below was Dan's scene, not the ending. Coordinator replayed
  the committed set from an empty cache and looked into the two unexplained backend reports (hanging route,
  raw/filtered picture difference): results in `docs/progress-log.md`.
- Status: lesson -> open lessons in feedback.md (and the first run's "try it on the last stage" lesson reworded:
  the trick gave the last stage's clear, not the ending); tool wishes: see `docs/backlog.md`; logged.

### 2026-12-08 - WinBack: Covert Operations (N64)
- Task: capture `main` and `start` for n64/winback, with lens documents and playbook (first game on the N64 backend).
- Worked: Trial's stage select as the level select gave views of 24 stages in two preview batches; preview sheets
  with `?` marks and `--peek` on the `ntsc-raw` model were the cheapest way to look; a RAM diff over hits found
  the BOSS bar after the life byte turned out not to decide the fight; one in-process helper (`bot.py`) that
  prints a route replaced many `play.py` calls; clearing the Trial bit and setting the BOSS bar to 1 made the
  game run its own story-form stage clear, SAVE? prompt, file select and (stage 31) ending.
- Friction: about 60 calls went into stage 1's exit without result (no walkthrough reachable; `walk.py map` and a
  breadth-first walk did not get past the first obstacles; a soldier in black kills within three seconds);
  `walk.py` failed without explanation while the character stood in wall cover; `shoot.py` printed "NOT settled
  (animated?)" for every route ending in `!`; `lenses.py` reports every `start` shot as unused until a document
  lists the whole set, and the skill does not say where that list goes; the story-form clear was tried on the
  last stage only at the very end, so the ending is not in the set. The container restarted before the final
  empty-cache verify of `main` finished.
- Proposed rule change: lesson: in a 3D game without a walkthrough cap honest exit-finding at 30 calls and first
  look for the stage-clear call in code; lesson: when a trick produces one story-only screen, try it on the last
  stage at once; tool wishes: `shoot.py` silent about settling for `!` routes, `walk.py` says when the stick moves
  nothing; skill text: name the place for the `start` set's play-order table.
- Corrected: coordinator reran both sets from an empty cache against the committed pictures (result in
  `docs/progress-log.md`), looked at the sheets, built both tool wishes the same day, and sent a follow-up run
  for the ending. `start` ends at the first death, not the first save: stage 1 was not cleared by play.
- Status: both tool wishes built 2026-12-08; the two lessons -> open lessons in feedback.md; play-order table ->
  skill.md step 6 (one clause); logged.

### 2026-12-02 - A Link to the Past (SNES, USA)
- Task: capture main and start sets plus the three lenses for snes/link-to-the-past.
- Worked: preview batches with `?` marks (30-50 frames a sheet) plus a script turning the Nth `?` into a route; the ROM's entrance table listed with names and a warp into every door in one preview found shops, minigames, Ganon's room (entrance 7B) and a game over in two calls; main verified 82/82 from an empty cache first time.
- Friction: honest overworld walking past soldiers (~15 calls lost in the castle garden); `walk.py map` counts knockback as moves, so its routes in enemy areas lead to death; cutting a blocking bush needs a slash at the right offset.
- Proposed rule change: skill.md step 2 "Survey first": list the door/entrance table and preview a warp into every door before planning interiors; backlog: `walk.py map` drops cells reached while watched HP falls or the game moves the character.
- Corrected: none (coordinator: main 82 and start 28 re-verified from an empty cache, sheets looked at). Start set ends at the first save in the castle garden (castle, Zelda's cell, sewers, Sanctuary not played); only boss Ganon; Fire/Ice Rod, swimming, lifting, fairy fountain not captured.
- Status: entrance survey promoted 2026-12-02 into skill.md step 2 (second case after Amberstar, whose feedback.md line was removed); walk.py wish -> backlog (row "Shared walker", Asked + 1).

### 2026-11-30 - MechWarrior (DOS)
- Task: capture MechWarrior (DOS) main and start sets and the three lenses, with priority on an enemy mech in combat.
- Worked: cycling contracts with Next in one preview found the contract with a visible enemy in 3 calls; a picture-only bot (find the green target box, turn, fire) turned the fight into routes; a memory diff around one observed hit found the enemy armour (0x30113), zeroed by macro KILL for the kill and victory debrief; two 12-line survey previews covered almost every menu.
- Friction: town pointer not drawn on settled frames; one extra `down` on the mech status screen sold a mech (seen only in the wealth watch); combatbot first called a `png()` method the DOS backend lacks (`image().save()`).
- Proposed rule change: docs/emulator/README.md RAM: enemy health by a diff around one visible hit, zero it for the kill. Backlog: a generic picture-driven aim bot in tools/.
- Corrected: none. Coordinator cold verify from an empty cache (see progress log); kill is poked, not honest (stated in game.json "open").
- Status: hit-diff lesson -> promoted 2026-11-30 into skill.md (second case after Spear of Destiny; its feedback.md line removed); pointer/extra-key lesson -> open in feedback.md; aim bot -> docs/backlog.md (Asked 1).

### 2026-11-30 - Darklands (DOS)
- Task: capture, verify and publish Darklands (DOS) `start` and `main` and fill the three lenses.
- Worked: `?` marks inside one preview route found the honest start chain in a few sheets; `--timeline 16:300` found the battle win frame and the game-over sequence in one look each; a RAM search for the party names found the character records (game over in one poke line); hover surveys (`PT:X:Y` at several heights) settled every menu.
- Friction: previews and shots in parallel wait on each other's cache locks; `cachecheck.py` exits 1 when differences are only "cold == hit"; inventory records not found by diffing whole dumps across a city/map change (~17 calls).
- Proposed rule change: docs/emulator/dos.md Keys: hover-survey every new kind of page before clicking (Darklands' gate page answers 16 px below its lines); backlog: cachecheck exit 0 when every difference is cold == hit.
- Corrected: none (coordinator re-verified start 36 and main 71 from an empty cache and looked at both sheets). Potion, successful prayer, mines/castles, copy protection not captured (game.json "open").
- Status: hover-survey -> promoted 2026-11-30 into docs/emulator/dos.md (second case after the Darklands scout); cachecheck exit code -> backlog.

### 2026-11-30 - Questron II (DOS)
- Task: capture the Questron II DOS main and start sets and write the three lenses from a scouted playbook.
- Worked: reading the map files directly (header byte 0 = width; Landor 90x90); a path helper (`tools/q2path.py`) plus `WARP:X:Y` (position poke, inventory open/close to redraw) made town and place surveys one preview each (18 places on one sheet); `strings` on the game's text files gave the Hall of Visions location and the rumours.
- Friction: two wrong scout facts (start pocket closed, town maps packed) cost ~10 calls; 5 scans before it was clear the step count decides the creature; a fight-scan crop at x=100 cut every message; set sheets label below tiles, preview sheets above.
- Proposed rule change: README "Cataloguing": before trusting a "packed"/"width does not match" note on a map file, check the header bytes for the width; skill step 2: when encounters seem tied to time, scan the step count first.
- Corrected: none. Coordinator: cold verify from an empty cache main 80/80, start 23/23; both sheets looked at. Halls of Maps/Visions reached by WARP inside Redstone Castle (not a player's way in), stated in the playbook. Second continent, tombs, dungeons, transport not reached.
- Status: map-header lesson -> open (game-scout feedback: the scout made the claim); step-count lesson -> open; sheet-label wish built 2026-11-30 (second ask): `emu.sheet` labels above tiles.

### 2026-11-29 - Resident Evil 3: Nemesis (PS1)
- Task: start set honest to the first typewriter save, main set with action, lenses, save export, verify.
- Worked: preview batches with `--peek` on x/y/z found stairs and walkways without pictures (y = floor); one
  survey preview of 26 creature rooms found every creature; the item box (800D21DC, found by reading the
  knife's bytes) shows poked items (~4 calls); fresh-process shoot/preview with --jobs 2: no memory trouble
  over 70 routes.
- Friction: the copied nav.py had RE1's turn sign and rate (~6 calls); room collision not decoded, walking the
  office ~15 calls of probing; `gameover_zombies_feed` differed from its earlier preview and was re-picked by
  timeline; a `--timeline` without a final `!` seemed to start from a settled frame.
- Proposed rule change: tank-control nav helpers copied from another game: measure turn sign and rate first
  (one `left:20`, read the angle). Backlog: RE2/RE3 room collision decoder (walkable grid + path search).
- Corrected: none. `gameover_zombies_feed` (full size) shows two zombies bending over Jill as she sinks at
  the bar door, as captioned; zombies crouched over her body on the ground are not shown. Coordinator: cold
  `--verify --published` of both sets, main sheet 2 and that shot looked at.
- Status: nav lesson -> feedback.md (open); collision decoder -> backlog; timeline/settle -> logged.

### 2026-11-29 - Resident Evil DC Dual Shock (PS1), round 2
- Task: main set round 2: pistol and zombie action, dog window scene, other monsters, Jill hurt, zombie game
  over, door transitions (owner's addition); main 80 -> 119.
- Worked: creature records (opcode 0x1B) from the room files plus one survey preview of ~28 warps found dogs,
  Black Tiger, Chimera, spiders and the Tyrant room in two looks; `?` marks every 1-2 frames found the muzzle
  flash (+12 frames; the game draws at 30 fps, frames come in pairs); door types by rewriting only the door
  record's model bytes.
- Friction: comparing frames (flash or not) needed hand-made PIL crop montages; the playbook's room-file base
  0x80122C00 is per room (attic 0x80122400, ~4 calls); story-gated creatures (crows, Yawn, wasps, adders,
  sharks, Neptune) did not appear after a warp, flag array not found (~12 calls, stopped).
- Proposed rule change: skill.md step 2 "3D games": read creature records as well as doors, warp into every
  creature room in one survey, treat a creature missing after a warp as story-gated (box it like code
  reading). Backlog: preview.py crop + scale per chosen `?` mark.
- Corrected: none. Coordinator: cold `--verify --published` 119/119 (see progress log), sheets 2-3 looked at;
  `battle_chimera` small in frame, `gameplay_shotgun_fire` flash still small.
- Status: creature-record lesson -> feedback.md (open; extends the promoted 3D rule); load base -> playbook;
  crop/scale montage -> backlog.

### 2026-11-29 - Resident Evil: Director's Cut - Dual Shock Ver. (PS1)
- Task: start set to the first save, main set, lenses, save export; first PS1 capture.
- Worked: extracting the disc (chdman) and parsing the room files' door records gave a clean warp in ~15
  calls and a 98-room survey in 4 preview sheets; poked items taken out of the item box draw correctly;
  preview `?` marks chose film frames in one sheet; `play.py sample` for cutscenes.
- Friction: PS1 workers 1.5-3 GB each, preview parent 4.4 GB: preview and shoot at once got killed twice on
  16 GB; after a kill the next shoot.py waited at 0% CPU (blamed on stale `.state.lock` files, ~10 calls);
  a pkill of a chained `shoot; rm cache; verify` started the verify beside the new run; start ids repeating
  their category drew a warning the capture guide seemed to allow (35 renamed and reshot); lenses.py checked
  only published sets (grep instead); tank-control navigation by eye ~60 calls until a helper (nav.py).
- Proposed rule change: ps1.md: `--jobs 2`, never two runs at once, delete the cache after a killed run.
  Backlog: cache lock detects a dead owner (pid check); lenses.py on a working set. Lesson: 3D games with
  room files on disc: extract and parse door records first; a door-record warp beats position pokes.
- Corrected: the stale-lock diagnosis: `flock` locks die with their process, so the wait was a live process
  holding it (most likely the verify the pkill started); the lock now names its holder's pid while a run
  waits. `lenses.py --work` already existed (second agent to miss it): now in AGENTS.md and skill.md. The
  guide's "id repeating its category: accepted" now excludes `start`. Coordinator: cold `--verify --published`
  of both sets (jobs 2), main sheet looked at; `gameplay_shotgun_fire` retake and `boss_plant42` (arrival,
  no fight) left open.
- Status: memory and chaining -> ps1.md; lock wish -> built (pid message), dead-owner check dropped (cannot
  happen with flock); lenses wish -> superseded (`--work`); door-record lesson + AvP's grid lesson (second case) ->
  promoted 2026-11-29 into skill.md step 2 "3D games: map data before walking"; start-id -> capture-guide fixed (logged).

### 2026-11-28 - Alien vs Predator (Jaguar), round 2
- Task: second capture round: Alien, Predator and Marine gameplay, enemy kinds, the Queen, endings; 54 new
  shots, main 129/129.
- Worked: actor pool found by diffing two DRAM dumps 6 frames apart (moving x/y pairs), kinds named by comparing
  the three species' pools on one level; ending strings -> end-screen dispatcher -> every end flag (~10 calls);
  preview `?` marks with --peek on the enemy's energy showed which attack frames landed.
- Friction: a first scan filtered on a state field and missed every active record until the allocator code
  showed the layout; scratch helpers lost between sessions; lenses.py counts the published set, not the work set.
- Proposed rule change: emulator README "RAM": actor pools by frame diffs + allocator, identify records by
  handler/kind not state; bosses/endings by following the ending text to the win-flag code. Backlog: shared
  tools/actors.py (list actor records by base/stride/fields).
- Corrected: none. Coordinator: cold verify 129/129; sheets 2-3 looked at.
- Status: actor-pool lesson -> feedback.md (open); actors.py -> backlog; lenses.py work-set count -> logged
  (`lenses.py --work` exists).

### 2026-11-28 - Alien vs Predator (Jaguar)
- Task: capture the start and main sets plus the three lenses for Alien vs Predator (Jaguar).
- Worked: DRAM diffs over scripted moves gave position/angle, the code using them gave the 64x64 wall grid (~6
  calls); position pokes in front of each rare wall id surveyed a sublevel's fixtures in one preview; a
  path-search walker that stops when energy falls made the honest start set possible; `--crop --scale 2`
  timelines read high-score letters cheaply. ~125 of 280 calls.
- Friction: shoot.py takes one model per set (the ntsc-bios boot logo cannot join main); `--crop` coordinates
  are native but were estimated from the sheet (2 calls); a walker without an energy check died and drifted
  into a new game through stray inputs.
- Proposed rule change: per-shot model in shots.txt (`model:ntsc-bios` route prefix honoured by shoot, preview,
  verify); skill.md step 2: grid-based 3D games: find x/y/angle and the wall grid first, survey fixtures by
  position pokes in front of rare wall ids.
- Corrected: none. Coordinator: cold verify start 28/28, main 75/75; both sheets looked at; save
  02_brig_terminal pushed to the vault.
- Status: per-shot model -> backlog; grid lesson -> feedback.md (open); --crop native coordinates -> open.

## Entries

### 2026-12-02 - Questron (Apple II)
- Task: Questron (Apple II) capture: main (111) and start (30) sets, lens documents, endgame and ending.
- Worked: reading the BASIC listings and one machine-code move routine made the endgame a known chain (~30 calls
  from Mantor to the credits, no fight rounds); survey scripts (town shop squares, terrain centres, steps to the
  first monster) let 4-5 preview batches cover the game; a turn-passing probe found dungeon monsters at once.
- Friction: keys sent during a message wait only end the wait, and pokes made during one are lost; a final
  `settle` on overworld screens that pass turns by themselves reproduced warm, not cold (2 shots re-routed);
  `preview --text` shows leftovers on hi-res screens.
- Proposed rule change: end such screens with a fixed wait and `!`, pokes after the message; tool wish: wait
  for the game's input prompt.
- Corrected: coordinator deleted the cache and reran --verify: start 30/30, main 111/111; sheet 3 (ending)
  checked; save 09_ending pushed to the vault.
- Status: idle-turn screens -> docs/emulator/README.md (`!` row, with the encounter rule); input-prompt wait ->
  backlog; logged.

### 2026-12-02 - The Legend of Zelda (NES)
- Task: capture and publish `main` and `start` for The Legend of Zelda (NES), write the three lenses.
- Worked: warps into all 128 overworld rooms in one preview shrunk to a 16x8 montage gave the world map in one look; a pixel scan for black 16x16 tiles found every cave door, one warp-plus-poke preview showed all 14 cave interiors; the same montage for dungeon rooms gave the enemy variety in two calls; `?` marks with `--peek` on hearts and mode found the honest start fights quickly.
- Friction: the scout's claim that `WARP:00` places Link at the cave spot was wrong (screen centre), ~4 calls; Ganon ~8 calls without result; naming enemies from small sprites is guesswork; montage written by hand three times.
- Proposed rule change: `preview.py --thumb N` (sheet scaled 1/N with labels) for 100+ route surveys; skill "Survey first": top-down games, warp into every room once and scan for door tiles before routing caves or shops.
- Corrected: none (coordinator: `--verify --published` main 75/75 and start 31/31 from an empty cache; both sheets looked at). Enemy names from sprites not checked against a reference (darknut, wizzrobe, like like flagged by the agent). Used ~115 of 250 calls.
- Status: montage -> backlog; room-survey lesson -> open in feedback.md (related to the Amberstar map-warp lesson; promote on the next case).

### 2026-12-02 - Silent Hill (PS1), run 2: school, Otherworld school, dogs, darkness
- Task: extend Silent Hill `main` with the Otherworld school, the normal school, dogs and darkness via warps.
- Worked: warps as save blocks (layout from the decompilation, XOR checksum recomputed, `tools/mksave.py` + `warps.txt` rebuild all 33 byte for byte) loaded through CONTINUE: every map loaded first try with creatures and lighting; surveys from the decompilation's spawn and map-point lists, one preview sheet each, found dogs, Grey Children, a Larval Stalker and Split Head in ~10 previews; timeline variants in one preview picked action frames.
- Friction: cross did nothing near objects until Harry stood exactly on the trigger point (~4 calls); town warp spots over buildings put Harry on roofs (~2 calls); early surveys did not peek y.
- Proposed rule change: emulator README "RAM" / skill 3D note: save-block warps through the game's Continue before in-RAM warps, positions from spawn/trigger data, peek the height; 3D examine: stand on the trigger point.
- Corrected: none so far (coordinator re-verifies main from an empty cache). The agent did not look at its opening cachecheck sheet. Not captured: Creepers, Split Head's death, melee, boiler/Golden Sun messages; radio static is sound only.
- Status: Continue-warp lesson promoted 2026-12-02 into skill.md step 3 (second case after Master of Orion; its line left feedback.md); trigger-point lesson open in feedback.md.

### 2026-12-01 - Silent Hill (PS1)
- Task: capture ps1/silent-hill sets `start` and `main`, lenses, playbook; start chain played honestly.
- Worked: the fan decompilation (`shdecompilations/silent-hill-decomp`, cloned outside the repo) found the cafe exit in a few calls (the map's event table: door needs knife and map; item-take code gave the order) and the creature's health address with no search; closed-loop turns (read angle, press, re-read) converted the alley checkpoints to real turns with identical end positions.
- Friction: ~40 calls walking in the cafe (booths, chairs, the creature's body block straight paths; nav.py stalled on plain walking at ~0.008 units/frame); turn presses ignored while a message closes; preview vs shoot once gave different frames on a dialogue route (`@cafe_wake,TALK*10,!`), later verify passed; room collision data never read.
- Proposed rule change: ps1.md / skill 3D note: closed-loop helper for tank controls, collision data before walking among furniture; backlog: shared nav.py-style helper from the position and heading watches in game.json.
- Corrected: none so far (coordinator re-verifies both sets from an empty cache). `town_cafe` reaches the town door by a position poke (main only, in "open"); health-colour portrait, flashlight in the dark, knife attack, Controller Config, dogs and the school not captured.
- Status: 3D steering lesson promoted 2026-12-01 into skill.md step 3 (extends the Resident Evil 3D note: second case); nav helper -> merged into the shared walker row in docs/backlog.md (Asked 3).

### 2026-12-01 - ShadowCaster (DOS, CD)
- Task: capture the main and start sets of ShadowCaster CD (DOS) plus the three lens documents.
- Worked: preview batches with `?` marks surveyed all 12 form abilities on one sheet with `--peek` of Power; `play.py sample "left:30,w10" 8` gave a panorama per call (found exit pad, vial, Floros); reading the game's `.BAT` files explained the "crash" at the exit pad and gave part two of Garden Ruins (`dos4gw raven restart`).
- Friction: position scans comparing walking against walking found timers (220704); copies at 220D52/54 do nothing when poked; ~15 calls on potion drinking and steering by eye.
- Proposed rule change: docs/emulator/README.md RAM: position searches include a wait-only control step and are confirmed by a poke that changes the picture; a game that quits mid-play: read its batch files (done in dos.md by the agent).
- Corrected: none (coordinator: main 54/54 and start 23/23 verify from an empty cache, contact sheets looked at; save ZIPs hold only the game's save files). Not reached: Flooded Palace, Super Boleth, potion use, "You Have Died!" text.
- Status: position-search lesson -> skills/game-capture/feedback.md (open); batch-file note already in docs/emulator/dos.md.
### 2026-11-30 - Ishar: Legend of the Fortress (DOS)
- Task: capture Ishar (DOS) sets main and start, lenses, playbook.
- Worked: finding the map file on disk (CONT*.FIC) and in memory, then printing it with codes, made the warp survey one preview per question and showed the island is joined edge to edge; `?` marks with `--peek` settled every route decision; a pointer-hiding macro (`HIDE`) fixed all text-covered frames at once.
- Friction: first warp survey assumed island-wide coordinates (they are per section, ~4 calls); facing poke and WARP's turn pair gave different facings per square, turns added route by route; the map file is column-major, found only from an autocorrelation peak at 90.
- Proposed rule change: docs/emulator/README.md "RAM": map row width by autocorrelation plus one known position; storage may be column-major; several map files may be sections with local positions.
- Corrected: none (coordinator: cache deleted, `shoot.py --verify` start 30/30, main 61/61; both contact sheets match the captions). Not captured: first aid result, pick lock, spell effect, temple/cave/walled town, more opponents, gold units.
- Status: promoted 2026-11-30 into docs/emulator/README.md "RAM" (second case of map-width trouble after the Questron II scout; its open lesson removed from game-scout/feedback.md).

### 2026-11-30 - Amberstar (DOS)
- Task: Amberstar DOS capture: main and start sets, lenses, first fight.
- Worked: poking the map number (`1F98E`) two frames after stepping into a door works as a warp to any of the 151 maps; one 22-line warp-survey preview covered 14 environments and found the first fight (goblins walked up in the Old Villa); a dump diff of 25 -> 16 LP found the monster records in one call; batches of 20-24 lines kept the capture cheap.
- Friction: ~60 calls finding a fight (exit records in packed maps, the dark sewer warp, random outdoor walks) before the broad warp survey; the battle grid's mouse scale is 4 counts/px across but 2 down (playbook said 4); Enter during battle messages starts a new target selection; `walk.py` 3D walker stops at the first one-way door.
- Proposed rule change: skill.md "3D games: map data before walking": when the game has a map-number variable, preview a warp into every map before decoding events. docs/emulator/dos.md Keys: mouse scale can differ per axis inside one game.
- Corrected: none (coordinator cold verify from an empty cache: main 42/42, start 20/20; sheet looked at; lenses: no unused shot). Weak frames kept: `gameplay_dark_sewers` and `env_realm_manyeye` are mostly black (darkness, as the game shows it), `map_automap` nearly empty (early game). Not reached: won fight, companions, open shops, magic, horse riding.
- Status: warp-survey lesson -> feedback.md (open); per-axis mouse scale -> docs/emulator/dos.md (platform fact).
### 2026-11-30 - Master of Orion (DOS)
- Task: capture and publish `main` and `start` for Master of Orion DOS, write the three lenses, set game.json.
- Worked: the full v1.3 save layout from the open-source reimplementation 1oom (raw.githubusercontent.com) turned reach-by-play targets into one-turn save edits (`tools/mksaves.py`): Guardian, invasion, council, all endings, defeat; one `?`-frame preview line per edited save showed each event chain; all eight copy-protection answers tried in one preview.
- Friction: 3 calls on the save dialog's invisible name field; preview tile origins worked out by hand for click coordinates, two reads wrong (council rows); a heredoc edit failed on a last section with no following heading.
- Proposed rule change: skill step 2 / docs/emulator/README "Cataloguing": check for an open-source reimplementation or save editor (1oom, OpenXcom, ...) for the save layout; raw.githubusercontent.com works when the GitHub API does not. Backlog: `preview.py --grid`. Platform: held click `mouse1:20` opens the planet close-up.
- Corrected: none (coordinator cold verify from an empty cache: main 86/86, start 31/31; both sheets looked at). Edited saves (`t130_*`) are in the vault, rebuilt from the committed 02_turn130 by `mksaves.py`. Some edited populations look high on hostile worlds (system_planets_empire).
- Status: reimplementation lesson -> feedback.md (open); --grid -> backlog (Asked 2); held-click note already in docs/emulator/dos.md (mouse menus, 20-frame holds).

### 2026-11-30 - Star Control II (DOS)
- Task: publish main and start sets plus three lenses for Star Control II (DOS); unblock the Starbase.
- Worked: preview batches with `--peek` and `--crop --scale 2` found the moon base in ~12 calls (landing cross lined up with the energy dot on the dispatch map); `--timeline` for combat and game-over frames; `lenses.py` clean first run.
- Friction: ~30 calls on the dropped-first-key problem: the padding key `K` (keypad 5) acts as Enter in this game when the load does not swallow it, so chains built from mid-report checkpoints shifted every later key; in-session checkpoints behaved differently once loaded from the cache (~8 previews); Ilwrath crew not found with `find` (real-time combat structures need a dump-diff helper).
- Proposed rule change: docs/emulator/dos.md "Dropped first key": check the padding key is a no-op on that screen (`@cp,K,w60` vs `@cp,w60`); prefer one long flat chain from a proven checkpoint over short links that load mid-menu or mid-report.
- Corrected: none (coordinator reran both sets from a clean cache).
- Status: dropped-key lesson -> docs/emulator/dos.md (platform fact, amended 2026-11-30).

### 2026-11-30 - Fire Emblem (Famicom, Polinym translation)
- Task: capture Fire Emblem (NES) `main` (81) and `start` (38) plus the three lenses.
- Worked: poke-through-the-unit-window listed all 91 item and 24 class names in two calls; `LOADMAP` + `TALK*14` + 5 B gave clean maps of 15 chapters in one preview; map cursor RAM + routes built by tracking the cursor (`tools/turn.py`) made turns reliable; `--timeline` battle previews picked every message frame.
- Friction: ~60 calls on input semantics (first D-pad press after selecting swallowed, Select context-dependent, no menu wrap, cursor fenced to the movement range, varying A presses at battle end); the scout's enemy-phase shot was a plain map; a whole honest tactics chapter does not fit ~300 calls with other targets.
- Proposed rule change: skill step 2: tactics and menu-cursor games: find the map cursor RAM first and build moves by tracking it, check helper routes with a peek of the unit record; capture guide `start`: tactics RPGs may cover 3-4 played turns plus the clear and save from a warp checkpoint, said plainly.
- Corrected: none; coordinator reran both sets from an empty cache (81/81, 38/38) and looked at the sheet. Start shots 34-38 come from the scout's warp checkpoint `ch1_castle` (stated in the report).
- Status: cursor-tracking lesson open; tactics start-set rule -> owner's decision (not promoted).

### 2026-11-30 - River City Ransom (NES) round 2
- Task: River City Ransom round 2: techniques, weapons, more bosses, Moose retake, wrong password (main 75 -> 94).
- Worked: same route with the technique bit off and on, peeking the animation state at `?` marks, showed which techniques have their own animation in one preview; decoding the per-area spawn script showed which boss lives where; a time-only preview of the roof showed Simon was there all along (the bot walked the wrong way).
- Friction: `dis6502.py SLUG 8 ADDR --bank-kib 8` dropped the bank (removed the first "8"); `IFS=:; set --` inside `xargs sh -c` broke a batch of bot runs; ~8 calls reaching lying objects past students.
- Proposed rule change: fix dis6502 option parsing; feedback.md: bosses that never appear: decode the spawn script and condition table first, "skip if beaten" may be "needs these beaten", test with all progress bits set once.
- Corrected: none; coordinator reran main from an empty cache (94/94) and looked at the sheet. Open: Javelin Man, Fatal Steps, chain and other weapons, six bosses.
- Status: dis6502 -> fixed 2026-11-30 (by position); boss lesson open.

### 2026-11-30 - River City Ransom (NES)
- Task: River City Ransom NES capture, main (75) and start (26), lenses, playbook.
- Worked: reading the area-load code gave a two-poke warp to every area (~6 calls); a bot that steers by RAM and prints the tokens it pressed (`tools/fightbot.py`) made real-time fights reproducible routes and the honest start fight; decoding the dialogue table named every boss and place; shop doors surveyed in one preview.
- Friction: long fight-route previews take 1-3 min per batch and parallel runs fight over the cache; bot frames numbered by step, routes cut by token (needed a splitter); `settle` at a checkpoint's end silently changes later real-time action.
- Proposed rule change: README RAM: real-time brawlers: write a bot that reads positions from RAM and prints its tokens (route = checkpoint + tokens), frame labels count tokens; backlog `preview.py --cuts 10,20,30`.
- Corrected: coordinator: action side thin (no techniques in motion, sticks only, 4 of ~15 bosses) with ~140 calls unused; sent back for round 2.
- Status: bot lesson open (second real-time bot after Wolfenstein fightscan -> consider promoting at the next case); cuts wish -> backlog.

### 2026-11-30 - Final Fantasy (NES)
- Task: capture main (84) and start (40) of Final Fantasy NES, three lenses.
- Worked: one long route with `?` marks covered a whole shop or menu sequence per sheet; `--timeline N:45` over a battle round gave every message frame; a shortest-path helper over the town map in RAM + ROM tile properties (`tools/tpath.py`) made the honest start set walkable; forced FIGHT/ENCOUNTER lines right on the first sheet.
- Friction: ~45 calls lost in menus (presses dropped soon after a screen change; play.py screenshots of the equip screen disagreed with what the game did, emu.py --seq and preview showed the real frames); scratch checkpoints with a committed name make every preview fail; building shots.txt from merged plan dicts let one id take another's route (verify's duplicate check caught it).
- Proposed rule change: README: menus that drop presses: check with `emu.py --seq` when play.py disagrees, write `key,w40`, preview menu routes with `?`; tool wish: `play.py checkpoint --scratch` refuses a committed name.
- Corrected: none. The coordinator misread the contact sheet (labels sit below their tiles) and sent `env_lefein`/`env_ordeals` back; the agent showed both are correct (5 calls, nothing changed).
- Status: menu lesson open; scratch-name wish -> backlog.

### 2026-11-30 - Sweet Home (Famicom)
- Task: Sweet Home (NES) capture of `main` (94) and `start` (26), three lenses, playbook.
- Worked: poking another member's room and position, then CHANGE to them, redraws the room cleanly (whole mansion in two survey previews, ~70 rooms); freezing the enemy id before the step gave every monster on one sheet; long `--timeline` previews found auto-advancing battle and death frames.
- Friction: pokes before a menu opens are overwritten when it opens (~5 calls); off-grid positions silently freeze input; `undo` after several `do` steps jumped back further than expected; game over and the key's lock not reachable by pokes (boxed).
- Proposed rule change: README RAM: party games with separated members: warp by poking another member's room/position and switching to them; poke while the game waits in a menu. A frozen enemy id must be `unfreeze`d before the enemy can die.
- Corrected: none; coordinator reran verifies from an empty cache and looked at the main sheet. Not captured: game over, key on a locked door, honest first battle in start, item pickup/trade/level-up, endings.
- Status: open (switch-warp, poke-in-menu); unfreeze note -> game playbook (already there).

### 2026-11-30 - Little Samson (NES)
- Task: capture Little Samson (NES) `main` and `start` sets and write the three lenses.
- Worked: a greedy honest search over token groups (run, jump heights, attack) scored by scroll and screen x played Kikira's opening stage at no look cost (30-frame look-ahead for lost lives; `tools/bot.py`); boss life byte `$9B` (find, `poke 01`, one hit) unlocked boss deaths, second forms and the password screen in one preview of six arenas.
- Friction: parallel search runs shared one temp state file and corrupted each other; look-ahead missed a life lost after 30 frames; wall-climbing needed vertical scoring; `preview.py --timeline` uses one long `wN`, so `freeze:` (GOD) does not hold inside it (`?` after `w10*N` worked); `boss_dragon` shot in a blink frame.
- Proposed rule change: skill step 6: platformer start sets by greedy honest search scored by scroll (per-run state files); backlog: `--timeline` that keeps freezes held.
- Corrected: none so far; coordinator reran both verifies from an empty cache and looked at the main sheets (77 + 27 shots). Start set ends partway through Samson's stage; Gamm/K.O. stages, pick-ups, final boss and ending not captured.
- Status: search lesson open (first platformer); timeline freeze -> backlog.

### 2026-11-29 - Populous (DOS)
- Task: capture and publish `main` (41) and `start` (18) for Populous DOS, with the lens documents and game.json `work`/`open`.
- Worked: Game Setup "PC vs PC" plus the game's speed key (alt+s held) gave castles, a won world, the next-world message and end tables in a few waits, no RAM hunting; previews of 6-13 lines per call settled each question in one look; the scout's checkpoints were all reliable. ~75 of 250 calls.
- Friction: flood/Armageddon hid behind a manna word read as signed (the scout's 32700 test was just under the threshold) and a switch in Options for Good; `--verify` from a wiped cache of chains waiting 72,000 frames runs long.
- Proposed rule change: capture skill / README "Cataloguing": use the game's own computer-plays-both-sides mode and speed control first in simulation and strategy games; try poked values above 32767 / 127 before calling a feature gated.
- Corrected: none (coordinator re-verified both sets from an empty cache).
- Status: open (both lessons in feedback.md).
### 2026-11-29 - Eye of the Beholder (DOS 1.7, `start` and `main`)
- Task: shoot, verify and publish `start` and `main`, write the three lenses.
- Worked: the scout's previewed plan shot at once; survey sheets of generated `WARP` lines cropped to the 3-D view
  with `w600 ?,w600,!` found every monster in 4 previews; `--timeline 8:15` for the door rising; real time did not
  hurt (126/126 from an empty cache).
- Friction: hand-computed `WARP` hex (y*32+x) gave a wrong spot once; a RAM search for the monster table failed
  (dropped); `--only` then a full `--verify` replays every shot twice.
- Proposed rule change: decimal warp (`WARPXY:x:y:F`) or arithmetic in macro arguments (backlog); skill note:
  in real-time games, a cropped survey with two `?` frames per spot finds monsters cheaply.
- Corrected: `l3_warp.sav` was not in the vault (the `l3` checkpoint needs it): pushed by the coordinator.
  Coordinator: cold verify start 41/41, main 85/85, lenses clean, all three sheets looked at. ~81 of 240 calls.
- Status: macro arithmetic -> backlog; survey lesson -> open lesson (first case); ladder after a warp -> playbook.

### 2026-11-25 - Doom (DOS registered 1.1, `start` and `main`)
- Task: capture `start` (honest) and `main` (Ultimate Doom mirror plus 1.1 differences), verify, publish, lenses.
- Worked: dplan spec -> `?`-frame preview -> dpick, 8-12 action lines per look; `bosskill.py` for real kills of
  barons, Cyberdemon and Spider; `?` after every token of a boss's last rounds finds the death frame without
  guessing waits; `preview --peek` gave health for the face fight.
- Friction: `preview --timeline` prints `--peek` only for the final frame; Cyberdemon fight stalled on pillars
  (added `bosskill.py --refill`, `--rounds`, line-of-sight wait); `help_keys` duplicated `readthis_help`, seen only
  at verify; three planned commits became two (bosses finished before weapons).
- Proposed rule change: backlog: `--timeline` prints `--peek` per frame; dos.md: 1.1 end-text timings and the E1M8
  teleporter walk; find death frames with `?` per token.
- Corrected: nothing wrong in the claims. Coordinator: cold verify start 30/30, main 64/64, lenses clean, both
  sheets looked at; weak frames `env_e3m1` (wall close-up) and `mon_spectre` (barely visible) put in "open".
  ~108 of 220 calls.
- Status: tool wish -> backlog; 1.1 timings are game facts -> playbook (already there); "`?` per token for death
  frames" -> open lesson (first case).

### 2026-11-25 - The Ultimate Doom (DOS 1.9, `main` follow-up: boss deaths and E2-E4 end texts)
- Task: kill the Cyberdemon and both Spider Masterminds for real and capture the E2-E4 end texts, after testing
  the coordinator's teleport-ghost hypothesis.
- Worked: thinker-list health, a whole-memory "what fell" diff, the rocket's stopping point, then the WAD lines
  there found the real cause in ~15 calls: the firing spot was inside a solid column (one-sided lines facing out,
  open-looking from inside). `dplan.autospot` spots with clipping back on: health dropped on the first BFG ball.
  `tools/bosskill.py`; `preview --timeline 16:250` for death, text and end picture on one sheet.
- Friction: `wadmap.py --at` reports the surrounding sector for a point inside a solid column; the previous run and
  the coordinator misread the muzzle bursts as a memory ghost; `dnav go` says "stuck" when the level has ended.
- Proposed rule change: dos.md: find where the projectile stopped and list the map lines before blaming memory;
  backlog: `wadmap --at` warns inside solid structure, `dnav go` stops on a state change.
- Corrected: the coordinator's hypothesis (teleport ghost) was wrong; the dos.md note it caused is rewritten.
  Coordinator: cold verify main 65/65, lenses clean, nine new frames looked at. 74 of 70 calls (slightly over).
- Status: dos.md note rewritten (platform fact); the open lesson "stop after two variants" now says to look for a
  position problem first; both tool wishes are game-specific (Doom tools): playbook open questions.

### 2026-11-25 - The Ultimate Doom (DOS 1.9, sets `start` and `main`)
- Task: `start` (33) and `main` (56: weapons, monsters, power-ups, bosses, faces, death, E1 end), lenses, playbook.
- Worked: a spec-to-plan generator (`tools/dplan.py`: teleport or walk to a spot, wait for a monster in line of
  sight, aim) plus `?` marks and a picker (`tools/dpick.py`) gave 8-12 action shots per sheet; the face-stage scan
  with `--peek` at `?` found a run through all five bands in two calls; every `@checkpoint` route reproduced first time.
- Friction: ~15 calls on boss kills that never took damage (E2M8, E3M8: health stayed 4000/3000, a poke to 40 did
  not help); the scout's TP recipe breaks missiles (one shot dropped); `dnav`'s memory scan returns ghost
  monsters; a multiprocessing pool around the emulator hung silently; the attract-demo trap also hits sub-menus.
- Proposed rule change: dos.md: teleport ghosts, test a projectile after a teleport, walk the last steps; skill
  step 4: a boss whose health does not move after visible hits: stop after two variants and report.
- Corrected: coordinator's reading of the boss failure: the bosses were shot from teleported spots and the health
  poke probably hit a ghost copy (the same scan returned ghosts); the barons, reached on foot, died normally. A
  follow-up walks to the bosses instead. Cold verify start 33/33, main 56/56; lenses clean; sheet looked at.
- Status: dos.md teleport note added (platform fact); "stop after two variants" -> open lesson in `feedback.md`.

### 2026-11-25 - Spear of Destiny (DOS, sets `start` and `main`)
- Task: `start` (24) and `main` (95) with the ending, face stages and lenses.
- Worked: the scout's plan and the Wolfenstein recipes carried over almost unchanged; a 20-line script found the
  Angel's hit points in one call (snapshot, fire, keep the words that keep falling); the whole ending followed with
  `?` marks in one preview; the copied fight scan gave the face-stage table in one background run.
- Friction: the hit-points address differs between `tedlevel` and DNEW+warp starts (actor order), one preview
  lost; a guessed end-page count typed a space into the name field (seen only on the sheet); the tall sheet
  (1600x4028) had to be cut to be looked at.
- Proposed rule change: skill step 4: find a boss's hit points by snapshot-fire-keep-falling, under the same boot
  route as the shots; backlog: paged set sheets.
- Corrected: none. Coordinator: cold verify 24/24 and 95/95, lenses clean, both halves of the sheet looked at
  (all five bosses, Spear taken, real face stages to death, full ending, high score as ryz). Pokes: Angel HP 64 then
  real fire, tally table, score (plausible). About 70 of 220 calls.
- Status: boss-HP search -> open lesson in `feedback.md`; paged sheets -> `docs/backlog.md`.

### 2026-11-25 - Wolfenstein 3D (DOS, `main` additions: difficulty faces, face stages, real victory)
- Task: the three other difficulty highlights, a real fight showing every status-bar face stage down to a real
  death, a real "You Win!" with totals.
- Worked: a headless fight scan (`tools/fightscan.py`: prefix, repeat a key cycle, log health per cycle) over 13
  timing variants, four at a time, found the one passing every face stage; one preview confirmed the frames.
  Searching memory for the known tally values found the per-floor record table (0x44C56) in one call.
- Friction: `--publish-only` kept old captions (recaption per id in a loop); `preview --peek` only after the last
  token (hence the scan script).
- Proposed rule change: backlog: `preview --peek` at every `?`, a `--cycle` fight-scan mode; `--publish-only`
  takes captions from the working shots.txt.
- Corrected: none. Coordinator: cold verify 80/80, lenses clean; the 16 new frames looked at, the captions with
  "red flash" / "gold flash" checked enlarged (damage tint and grin visible). Victory totals and score are poked
  (as asked: "cheat if necessary"); the fight itself has no god mode or pokes. 58 of 150 calls.
- Status: both second asks built 2026-11-25: `preview.py --peek` prints at every `?` mark, `shoot.py` syncs
  captions/categories from the set's shots.txt on every reindex (test added); `--cycle` mode -> backlog.

### 2026-11-25 - Wolfenstein 3D (DOS, sets `start` and `main`)
- Task: `start` (30) and `main` (64) verified from an empty cache and published, lenses written.
- Worked: preview with many `?` frames per route (`ctrl:4,?,...` for held fire) picked every action frame in about
  8 sheets with no `play.py` exploring; `wlmap.py --tp` and `--crop` found each boss and mutant spot without
  walking; shooting is fast (about a minute for 64).
- Friction: misread `wlmap.py --crop` columns twice (offsets from the crop's left edge); a teleported boss stays
  idle until shot (one batch lost); `--publish-only` kept old captions after shots.txt was edited
  (`play.py recaption --game` fixed it).
- Proposed rule change: `wlmap.py --near X,Y R` with absolute coordinates; dos.md: actors next to a teleported
  player may stay idle until damaged.
- Corrected: none. Coordinator: cold verify start 30/30, main 64/64; lenses clean; main sheet looked at (all six
  bosses, four weapons, high score as ryz, episode end, tally); `enemy_ss` checked enlarged: a blue SS is in frame.
  About 50 of 250 calls.
- Status: idle-boss recipe is a game fact (playbook "Recipes", already there); `wlmap --near` is game-specific
  (playbook open questions); `--publish-only` caption staleness -> `docs/backlog.md`.

### 2026-11-24 - Quake (DOS shareware 1.06, set `main`: weapons, armor, power-ups, action)
- Task: `main` with every weapon, the three armors, the four power-ups active, monster action (Shambler) and the
  must-haves.
- Worked: the level BSP (`tools/qpos.py`: hull fit, drop to floor, line of sight) plus a pokeable teleport put a
  monster in frame on most placements; large flat preview batches (up to 38 lines) in the background; teleporting
  onto real pickups avoided cheat messages.
- Friction: foreground Bash stops at 120 s (long preview/shoot moved to the background); `lenses.py` only reads
  the published set; a wrong RAM field in the playbook (armor) caught only by a check.
- Proposed rule change: dos.md "Real-time games": a spot finder from the level data before placing by hand;
  `lenses.py` on the work set.
- Corrected: none. Coordinator: cold verify 47/47, lenses clean, sheet looked at (weapons, armors, four tints,
  Shambler walk/charge/lightning, Chthon, gibs, game over). Shambler: reachable on Normal only in E1M8. Not shot:
  Zombie (too small), E1M7 ending, underwater. About 60 of 220 calls.
- Status: dos.md note added (platform fact); `lenses.py --work` built 2026-11-24 (second ask); spot finder in
  `docs/backlog.md`.

### 2026-11-23 - Quake (DOS shareware 1.06, set `start`)
- Task: `start` set from the scout's 34 lines; verify cold, publish, two milestone commits.
- Worked: the `at_checkpoint` fix made cold and warm runs identical (both verifies passed first time, no
  warming); `qstate.py --chain --png` gave position, yaw and frames for 8-10 steps per call; `preview.py` with
  several `?` marks per route answered six questions on one sheet.
- Friction: start ids repeating the category (`01_boot_command_line`) and no tool flagging it; 3D map geometry
  only through hand-written readers, walking exploration costs many calls (no floor heights or reachability
  without a BSP tool).
- Proposed rule change: `shoot.py` warns in `start` when a step begins with its category; backlog: a per-engine
  map reader (entities plus brush boxes) as the first step for 3D games.
- Corrected: none. Coordinator: cold verify 35/35; lenses clean; sheet looked at. Not reached: Nailgun pickup,
  first secret (dead ends in the playbook). 46 of 150 calls.
- Status: repeat-category warning built 2026-11-23 (second case after Might and Magic II DOS; new ids only,
  test added); map-reader wish in `docs/backlog.md`.
### 2026-11-22 - Wasteland (C64), sides 2-4
- Task: add the locations on disk sides 2-4 (Quartz, Needles, Las Vegas, Guardian Citadel, Darwin, Sleeper Base,
  Base Cochise) to `main`, plus the disk prompts and the lenses.
- Worked: survey by preview: a script writes one plan line per event square of a town map from a RAM dump, one
  `preview.py --crop` sheet shows the whole town (four towns in four calls); the warp by poking all position copies
  at once, self-modifying code operands included (~10 calls).
- Friction: reading big preview sheets costs per call; bare `sleep` blocked, waiting on a background verify needed
  a `timeout bash -c 'until grep ...'` loop; world tile values are event indexes, not location ids (wrong town
  base addresses at first).
- Proposed rule change: skill step 2: survey event squares as one cropped preview before exploring by hand;
  shared `tools/eventsurvey.py` (map base, width, open values).
- Corrected: coordinator verify from an empty cache 124/124, both sheets looked at; saves 03_quartz and 04_cochise
  pushed to the vault (not loaded by the agent). Sleeper Base / Base Cochise names inferred from content (not shown
  in game), recorded in "open". Survey lesson was a second case (Might and Magic I DOS): promoted into skill.md
  step 2, line removed from feedback.md. Tool wish: "Asked" raised on the shared survey row in the backlog.
- Status: promoted 2026-11-22 (survey first); backlog (eventsurvey)
### 2026-11-22 - Dragonflight (Amiga) round 4
- Task: Dragonflight Amiga capture round 4: shops (buy, sell) and potion mixing appended to `main`, lenses.
- Worked: reading code from a chip dump from the message index (count strings from the start of the message
  bank, search `move.w #idx`) led to the door lookup, the shop loop and the mix screen; the click-zone routine
  (5EA0) explained three rounds of failed list clicks; preview batches of 4-11 lines found the mixing sequence
  and nine recipes in about 6 looks.
- Friction: a poked pointer plus `at.py` (calibrated on icons) mapped list zones wrongly; two rounds blamed
  "only slot +F4 takes clicks"; a caption ("the mix is drunk") was written from the keys sent and was wrong
  until a recipe batch exposed it (retaken).
- Proposed rule change: emulator README (mouse games): when clicks on a list do nothing, read the game's
  click-zone routine before trying more positions. Lesson: a drink/use/select shot on a list line: check
  which item the line holds after the list re-sorts before writing the caption.
- Corrected: coordinator verify 113/113 and 24/24 from an empty cache; save 04_drombul pushed.
- Status: click-zone rule -> docs/emulator/README.md (applies to every mouse game); caption lesson is the
  second case of "caption from the frame, not the keys" (Ultima II 2026-11-19) -> promoted into skill.md.
### 2026-11-22 - Ultima I (DOS) set start
- Task: Ultima I DOS, set `start`, the early game played honestly to the first save (52 shots).
- Worked: a walker planning a path around the people (read from RAM), a few steps per `play.py do`, crossed
  castle and town at about one call per destination; a path search on MAP.BIN did the same outdoors; a
  checkpoint before each fight plus `goto` and the exact number of blows kept routes free of extra turns;
  `ROUTE,a,!` caught "Killed!" before the monster's answer scrolled it away.
- Friction: the walker's `play.py peek` calls count toward `call=` (~5x the agent's own calls); extra blows
  after a kill needed a `goto` (undo is one level).
- Proposed rule change: skill.md line for top-down `start` sets: walk with a path-search helper instead of
  position pokes; checkpoint before each fight, replay the exact blows. Backlog: peek counts toward `call=`.
- Corrected: none; sheet checked by the coordinator. Wrote games/dos/ultima/tools/walk.py (per game: the shared
  walk tool is on the backlog, now asked four times).
- Status: promoted 2026-11-22 (walk-helper lesson, three start-set runs: skill.md); backlog (walk tool, peek count).

### 2026-11-22 - Ultima III (DOS) set start
- Task: capture the Ultima III DOS `start` set (60 shots, honest play to the first Quit & Save).
- Worked: a BFS path script over the town file (moves joined by `w20`) gave walking routes in one call; a
  headless script passing turns and reading the object table found an honest first fight (eight wait variants
  in parallel, no pokes); branch shots built by splitting checkpoint routes at `,settle,` reproduced first try.
- Friction: renumbering ids after dropping shots made `shoot.py --prune` delete every renamed shot, so the
  whole set was reshot (the capture guide says renumbered files are renamed on the next run; they were not);
  the shop exit key was missing from the playbook (~4 calls).
- Proposed rule change: `shoot.py SLUG start --renumber` (rewrite `NN_` ids in play order, rename files
  instead of pruning); in `docs/emulator/README.md`: scan turn variants headless for honest fights on maps
  with wandering monsters.
- Corrected: none; four shots checked against captions by the coordinator. 60/60 verified by the agent,
  cachecheck 44/44.
- Status: backlog (renumber; walk/path tool third ask); headless fight scan logged (open lesson).

### 2026-11-22 - Ultima II (DOS) set start
- Task: Ultima II DOS set `start`, honest play from creation to the first Q save (48 shots).
- Worked: a short breadth-first search over the map bytes told at once which places are reachable on foot and
  gave exact key lists; walking them produced a real first fight with no setup. Previewing shop/talk lines in
  batches and checking merchant squares with `u2objs.py` fixed every failed Transact in one round.
- Friction: preview and the play session disagreed about the fight until the agent saw that settles between
  calls had moved the RNG (fight shots built in preview from a clean route); wandering merchants made each
  Transact timing-dependent; one key dropped during an automatic PASS on a long walk.
- Proposed rule change: a shared `tools/path.py SLUG MAP FROM TO` (map bytes + walkable tiles from game.json)
  for reachability and key routes on top-down maps.
- Corrected: none; sheet checked by the coordinator (48 shots in play order). Lord British's healing not
  reachable on foot (castle on an island), recorded in game.json "open".
- Status: backlog (walk/path tool, second ask: `docs/backlog.md`); RNG-moved-by-settles lesson logged.

### 2026-11-22 - Dragonflight (Amiga) round 3
- Task: Dragonflight Amiga capture round 3 (dungeon, Great Map, magic/potions) appended to `main`.
- Worked: rendering the suspected land grid as an image showed the whole world and its place icons in one
  look; one preview batch of Search+Enter per icon found two temples, two towns and the dungeon; a short
  disassembly (`moveq #msg` of a message index, then branches) answered "how to drink a potion" in ~5 calls
  after ~10 calls of UI guessing.
- Friction: `dis68k.py` treats an Amiga dump as Mega Drive (`--xref` maps to FF....); `play.py dump` writes
  JSON, not binary; preview label bars misled y offsets once; a black dungeon view looked like a disk hang.
- Proposed rule change: emulator README: a first-person view that stays black: try a click or a light
  before suspecting a load hang. Backlog: `dis68k.py` for Amiga dumps; `play.py dump --bin`.
- Corrected: the report called the red symbol after "Potion" a stray glyph from a poked suffix 00; the item
  names in RAM are "Potion " + character 88-91 (the game's marks), the suffix changes nothing: shots kept,
  playbook corrected. Coordinator verify 93/93 and 24/24 from an empty cache; save 03_dungeon pushed.
- Status: darkness lesson -> open lesson in feedback.md; two tool wishes -> backlog.

### 2026-11-22 - Dragonflight (Amiga) round 2
- Task: Dragonflight Amiga round 2: combat, magic and other systems, appended to `main`.
- Worked: `preview.py` with `?` frames and sheets to compare restore points; a flat route against chained
  routes isolated the restore problem in about 6 calls; poking the opponent kind/count during the load gave
  every monster picture; `--only` batches.
- Friction: the checkpoint cache is keyed by the expanded flat route, so a checkpoint rewritten from
  `@world,...` to the same tokens from power-on silently reused the state built through restores (file deleted
  by hand); a restore before a disk load changed what the load did, unflagged; ~30 calls hunting opponent HP.
- Proposed rule change: amiga.md: a state restored before a disk load can make the load fail; build such a
  checkpoint flat from power-on and checkpoint only after the load. Tool wish: cache key includes the build
  path (chained or flat).
- Corrected: coordinator verified 58 shots from an empty cache (result in progress log); pushed save 02_armed.
- Status: amiga.md note added (platform fact); cache key wish built 2026-11-22 (parent in the key).

### 2026-11-22 - Dragonflight (Amiga)
- Task: capture the Dragonflight (Amiga) start and main sets with the three lenses; find fights, shops,
  dungeon and magic.
- Worked: a random-walk script comparing part of the screen with the normal panel found the first encounter
  in one run; RAM string dumps (items, monsters, spells, shops) gave the content lens and item indexes; preview
  batches covered 12 unknown commands in one look.
- Friction: restores not exact on this core, so pictures depended on the order the checkpoint cache was built:
  four-job verifies from an empty cache disagreed, only `--jobs 1` full runs were stable (~30 calls); combat
  frames (Disk A load) never reproduced; watches printed byte-swapped on the Amiga; `play.py checkpoint` writes
  checkpoints.txt lines silently.
- Proposed rule change: Amiga sets shot and verified as full `--jobs 1` runs from an empty cache; tool wish:
  build every checkpoint as a flat replay from power-on where restores are not exact.
- Corrected: cause found in `tools/emu.py` `at_checkpoint`: on a cache miss it returned the machine that had
  just built the checkpoint, on a hit a machine loaded from the file; on an inexact platform the two go on
  differently. Fixed 2026-11-22: a miss now saves, then continues from the loaded file, so build order and
  `--jobs` no longer matter (verify result in the progress log). Watches: `Amiga.ENDIAN = "be"` was missing,
  added. The proposed `--jobs 1` rule is not needed after the fix.
- Status: tool wishes built (at_checkpoint reload, Amiga byte order); `play.py checkpoint` silence -> logged.

### 2026-11-22 - Wasteland (C64)
- Task: publish the Wasteland C64 `start` and `main` sets with the three lens documents.
- Worked: zero-page map size ($55/$56 = 64x64) led to the world map byte grid at $3C00 in about 5 calls; a search
  over it found the route to Highpool the scout missed. `--timeline` batch found the honest first fight in one call.
- Friction: C64 `play.py export` writes to `rom/saves/` (whole images), unclear whether owner milestone saves are
  committed; a repeated combat macro goes out of step as rangers fall (game over needs a poke, not input); the
  scout's `shots.txt` at the game root duplicates `shots/main/shots.txt` and goes stale.
- Proposed rule change: docs/emulator/README.md RAM: look for a byte grid of a top-down map's size before walking.
- Corrected: coordinator verify from an empty cache 49/49 and 62/62, both sheets looked at. README rule added
  (RAM, item 3). Save 02_highpool pushed to the vault (C64 saves are game data: vault, README row in saves/ only,
  as c64.md says). shots.txt duplication -> backlog. No state divergence seen (the scout's claim stays unconfirmed).
- Status: logged (README rule; backlog row)
### 2026-11-21 - Phantasie (C64)
- Task: capture the Phantasie (C64) start and main sets, write the lenses, update the playbook.
- Worked: decoding the BASIC variable table (VARTAB at 2D/2E) found position, party and combat state at once after
  per-byte RAM searches found nothing; float pokes gave a clean warp; a background walk script stopping on a map
  change found encounters without looking at frames; `--timeline` previews picked combat message frames.
- Friction: routes need `settle` after every menu key (presses during busy BASIC are dropped; same keys as separate
  `play.py` calls worked), ~15 calls to diagnose; first press after a message only clears it; `find` cannot find
  BASIC floats.
- Proposed rule change: c64.md note on BASIC games (variable table, floats); backlog `tools/c64vars.py`.
- Corrected: coordinator cold verify 39/39 and 77/77, lenses clean, contact sheet checked.
- Status: logged (platform fact -> c64.md; tool wish -> backlog)

### 2026-11-21 - The Bard's Tale III (Apple II), sequences
- Task: seq-dungeon-walk (29) and seq-automap (18), honest walks on UnterBrae 1-2 (owner: dungeon walk, more
  automap).
- Worked: scan.py on both levels plus a tiled crop of the message windows gave every stairs, message and fight
  square in one look; BFS over the decoded map planned the routes (tools/mazeroute.py); a per-step fight-free
  wait search (tools/safewalk.py) replaced trial previews; both sets in ~60 calls.
- Friction: doors need `k` (playbook said buildings only); scan.py's "name plate" rows were the roster, so the
  fight check missed fights until moved to rows 98-110; lenses.py does not take a whole seq set named in a row;
  the Mage Flame ran out mid-sequence without warning.
- Proposed rule change: README "Two loops": per-step wait search for fight-free walks; backlog: shared safewalk,
  lenses.py accepting `seq-NAME`.
- Corrected: coordinator deleted the cache and reran --verify: 29/29, 18/18; automap strip checked (the map
  grows modestly: small window, walls and doors only). No clips (the game redraws each step at once).
- Status: fight-free walk lesson -> feedback.md (open); safewalk -> backlog row "Shared module" Asked 8;
  lenses seq row -> backlog; logged.

### 2026-11-21 - The Bard's Tale III (Apple II)
- Task: capture `main` (110) and `start` (54) sets, 58 level maps, three lenses.
- Worked: preview batches (25 lit dungeon lines on one sheet showed which levels arrive in a fight, dark or on a
  prompt); start-set lines built from prefixes of the checkpoint routes by a script; scan.py found Tarjan on his
  6x6 level in one run; hirestext.py: two `learn` calls read message windows with few `?` (party roster
  unreadable).
- Friction: `preview.py --text` printed the text page until font.json existed; no monster group counts found
  for a won fight or the ending (~25 calls on fights that did not end); tall contact sheets downscale in Read.
- Proposed rule change: README: find the monster group record before playing rounds for a won fight or ending
  (~10 calls); backlog: contact sheet with 6 columns of half-size tiles for sets over 60 shots.
- Corrected: coordinator deleted the cache and reran --verify: start 54/54, main 110/110; sheet 2 checked.
  Level maps: wall decoding checked only against the catacombs automap (doubtful on UnterBrae 4, Sceadu).
- Status: group-record lesson promoted 2026-11-21 into skill.md step 4 (second case: Might and Magic II Apple
  II, Sheltem); contact-sheet wish -> backlog; logged.

### 2026-11-21 - Beyond Zork (DOS, palette 6 retake and Frotz shots)
- Task: retake main (88) and start (34) in COLOR palette 6 (owner's choice) and add Frotz comparison shots.
- Worked: a memory diff over repeated `color` commands plus the published ZIL source found the colour globals in 3
  calls; two pokes in BOOT (`GREYPC` interpreter defaults, `GREY` game globals) give grey from the first prompt;
  recolouring the old PNGs and comparing proved 122/122 routes unchanged; one preview sheet for 12 Frotz candidates.
- Friction: scripts get the game from `emu.Game(name)`, not `find_game`; the set index has no notes field (note
  went to a `#` line in shots.txt); plain `sleep` blocked (until-loop on a done file worked).
- Proposed rule change: README "RAM": for a restyle that must not change routes, copy the published PNGs first and
  compare each retake through a colour map; backlog: `shoot.py --verify --published --map OLD=NEW`, a notes field
  in the set index.
- Corrected: none. Coordinator: cold verify start 34/34, main 100/100; lenses clean; sheet looked at (grey except
  the palette and Frotz shots); four moors/shop shots compared with d8587ce0 through a colour map: consistent.
  About 50 of 180 calls.
- Status: restyle check -> open lesson in `feedback.md`; both tool wishes -> `docs/backlog.md`.

### 2026-11-21 - Beyond Zork (DOS, first text adventure)
- Task: sets `main` (87) and `start` (34) with the three lenses, from the scout's chain.
- Worked: `preview.py` sheets of 9-12 exploration routes explored an unknown text adventure (one look per 12
  commands) far better than `play.py` steps; the scout's chain and plan lines used as they were; `find "new == 6"`
  after a sale found the money at once.
- Friction: `play.py` restarts `call=N` with every `start` (no budget count across sessions); `gamestable.py`
  writes outside the game folder; `unsnap` also removes the line from the working `shots.txt`; routes differing
  only in typed commands change random layouts and scroll words (captions from the frame); "NOT settled" on every
  line from the blinking cursor buries real warnings.
- Proposed rule change: skill step 8: leave `gamestable.py` to the coordinator; dos.md: Z-machine object data
  stays big-endian.
- Corrected: no separate first-half commit (main shot in one batch): accepted. Coordinator re-verified from an
  empty cache: start 34/34, main 87/87; lenses clean; main sheet looked at (variety, deaths, shop, options, Frotz
  comparison). About 95 of 280 calls used.
- Status: gamestable rule promoted into skill.md 2026-11-21 (second case: the scout skill already has it); dos.md
  note extended; the settle noise is now a second case -> backlog row; `call=N` across sessions and `unsnap`
  editing shots.txt logged.

### 2026-11-21 - The Bard's Tale (Apple II)
- Task: capture `main` and `start` sets, lenses and dungeon maps for Bard's Tale (Apple II), including the open
  level warp and Mangar's Tower.
- Worked: `dis6502.py --route` plus a byte-pattern search over live memory found the level-change code in ~6
  calls; the warp opened every level, the final boss and the ending. `preview.py --crop` over the message
  window (38 special squares on one sheet) found Kylearan, Mangar and the riddles in one call. Varying the wait
  before a forced fight gave a different monster group each time (cheap portrait gallery).
- Friction: `play.py text` useless on Apple II hi-res screens (every message read from a picture); forced-fight
  flags are cleared on use, so the first map dumps lost the arrival square's flag; one wrong LV argument.
- Proposed rule change: README RAM: one-time square flags are cleared as they fire; dump before stepping on
  the arrival square or patch out the write-back.
- Corrected: coordinator deleted the cache and reran --verify: start 45/45, main 132/132; sheet 2 and the
  Mangar level 5 map checked. No honest won fight in main (ending by group-count poke, captioned).
- Status: one-time flags -> docs/emulator/README.md; hi-res text reader -> backlog (asked twice, with the
  Might and Magic II scout's text-page friction); logged.

### 2026-11-20 - Might and Magic II (Apple II), automap
- Task: add the Cartographer automap to the main set: one map partly walked, filled maps (Middlegate, C2, cavern).
- Worked: snapshotting 10000-1FFFF and 20000-2FFFF with peek and diffing around one step found the visited bits
  in auxiliary RAM in ~3 calls; a 256-byte block with walls on every edge found the wall map at once; a walker on
  emu.start/emu.play checking each step against the position byte gave a reproducible honest walk in one call.
- Friction: play.py find/dump/diff did not cover aux RAM or the language card (own peek-dump diff); a poke into
  page 2 looked ineffective because `m` rebuilds it (3 calls); shoot.py reports "NOT settled" for every shot of
  this game (all screens animate).
- Proposed rule change: apple2.md Memory: diff 10000-1FFFF too; raise the find/diff backlog row.
- Corrected: coordinator reran --verify --only on the 4 new ids from an empty cache (4/4), looked at all four
  maps; ran gamestable.py (README/status were stale after the game.json change).
- Status: find/dump/diff range asked twice -> built 2026-11-20 (Apple II SEARCH = mapped 48K + aux + language
  card; apple2.md updated, backlog row moved to done); "NOT settled" noise logged.

### 2026-11-20 - Might and Magic II (Apple II)
- Task: capture `main` and `start` for Might and Magic II (Apple II), solve the year variable, try the Sheltem fight.
- Worked: converting the DOS set's routes with a script gave ~150 working Apple II routes in three preview
  sheets; DOS event squares and start-set walking keys transfer one to one; `?` frames and `--timeline` found
  combat and victory frames; diffing a counter the game advances (the day, by resting) led to the century byte.
- Friction: `play.py dump`/`diff` cover only 0000-BFFF on the Apple II while this game keeps its state in the
  language card (own 192K dump script); encounter pictures load ~600 frames after "Encounter!"; a `freeze`
  cannot undo a condition set before it started.
- Proposed rule change: apple2.md: search all of 0-2FFFF (state in the language card), tool wish for
  find/dump/diff there; skill step 2: convert a captured port's routes with a script and preview in bulk.
- Corrected: coordinator deleted the cache and reran --verify: start 45/45, main 216/216; one caption over 80
  characters (gameplay_luck_plaque) shortened with recaption and republished; sheet 3 checked (Year= shows 900
  on some year-800 shots: the display quirk is in findings.md).
- Status: port-route conversion promoted 2026-11-20 into skill.md step 2 (second case: Might and Magic I Apple
  II replayed the DOS routes); language card note -> apple2.md; find/dump/diff range -> backlog; encounter
  load time already in the game's playbook.

### 2026-11-20 - Might and Magic II (DOS, set `start`)
- Task: set `start` for an honest new party from power-on to the first inn sign-in.
- Worked: decoding the area's wall map early (one dump, 161D6) plus a small BFS gave every walking route and
  showed the dispatch's (8,1) fight is walled in; a scripted walker stopping on a monster-record change found the
  first encounter in a few calls; logging both sides' HP per round picked fight frames, `preview.py` fixed them.
- Friction: the dispatch assumed the (8,1) fight was walkable and a purchase possible (walled in; 0 gold for all
  six), ~15 calls; `rm -f $W/*.png` blocked (`shoot.py --prune` is the tool); ids repeating the category
  (`01_boot_nwc_logo`) cost a rename pass; `play.py peek` per record costs one call each.
- Proposed rule change: guide/`shoot.py` warn when a start id repeats the category; coordinator: check starting
  gold and reachability of the first fight before dispatching a start set; backlog `tools/walk.py SLUG FROM TO`
  building walking routes from a wall-map decoder in `game.json`.
- Corrected: one commit instead of the two asked for (whole route verified in one pass): accepted. Coordinator
  re-verified `start` from an empty cache: 52/52 (104 s); sheet and battle captions checked against the frames.
  The repeat-category warning not built: the guide already accepts such ids and 20 published start shots in four
  games use them, so it would be noise.
- Status: coordinator lesson in `skills/coordinator/feedback.md` (open); walk.py in `docs/backlog.md`; id
  repeat logged.

### 2026-11-20 - Wizardry II (Apple II)
- Task: capture `start` (35) and `main` (229) for apple2/wizardry-2, plus the three lens documents.
- Worked: preview.py batches without a play.py session; `--text` captions for town screens; cropped
  `--timeline` sheets with `--page 90` found every timed battle, chest and guardian message; a montage script
  checked 58 new shots at once (caught captions where monsters struck first); a door-kick route generator from
  the decoded map (tools/doors.py) gave 13 encounters in two previews.
- Friction: captions edited in the work shots.txt do not reach index.json; --verify/--publish-only keep the old
  caption (second pass with recaption, one commit with long captions); preview --set does not flag identical
  frames inside an unshot plan.
- Proposed rule change: backlog: shoot.py takes captions/categories from the work shots.txt or warns; apple2 /
  Wizardry playbooks: after a poke warp the wireframe view is stale until a turn (`l,w200,r,w200`).
- Corrected: coordinator deleted the cache and reran --verify: start 35/35, main 229/229; sheet 3 checked.
- Status: caption sync and identical-frame flag -> backlog; stale view -> already in the game's playbook (Read
  first, Shortcuts WARP row); logged.

### 2026-11-20 - Sword of Vermilion (Mega Drive, run 4: town talk, encounters with map)
- Task: outdoor talk shots with the hero and speaker side by side mid-screen (owner's Stow example) and overworld
  encounters with the full area map in the panel (owner's example).
- Worked: line text -> ROM pointer -> Stow's line selector named the raid flag (FFC75C); NPC table FFD0E0 + n*0x40
  and the collision grid FF2000 (found via dis68k from FFC606) gave a BFS planner (tools/npcs.py --plan); one
  preview of 23 routes gave 14 usable talks; panels chosen at an Aries arrival show map and stats without walking.
- Friction: a `cat >` without heredoc hung ~10 calls; the Aries list ignores 8-frame taps and lands a row lower
  from a checkpoint than in a flat route (fixed by checking FFC40C); EXP above the threshold opened a level-up
  window (poke the whole stat block); `set:...:bcd` defaults to little-endian.
- Proposed rule change: README RAM section: NPC table + collision grid early, per-game talk planner; check
  menu-driven warps by RAM index.
- Corrected: none; coordinator re-verified main from an empty cache: 136/136; talk and encounter shots checked on
  a sheet (talk_stow_old_man matches the owner's example).
- Status: both lessons open in feedback.md; `set:bcd` byte order on big-endian platforms: backlog.

### 2026-11-20 - Sword of Vermilion (Mega Drive, run 3: bosses and ending)
- Task: first boss and the ending found through the code with dis68k, captured in main plus seq-boss and seq-ending.
- Worked: dis68k --xref plus a ROM search for 4-byte pointers found both triggers in ~15 calls (ending text ->
  state dispatcher FFC400 = 0x12; battle flag -> field loop boss request FFC8NN/FFC817); one preview --timeline
  sheet each for ending and boss intro/defeat; all 14 boss indices on one preview sheet.
- Friction: `--xref C400` gave an unrelated hit (needed FFC400); the dispatch's text address was 4 bytes early
  (0x17722 vs 0x17726); `play.py find` twice without play in between gives 0 candidates without a hint;
  preview --timeline applies to every -r route.
- Proposed rule change: (1) dis68k: 4-digit addresses as FFxxxx, hint when an address points inside an
  instruction/string; (2) md.md: recipe for finding what starts a scene; (3) playbook facts (written).
- Corrected: none; coordinator re-verified from an empty cache: main 113/113, seq-boss 14/14, seq-ending 12/12;
  boss and ending frames checked on a sheet. Bosses and ending are poked; boss 0 is not confirmed as the first
  met in play.
- Status: (1) 4-digit form built 2026-11-20, inside-instruction hint not built (backlog); (2) logged in md.md;
  (3) logged. find/timeline friction: backlog.

### 2026-11-20 - Sword of Vermilion (Mega Drive, run 2: area maps, presentations)
- Task: extend main with presentations and area maps; republish, lenses, playbook.
- Worked: preview --timeline found intro, prologue, Aries and battle-start frames in a few looks; RAM diff around
  the mirror found the map flags in 2 calls; searching the ROM for 4-byte pointers to a dialogue line found the
  town's (line table, flag) list and the story flags without a disassembler; RAM compared across 3 battle
  checkpoints gave the encounter-type byte.
- Friction: no 68000 disassembler (boss and ending triggers unreached; capstone install refused); preview --out
  with a path doubled it; --peek wanted a decimal length; wandering NPCs cost ~15 calls.
- Proposed rule change: (1) backlog: tools/dis68k.py; (2) fix preview --out and hex --peek; (3) md.md: a
  mode-like byte can be an ignored status copy.
- Corrected: none; coordinator re-verified from an empty cache: main 96/96, seq-aries 7/7; map shots checked on a
  sheet. Note: seq-aries 04_warp_clip.png equals 05_arrival (the warp is only in the GIF).
- Status: (1) backlog; (2) fixed 2026-11-20; (3) logged in md.md.

### 2026-11-20 - Sword of Vermilion (Mega Drive)
- Task: capture and publish `main` and `start` of Sword of Vermilion (md) with the three lenses.
- Worked: preview.py with `?` markers gave whole dialogue/menu sequences on one sheet; the map as a 48x32 byte
  window in RAM and a BFS walker (battles fought with HP frozen) reached Parma and two caves without frames;
  item/spell lists found by diffing around one purchase.
- Friction: cursor moves after `c,w60` dropped in preview/shoot but not in play.py (settles between calls);
  the walker lost its place when the map window re-centred; town interiors have no readable map; enemies can
  push the prince off the edge (battle ends as an escape). Playbook "Read first" 61 lines (limit 60).
- Proposed rule change: (1) README "Two loops": routes copied from play.py need `settle` where calls were split;
  (2) md.md: maps as byte grids in work RAM.
- Corrected: none; coordinator re-verified from an empty cache: main 65/65, start 35/35; sheets checked.
- Status: (1) promoted 2026-11-20 into docs/emulator/README.md (second case: the scout's round-1 friction);
  (2) logged in md.md.

### 2026-11-20 - owner's rule: start sets in sequential order
- Task: owner's request, not an agent run.
- Worked: Dungeon Master's `start` set already used numbered ids (`01_crack_note` ...) in play order.
- Friction: Apple II Wizardry's `start` set has unnumbered ids, and its list and `index.md` are not in play
  order (Tavern A)dd after the roster, a chest before the first shop), so the set is hard to follow.
- Proposed rule change: `start` ids numbered `01_<step>` ... in play order, `shots.txt` in that order.
- Corrected: -
- Status: promoted 2026-11-20 (owner's rule; `docs/capture-guide.md` "Sets", skill step "Standard environment shots").
  Same day, owner's follow-up: in `start` sets the number goes before the category in the file name
  (`tools/shoot.py` `stem()`); both existing `start` sets renamed.

### 2026-11-20 - Dungeon Master (Amiga)
- Task: Dungeon Master (Amiga v3.60) sets `main` (to the ending) and `start`, three lenses, from the scout's playbook.
- Worked: reading the whole dungeon from RAM once (map descriptors, squares, thing tables) gave stairs, monsters and
  walls for every level; the level warp is "poke onto a down staircase and turn"; generated viewing positions gave
  22 creature kinds in one preview batch; a parallel previewer (4 routes, tiled at native size) and a timeline tool
  (route plus N times a step, tiled) found every frame (damage starbursts, ending messages); poking map squares
  into walls in the same frame as the click made the scripted ending (FUSE) possible.
- Friction: (1) the scout's same-level warp poked the facing byte, which with champions in the party leaves their
  formation cells unrotated and the fighters' blows never land (about 15 calls to diagnose); (2) previewing with
  `emu.play` needs `E.expand(g, E.split(...))` for macros; (3) the PUAE core printed `retro_vfs_file_open_impl`
  lines on every state load; (4) the cold verify of 148 shots took about 35 minutes.
- Proposed rule change: (a) docs/emulator/README.md, RAM: in party games never poke the facing byte, move by
  position pokes plus the game's own turns; (b) a shared `tools/preview.py` (parallel previews tiled at native
  size, timeline mode); (c) silence the core's VFS log.
- Corrected: coordinator checked the commits (game folder only), counts (main 111, start 37), lenses (clean), the
  contact sheets, and re-verified `ending_grey_lord` and `start/37_saved` from an empty cache (both reproduce).
  (c) fixed: two leftover debug printfs in the core's libretro-common VFS removed in `tools/puae-debug.patch`.
- Status: (a) open (first time seen; promote on a second case or the owner's word); (b) open (also asked for by
  earlier runs as cachecheck/screen tools); (c) done 2026-11-20.

### 2026-11-19 - Wizardry I (Apple II)
- Task: set `main` for Apple II Wizardry I from the title to the ending with three lenses: 291 shots, cold verify
  298/298 before seven duplicates were dropped, published, commit c846278 pushed.
- Worked: no interactive session at all. Plan files in shots.txt format, previewed four at a time by a small
  wrapper that plays each line exactly as `shoot.py` does and prints the 40x24 text screen, so about 120
  text-screen shots were captioned from text without opening a picture. Timelines (route + N x `w80`, tiled)
  found every battle, chest and temple message. Rebuilding all 25 checkpoints in parallel first took about 7
  minutes.
- Friction: (1) a checkpoint route is flattened and replayed from power-on, so each of 25 checkpoints costs a full
  boot and the serial cold verify took 30 minutes; (2) the `--frames K` count of `try.py` includes the trailing
  `!`, so every timeline was read one step early and 42 shots were reshot; (3) `w100*26` is one token, not 26;
  (4) duplicates surface only in the final verify, and after `unsnap` `--publish-only` ran on a set that differed
  from the verified one; (5) milestone commits were skipped to save time that was not short; (6) the skill's
  commit recipe says `git pull --rebase`, which the dispatch forbade and the permission system refused.
- Proposed rule change: skill step 3: replace `git pull --rebase` with a plain push and retry when the dispatch
  forbids rebasing. Emulator guide: "frame k of a timeline = `w(step*k)`; check one message shot before writing
  forty", and "Apple II Wizardry: doors need K, the temple needs the patient out of the party". Tool wishes: a
  duplicate check in `shoot.py --only`, and a shared previewer with a text-screen option for Apple II.
- Corrected: coordinator re-verified the 291 published shots, ran the lens check (clean) and read the one caption
  the agent flagged as unreadable (`gameplay_elevator_f2`: buttons A through D). One commit instead of
  milestone commits; no shared file changed for the proposals: the owner halted the queue after this run.
- Status: open

### 2026-11-19 - Phantasy Star (Master System, US/EU), part 2
- Task: rest of the game, a battles set, four dungeon sequences: main 109, battles 12, seq-dungeon-walk/turn/
  stairs/door 6/6/4/4, commit 32802e3; ending not reached (Dark Falz trigger not found).
- Worked: decoding the ROM's own tables (entrances, town buildings/people, dungeon events, monsters, text) made
  every place reachable from @start; writing the game state byte C202 gave clean warps and battles; a small
  preview harness (~0.1 s per route) before `shoot.py --only`.
- Friction: ending trigger and event-scene cursor timing (Odin's cure) cost many calls without result; a warped
  overworld still counts as a town for vehicles; no Z80 disassembler; full-page fetches of walkthrough hosts fail.
- Proposed rule change: (1) emulator README RAM section: find the game's main state byte and write its
  "enter map"/"start battle" values for clean warps; (2) tools: a Z80 disassembler like dis6502.py.
- Corrected: coordinator re-ran all six sets from an empty cache: 141/141; lenses clean; sheets looked at.
  The battles set is mostly forced encounters on one field background (Lassic and Dark Falz included, captioned
  honestly), weaker than the dispatch asked for real boss rooms; retakes listed by the agent.
- Status: (1) logged; (2) open tool wish.

### 2026-11-19 - Phantasy Star (Master System, US/EU), early game
- Task: early part of the main set: 53 shots (title, intro, Camineet, shops, church, menus, items, overworld,
  battles with EXP/level-up/chests, lit cave with clips and a chest, death and game over, continue), 53/53 from
  an empty cache, three lenses for the early game, commit 75ae7b7.
- Worked: shooting the scout's planned lines first, then fixing what the sheet showed; `play.py sample` for
  flash/typing frames; a RAM dump in first person showed the 16x16 floor map (CB00) in two calls.
- Friction: `record` refuses after `sample` (stale screen); ~12 calls lost on how to talk to townspeople (no
  source reachable); the playbook's town-poke note read as a warp, it is not.
- Proposed rule change: (1) emulator README: in first-person views dump RAM once and look for a 16x16 block
  with few distinct values (the floor map); (2) tools: `sample` should not mark the screen stale, or `record`
  should take leading tokens.
- Corrected: coordinator re-ran `shoot.py sms/phantasy-star main --verify` from an empty cache: 53/53; sheet
  looked at, all frames as captioned (intro_nero_dying is one page of a longer speech).
- Status: (1) logged (first report); (2) open tool wish.

### 2026-11-19 - Ultima III (DOS) set main
- Task: set `main` from power-on to the ending with three lenses: 260 shots, 260/260 from an empty cache,
  published and pushed (c835148, 9a54149).
- Worked: a simulator of the random generator (`u3rng.py`) found the state for every chest, trap and steal
  outcome in one try; a monster-placement macro (`MON`) gave all nine combat fields; `play.py sample
  "space,w90" N` with a crop of the message area found the rare combat lines; cold verify of 260 shots took a
  few minutes.
- Friction: a poke before a waiting prompt does not survive the idle loop, which rolls every frame (one shot
  lost); the scout's `SHIP` note was wrong (a calm blocks frigates too); `DNG` needs a two-digit facing;
  `recaption` updates the work `shots.txt` but not the game's copy; background waits hit the shell's sleep
  and timeout rules. Not captured: Ready refused in combat, Surmandum failing into ashes, lava damage without
  the Mark of Fire, the Shrine of Strength (same picture as Intelligence), the wandering jester, starvation
  and poison damage per turn.
- Proposed rule change: emulator guide: write a simulator of the generator and poke right before the deciding
  key, not before a waiting prompt; skill step 7: copy the work list to the game's `shots.txt` before the final
  verify.
- Corrected: coordinator cold `--verify` 260/260, lenses clean (189 / 100 / 115), sheets looked at.
- Status: random-state rule promoted 2026-11-19 into docs/emulator/README.md (third report: Ultima I, II, III);
  `recaption` and the game's shots.txt: open tool wish.

### 2026-11-19 - Ultima II (DOS) set main
- Task: set `main` from power-on to the ending with the three lenses: 226 shots, 226/226 from an empty cache,
  published, commit 3288ec2.
- Worked: a string-to-offset helper over the scout's disassembly answered the open questions in a few calls
  each (shops, spawning, dungeon format, chests, traps, steal, the clerk, death); random-state pokes forced
  every rare outcome; small route generators (merchant, monster, talk placement) + try.py sheets of 10-50
  candidates, then `shoot.py --only`, ~15 batches; Minax killed in an honest fight.
- Friction: captions had to be checked against the four-line command log (long answers scroll earlier lines
  away; two captions first named commands no longer on screen); `!,settle` inside recorded routes reads oddly;
  a cold verify of 226 DOS shots ~15-20 min, and one late HUD shot cost a second full verify; no way to wait
  for a background verify except a polling loop. Not captured: Up ladder and Blink spells (FAILED), fleeing,
  natural-kill loot, Uranus talk lines (no named people), dungeon pictures 2/4/6 on their own.
- Proposed rule change: skill step 6: check the must-have list (title, menu, first control, HUD, game over)
  before the first cold verify; emulator guide: in games with a short scrolling command log, write the caption
  from the frame, not from the keys sent.
- Corrected: coordinator cold `--verify` 226/226, lenses clean (164 / 72 / 152), sheets looked at; the scout's
  Lord British thresholds corrected by this run.
- Status: logged (first report of both).

### 2026-11-19 - Ultima I (DOS) set main
- Task: set `main` from power-on to the ending with the three lenses: 195 shots, 195/195 from an empty cache,
  published and pushed (1c37e9d, d19fdf1).
- Worked: string refs plus ndisasm gave steal, pub, king, landmark, chest/coffin and docking rules in a few calls;
  the random number state (115CC) poked right before the deciding key picks any roll reproducibly; dungeon
  monsters placed by poking the square in front (all 25 kinds in one sheet); a mid-game save through `sav:` gives
  correct panel values; batches of 10-30 lines previewed, shot with `--only`, new shots tiled.
- Friction: try.py and the shot of `system_steal` disagreed until the cache was deleted (stale scout states);
  try.py labels hide bottom-line messages; checkpoint-only lines give no try frame; ~25 calls on starbase docking
  without success; `w650!` fails (`w650,!` works). Not captured: starbase docking and ship choice, pub seduction,
  bard/jester songs, Steal spell (not sold), Evil ranger and Invisible seeker shots.
- Proposed rule change: emulator guide: find the game's random number state early and poke it right before the
  deciding key; capture skill: delete the game's cache at the start of a capture that follows a scout.
- Corrected: coordinator cold `--verify` 195/195, `lenses.py` clean, sheets looked at (overworld, all dungeon
  levels, space, Mondain, ending).
- Status: cache-at-start promoted 2026-11-19 into skill.md step 1 (second report of stale states, after
  Wizardry III); RNG rule logged (first report).

### 2026-11-19 - Wizardry III (DOS) fix-up: cold verify
- Task: 29 shots (everything from checkpoint `gfloor6` on) did not reproduce from an empty cache (coordinator
  verify 199/228); fixed the `gfloor6` route, cold verify 228/228 (commit ad4511a), no shot retaken.
- Worked: the coordinator's evidence (loaded states and cold build agree, the session's states do not) pinned it
  to one checkpoint; reading `emu.play()` gave the cause; a try.py pixel comparison against the published
  PNGs proved the fix before the 15-minute verify.
- Friction: `play.py do "y,w300!"` pressed `y`, then failed on the bad token: the press was in the machine but
  not in the route, nothing rolled back; the agent's own verify passed because the cache held the drifted
  states.
- Proposed rule change: play.py `do` validates or rolls back; skill step 7: final `--verify` after deleting
  the cache; emulator guide: `undo` after a failed `do`.
- Corrected: coordinator fixed `play.py` (`do` and `sample` restore the state on any error; regression check in
  `test_dos_pipeline` fails without the fix, 0/3 reproduce) and reran the cold verify (docs/progress-log.md).
- Status: tool fixed 2026-11-19 (the `undo` rule is not needed); step 7 promoted 2026-11-19 (empty-cache final
  verify: the coordinator's own practice since Wizardry I, now required of the agent).

### 2026-11-19 - Wizardry III (DOS) set main
- Task: set `main` to the ending, Neutral Crystal made in play, three lenses (228 shots, commit de02d74).
- Worked: testing the dispatch's lead with try.py variants on poked crystals first (minutes), then the whole
  quest as one play.py checkpoint chain; timelines (`w40`/`w20` x N, `--frames N --crop`); survey.py lines
  rebased onto geared checkpoints (~40 message squares in one sheet); reading the item records' special-power
  field pointed at the mechanism (the crystals' power is behind E)quip, not U)se).
- Friction: (1) try.py shows nothing for a route that is only `@checkpoint`; (2) full `--verify` and
  `--publish` ~15 min each, `--publish` replays without comparing; (3) the same guardian orders gave a different
  battle with `w40` steps than with one long wait: frames must come from the exact route; (4) macro waits hide
  prompts (`WARP` contains `y,w600`); (5) message boxes eat the next key. Not captured: Abdul's sale and coffer
  on floor 5, floor 6 dragon room fight, M)ake scenario disk after Y, Divvy/Run messages, level drain,
  friendly group.
- Proposed rule change: emulator guide (first-person RPGs): item powers can hide behind Equip as well as Use;
  read the item records before calling a quest item inert. Tool wishes: try.py tiles checkpoint-only lines;
  the skill should steer to `--publish-only` right after a passing `--verify`.
- Corrected: coordinator looked at the sheets; floor-gate rule now verified in play (any good member admits to
  2/4, any good member refused on 3/5), correcting both the scout and the walkthrough; cold `--verify` by the
  coordinator (docs/progress-log.md 2026-11-19).
- Status: logged; `--publish-only` after `--verify` promoted 2026-11-19 into skill.md step 3 (the skill text
  named only `--publish`; MM2 and this run both paid a second full replay); previewer wishes added to the tool
  item in docs/status.md (fourth request).

### 2026-11-19 - Wizardry II (DOS) set main
- Task: set `main` to the ending with the three lenses and the Wizardry III transfer save (213 shots, commit
  af9641c).
- Worked: plan files per area previewed with try.py, then `shoot.py --only` in the background while planning
  the next batch; `w40`/`w20` timelines for message frames; a survey script choosing the approach side from the
  decoded walls of both squares (doors can be one-way); interactive `play.py` with a checkpoint per round for
  multi-round guardian fights; the backend open-file fix let the ending chain run from cached checkpoints.
- Friction: (1) try.py `--frames K` counts from the end of all tokens, so short routes mix in early frames;
  (2) forcing random fights on floors 3-6 (arrival/turn on a fight-zone square rarely worked; a real step into a
  room with wait variants did); (3) HP/status pokes show only after a menu change, battle HP written back at
  round end; (4) identical wireframe floor views found only by the final verify (4 shots dropped, another full
  replay); (5) `checkpoint` refuses the session's start checkpoint name after an `undo`. Not captured: floor 2
  (16,3) room (doors open outward only), floor 6 fixed fight, spinners, stones, M)ake scenario disk after Y.
- Proposed rule change: emulator guide, first-person RPGs: compare new "floor view" shots with the existing ones
  before snapping (wireframe floors can be pixel-identical); tool wishes: a shared previewer (shoot.py's settle,
  plan-file input, `--frames` from a marker token) and a duplicate check in `shoot.py --only`.
- Corrected: coordinator looked at the sheets and dropped `save_leave_game` (mostly DOSBox Pure's own
  "press any key to return to start menu" overlay: emulator UI, which the Wizardry I capture had left out for
  that reason); lens rows updated; cold `--verify` by the coordinator (docs/progress-log.md 2026-11-19).
- Status: floor-view rule promoted 2026-11-19 into docs/emulator/README.md; previewer wish: third occurrence
  (MM2, Wizardry I, this run), moved to docs/status.md Next as a tool to build.

### 2026-11-19 - Wizardry I (DOS) set main
- Task: set `main` from power-on to the ending with Werdna beaten on screen, three lenses, transfer save for
  Wizardry II (208 shots, commits 23dc245 and 89185fc).
- Worked: shot lines written straight into plan files and previewed with the game's `try.py` (dozens of routes
  in parallel, one sheet) before `shoot.py --only`; timelines of 40-80 `w40` frames to pick battle message
  frames; a scripted "approach a square from every open side" survey from the decoded floor walls (~40 message
  squares in two runs); all 100 item names read by poking 8 items at a time into a pack; the real Werdna fight
  won with wait variants, no pokes.
- Friction: (1) try.py routes lack shoot.py's final settle, so previews can differ slightly; (2) long timeline
  sheets had to be cropped and split by hand; (3) reordering shots needs an edit script plus a full verify
  before `--publish-only`; (4) "NOT settled" noise for message frames ending in `!`. Not captured: Murphy's
  ghost and the keys (floor 1 statues never offer a search), spinner (no visible effect), Leave game screen
  (loader prints in DOS text mode), criticals, stoning, body recovery, Divvy message, M)ove characters past its
  first prompt.
- Proposed rule change: emulator guide, Cataloguing: party RPG battles: pick message frames from a timeline
  (`enter` then N x `w40`, tiled) instead of guessing waits; special squares: one route per open side from the
  decoded walls. Tool wishes: a shared try.py-style previewer with shoot.py's settle and paged timelines;
  `shoot.py --reorder FILE`.
- Corrected: coordinator looked at the contact sheets (game order, no broken frames) and reran `--verify` from
  an empty cache (result in docs/progress-log.md 2026-11-19).
- Status: logged (first report of the timeline technique; MM2's capture used try.py previews the same way:
  the previewer wish is the second occurrence, still a tool wish, not built).

### 2026-11-19 - Might and Magic II (DOS) set main
- Task: set `main` from power-on to the ending with the three lenses, saves 02-04 and the playbook (228 shots,
  commit f5a948a).
- Worked: decoding the end from memory and code instead of playing it (record diff around Kalohn -> quest-mark
  byte; test pokes -> the gate's bit; text-pointer tables -> ending code in 2SMITH.OVL -> fixed override code
  WAFE and the cipher answer's address); `try.py` previews of 20-55 candidate routes per run chose almost the
  whole set; party macros generated by a script and checked by tiling all twelve profiles in one run.
- Friction: (1) `play.py goto CHECKPOINT` loads the state saved when the checkpoint was made, not one rebuilt
  from the current macros, so after a macro edit the session silently differed from `shoot.py` replays;
  (2) full rebuild and full `--verify` of 228 DOS shots ~35 min each; (3) `unsnap` piped into `tail -0` raised
  BrokenPipe tracebacks; (4) turning to set the facing fires events on the landing square (captions adjusted).
  Not captured: hireling hire, Cartographer automap, elemental shrines/lords, bashing a locked door, time travel
  by the game's own means (YEAR poke used), temple cure and spell purchase transactions.
- Proposed rule change: emulator guide: after editing a macro a checkpoint uses, run `play.py checkpoint NAME`
  again or restart with `start --route`; tool wish: `goto` rebuilds when the expanded route's cache key changed.
- Corrected: coordinator looked at all three contact sheets (title to Congratulations, no broken frames),
  `lenses.py` 147 / 109 / 121 of 228, 133 in two or more; full `--verify` rerun by the coordinator (result in
  docs/progress-log.md 2026-11-19).
- Status: rule promoted 2026-11-19 into `docs/emulator/README.md` (third report of macro edits and checkpoints
  drifting apart: Might and Magic NES scout, MM1 DOS fix-up, this run); `goto` rebuild open tool wish.

### 2026-11-18 - Might and Magic Book One (DOS) fix-up round
- Task: fix-up of the published `main` set (3 duplicate groups, long captions, corrected LOWHP/WORTHY macros):
  249 shots verified and published.
- Worked: the game's `tools/try.py` with `--frames K --peek` answered all five questions (retreat frames,
  temple, trap-door map number, macro values, death timing) in one parallel run; a script looping
  `play.py recaption` with a length assert; `shoot.py --only` plus a comparison sheet of old and new frames; one
  background full verify.
- Friction: the agent's edit script stopped on an assert after the recaptions and the following `shoot.py
  --only` silently reshot the old routes (caught by looking at the pictures); the coordinator's count of long
  captions (33, from the published index) differed from the work list (38); a checkpoint that contains a
  superseded macro (`astral` with `WORTHY`) needs the same "new name" treatment as the macro; `lenses.py`
  checks the published set, not the work set.
- Proposed rule change: (1) a checkpoint whose route uses a superseded macro is superseded too: add a new
  checkpoint and move the shots; (2) `lenses.py SLUG SET --work`; (3) emulator guide, RAM section: after
  writing record pokes for a party, read all members on screen before using the macro in a shot.
- Corrected: nothing wrong found. Coordinator audited the republished index (no identical pictures, no caption
  over 80, no route with the old macros), looked at the six retaken shots, and re-verified the set (count in
  the progress log). The old macros were worse than the audit said: `WORTHY` marked only the first member, so
  the ending's performance total changed from 70122 to 399602 with the corrected macro.
- Status: (3) promoted 2026-11-18 into `docs/emulator/README.md` (second report of the same error: the scout's
  spacing and this round); (1) promoted into the same guide next to the macro rule; (2) open tool wish.

### 2026-11-18 - Might and Magic Book One (DOS) round 2
- Task: round 2 of set `main`: 137 shots added (mechanics, battles, environments, level-7 spells), the first
  three lens documents (systems, interface, content), 250/250 verified in two halves.
- Worked: an in-process survey of all 55 areas that reads the encounter list from memory (text instead of 55
  sheets to read); a parallel tester that tiles the last K frames of many candidate routes, with a crop for the
  combat message lines; generating the shot list from a script with anchors so new shots land in game order;
  setting the level and asking the trainer to confirm the experience value.
- Friction: a full `--verify` of 250 DOS shots was killed for lack of memory; `unsnap` needs a session; an
  off-by-one in the agent's own frame tester cost a reshoot of ten fights; the first survey read half of the
  monster number; a 400-line debug print wasted context; the contact sheet at 250 shots cannot be read as one
  image.
- Proposed rule change: (1) `shoot.py --verify` should free the emulator per shot or chunk itself; (2)
  `shoot.py` should drop the old file when a shot's id or category changes; (3) contact sheets over ~100 shots
  in pages; (4) promote a per-game survey (event squares + memory read of the encounter) into the skill for
  first-person RPGs.
- Corrected: (1) was a leak in `tools/lrcore.py`, not in shoot.py: a private copy of the core stayed loaded
  after close, about 40 MB per machine opened (measured 1232 MB after 30 opens, 120 MB after the fix). Fixed
  by the coordinator; the full verify in one run is in the progress log. The agent found that the scout's party
  record spacing was wrong (0x80, not 0x7F), so round 1's LOWHP and WORTHY macros hit a neighbouring byte for
  members 2-6; the macros were left as they are so round-1 routes reproduce, and the playbook says so.
  Coordinator looked at sixteen new shots and the captions of three that looked odd; nothing wrong found.
- Status: (1) done; (2), (3) open tool wishes (second request for unsnap/cleanup: see the entry below);
  (4) open, first request.

### 2026-11-18 - owner's rule: breadth
- Task: after the Might and Magic 1 (DOS) main set (113 shots) the owner asked for more battles with interesting
  enemies, the minor commands (bash, trade ...) to document mechanics, and several visual environments, and
  said to make this part of the skill: rather more features/mechanics/systems and shots than fewer.
- Status: promoted 2026-11-18 (skill.md step 6, `docs/capture-guide.md` must-have list).

### 2026-11-18 - Might and Magic Book One (DOS, first DOS game)
- Task: main set for Might and Magic 1 (DOS): 113/113 verified and published, three commits, area warp found,
  design reference and playbook extended.
- Worked: reading the Sorpigal overlay's exit handler gave the map loader and its id table in about six calls,
  and poking that handler's operands made every area one macro (WARP). Writing shot lines straight into the work
  `shots.txt` and running `shoot.py --only` (about 15 s per 20 shots) was faster than `play.py snap`. Parallel
  `emu.py --out` runs with one frame per token found every combat and ending frame. `scan.py` per area gave
  ready-made shot candidates.
- Friction: the scout's `maps.py` read event tables two bytes early (14-byte OVR header, not 12), which hid two
  event squares per area including the ending square, until the overlay was disassembled. `--publish-only`
  orders the index by the game folder's `shots.txt`, not the work set's. `unsnap` needs a running session.
  `emu.py` and `shoot.py` frames differ by a few frames on the animated title. The container clock barely
  advanced, so the time budget could not be measured. The contact sheet at 113 shots is too tall for one view.
- Proposed rule change: (1) skill.md: allow "write lines into the work `shots.txt` + `shoot.py --only`" as an
  alternative to `snap` for known routes, and copy the list to the game folder before `--publish-only`;
  (2) dos.md: an area overlay's exit handler holds the loader call, poke its operands for a warp; the 14-byte
  OVR header; (3) `play.py unsnap` without a session; (4) dispatches state the budget in tool calls too.
- Corrected: nothing found wrong. Coordinator re-verified the set from an empty cache (see the progress log for
  the count) and looked at twelve shots across the set (title, creation, shop, spell hit, victory, game over,
  lit cavern, forest, Okrim, Ironfist, both ending shots). The ending was reached by position poke with quest
  marks set on a level-1 party, as the agent states; captions say so.
- Status: open ((1) and (4) first asked here; (2) is game-specific and stays in the playbook; (3) tool wish).

### 2026-11-18 - Megami Tensei round 2
- Task: ROM maps of all 35 floors, level-up, battle magic, demon in battle, six bosses, ending, late password (41 ->
  88 shots; commits 5702a0b 1030de2).
- Worked: following the map-read routine from the position bytes decoded the format in ~20 calls; `play.py sample`
  picked every battle and typing frame; searching boss code by enemy id found each boss's required item; reading
  the level-up code showed the "next level" counter matters, not EXP.
- Friction: a warp does not reload a section's wall graphics; status window not redrawn after HP pokes; snap right
  after goto failed as stale (shot lost until a retake); battle cursors need longer waits; shared boss battle
  flags forced all boss routes from one checkpoint. ~260 calls (budget ~250).
- Proposed rule change: emulator guide: decode floor ownership before trusting a position scan; skill: `do settle`
  after `goto` before `snap`.
- Corrected: floor-ownership note added to the emulator guide; set and game.json checked, 6/6 re-verified.
- Status: promoted 2026-11-18 (floor ownership); logged (settle after goto: play.py already refuses a stale snap)

### 2026-11-18 - Megami Tensei II round 2
- Task: game order, start_room retake, Pazuzu, demons and fusion, shop and save point, maps (67/67; commits 9e8c146
  6d009b8).
- Worked: stepping onto every square of the ROM's overhead event table cracked the Devil Buster ending after 60+
  calls of code tracing; reading the code next to a system message gave the COMP layout in ~4 calls; a variant
  runner (`var.py`) and sampling typing text every 30 frames; map stitching from warped, sprite-hidden centre crops.
- Friction: `--publish` without `--only` re-shoots everything (past the 120 s limit); uncached `goto` timed out
  once; fusion menu needed held presses; events stepped on in the wrong area context show ERROR; third hand-made
  scanner, first map stitcher.
- Proposed rule change: (1) emulator guide: story gate -> step on every event-table entry first; (2) shared
  `tools/mapgrab.py`; (3) shared variant/sampling runner; (4) skill: run a full `--publish` in the background.
- Corrected: (1) added; (3) built as `play.py sample` (fifth request); 6/6 re-verified; naming roles checked on
  screen. (2) logged (first stitcher); (4) logged.
- Status: promoted 2026-11-18 ((1), (3)); open ((2), (4))

### 2026-11-18 - Deep Dungeon III (Famicom, Japanese) main set
- Task: main set (74/74; commits fb6c8ee c3b8e42 4294138), event squares and towns decoded, ending found, saves.
- Worked: in-process event scanner over all 16 floors in one parallel call (~3 min), tiled sheets readable enough to
  caption; `w.sh` (goto + warp tokens + snap) made each dungeon shot one call; poking status-page bytes in turn found
  level/EX in ~4 calls; warping to area 6 gave the ending.
- Friction: freeze cannot save a character whose death check falls inside one `w60`; leaving a shop overwrote
  position pokes in the same `do`; a town stairs prompt blocked input after arrival (~4 calls); typewriter text
  again needed `do!` sampling. ~205 calls (within budget).
- Proposed rule change: (1) emulator guide: new `do` after a building exit before poking position; (2) shared
  warp-shot helper with a per-game warp template in game.json.
- Corrected: (1) added to the emulator guide; (2) built as macros with arguments in `tools/emu.py` (`WARP:a:b:c`,
  fifth hand-built warp helper) with a test; 6/6 sample re-verified; set folder = index.
- Status: promoted 2026-11-18 ((1), (2)); open: typewriter-text sampling (`snapafter`), now reported four times

### 2026-11-18 - Might and Magic (NES) main set
- Task: main set (93/93; commits 63279a4 5d0785b 3a6af15), maps (legend, terrain, exits), boss and ending, saves.
- Worked: stepping into every event square from each open side (warp, face, Up) found shops, the Soul Maze answer
  and the ending; per-area script table in ~5 disassembly calls gave exits and the ending square; the item-name
  table made the boss a poke (Eye of Goros); reloading the save proved the story state persisted.
- Friction: event-script facing differs from $A2 (~6 calls); typewriter battle text needed `do!` sampling (third
  report); a late snap fixed by unsnap + replay; full verify ~25 min; publish-only left a stale PNG; ~376 calls
  (budget ~250).
- Proposed rule change: (1) shared `tools/eventscan.py` (third hand-written copy); (2) publish removes stale PNGs;
  (3) emulator guide: test all four facings before calling an event gated.
- Corrected: (2) done in `tools/shoot.py` (second report), (3) added to the emulator guide; set folder checked
  (93 = index); 6/6 re-verified. (1) not built yet: hooks differ per game (position, facing, pending map).
- Status: promoted 2026-11-18 ((2), (3)); open ((1) eventscan, `snapafter` for typewriter text: third report;
  budget overrun 376/250)

### 2026-11-18 - Wizardry II (NES) main set
- Task: main set (91/91 verified; commits 9bda454 a3cb2bd 498f4f3 20aa150), special types checked on all floors,
  maps.md, castle/combat/story docs, ending via RAM edits, saves 02-04.
- Worked: in-process scanner (warp next to every special record, step in, log new ASCII strings from 6000-7FFF)
  checked all types in three runs; reading text from cart RAM beat screenshots; `add.py` (shot = another shot's
  route + tokens) + `shoot.py --only` for long battle/ending chains; decoding the type 11/12/13 handlers (~6 calls).
- Friction: first presses after a menu change dropped (checkpoint ended right after a menu); a route recorded
  after `undo` replayed differently; `--publish-only` crashed on hand-deleted PNGs (a commit went through anyway
  because of a pipe to `tail`); poked records vanish from exports unless the game re-saves them; tiling helper
  sometimes dropped the last frame.
- Proposed rule change: (1) emulator guide: `w30` after the last menu action in checkpoints; remove shots only
  with `unsnap`; (2) `play.py` undo route warning/fix; (3) nes.md: veteran saves from a game-saved base; (4)
  shared `tools/textscan.py`.
- Corrected: (1) and (3) added to the docs; published folder checked (91 ids = 91 PNGs); 6/6 sample re-verified.
  (2): the undo code restores state and tokens together; the replay difference is not reproduced yet.
- Status: promoted 2026-11-18 ((1), (3)); open ((2) needs a repro, (4); auto-advancing text and "shot = route +
  N steps" now asked for twice (see Wizardry I): candidate for `play.py snapafter`)

### 2026-11-18 - Wizardry I (NES) main set
- Task: main set (71/71 verified; commits 69d7eaa 5805efa 41939b7), special squares decoded, maps.md, saves 02-03.
- Worked: special-square jump table (~6 disassembly calls) explained squares and floor-entry fixed fights; the
  roster-to-battle copy loop gave record offsets; monster HP poked to 1 for bosses/chests; auto-advancing battle
  text: `do "a,w40"` loops + tiled image, then routes from `play.py route` + N `,a,w40,settle`, `shoot.py --only`.
- Friction: `--name wiz` reused the scout's folder, stale numbered PNGs read for ~10 calls; remembered battle
  cursors shifted orders; poking monster status to dead does not end a fight; no snap for "route + N more steps";
  full verify of 70 needed a background run; ~300 tool calls (budget ~250).
- Proposed rule change: (1) clear stale PNGs on `play.py start`; (2) emulator guide: fixed encounters may be set
  up only on floor entry, warp onto stairs/elevator/chute; (3) `play.py snapafter ID N`.
- Corrected: (1) done in `tools/play.py`; coordinator re-verified 6/6 incl. Werdna and the ending.
- Status: promoted 2026-11-18 ((1)); open ((2) first occurrence, (3))

### 2026-11-18 - Dungeon Magic (NES) main set and floor maps
- Task: main set (41/41 verified; commits 91cae5d 242b035 1e9c2b0 9171d1e), floor maps of every town and dungeon,
  milestone saves.
- Worked: decoding the exit tables (~6 calls) gave exact warps to every floor and the map index; writing the game's
  own transition variables beat position pokes; in-process scripts (warp-scan of all floors, four-facing views,
  door survey, random walk with a "monster in view" detector); RAM diff of declined vs accepted apprenticeship.
- Friction: sheet/index.json in snap order, not shots.txt (reordered by hand; second occurrence); freeze inside
  one `wN` again; the scout's `maps.py` bank formula was wrong; auto-advancing text needed frame sweeps; casting
  controls by experiment.
- Proposed rule change: (1) publish in shots.txt order; (2) emulator guide: decode exit/warp tables early, warp via
  the game's transition variables; (3) `play.py snap` warns on `freeze:` before a long single `w`.
- Corrected: (1) done in `tools/shoot.py` (every snap, reindex, publish), (2) added to `docs/emulator/README.md`;
  6/6 sample re-verified; 228 calls; all four milestone commits made.
- Status: promoted 2026-11-18 ((1), (2)); open ((3); freeze-in-long-wait now reported by three runs: consider
  making freezes per-frame for new routes only)

### 2026-11-18 - Megami Tensei II (Famicom) main set
- Task: capture the main set (36 shots, 36/36 verified; commits fa9a47d e2d1b8b), save 01_computer_room, design.
- Worked: throwaway in-process scripts on `tools/emu.py` (breadth-first explorer over savestates, 16x16 event-scan
  sheet for first-person mazes, frame sweep for CHAT outcomes); cheat addresses from web-search summaries when
  TCRF would not load (no-encounter byte); losing on purpose inside the game-within-the-game moved the story on.
- Friction: ~60 calls of 6502 RE on the Devil Buster ending without result (no shared disassembler); HP freeze
  did not stop a wipe inside `w10*25`; savestates refuse `rom:` variants; a script wrote into the repo root once;
  published order is snap order, not game order.
- Proposed rule change: (1) emulator guide: on a story gate try losing/quitting, time-box ROM RE to ~20 calls;
  (2) shared `tools/explore.py` (BFS + event scan) and `tools/dis6502.py`; (3) publish in shots.txt order.
- Corrected: coordinator re-verified 6/6 from an empty cache and checked the "untranslated text" finding against
  the unheadered patch layout (layout right, patch gap). Milestones (a)(b) committed; (c) not reached. 231 calls.
- Status: open ((1)-(3): first occurrence each; the RAM-warp scan of Megami Tensei is the same idea as (2))

### 2026-11-18 - Megami Tensei (Famicom) main set
- Task: capture the `main` set: sage password, negotiation/summon/fusion, shop/healer/status, Minotaur (41/41
  verified; commits 23a7460 b29aa51 e88f35c).
- Worked: a scanner that warps the party in RAM to each square and steps in found every NPC/service on 8F in ~5
  min per facing (hand exploration failed for ~25 calls); poking value ranges at a negotiation prompt found the
  money bytes; `shoot.py --verify --only` made milestone checks cheap.
- Friction: `freeze:` only re-applied between tokens, a long `wN` let HP reach 0 (two game overs); `play.py do`
  ends with a `settle`, so RNG outcomes differed between session and `emu.py` replay; `undo` one level deep; a
  full verify of ~40 shots exceeds the 120 s Bash timeout; position bytes found only via view-relative copies.
- Proposed rule change: emulator guide: freeze timing and `w10*N`; "`do` ends with a settle; for timing-decided
  outcomes keep the sequence in one `do`"; first-person dungeons: find position, then RAM-warp scan.
- Corrected: freeze timing and the RAM-warp scan added to `docs/emulator/README.md` (code unchanged: per-frame
  freezes would change existing verified replays). Milestone commits made as asked (dispatch listed them
  explicitly). Budget 289 tool calls against ~250. 6/6 sample re-verified by the coordinator.
- Status: promoted 2026-11-18 (freeze note, RAM-warp scan); open (`do` settle note, deeper undo, long verify
  timeout)

### 2026-11-17 - Shin Megami Tensei main set, run 2
- Task: extend the Shin Megami Tensei main set past run 1's apartment blocker; battles, negotiation, game over,
  automap (56/56 verified, one commit bd1607c).
- Worked: listing RAM bytes that took a distinct value in each of three buildings found the map id; the door
  table in the ROM explained the entrance; decoding the event text in the ROM showed the sleep script has a
  condition; testing one bit at a time with emu.py found the flag in a few runs; a checkpoint before every
  negotiation choice made branch exploration cheap.
- Friction: watches print decimal while the playbook uses hex coordinates (the cause of run 1's wrong square); a
  brute-force script comparing whole screens gave false positives from animation timing; a full `--verify`
  takes about 10 minutes and blocks snapping; the end-of-task wait loop overflowed the output (own mistake);
  one commit only, despite the dispatch asking for milestone commits; about 325 tool calls against a budget of
  about 250.
- Proposed rule change: (1) `"fmt": "hex"` for RAM watches; (2) emulator guide: decode the script next to a
  stuck event and test nearby flag bits one at a time; (3) mention `shoot.py --verify --only ID,...` in the skill
  for shots added during a run.
- Corrected: (1) added to `tools/play.py`; (2) added to `docs/emulator/README.md`; `automap` (snapped during a
  verify) verified by the coordinator, 4/4 sample incl. it.
- Status: promoted 2026-11-17 ((1), (2)); open ((3) skill wording; milestone commits asked for twice and
  skipped twice: next time state the milestones explicitly in the dispatch)

### 2026-11-17 - Shin Megami Tensei (Super Famicom, English patches; first SNES game) main set, run 1
- Task: capture, verify, publish and commit the early-game main set of Shin Megami Tensei (first SNES game);
  34 shots, priorities 1-4 plus the full moon, story blocked at re-entering the apartment.
- Worked: RAM dumps before and after single steps (`work/capture/ramdiff.py`) found position where `play.py
  find` did not; poking the map tile at an exit prompt gives a correctly drawn warp; watches for x/y/facing made
  lost inputs visible at once; a depth-first explorer found every shop and NPC of the arcade in one call;
  committing at three milestones.
- Friction: `find` narrowed to nothing when one of the test steps silently hit a wall; lost inputs after doors
  and scenes broke two "clean" routes and produced wrongly captioned snaps caught only by looking; no command to
  delete or recaption a shot; the `pow,sav:` route problem; the empty `.sav` export; contact-sheet labels are
  hard to match to images when a 512x448 frame is in the row.
- Proposed rule change: (1) record or accept `sav:`/`rom:` after `pow`. (2) `play.py export` refuses an empty
  battery. (3) `play.py unsnap ID` and `recaption`. (4) emulator guide RAM section: if `find` runs dry, dump RAM
  before and after one confirmed step and diff. (5) skill.md: look at the snapped PNG, not the last play frame.
- Corrected: (1) `emu.prefix()` skips `pow`; (2) export refuses all-00/FF battery RAM; (3) `play.py unsnap` and
  `recaption` added (recaption was also asked for in the Dragon Quest entry); (4) added to
  `docs/emulator/README.md`. All with tests. Coordinator reran the full verify.
- Status: promoted 2026-11-17 (tools); open ((5) skill wording, contact-sheet labels with mixed frame sizes,
  session clock from the Dragon Quest entry)

### 2026-11-17 - Dragon Quest (Famicom, English patch; first NES game) main set
- Task: capture, verify, publish and commit the Dragon Quest (Famicom) main set, first NES game, title to credits.
- Worked: checkpoint at every menu or battle the moment it appeared (cheap retakes); a shell loop on the `ehp`
  watch to find random battles; poking position or map number during a map transition (correctly drawn warps,
  skipped the seven-floor castle); reading the ROM bytes around `LDA #enemy` to find the fixed-fight triggers;
  full `--verify` in the background while exploring.
- Friction: the position warp leaves a stale background (three retakes before the transition trick); `do!` can
  capture mid-scroll; `ls 0*.png` stopped matching once play screenshots passed 099; snapping while a
  `--verify` or `--publish` is running is unsafe; caption edits need a re-shoot to reach `index.md`; no usable
  wall clock in the container (budget could not be measured); only one in-between commit, at the end.
- Proposed rule change: (1) emulator.md RAM section: a position poke does not redraw the map; poke during a map
  transition or use stairs. (2) `play.py recaption ID "caption"`. (3) `play.py status` prints elapsed session
  time so agents can keep a time budget.
- Corrected: (1) added to `gamedb/docs/emulator.md`. Coordinator reran the full verify from an empty cache.
- Status: open ((3) session clock); (2) recaption command added 2026-11-17

### 2026-11-15 - Pokémon Blue sequences: seq-fishing, seq-fly
- Task: publish seq-fishing (15 steps, 3 clips, incl. the no-bite branch) and seq-fly (9 steps, 2 clips),
  design notes, commit 12fdafe.
- Worked: record fits the do/snap loop, undo after record works; checkpoints just before each deciding input
  made retakes cheap; an emu.py w0..w3 loop found the bite frame; --verify handles clips; --publish-only.
- Friction: poster = first frame (transitions start white; 3-4 re-records for usable posters); clip length is
  hard to judge (GIF merges duplicate frames); no `clip` category, unknown categories only warned after the
  fact; hand edits of index.json did not refresh index.md/strip; re-recording a later clip from a checkpoint
  needed a hand-made `wN` for the earlier `rec:` (undocumented).
- Proposed rule change: record --poster N (or first non-blank frame) + a frame strip; reject unknown categories
  up front, clips take the category of what they show; --verify regenerates index.md/strip/steps; capture-guide
  line on posters.
- Corrected: coordinator reran --verify (15/15, 9/9), looked at both strips. Implemented: `rec:N:K:P` poster
  index, `record --poster P` + numbered kept-frame sheet, category check in snap/record, a full passing --verify
  rebuilds index.md/sheet/strip/steps; capture-guide poster and category notes. Re-picked the posters of
  07_cast_clip (102), 09_battle_clip (72), 07_takeoff_clip (42), 08_landing_clip (24), republished.
- Status: promoted 2026-11-15 (all four)

### 2026-11-15 - Pokémon Blue main set, run 2 (50 -> 92 shots)
- Task: extend the main set (gym, learn move/evolution, field moves, locations, endgame, PC), design docs,
  saves, milestone commits.
- Worked: one recipe tuned to a single fight (BROCK) gave five shots (learn move, level-up, badge, evolution,
  gym); lobby-exit warps + a map-script poke (D64C) reached Champion, Hall of Fame and credits in ~10 min;
  background `--verify --only` between milestones; goto + do loops with montages to pick frames.
- Friction: animation frames found with emu.py montages did not appear at the same wN in play.py (Safari rock,
  6 tries); start/party cursors remembered inside checkpoints broke `down*N`; a re-snap identical to the old
  PNG gave no sign (pokecenter_heal retake changed nothing); --publish replays the whole set.
- Proposed rule change: pick `!` frames in play.py, not emu.py; snap reports an unchanged re-snap;
  --publish copies without replay after a passing --verify.
- Corrected: coordinator checked both commits (game folder only), the contact sheet, booted saves 04 and 06
  (values as reported), reran full --verify. Added: snap prints UNCHANGED, `shoot.py --publish-only`,
  emulator.md note on picking animation frames in play.py. Cursor memory stays a playbook note.
- Status: promoted 2026-11-15 (all three, in tools/docs)

### 2026-11-15 - Pokémon Blue main set (first capture)
- Task: capture the Pokémon Blue main set (early game, menus, battles, Elite Four, blackout), design docs,
  saves, milestone commits (rule arrived mid-run).
- Worked: deterministic replays (~75 battle turns land on the same frame); `do!` + sampled `wN` montage to pick
  animation frames; goto + do loops with RAM peeks to drive long battles; `shoot.py --list --only` to bring
  proven scout routes into main.
- Friction: snap right after goto saved a black frame, after undo a stale one (the one MISMATCH); new game.json
  macros needed a session restart; --verify/--publish 4-5 min with no output until the end; single-tile walking
  never triggers wild encounters; the scout's LATE recipe had wrong EXP (growth groups 3/5 swapped, fraction
  >100%).
- Proposed rule change: "after goto/undo, `do settle` before snap" (or render a frame on load); check RAM-recipe
  values on screen (summary/EXP pages) before snapping late-game menus; flush --verify output.
- Corrected: coordinator reran --verify; play.py now refuses snap until a frame ran after goto/undo/start at a
  checkpoint, reloads game.json on every do; shoot.py flushes each line; mkrecipe.py fixed (pret
  data/growth_rates.asm) and committed as games/pokemon-blue/tools/mkrecipe.py; MID regenerated (EXP only).
- Status: promoted 2026-11-15 (stale-frame guard in the tool, recipe check in skill.md)
