# Status - game database

Current snapshot of the shared tooling and the games (rewritten as a snapshot 2026-11-20). History, newest first:
[progress-log.md](progress-log.md). Tool work that is wished for or planned: [backlog.md](backlog.md). The notes
this file accumulated from 2026-11-15 to 2026-11-20: [archive/status-2026-11-20.md](archive/status-2026-11-20.md).

Keep this file short: one line per platform and tool, the generated game table, what is next. A finished run
changes `game.json` ("work", "open") in its game folder and one line in the progress log, not this file.

## Platforms
Each session builds only the emulator it needs (`sh tools/setup_emu.sh PLATFORM`; no setup script, decided
2026-11-18). All backends: deterministic, exact savestates, peek/poke/RAM search, battery or file saves through
`play.py export` and `sav:`. RAM watches and `set:` follow the CPU's byte order (backend attribute `ENDIAN`).

| Platform | Backend (pinned commit) | Build | A game is | Not supported or untested | Notes |
|---|---|---|---|---|---|
| `gb`, `gbc` | gbemu-cli (headless SameBoy) | 9 s | `.gb` / `.gbc` | `--model sgb` hangs on the SGB transfer screen (capture in dmg) | [gb.md](emulator/gb.md) |
| `nes` | Mesen libretro core | 57 s | `.nes` (NES and Famicom) | Famicom Disk System, second controller, 6-letter Game Genie codes on bank-switched games | [nes.md](emulator/nes.md) |
| `snes` | Mesen-S libretro core | 53 s | `.sfc` / `.smc` | special-chip games untested | [snes.md](emulator/snes.md) |
| `sms` | Genesis Plus GX libretro core | 11 s | `.sms` | Game Gear, SG-1000, light gun, paddle, Reset button, Sega Card | [sms.md](emulator/sms.md) |
| `md` | Genesis Plus GX libretro core (the `sms` build) | 11 s | `.md` / `.gen` / `.bin` (Mega Drive and Genesis) | Mega-CD, 32X, lock-on, second pad, mouse, light guns, `.smd` dumps; no game registered yet (backend 2026-11-20) | [md.md](emulator/md.md) |
| `dos` | DOSBox Pure libretro core | 32 s | a ZIP of the game's files | CD images and installers, mouse tokens, sound card choice; `cga`/`tandy` lose the palette on a state load (use `ega`) | [dos.md](emulator/dos.md) |
| `apple2` | AppleWin libretro core (needs cmake) | 78 s | a disk image or a ZIP of disk images | reset keys, hard disk images with a real game, held keys / auto-repeat | [apple2.md](emulator/apple2.md) |
| `amiga` | PUAE libretro core | 90 s | an ADF or a ZIP of ADFs; Kickstart ROMs in `rom/kickstart/` | `.ipf`, hard disk / WHDLoad, CD32 / CDTV, write-protected disks | [amiga.md](emulator/amiga.md) |
| `c64` | VICE x64sc libretro core | 21 s | a D64/G64 (or a ZIP of them), PRG/T64, TAP or CRT | second drive, audio, paddles/mouse/light pen; G64, D71/D81, tapes and cartridges untested; first game Phantasie (2026-11-21) | [c64.md](emulator/c64.md) |
| `ps1` | Beetle PSX libretro core, software renderer (+ OpenBIOS for tests) | 3 min | a CHD disc image (intake converts .cue/.bin); the region's real BIOS in `rom/bios/` | multi-disc, analog pad, port 2, memory card 2, `.pbp`/`.iso`/`.m3u`, `--patch` on discs; discs over 100 MB do not fit the vault; no game registered yet (backend 2026-11-26) | [ps1.md](emulator/ps1.md) |
| `jaguar` | Virtual Jaguar libretro core (boot ROMs built in) | 41 s | a `.j64` / `.jag` cartridge | Jaguar CD, port 2 and other controllers, cheat codes; no game registered yet (backend 2026-11-27) | [jaguar.md](emulator/jaguar.md) |
| `n64` | Mupen64Plus-Next libretro core, software renderer Angrylion Plus + low-level RSP cxd4 (needs libgl-dev, nasm: installed by the target) | 80 s | a `.z64` / `.v64` / `.n64` cartridge (stored as `.z64`) | 64DD, Transfer Pak, ports 2-4, bare `.eep`/`.sra`/`.fla`/`.mpk` saves (backend 2026-12-08; first game WinBack) | [n64.md](emulator/n64.md) |

## Tools
| Tool | State |
|---|---|
| `vault.py` | game data (ROMs, dumps, patches, saves, Kickstarts, PS1 BIOS) to and from the private repository `ryz/game-hacking-r`, one folder per game, SHA-1 checked; ROMs only after a boot check (2026-11-21); ROMs over 100 MB as the owner's download link (`--url`, 2026-11-28) |
| `intake.py`, `patch.py` | register a ROM (header, hashes, boot probe), owner's patches applied in order (IPS, BPS, UPS) |
| `emu.py` | tokens, macros with arguments, checkpoints; a checkpoint chain is built once, each link cached, under a lock (2026-11-20) |
| `play.py` | persistent session for exploring: do / undo / snap / checkpoint / goto / find / dump / diff / sample / record / export / text; native pictures, `call=N` in every status line (2026-11-20) |
| `preview.py` | candidate routes or a plan file in parallel on one sheet, played as `shoot.py` plays them; `?` marks, `--timeline`, `--text`, `--peek`, `--set` (2026-11-20; replaces ten per-game `try.py` copies) |
| `shoot.py` | replay, `--verify`, `--publish[-only]`, `--only`, `--prune`; `--jobs N` (default 4); identical pictures reported by `--only` and by `snap`; the set's own `shots.txt` gives the order (2026-11-20) |
| `cachecheck.py` | every checkpoint: flat replay vs chained build vs cache hit vs the existing cache, with a sheet (2026-11-20; replaces five per-game copies) |
| `lenses.py` | which shots the three lens documents use, rows without a shot |
| `x3.py` | enlarged copies on demand; sets hold native pictures only (owner's rule 2026-11-20) |
| `gamestable.py` | writes the game tables below and in `README.md` from each `game.json` |
| `dis6502.py` | 6502 disassembler for NES games |
| `dis68k.py` | 68000 disassembler for Mega Drive and Jaguar games (capstone) |
| `dismips.py` | MIPS disassembler for Nintendo 64 games: live RAM after a route or the cartridge, `--xref` through `lui` pairs and `jal` (own decoder) |

Tests: `python3 -m pytest -q tests` (102, on generated test ROMs, disks and a test disc for all twelve platforms; a platform's
tests are skipped when its emulator is not built).

**Published sets re-verified with the 2026-11-20 tools** (chained checkpoint builds, parallel replays), each
from an empty cache against the committed pictures (`shoot.py SLUG SET --verify --published`):

| Set | Result | Cold verify |
|---|---|---|
| `dos/wizardry-3` main | 228/228 (2026-11-20) | 64 s with 4 processes, 201 s with 1 (the capture run reported about 15 minutes with the old tools) |
| `dos/might-and-magic-2` main | 228/228 (2026-11-20) | 213 s with 4 processes (11 min CPU) |
| `snes/shin-megami-tensei` main | 56/56 (2026-11-20) | 428 s with 4 processes: 41 checkpoints in one line (depth 37), so the chain is built by one process while the others wait; no cold figure from the old tools to compare with |

Still to do as dumps arrive: `apple2/wizardry` (main, start), `amiga/dungeon-master` (main, start),
`nes/megami-tensei-2`; optional `gb/pokemon-blue`, `sms/phantasy-star`. The Apple II
and Amiga sets need their uncommitted save disks rebuilt first (routes in each `saves/README.md`).

## Games
Generated by `python3 tools/gamestable.py` from each game's `game.json` ("work", "open"), its published sets and
its lens documents. Do not edit between the markers.

<!-- games:begin -->
| Game | Folder | Sets (shots) | Three lenses | Open |
|---|---|---|---|---|
| Wizardry Empire | `games/gbc/wizardry-empire/` | own tools | - | see games/gbc/wizardry-empire/translation/docs/status.md |
| Pokémon Blue Version | `games/gb/pokemon-blue/` | [main](../games/gb/pokemon-blue/shots/main/index.md) 92, [seq-fishing](../games/gb/pokemon-blue/shots/seq-fishing/index.md) 15, [seq-fly](../games/gb/pokemon-blue/shots/seq-fly/index.md) 9 | no | trainer "!" spotting, a PC box with Pokémon, Safari BAIT, stone evolution, Rocket Hideout; the MID recipe has never been shown on screen; model sgb hangs on the transfer screen (capture in dmg) |
| Deep Dungeon III: Yuushi e no Tabi | `games/nes/deep-dungeon-3/` | [main](../games/nes/deep-dungeon-3/shots/main/index.md) 74 | no | castle master, other towns' item shops/temples, lit cave |
| Dragon Quest (Famicom, English translation patch) | `games/nes/dragon-quest/` | [main](../games/nes/dragon-quest/shots/main/index.md) 67 | no | shop_keys, swamp, bridge, check_command, a rainbow-bridge clip set, the middle floors of the Dragon King's castle, a retake of commands_window (cursor blinked off) |
| Dungeon Magic: Sword of the Elements (NES, USA) | `games/nes/dungeon-magic/` | [main](../games/nes/dungeon-magic/shots/main/index.md) 41 | no | the King, camp, swords, bosses beaten, Darces, ending |
| Final Fantasy | `games/nes/final-fantasy/` | [main](../games/nes/final-fantasy/shots/main/index.md) 84, [start](../games/nes/final-fantasy/shots/start/index.md) 40 | yes | level-up message, Princess and ending scenes, deeper dungeon floors (WARP reaches floor 1 only), ship sailing at sea, Sea Shrine and Flying Fortress, Sell/TRADE/DROP screens |
| Fire Emblem: Ankoku Ryuu to Hikari no Tsurugi | `games/nes/fire-emblem/` | [main](../games/nes/fire-emblem/shots/main/index.md) 81, [start](../games/nes/fire-emblem/shots/start/index.md) 38 | yes | vendor and secret shop not found; start set reaches the castle by the scout's turn-1 warp (warp on turn 4 gave no CASTLE); other promotion items, player Mamkute, mid-game bosses (Camus, Gharnef) not fought; ending not reached |
| The Legend of Zelda | `games/nes/legend-of-zelda/` | [main](../games/nes/legend-of-zelda/shots/main/index.md) 75, [start](../games/nes/legend-of-zelda/shots/start/index.md) 31 | yes | Ganon fight (room warp shows no Ganon), hidden caves (money game, door repair), potion/food/raft/ladder in use, item cellars, Second Quest dungeon differences |
| Little Samson | `games/nes/little-samson/` | [main](../games/nes/little-samson/shots/main/index.md) 77, [start](../games/nes/little-samson/shots/start/index.md) 27 | yes | items other than the heart; Gamm/K.O. opening stages and opening bosses; Samson's shaft climb; 1A beast life; final boss and ending |
| Digital Devil Story: Megami Tensei (Famicom, English translation patch) | `games/nes/megami-tensei/` | [main](../games/nes/megami-tensei/shots/main/index.md) 88 | no | other sections' wall graphics after a warp, stairs prompt shot |
| Digital Devil Monogatari: Megami Tensei II (Famicom, English translation patch) | `games/nes/megami-tensei-2/` | [main](../games/nes/megami-tensei-2/shots/main/index.md) 67 | no | a CHAT join, automap, Nebro and later bosses, first-person maze maps |
| Might and Magic: Secret of the Inner Sanctum | `games/nes/might-and-magic/` | [main](../games/nes/might-and-magic/shots/main/index.md) 93 | no | services in the other towns, spells above level 1, Bribe/Giveup |
| River City Ransom | `games/nes/river-city-ransom/` | [main](../games/nes/river-city-ransom/shots/main/index.md) 94, [start](../games/nes/river-city-ransom/shots/start/index.md) 26 | yes | bosses Rocko, Blade, Thor, Ivan, Otis, Tex; Javelin Man and Fatal Steps on screen; chain, trash can, rock, tire; 2P mode |
| Sweet Home | `games/nes/sweet-home/` | [main](../games/nes/sweet-home/shots/main/index.md) 94, [start](../games/nes/sweet-home/shots/start/index.md) 26 | yes | game over; Emi's key on a locked door; honest first battle; win screens beyond maggots; item pickup, trade, level-up, CALL result; final area and endings; no Game Genie/TCRF (sites blocked) |
| Wizardry: Proving Grounds of the Mad Overlord (NES, USA) | `games/nes/wizardry/` | [main](../games/nes/wizardry/shots/main/index.md) 71, [compare-maze](../games/nes/wizardry/shots/compare-maze/index.md) 9 | no | Identify, spinner, teleport square; party_dead retake |
| Wizardry: Knight of Diamonds - The Second Scenario (NES, USA) | `games/nes/wizardry-2/` | [main](../games/nes/wizardry-2/shots/main/index.md) 91, [compare-maze](../games/nes/wizardry-2/shots/compare-maze/index.md) 11 | no | Sell/Identify, darkness, spinner, level drain, floor 4 room fight |
| The Legend of Zelda: A Link to the Past | `games/snes/link-to-the-past/` | [main](../games/snes/link-to-the-past/shots/main/index.md) 82, [start](../games/snes/link-to-the-past/shots/start/index.md) 28 | yes | start set ends at the castle garden (castle, Zelda's cell, sewer escape and Sanctuary not played honestly); bosses other than Ganon (Armos Knights, Agahnim) and dungeon monsters; Fire/Ice Rod frames, swimming, Dark World village exteriors |
| Shin Megami Tensei (Super Famicom, English translation patch) | `games/snes/shin-megami-tensei/` | [main](../games/snes/shin-megami-tensei/shots/main/index.md) 56 | no | no demon has joined (negotiation needs a Bead; item list not found in RAM), so no summoning, fusion or terminals; the second dream needs a flag poke (real trigger unknown) |
| Phantasy Star | `games/sms/phantasy-star/` | [main](../games/sms/phantasy-star/shots/main/index.md) 109, [battles](../games/sms/phantasy-star/shots/battles/index.md) 18, [loops](../games/sms/phantasy-star/shots/loops/index.md) 4, [seq-dungeon-door](../games/sms/phantasy-star/shots/seq-dungeon-door/index.md) 4, [seq-dungeon-stairs](../games/sms/phantasy-star/shots/seq-dungeon-stairs/index.md) 4, [seq-dungeon-turn](../games/sms/phantasy-star/shots/seq-dungeon-turn/index.md) 6, [seq-dungeon-walk](../games/sms/phantasy-star/shots/seq-dungeon-walk/index.md) 6 | yes | the ending (Dark Falz trigger, likely floor 3B/3C squares coded 7), Noah joining, Odin's cure, vehicles in use, RUN/DRP, spells cast, a trap, milestone saves, battle retakes in the real boss rooms |
| Sword of Vermilion | `games/md/sword-of-vermilion/` | [main](../games/md/sword-of-vermilion/shots/main/index.md) 136, [seq-aries](../games/md/sword-of-vermilion/shots/seq-aries/index.md) 7, [seq-boss](../games/md/sword-of-vermilion/shots/seq-boss/index.md) 14, [seq-ending](../games/md/sword-of-vermilion/shots/seq-ending/index.md) 12, [start](../games/md/sword-of-vermilion/shots/start/index.md) 35 | yes | the bosses' real cave squares and the ring quest played on foot (bosses and ending are poked); rings after Wisdom; Watling, Barrow, Tadcaster, Swaffham and Hastings not shot; Malaga talk; message-speed option; Sangua and other spells cast; a church save after Parma |
| Amberstar | `games/dos/amberstar/` | [main](../games/dos/amberstar/shots/main/index.md) 42, [start](../games/dos/amberstar/shots/start/index.md) 20 | yes | a won fight and its rewards, companions joining, shops open (hours), magic, horse riding, automap with light, the lock screen of doors, more monster kinds |
| Beyond Zork: The Coconut of Quendor (DOS) | `games/dos/beyond-zork/` | [main](../games/dos/beyond-zork/shots/main/index.md) 100, [start](../games/dos/beyond-zork/shots/start/index.md) 34 | yes | level 2 and beyond, the cellar after the door locks (light, wine for the cook), lighthouse upper floors, Fields of Frotzen, Skyway and Gurth City beyond the market, potion and scroll effects |
| Darklands | `games/dos/darklands/` | [main](../games/dos/darklands/shots/main/index.md) 71, [start](../games/dos/darklands/shots/start/index.md) 36 | yes | potion brewing (ingredients not sold in Schleswig), a successful prayer, mines/castles/monasteries, copy-protection quiz never triggered |
| Doom | `games/dos/doom/` | [main](../games/dos/doom/shots/main/index.md) 64, [start](../games/dos/doom/shots/start/index.md) 30 | yes | key doors and keycards, the secret ninth maps and their tallies, a clear spectre and a demon-only frame, gibs, env_e3m1 (a wall close-up), sound on |
| Eye of the Beholder | `games/dos/eye-of-the-beholder/` | [main](../games/dos/eye-of-the-beholder/shots/main/index.md) 90, [start](../games/dos/eye-of-the-beholder/shots/start/index.md) 41 | yes | level-1 ladder not working after a warp (level change by save only); flinds, rations, scrolls (Scribe), pressure plates, NPCs, levels 4-12 not captured; LEVELn.INF wall mapping not decoded |
| Ishar: Legend of the Fortress | `games/dos/ishar/` | [main](../games/dos/ishar/shots/main/index.md) 61, [start](../games/dos/ishar/shots/start/index.md) 30 | yes | spell casting effect, pick lock result and signpost reading not seen; more opponents (enemy table EN1.FIC not decoded), temple, caves and the walled town not found; region-name rule after section changes; units part of gold |
| Master of Orion | `games/dos/master-of-orion/` | [main](../games/dos/master-of-orion/shots/main/index.md) 86, [start](../games/dos/master-of-orion/shots/start/index.md) 31 | yes | spy reports; Map environments/minerals views; save-slot names; wrong copy-protection answer effect; other monsters and random events |
| MechWarrior | `games/dos/mechwarrior/` | [main](../games/dos/mechwarrior/shots/main/index.md) 61, [start](../games/dos/mechwarrior/shots/start/index.md) 33 | yes | no honest kill (enemy destroyed by an armour poke); battles on arctic/tropical planets and lancemates in battle not shown; story scenes and ending not reached |
| Might and Magic Book One: The Secret of the Inner Sanctum (DOS) | `games/dos/might-and-magic/` | [main](../games/dos/might-and-magic/shots/main/index.md) 249 | yes | surprise message, search find, rest interrupted, surrender accepted, impostor, Eye of Goros, Astral door, wall sets decoded from WALLPIX.DTA, Fire Ball hitting the party (unexplained) |
| Might and Magic II: Gates to Another World (DOS) | `games/dos/might-and-magic-2/` | [main](../games/dos/might-and-magic-2/shots/main/index.md) 228, [start](../games/dos/might-and-magic-2/shots/start/index.md) 52 | yes | hireling hire, Cartographer automap, elemental shrines and lords, bashing a locked door, time travel by the game's own means (YEAR poke used), temple cure and spell purchase transactions, a won fight and a purchase in the start set (the new party has 0 gold; the only encounter met on foot near Middlegate, ten Orcs at C2 (2,5), beats it) |
| Populous | `games/dos/populous/` | [main](../games/dos/populous/shots/main/index.md) 41, [start](../games/dos/populous/shots/start/index.md) 18 | yes | world-name generator (5 Conquest names known); knight and query shield not seen; behaviour modes and a battle close-up not shot; score rule |
| Quake | `games/dos/quake/` | [main](../games/dos/quake/shots/main/index.md) 47, [start](../games/dos/quake/shots/start/index.md) 35 | yes | Zombie action shot (no close spot found in E1M3); E1M7 ending text (Chthon killed by the lightning traps); underwater view; first weapon pickup and first secret in E1M1 not routed honestly; a loaded state plus keys diverges from the flat replay (DOSBox Pure core: checkpoint routes must stay flat) |
| Questron II | `games/dos/questron-2/` | [main](../games/dos/questron-2/shots/main/index.md) 80, [start](../games/dos/questron-2/shots/start/index.md) 23 | yes | the Realm of the Sorcerers (second continent, how to cross), tombs and 3-D dungeons, Board/Dismount transport, the Gold Key door in Redstone Castle, bank, rank-gated shop stock, encounter table and monster HP in RAM |
| ShadowCaster | `games/dos/shadowcaster/` | [main](../games/dos/shadowcaster/shots/main/index.md) 54, [start](../games/dos/shadowcaster/shots/start/index.md) 23 | yes | Garden Ruins part two beyond its arrival (Super Boleth, chest, wands, teleporter to Flooded Palace), later levels and bosses; potion drinking; position/level RAM and a level warp |
| Spear of Destiny | `games/dos/spear-of-destiny/` | [main](../games/dos/spear-of-destiny/shots/main/index.md) 95, [start](../games/dos/spear-of-destiny/shots/start/index.md) 24 | yes | SS and dog close-ups, key doors, pickups (25-clip box, one-up), secret elevator use, floors 9/12/14 env views, game over by losing all lives; mission packs (Return to Danger, Ultimate Challenge) not in this ZIP |
| Star Control II | `games/dos/star-control-2/` | [main](../games/dos/star-control-2/shots/main/index.md) 62, [start](../games/dos/star-control-2/shots/start/index.md) 35 | yes | Ilwrath fight after the moon base not won (Starbase: Outfit Starship, Shipyard, module and ship prices not seen); more aliens in conversation (Spathi, Zoq-Fot-Pik, Melnorme trade, Syreen, Arilou); lander life-forms and hazards on screen; QuasiSpace; Super Melee victory screen |
| Ultima I: The First Age of Darkness (DOS) | `games/dos/ultima/` | [main](../games/dos/ultima/shots/main/index.md) 201, [start](../games/dos/ultima/shots/start/index.md) 52 | yes | starbase docking and ship choice, pub seduction, Steal spell |
| Ultima II: The Revenge of the Enchantress (DOS) | `games/dos/ultima-2/` | [main](../games/dos/ultima-2/shots/main/index.md) 226, [start](../games/dos/ultima-2/shots/start/index.md) 48 | yes | Up ladder and Blink spells, fleeing, natural-kill loot; start set without Lord British's healing (his castle is on an island, not reachable on foot at the start) |
| Ultima III: Exodus (DOS) | `games/dos/ultima-3/` | [main](../games/dos/ultima-3/shots/main/index.md) 260, [start](../games/dos/ultima-3/shots/start/index.md) 60 | yes | Surmandum failing into ashes, lava damage without the Mark of Fire, starvation and poison per turn |
| The Ultimate Doom | `games/dos/ultimate-doom/` | [main](../games/dos/ultimate-doom/shots/main/index.md) 65, [start](../games/dos/ultimate-doom/shots/start/index.md) 33 | yes | spectre in action; keys and key doors; secret map tallies; Doom II, Final Doom and the Master Levels in the same ZIP need their own slugs |
| Wizardry: Proving Grounds of the Mad Overlord (DOS) | `games/dos/wizardry/` | [main](../games/dos/wizardry/shots/main/index.md) 208 | yes | Murphy's ghost and the keys (floor 1 statues never offer a search), spinner, criticals, stoning, body recovery |
| Wizardry II: The Knight of Diamonds (DOS) | `games/dos/wizardry-2/` | [main](../games/dos/wizardry-2/shots/main/index.md) 212 | yes | floor 2 (16,3) room (doors open outward only), floor 6 fixed fight, spinners, stones |
| Wizardry III: Legacy of Llylgamyn (DOS) | `games/dos/wizardry-3/` | [main](../games/dos/wizardry-3/shots/main/index.md) 228 | yes | Abdul's sale and coffer (floor 5), floor 6 dragon room fight |
| Wolfenstein 3D | `games/dos/wolfenstein-3d/` | [main](../games/dos/wolfenstein-3d/shots/main/index.md) 80, [start](../games/dos/wolfenstein-3d/shots/start/index.md) 30 | yes | silver key door, food and extra-life pickups, secret floors, Hitler's ghosts and the god-mode face not shot; why a loaded state differs from the flat replay in actor memory |
| The Bard's Tale: Tales of the Unknown | `games/apple2/bards-tale/` | [main](../games/apple2/bards-tale/shots/main/index.md) 132, [start](../games/apple2/bards-tale/shots/start/index.md) 45 | yes | riddle answers and Kylearan's tower quest objects not played; bard tune effects and most spell codes unmeasured (manual unreachable); a fight won honestly with real rewards; disk 4 never asked for (Mangar's Tower is on disk 3) |
| The Bard's Tale III: Thief of Fate | `games/apple2/bards-tale-3/` | [main](../games/apple2/bards-tale-3/shots/main/index.md) 110, [seq-automap](../games/apple2/bards-tale-3/shots/seq-automap/index.md) 18, [seq-dungeon-walk](../games/apple2/bards-tale-3/shots/seq-dungeon-walk/index.md) 29, [start](../games/apple2/bards-tale-3/shots/start/index.md) 54 | yes | a won fight with its rewards; game over (party wipe); the ending (Tarjan's fight not won: monster counts not found in RAM); encounter switch; Chronomancer travel; Hawkslayer joining; Malefia 2A-2C maps; square flag bytes |
| Might and Magic Book One: The Secret of the Inner Sanctum | `games/apple2/might-and-magic/` | [main](../games/apple2/might-and-magic/shots/main/index.md) 308 | yes | not scouted as a game of its own (the DOS routes were carried over); disk side 4 not reached |
| Might and Magic II: Gates to Another World | `games/apple2/might-and-magic-2/` | [main](../games/apple2/might-and-magic-2/shots/main/index.md) 220, [start](../games/apple2/might-and-magic-2/shots/start/index.md) 45 | yes | Sheltem fight not won (no ending shots); Earth/Water plane looks, Unlock, Use, hirelings, training level-up not shot |
| Questron | `games/apple2/questron/` | [main](../games/apple2/questron/shots/main/index.md) 111, [start](../games/apple2/questron/shots/start/index.md) 30 | yes | cathedral services and urn routine, spells in use, traps and chest/safe finds, transport rides, wandering merchants not captured |
| Wizardry: Proving Grounds of the Mad Overlord | `games/apple2/wizardry/` | [main](../games/apple2/wizardry/shots/main/index.md) 304, [start](../games/apple2/wizardry/shots/start/index.md) 47 | yes | see the playbook, "Not captured" |
| Wizardry II: The Knight of Diamonds | `games/apple2/wizardry-2/` | [main](../games/apple2/wizardry-2/shots/main/index.md) 229, [start](../games/apple2/wizardry-2/shots/start/index.md) 35 | yes | not shown: R)un, Q)uick, S)tatus, Dispell's effect, the staff in use, paying a fee (the well's Y returned to the Castle), floor 4 random groups, floor 6 fixed fights (High Priest) |
| Wizardry III: Legacy of Llylgamyn | `games/apple2/wizardry-3/` | none | no | not scouted: next step game-scout with rom/saves/apple2/wizardry-3/00_transfer.sav (rebuilt by wizardry-2's tools/transfer.py) |
| Wizardry IV: The Return of Werdna | `games/apple2/wizardry-4/` | none | no | not scouted |
| Wizardry V: Heart of the Maelstrom | `games/apple2/wizardry-5/` | none | no | not scouted |
| Dragonflight | `games/amiga/dragonflight/` | [main](../games/amiga/dragonflight/shots/main/index.md) 113, [start](../games/amiga/dragonflight/shots/start/index.md) 24 | yes | won fight (opponent hit points not found), Healing cast (target click not taken), potion recipes beyond one, shops of Pegana and other towns, dungeon stairs and other dungeons, ship, dragon, Brindil-Bun and the other towns; manual not reachable |
| Dungeon Master | `games/amiga/dungeon-master/` | [main](../games/amiga/dungeon-master/shots/main/index.md) 111, [start](../games/amiga/dungeon-master/shots/start/index.md) 37 | yes | a teleporter, pressure plate, chest, scroll, three creature kinds, Gando's mirror, a few actions (KICK, WAR CRY, CALM, INVOKE) |
| Phantasie | `games/c64/phantasie/` | [main](../games/c64/phantasie/shots/main/index.md) 77, [start](../games/c64/phantasie/shots/start/index.md) 39 | yes | game over; other towns and wilderness sections; dungeon floors beyond the first rooms; scroll reading; spell names; greetings result |
| Wasteland | `games/c64/wasteland/` | [main](../games/c64/wasteland/shots/main/index.md) 124, [start](../games/c64/wasteland/shots/start/index.md) 49 | yes | game over not reached; NPC talk and shop lists in the later towns, Quartz Emporium; Savage Village, mine shaft, Desert Nomads not shot; Sleeper Base/Base Cochise identified by content (reached by a poked entry record); Utils Copy/Restart and the disk-9 editor not tried |
| Resident Evil 3: Nemesis | `games/ps1/resident-evil-3-nemesis/` | [main](../games/ps1/resident-evil-3-nemesis/shots/main/index.md) 70, [start](../games/ps1/resident-evil-3-nemesis/shots/start/index.md) 41 | yes | dodge not caught on a frame; Carlos as a playable character, Grave Digger and later live selections (story-gated, not present after a warp); Nemesis with the rocket launcher; Mercenaries and epilogues (need a cleared save); about 25 warp targets black or prompt-only; English manual not found |
| Resident Evil: Director's Cut - Dual Shock Ver. | `games/ps1/resident-evil-directors-cut-dual-shock/` | [main](../games/ps1/resident-evil-directors-cut-dual-shock/shots/main/index.md) 119, [start](../games/ps1/resident-evil-directors-cut-dual-shock/shots/start/index.md) 35 | yes | crows, Yawn, wasps, adders, sharks and Neptune (story-gated rooms, flag array not found); the ending; RADIO; Chris's own events with Rebecca; saves later in the game; the DualShock's analog stick and vibration are not set up (digital pad only) |
| Silent Hill | `games/ps1/silent-hill/` | [main](../games/ps1/silent-hill/shots/main/index.md) 98, [start](../games/ps1/silent-hill/shots/start/index.md) 35 | yes | Creepers not met; Split Head kill and later areas (church, hospital, central town) not shot (warp saves reach any map); knife/pipe melee, health colours on the Status tab, Controller Config; radio static is sound only; the cafe-to-town checkpoint pokes Harry to the door |
| Alien vs Predator | `games/jaguar/alien-vs-predator/` | [main](../games/jaguar/alien-vs-predator/shots/main/index.md) 129, [start](../games/jaguar/alien-vs-predator/shots/start/index.md) 28 | yes | boot logo (ntsc-bios model, no per-shot model in shoot.py); medkit/food/security card pick-ups, med-lab First Aid, Predator health reserve, the self-destruct and escape-capsule terminal pages (endings and timer shown by poke) |
| WinBack: Covert Operations | `games/n64/winback/` | none | no | no story stage cleared yet: stage-clear and SAVE? screens and a story save are missing; Trial stage checkpoints 04/24/31 stand in their opening scenes; versus needs controllers in ports 2-4 |
<!-- games:end -->

## Container notes
- Dumps, patches, downloaded saves, Kickstart ROMs and transfer disks exist only in the container that received
  them. A new container needs the owner's uploads again; the Apple II Wizardry transfer disks are rebuilt from
  the `final` checkpoints with each game's `tools/transfer.py`.
- Research hosts allowed by the environment: GameFAQs, TCRF, Data Crystal, StrategyWiki, Wikipedia,
  gamehacking.org, Kodewerx, archive.org. GameFAQs, TCRF and StrategyWiki answer automated requests with 403:
  agents note them as unavailable and do not work around it.

## Next
- Queue (halted by the owner 2026-11-19): Wizardry II (Apple II) capture; Wizardry III, IV, V (Apple II) scouts.
- Re-verify published sets with the new tools as dumps become available (above).
- Playbooks written before 2026-11-20 have no "Read first" block: the next run on a game writes it
  (`skills/game-capture/skill.md`, step 8).
- Twelve `maps.py`, four `roster.py` and four `transfer.py` still live per game; the Wizardry ones on one
  engine are candidates for a shared module (`backlog.md`). Not touched without the dumps to test against.
- Might and Magic 1 exists on NES, DOS and Apple II: a comparison of the three versions is possible from the sets.
- A database export step once the target schema is known.
