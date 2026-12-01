# ShadowCaster - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/shadowcaster.zip` (GOG CD release; `vault.py pull shadowcaster`). Model `svga-7800`, Sound Blaster
  left on (DRIVERS.CFG unchanged): cachecheck says "same" with memory on every checkpoint, including a key after a
  load, so no sound workaround is needed. `@title` = Option Screen (main menu), `@start` = first control.
- **Chain:** `title` -> `start` -> `boleth` (first monster dead) -> `obelisk` (Maorin granted) -> `maorin`
  (morphed) -> `saved` (slot 1 written); `allforms` (all six metaforms by poke, Kirt again, panel refreshed);
  `door` (through the courtyard's east door into a 2-tile alcove); `ruins2` (Garden Ruins part two, after the
  alcove's exit pad and `dos4gw raven restart`); `saved2` (slot 2 written there). `INTRO` macro plays the CD intro
  (ADPLAY) instead of the game: logos, credits, title `INTRO,w1600`, the Grandfather cutscene.
- **Part changes quit the program** (verified 2026-12-01): the black sparkling floor north of the `door` tile
  shows the Raven logo and drops to the DOS prompt; SHADOW.BAT would run `ADPLAY read` (cutscene + next form's
  card: `type:dos4gw adplay read\n`, frames every 300) and then `RAVEN restart`. Routes type
  `type:dos4gw raven restart\n,w600` themselves (see checkpoint `ruins2`). Level warps may work the same way.
- **Mouse:** `PT:X:Y` (menus) / `PTG:X:Y` (in play: slower, use it everywhere in the game) put the pointer at
  pixel X,Y (1 count per pixel). **Presses shorter than ~20 frames are lost in play**: `mouse2:24`, `space:24`,
  `mouse1:20`. The default 8-frame press works only on the Option Screen (`CLICK`).
- **Fight:** select a hand (`f3`/`f4`) or kick (`f6` for Kirt), pointer high in the view (`PTG:110:40`), then
  `HITF` = left button held (walk toward the pointer) + Space (attack). `HITF*10` kills the first Boleth.
- **Click zones on the Option Screen sit a few pixels above the drawn buttons:** NEW 113:15, RETURN 113:71,
  LOAD 113:93, SAVE 113:121, YES 139:105, slots 35:38 (1, red), 35:88, 35:138, 35:188 (guess for 2-4). Macros
  `SAVE:X:Y:comment` (no commas in the comment), `LOAD:X:Y`, `RETURN`.
- **Morph:** ability/form panel bottom right, icons at 238:176, 270:176, 302:176, 238:192, 270:192, 302:192
  (`MORPH:X:Y`). As Kirt with all forms: Maorin, Caun, Opsis / Kahpa, Ssair, Grost. As another form the first
  icon is Kirt. Clicks at the drawn centre (241:182) miss: use 238:176.
- **Pokes:** forms owned 220BA4.. (Kirt, Maorin, Caun, Opsis, Kahpa, Ssair, Grost; `FORMS:010101010101`
  writes Maorin..Grost); the panel only shows new forms after a morph (morph back to Kirt). Power 220BF3 /
  max 220BF7, Kirt's Life 220983.
- **Traps:** the game is real time: end in-game shot lines with `!`, a `settle` lets the Boleth walk in. `F2`
  opens the automap but does not close it: click RETURN (`PTG:265:79,mouse1:10`). "?Please Pick a level" in
  RAVEN.EXE is the difficulty screen, not a level select. A boot with a save on the disk (`sav:`) skips the attract
  demo: `BOOT,w300` is already the Option Screen. The pointer stays where the last click put it: park it
  (`PTG:300:120`, outside the view) before env shots.
- **Turning accelerates:** `left:30,w10` is a steady 45 degrees (8 = full circle); `left:60` / `left:120` are
  not 90 / 180. Look around with `play.py sample "left:30,w10" 8` (one call, eight views).
- **Abilities:** F5/F6 + `space:24`; Power for shots: `set:220BF7=100:4,set:220BF3=83:4`. Against the first
  Boleth: `@start,<power>,FORMS:010101010101,MORPH:X:Y,f5,w10,PTG:110:60,space:24,!`.
- **Game over:** `@start,set:220983=1:4,w200,w40*9,!` (skull), `...w40*11,!` (Option Screen).
- **State:** captured 2026-12-01: `main` 54 shots, `start` 23 shots, lenses written. Open: Garden Ruins part two
  beyond the arrival (Super Boleth, chest, wands, teleporter E), later levels, bosses, potion drinking,
  position/level RAM.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | ShadowCaster (CD version, "CD V1.xx", title screen "ShadowCaster CD, copyright 1993, 1994, Raven Software") |
| Platform / model used | DOS, `svga-7800` (see `game.json`); DOS/4GW protected mode, 320x200 VGA |
| Release (region, year) | North America; floppy 1993-10-28, CD 1994 (Wikipedia); this dump: GOG's CD release (HD install + CUE/BIN with 39 CD audio tracks) |
| Developer / publisher | Raven Software / ORIGIN Systems (Electronic Arts) |
| Genre | real-time first-person action RPG with shape-shifting (Wolfenstein 3D engine, licensed) |
| Players / save system | 1 player; 4 save slots (+ thumbnail, 8-line comment) on the Option Screen, any time (verified) |

## Boot sequence
- `BOOT` (written at intake, verified): DOSBox Pure start menu -> Go to Command Line, makes `C:\SHADOWCD` and
  copies HD_CASTR.DAT and SHADOW2.LIB there (SHADOW.CFG points to them; `if not exist` guards keep the launch
  replay from rewriting files), `cd shadcast\shadowcd`, `dos4gw raven`. The CD is mounted as D: by DOSBox Pure
  from the CUE (SHADOW.CFG reads D:\CD_CASTR.DAT and D:\SHADOW.LIB).
- RAVEN alone skips the intro and, with no save on disk, runs an attract demo (the first corridor with the
  Boleth) for ~1,200 frames, then shows the Option Screen. `TITLE` = `BOOT,w1500` (verified, settled). Keys
  during the demo do nothing except F1 (opens the Option Screen early, RETURN then enabled).
- `NEWGAME` = `CLICK:113:15,w60,CLICK:139:105,w120`: NEW, "Are you sure?" YES; play starts ~90 frames after YES
  (verified). Kirt stands at the west end of a corridor facing east; a Jumping Boleth comes at him.
- `INTRO` = BOOT with `dos4gw adplay` instead of raven: ORIGIN logo (+200), Raven Software logo (+1000), credits
  (+1100..1300), title (+1600), cutscenes with captions (Grandfather +1800..3000, gargoyles +3000..4800, "Fulfill
  your destiny as Shadowcaster" +5100..5700), then it loops back to the ORIGIN logo (+6300). Frame counts after
  the macro (verified, `work/preview/.../intro.png`).
- With a save on the disk the game starts on the Option Screen at once (no demo; RETURN starts a new game at the
  corridor). Load: `sav:01_start,BOOT,w300,LOAD:35:38,RETURN` (verified: the Maorin in the courtyard).

## Controls
Reference card + manual (source), checked here (verified with the context).
| Context | Key / button | Action | Status |
|---|---|---|---|
| View window | mouse1 held | move toward the pointer (arrow shape = direction, distance from the centre = speed) | verified (HITF) |
| View window | mouse2 / Space (hold >= 20 frames) | attack with the selected hand/ability; with nothing selected: pick up, put down, open/close, touch (obelisk) | verified (punch, kick, obelisk, door) |
| Enter | | = left click | source (Enter acted like mouse1 on the obelisk test: no effect there) |
| Play | up / down | forward / back | verified |
| Play | left / right | turn; `left:15` is about 22.5 degrees, `left:60` 90 | verified |
| Play | keypad 7 / 9 etc. | move ahead-left/right, sidestep (card) | kp7 verified (turns/moves), rest source |
| Play | F1 | Option Screen (pauses) | verified |
| Play | F2 | automap (close with its RETURN bar) | verified |
| Play | F3 / F4 | select left / right hand (white border) | verified |
| Play | F5 / F6 | select first / second ability of the form (Kirt: jump / kick; Maorin: jump / cat sight; Ssair: tail / fire) | verified for Kirt, Maorin, Ssair |
| Play | Tab | Normal / Mega mode (big view, side panel toggled by clicking the portrait) | verified |
| Play | F7 / F8 | sound / music on/off | source |
| Play | click Life / Power bar (180:6 / 40:6) | "Remaining health/power: N of M points." in the text bar | verified |
| Play | click portrait with an item | eat / drink | source |
| Play | click the gold-outlined box (297:143) | Inventory Overview (all forms; click to close) | verified |
| Play | click the altitude bars beside the view | fly/swim up or down | source |
| Play | purple size gems beside the portrait | shrink / enlarge the view (largest + 1 = Mega mode) | source (231:20 click did nothing) |
| Option Screen | mouse1 (8-frame press works) | buttons, save slots, sound/music/difficulty icons | verified |
| Save comment | type, Esc | finish the comment, then "Are you sure?" | verified |

Input timing: in play every mouse button or Space press must be held ~20+ frames (an 8-frame press is ignored);
keys (F-keys, Tab, arrows) work with the default press. Pointer moves: `PTG` (8-frame gaps) in play; `PT` (2-frame
gaps) loses half the movement there.

## Game structure
- Option Screen: NEW, QUIT, RETURN, LOAD, SAVE; sound, music, difficulty (Wimp, Weakling, Mortal (default),
  Champion, Hero; score scales with it) (verified screen, source rule); four slots on the left (red, orange,
  blue, green), large view top right, score, comment box.
- Levels (cluebook numbers): Garden Ruins 1, Flooded Palace 2, Misty Ruins 4, Dark Temple 6, Temple of the Dark
  God 7 (hub, parts one to five), Castle Dungeon / Wine Cellar 11, Castle Keep 12, Castle Tower 13, Slave Mines 14,
  Spider Den 15, Flooded Caverns 16, Sea King's Labyrinth 17, Ssair Wellspring 18, Mud Mines 20, Lava Tunnels 21,
  Maze of Madness 22, River of Blood 23, Veste's Lair 24 (source). The CD adds two levels (24 and 25 by the CD's
  shadowin.pdf; StrategyWiki names Bile Sewers and Halls of the Watcher) (source, unverified).
- Forms are granted at obelisks: Maorin in the Garden Ruins courtyard (verified); the others later (cluebook
  walkthrough per level, not read in full).
- Teleporters: black sparkling floors (source). Garden Ruins has the teleporter to Flooded Palace (map key E).
- Death: Life 0 -> portrait turns to a skull, view darkens (~+360 frames after `@start,set:220983=1:4,w200`), Option
  Screen with RETURN greyed ~80 frames later (verified: `gameover_dying`, `gameover_options`); no "You Have Died!"
  text in the text bar on this path (checked every 5 frames).
- Garden Ruins is split in the CD version: the courtyard part ends on the black sparkling floor in the alcove
  behind the courtyard door (one tile north of the `door` checkpoint's tile). The game quits; `ADPLAY read` plays
  "In the ruins of an ancient city, ... is the evil Zardaz" and the Maorin card; `RAVEN restart` continues in
  part two, an open garden with trees, Floros and pillars, still "LEVEL 1" on the automap (verified). The save
  slots keep the carry-over in `S5/` (GAME.SAV, RUINSA.SAV). Map files named in RAVEN.EXE: ruinsa, ruinadrn,
  ruinawat, ruinsb, ruinbwat, ruinbtem, temple, tempwatr, castle, castwatr, castwine, castthrn, castmoon,
  undrmine, underspi, wateraci, watercan, waterdra, waterobe, lavamud, lavamine, vestetst, vestebld, vest2tst,
  vestemaz, vestefin.

## Shot plan
Captured 2026-12-01 (`shots/main/`, 54; `shots/start/`, 23): everything below except the TODO line's open items
(done: Floro fight, potion named and taken, game over, abilities of Opsis/Kahpa/Ssair/Maorin, part-change
cutscenes, part two environments, explored automap). The scout's plan, for the record:
- boot: `boot_origin`, `boot_raven`; title: `title_screen`; cutscene: `cutscene_credits`, `cutscene_grandfather`,
  `cutscene_gargoyle`
- menu/options: `menu_options`, `menu_new_confirm`, `options_difficulty`
- gameplay/env: `gameplay_first_control`, `env_garden_corridor`, `env_garden_courtyard`, `gameplay_door`,
  `gameplay_door_open`; battle: `battle_boleth_punch`
- system: `system_obelisk`, `system_maorin_morph`, `system_cat_sight`, `system_mega_mode`, six forms
  `system_forms_caun/opsis/kahpa/ssair/grost`; hud: `hud_life`; inventory: `inventory_overview`; map:
  `map_automap`; save: `save_comment`, `save_saved`
- TODO: more env shots (Garden Ruins plants, Flooded Palace water, a dark level, lava), Floro and Super Boleth
  fights, chest, potion drunk, wand fired, Caun Light / Grab, Opsis spells, Kahpa under water, Ssair flying,
  Grost breaking a wall, a boss, game over. Fastest way to later levels: walk Garden Ruins to its teleporter
  (map key E) with health/power frozen and all forms poked; deeper levels need play (no level warp found).
- `start` set: plan as comments at the end of `shots.txt` (12 steps, intro to the first save).

## Strategy and walkthrough notes
- First Boleth: punch with `f3` + `HITF*10` from `@start,f3,w250,PTG:110:40` (verified, score 200, Life 23/25).
  Kick (`f6`) at a distance without moving did not land; holding mouse1 to keep closing the distance does (the
  manual says the same).
- The courtyard is north of the corridor's east end: `left:60,up:90` from `@boleth` (facing north). Obelisk in
  the middle; right-click it from close range (`up` until it fills the view centre). The door on the east wall
  opens with a right-click after the obelisk.
- Cluebook hints (source): clear Garden Ruins as the human with jump-kick to raise Power and Life to 100; use the
  Maorin past the fire walls; shuriken for range; chests open only by breaking; power pools refill Power (100;
  150 in Lava Tunnels) and charge items; Trident of Might is the best melee weapon; save Power Potions and the two
  Chalices of Power for Veste.
- Safe pokes: `freeze:220983=19` keeps Kirt's Life at 25 (hex value) and did not break anything in the Boleth
  fight; forms poke as above. Values shown on screen must stay realistic (Life 23 of 25, not 999).

- Capture run 2026-12-01: the vial in the courtyard's north-east corner: `@obelisk,PTG:300:120,down:20,w20`, four
  `left:30,w10`, `up:40,w20,down:10,w20`, right-click it (`PTG:185:138,mouse2:24`) -> "HEALTH POTION" in the text
  bar; `mouse1:20,w30,PTG:300:120,up:12,w20` -> it sits in the side panel. Drinking failed: carried onto the
  portrait (`PTG:268:30`) neither right- nor left-click consumed it; put into a hand + Space did nothing (Life
  23/25). Open.
- Floros (part two): stand still, hit for 1 Life when Kirt is beside them; route in `shots.txt`
  (`battle_floro_*`, from `@ruins2`). The pointer-walk (mouse1 held) turns hard toward the pointer: prefer keys.
- Morph costs from 83 Power: Maorin/Caun/Opsis 1, Kahpa 2, Ssair 4, Grost 6; abilities: Cat Sight 2, Caun F6 6,
  Opsis fire 6 / cold 3, Kahpa shock 3 / F6 6, Ssair fire 6, Grost F5 25; jumps and tail 0 (RAM).

## Naming
The game has no character naming (Kirt is fixed). Save comments are free text: use `ryz ...` (done in slot 1).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| All metaforms | `FORMS:010101010101` then `MORPH:238:176` (back to Kirt; panel refreshed) | RAM search here | verified (checkpoint `allforms`) |
| Power | `set:220BF3=..:4`, max `220BF7` | RAM search here | verified (max shown on click) |
| Kirt's Life | `220983` int32 (freeze keeps him alive) | RAM search here | verified |
| Cheat codes / level select | none found: manual, reference card, cluebook, web search; "Please Pick a level" is the difficulty prompt | | none |
| Debug display "FPS:%d,LV:%d@%d,%d,%d" | string in RAVEN.EXE, trigger unknown | RAVEN.EXE strings | not found |

### Saves (rom/saves/shadowcaster/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| none | no downloadable saves found (GameFAQs refuses automated access) | | | |
Own export: `saves/01_start.sav` (slot 1, Maorin in the courtyard; loads, verified). `saves/02_garden_part2.sav` (slot 2, Garden Ruins part two arrival; made 2026-12-01, `@saved2`).

## RAM map (for `game.json` "ram" watches and pokes)
Physical addresses with `svga-7800` and `BOOT` (DOS/4GW: in extended memory; `play.py find` does not search
there, `games/dos/shadowcaster/tools/scanram.py` (value per route), `trackram.py` (values that only fall while TOKENS repeat) and `patternram.py` (byte pattern across routes) do).
| Address | Size | Meaning | How found |
|---|---|---|---|
| 220983 | 4 | Kirt's current Life (25 at start) | 25 -> 22 after a hit, poke 19 shown on the life bar click (verified) |
| 220BF3 / 220BF7 | 4 / 4 | Power current / maximum, shared by all forms | max poke shown on the power bar click (verified) |
| 220BA4..220BAA | 1 each | forms owned: Kirt, Maorin, Caun, Opsis, Kahpa, Ssair, Grost | 0 -> 1 at the obelisk; pokes give the forms (verified) |
| ~~220704~~ | 2 | ~~a coordinate~~: a timer (2206F4 rises and 220704 falls by the same amount whatever the direction, while waiting too) | capture run 2026-12-01 |
| 220D52 / 220D54 | 2 / 2 | copies of x / y (64 units per tile?): x rises walking east, y falls walking north; pokes change nothing on screen and are overwritten by the next step | `work/sc/posscan2.py`-style scan (walk vs wait); the real position was not found in 1-4 MB |
| 2209xx-220Bxx | | per-form stat records (Life/Power/score/abilities), not decoded | peek |

## Emulation notes
- Sound Blaster (A32SBDG/A32SBFM, as GOG ships it) left on: every checkpoint "same" in frame, memory and disk;
  no sound-off route needed. A loaded state followed by keys gave the same result as the flat replay (`t2` test).
- The CD audio tracks play from the CUE; nothing for the pictures.
- Real time: nothing settles in play (sky and monsters move); `settle` runs its 300 frames.
- The attract demo after a plain BOOT is an in-engine demo, identical on every run.

## Checkpoints
| Name | What |
|---|---|
| title | Option Screen after the demo (`TITLE`) |
| start | first control in the Garden Ruins corridor |
| boleth | first Boleth killed (score 200) |
| obelisk | obelisk touched, Maorin icon in the panel |
| maorin | morphed into the Maorin |
| allforms | Kirt with all six forms poked and the panel refreshed |
| door | through the east door of the courtyard |
| saved | Option Screen after saving slot 1 (`SAVE` macro) |
| ruins2 | Garden Ruins part two: exit pad, game quits, `dos4gw raven restart` typed (cutscene skipped) |
| saved2 | Option Screen after saving `ruins2` in slot 2 (`SAVE:35:88:...`: slot 2 click verified) |
The `obelisk` route still holds the scout's wandering (automap open/close, a look around): it reproduces; a
shorter one (`left:60,up:90,w5,left:8,up:35` shows the obelisk) did not touch it reliably.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Player's Guide (manual), OCR text | https://archive.org/details/manual_Shadowcaster (text via archive.org/stream/.../Shadowcaster_djvu.txt) | story, Option Screen, tutorial, controls, forms | 2026-12-01 |
| Reference Card | https://archive.org/details/shadow-caster-reference | key list, form abilities | 2026-12-01 |
| Cluebook (ORIGIN) | https://archive.org/details/Shadowcaster_Cluebook | level names/numbers, monster stats, hints | 2026-12-01 |
| Wikipedia | https://en.wikipedia.org/wiki/ShadowCaster | release dates, engine, forms, CD levels | 2026-12-01 |
| RAVEN.EXE / ITEMTYPE.NFO strings | the dump | item names, messages, internal form names | 2026-12-01 |
| StrategyWiki, GameFAQs | strategywiki.org/wiki/ShadowCaster, gamefaqs.gamespot.com/pc/565003-shadowcaster | unavailable (HTTP 403) | 2026-12-01 |
| manualmachine.com | | not reachable from this session | 2026-12-01 |
archive.org file downloads are blocked (per-file hosts); the `stream/` pages give the OCR text.

## Open questions
- Position and facing bytes, level number: not settled (220704 moves with walking). A level warp would help most.
- Save slots 3-4 click positions (slot 1 35:38 and slot 2 35:88 verified).
- Game over captured (Boleth kill with Life poked to 1); the "You Have Died!" string never showed.
- Real position/facing: not found (see RAM map); a level warp may be possible by preparing the part-change files
  (`S5/`, `apdf`) and typing `dos4gw raven restart`: untried.
- Drinking a potion; Caun's and others' third to sixth abilities (how to select them).
- Enter = left click? (card; not proven).
- Which obelisk grants which form after the Maorin (cluebook walkthrough not read beyond level 1).
- Size gems: click position not found.
