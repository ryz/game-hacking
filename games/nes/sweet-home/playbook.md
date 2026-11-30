# Sweet Home - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/sweet-home.nes` (Japanese original, no patch), model ntsc. `python3 tools/play.py --name sweet-home
  start sweet-home --route @start` (entrance hall, Kazuo in control, all five alive, default names).
- **Text is Japanese** (kana only). Glosses for every screen: `design/interface.md` (the old Menus section lives
  there now). The name keyboard has no Latin letters: routes keep the default names.
- **Sets (2026-11-30):** `start` 26 shots (intro to the first save, honest), `main` 94 shots (menus, every tool
  but the key at work, 22 rooms, all 24 enemies + Lady Mamiya in two forms, battle commands, death). Lenses written.
- **ROOM WARP (the key shortcut):** from `@start` (Kazuo selected) `WA:RR:XX:YY` puts Akiko in room RR at x/y and
  switches to her (the CHANGE redraws the room cleanly); `WT`, `WS`, `WE` do the same for Taguchi, Asuka, Emi; with
  Akiko selected, `WK:RR:XX:YY` brings Kazuo (`@start,WA:20:C8:78,WK:20:B8:68`). Positions must be 8 mod 16
  (`78`, `88` ...): an x like `70` freezes the controls (fine for a still picture). A spot that is not floor makes
  the member scream "きゃー!! たすけてー!" - pick another spot. Pokes must come AFTER the field menu opened (the
  macros do this): poked before, the menu writes the old values back.
- **Forced battle with a chosen enemy:** `FIGHTS:EE` (Asuka, from `@s_hall,right:40,w120,settle,a,w30`, then
  `right:100,w120,settle,w200,settle`) or `FIGHTA:EE` (Akiko after `WA`). EE = 624E enemy id 00-17, 1D/1E Lady
  Mamiya (list in design/content.md). The freeze must be dropped (`unfreeze`) before the enemy can die.
  Kill: `unfreeze,...,poke:6252=00,a` (enemy HP 6252, 8-bit, dies below 0) - works on maggots, NOT on the zombie.
- **Macros:** `TITLE`, `NEWGAME`, `GLASS`, `HALL` (scout), `WA/WT/WS/WE/WK`, `FIGHTS/FIGHTA`, `PACE` (right/left).
- **Checkpoints:** `title`, `start`, `s_glass`, `s_hall`, `s_room1f`, `s_fresco1`, `s_saved` (after the save in
  room 1F, start-set end), `s_team`, `battle_doll`, `hall0`.
- **Menu input:** open with A, wait `w40`; `down:4,w20` per entry. After a walk add `w30` before the next
  direction or the press is lost. Doorway squares allow only up/down.
- **Messages:** field messages type and wait for A (`w120`-`w150` before it); battle messages advance alone
  (pick frames with `preview.py --timeline`).
- **Death:** `poke:6197=03` (Asuka) then FIGHT against the zombie: hit flash, wall scene, "しんでしまった!", CHANGE list.
- **Poison:** `poke:6180+char=01` -> "X は どくに おかされた!"; Akiko's first-aid kit cures it.
- **Open:** game over (poking all HP/status dead did not trigger it), Emi's key on a real locked door (two
  doors tried: "nothing happened"), honest first battle (the hall walk from s_hall never hit an encounter zone),
  win screen against anything but maggots, item pickup, level-up, final area (room 19 is dark at warp spots).

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | Sweet Home / スウィートホーム (title screen, verified) |
| Platform / model used | Famicom, ntsc (see `game.json`) |
| Release (region, year) | Japan only, 15 December 1989 (Wikipedia, Data Crystal); dump CRC32 6ab7673a = "Sweet Home (Japan)" retail (a "Sample" prototype exists, Data Crystal) |
| Developer / publisher | Capcom / Capcom; director Tokuro Fujiwara; tie-in to Juzo Itami's film (title screen: "1989 ©イーティー", "1989 ©CAPCOM") |
| Genre | horror role-playing game, top-down exploration, first-person turn-based battles |
| Players / save system | 1 player; battery save (MMC1, 8 KiB), one game, SAVE from the field menu at any time (verified) |

## Boot sequence
- Intake probe: `work/intake/nes/sweet-home/sheet.png`: the title is static, no attract mode (verified to frame 2400).
- `TITLE` = `w120` (title "PRESS START", verified).
- New game (no save in SRAM): Start -> "かずお ぷれいやーの なまえを かえますか? はい/いいえ" (change Kazuo's
  name? yes/no). `right,w20,a` = No -> intro. Yes opens a hiragana keyboard (not used).
- Intro runs by itself (no input needed, verified): the van arrives at the mansion with narration (the frescoes of
  Mamiya Ichirou), the door screen, the five enter, the door shuts, Lady Mamiya (まみやふじん) appears and curses
  them, rubble blocks the entrance; Kazuo: "let's look for another exit". Control at about frame 5400 after the
  answer. `NEWGAME` = `start,w200,right,w20,a,w5400` (verified as one route from power-on).
- With a save in SRAM, Start on the title goes straight back into the saved game (no menu; verified with
  `sav:01_start,w120,start,w200`). To start fresh, GIVE UP first or boot without `sav:`.

## Controls
| Context | Button | Action | Status |
|---|---|---|---|
| Title | Start | new game (name prompt) or continue the save | verified |
| Field | D-pad | walk; one 16-pixel square takes about 32 frames | verified |
| | A | field menu | verified |
| | B | HP list (たいりょく, "stamina") of all five | verified |
| | Start | pause: "ストップ!" | verified |
| | Select | nothing seen | verified (one try) |
| Menus | A / B | confirm / back | verified (A); B source |
| Messages | A | next page / close (after the text has finished) | verified |
| Battle | A on a command | see Menus | verified |
| Pray gauge | A | stops the moving bar 0-4 | verified |

Input timing: default press (hold 8, wait 40) works; menus need `w20` after opening before the first move
(`w40` right after a walk), single `down:4` presses. See "Read first" for the CHANGE list quirk.

## Menus (Japanese, gloss)
Moved to `design/interface.md` (screen inventory with every menu, prompt and its gloss).

## Game structure
- Five characters, ids 0-4 in RAM order (verified: tool slots and HP): Kazuo かずお (director, lighter
  ライター, HP 150), Akiko あきこ (nurse, first-aid kit, 100), Taguchi たぐち (cameraman, camera, 120), Asuka あすか
  (restorer, vacuum そうじき, 100), Emi えみ (Kazuo's daughter, key, 100). Roles: source (archive.org longplay notes).
- Teams of up to three; others stay where they were left (source, verified for a team of two). CALL in battle
  brings in a member from elsewhere (source).
- Mansion: entrance hall (room 55) -> main hall (00, a big scrolling room with a staircase north, a floor gap
  "はしに なるような ものがあれば" = if only I had something to bridge it) -> rooms left/right. 79 room numbers
  (Data Crystal list in the RAM map). Floors: ground floor, 2nd floor, basement, cavern; final area (19).
- Progress is by tools and items: glass -> vacuum, locked doors -> key, ropes/obstacles -> lighter, frescoes ->
  camera/look, poison -> first-aid kit (source, glass verified). Boards bridge gaps; tonics heal (source).
- Dead characters stay dead; replacement items appear near their bodies (source). Five endings by survivors (source).

## Shot plan
Done 2026-11-30 (main 94, start 26); remaining items are in "Read first" Open and game.json "open".
Main set (~45). Reach: P = play from a checkpoint, F = forced battle poke, K = poke.
- [ ] `title_screen` title - `@title` (have)
- [ ] `intro_van`, `intro_narration`, `intro_door`, `intro_enter`, `intro_lady_mamiya`, `intro_trapped` cutscene - `@title,start,w200,right,w20,a,wN` frames +300, +600, +1200, +2100, +3900, +4500 (preview of 2026-11-30)
- [ ] `menu_name_prompt` menu - `@title,start,w200` (Kazuo rename prompt)
- [ ] `env_entrance`, `env_main_hall`, `env_main_hall_stairs`, `env_room_left`, plus 4-6 more rooms (2nd floor, basement, lake) gameplay - P
- [ ] `hud_hp_list` hud - B in the field
- [ ] `menu_field` menu, `menu_change`, `menu_items`, `menu_item_use`, `menu_save`, `menu_giveup` (from `@start`, preview routes in work/scout/sweet-home/menu.txt)
- [ ] `dialogue_tutorial` (tools one each), `dialogue_team_hint`, `dialogue_gap` dialogue - P
- [ ] `system_vacuum_glass` (Asuka uses the vacuum, `@start,GLASS` minus the last A), `system_team_up` (`@s_team`), `system_switch` (CHANGE list), `system_lighter`, `system_camera_fresco`, `system_key_door`, `system_medkit_poison` - lighter/camera/key/medkit need the first puzzle rooms (P)
- [ ] `fresco_room1f`, `fresco_closeup_menu` (`@s_fresco1`), two more frescoes - P
- [ ] `battle_maggots`, `battle_doll`, 3-4 more enemies (zombies, ghosts, dogs) battle - F with wait variations
- [ ] `battle_menu`, `battle_pray_gauge`, `battle_call`, `battle_hit_flash`, `battle_win` battle
- [ ] `boss_...` (mid bosses), `boss_lady_mamiya` - P or a late save
- [ ] `system_death_scene`, `system_death_message` (permadeath) - K (HP poke)
- [ ] `gameover` - open (see Open questions)
- [ ] `save_prompt` save
- [ ] `ending_...` if a late save is made
Start set: `01_title` ... the intro, `@start`, glass and vacuum, the hall, room 1F, the fresco, a team-up, the
first natural battle, save: all from `start` without pokes (`s_` checkpoints).

## Strategy and walkthrough notes
- First puzzle (verified): Kazuo cannot pass the glass shards under the north door of the entrance hall; switch
  to Asuka, walk up, ITEMS -> vacuum -> USE ("そうじきを つかった"). Asuka then hints to team up.
- The main hall's first left room (1F) holds the first fresco on its north wall (examine facing it) and a note
  on the right table (not read yet).
- North of the main hall a floor gap needs a board (source: boards bridge gaps; Data Crystal "board gap steps").
- Battles: Asuka unarmed does 1 damage to maggots; maggots poison. Use PRAY for damage (source). Run worked first
  try against the maggots (verified once).
- Encounters happen only in rooms with an encounter table and in some zones of them (code: bank 13 $ABA7; table
  at $BB64 per room); the counter 617D starts at 30 and counts down per step in those zones.

## Naming
Owner's rule is ryz, but the name keyboard has hiragana only (no Latin letters); the routes keep the default
names (かずお, あきこ, たぐち, あすか, えみ), matching all English sources. Only Kazuo is asked at the start.

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Force a battle | `poke:617D=00,poke:04A5=00` (Asuka; 04A2+sel) then one step in an encounter room | ROM code, Data Crystal 617D | verified (main hall) |
| Death of a member | in battle `poke:6197=03` (Asuka's HP), then FIGHT until the enemy hits | test 2026-11-30 | verified with the maggots |
| Heal / stats | HP 6194-6198 (shown +1), max 6199-619D, PP 61C6-61CA (shown +1) | Data Crystal + verified | verified read; poke shown in battle |
| Items | slots 625A/625F (item 1/2), 6264 (weapon) per character, codes in Data Crystal's table | Data Crystal | source |
| Room warp | macros WA/WT/WS/WE/WK: poke member room 61FD+c, x 046C+c, y 04BD+c with the menu open, then CHANGE to them | capture 2026-11-30 | verified (22 rooms) |
| Enemy choice | `freeze:624E=EE` before the step (macros FIGHTS/FIGHTA); `unfreeze` once the battle runs | capture 2026-11-30 | verified (all 26 ids) |
| Win a fight | `unfreeze`, `poke:6252=00` (enemy HP), FIGHT | capture 2026-11-30 | verified on maggots; zombie does not die |
| Poison | `poke:6180+char=01` | Data Crystal + capture | verified |
| Debug menu / level select | none found: TCRF page 403 from here | - | unavailable |
| Game Genie | none found: GameFAQs and gamehacking.org 403 from here | - | unavailable |

### Saves (rom/saves/sweet-home/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| (none) | no downloadable save reached: GameFAQs 403 | - | - | - |
Exported here (committed): `saves/01_start.sav` (entrance hall after the intro), loads via title Start (verified).

## RAM map (for `game.json` "ram" watches and pokes)
Character order everywhere: 0 Kazuo, 1 Akiko, 2 Taguchi, 3 Asuka, 4 Emi.
| Address | Size | Meaning | How found |
|---|---|---|---|
| 0050 | 1 | game state 00 title, 01 in game (02 game over, 03 ending: poking them breaks the screen) | Data Crystal; verified 00/01 |
| 004B | 1 | room of the selected character (55 entrance, 00 main hall, 1F first left room; 70 during a fresco view, 93 in battle) | Data Crystal; verified |
| 6179 | 1 | selected character 0-4 | Data Crystal; verified |
| 6025 / 6027 | 1 / 1 | x / y of the controlled character in pixels (multiple of 16 when standing) | find; verified |
| 6194-6198 | 5 | current HP, shown +1; negative after death | Data Crystal; verified |
| 6199-619D | 5 | max HP (149, 99, 119, 99, 99 at start) | verified |
| 61C6-61CA | 5 | current prayer points, shown +1 (14 = "15") | verified (pray cost 2) |
| 6255-6259 | 5 | tool slot: 05 lighter, 04 first-aid kit, 01 camera, 02 vacuum, 03 key | verified |
| 625A-625E, 625F-6263, 6264-6268 | 5 each | item 1, item 2, weapon | Data Crystal |
| 616A-616E | 5 | team: 00 alone, 01 leads a team of two, 02 of three, FF follows | Data Crystal; verified (Kazuo 01, Asuka FF) |
| 616F-6173 | 5 | partner id | verified (Kazuo -> 03) |
| 617D | 1 | steps to the next encounter (30 at start); 617F = -1 while a step is counted | Data Crystal; code bank 13 $ABD2 |
| 04A2-04A6 | 5 | encounter zone per character (index into the room's table; 0 = zone with encounters in the hall) | code; verified |
| 624E | 1 | enemy type 00-17, 1D/1E Lady Mamiya (freeze before the step picks it) | verified |
| 6250 / 6252 | 1 / 1 | enemies alive (FF when won) / enemy HP (falls by the damage; below 0 = dead) | find; verified |
| 046C-0470 / 04BD-04C1 | 5 / 5 | x / y of each member (written to the room on CHANGE) | dump; verified by warps |
| 6180-6184 | 5 | status: 00 normal, 01 poison (others per Data Crystal) | verified 01 |
| 6302-6309 | bits | barriers removed (6305 bit 80 = rope in room 20 burned) | Data Crystal; verified 6305 |
| 61FD-6201 | 5 | room of each character | Data Crystal |
Rooms without random encounters (table mode 0, bank 13 $BB64): 05 07 16-1D 1F 23-27 29 2A 2F 30 34-36 38-3C
3E-41 48-4B 4E 55. Room names: Data Crystal "Room Number Value" table (e.g. 29 Lady Mamiya's bedroom, 2F
Ichirou's study, 45 generator room, 19 final area).

## Emulation notes
- ntsc, mapper 1 (MMC1), battery RAM; no lag issues. Characters idle-animate in the field: `settle` often reports
  "still changing", checkpoints use fixed waits.
- Encounters are random: two routes to the same forced battle that differ only in `settle` steps met different
  enemies (maggots vs cursed doll). Keep battle checkpoints in cache order (`@battle_doll`).

## Checkpoints
| Name | What |
|---|---|
| title | static title |
| start | entrance hall, first control as Kazuo |
| s_glass | Asuka has vacuumed the glass shards |
| s_hall | main hall, Asuka just inside, arrival message "こんなに ひろいのか! まず ひだりの へやを しらべてみようかしら" (so big! let's check the room on the left first) on screen |
| s_room1f | first room left of the hall (no encounters), painting on the north wall |
| s_fresco1 | fresco close-up with its menu (Asuka) |
| s_team | Kazuo and Asuka teamed up (message closed); the field menu does not open from here (unclear why) |
| s_saved | room 1F after SAVE and "continue? yes" (export 02_first_fresco) |
| battle_doll | forced battle against a cursed doll (のろいの にんぎょう) in the main hall |

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Data Crystal RAM map | https://datacrystal.tcrf.net/wiki/Sweet_Home/RAM_map | RAM map, item and room tables | 2026-11-30 |
| Data Crystal main page | https://datacrystal.tcrf.net/wiki/Sweet_Home | release date, mapper, dumps, translations | 2026-11-30 |
| Wikipedia | https://en.wikipedia.org/wiki/Sweet_Home_(video_game) | release, staff, plot, permadeath, endings | 2026-11-30 |
| archive.org NES Longplay 742 | https://archive.org/details/NES_Longplay_742_Sweet_Home | character roles and stats, fan translation notes (Taguchi = "Taro") | 2026-11-30 |
| archive.org manual scans | https://archive.org/details/sweet-home-cap-eh-fc-jp-manual-600-dpi | exists; download host blocked | 2026-11-30 |
| TCRF, GameFAQs, gamehacking.org, StrategyWiki | tcrf.net/Sweet_Home, gamefaqs.gamespot.com, gamehacking.org | 403 from this container | 2026-11-30 |
| RPG Classics shrine, rainwarrior.ca manual translation | shrines.rpgclassics.com/nes/sweethome, rainwarrior.ca/projects/nes/sweethome_manual.html | not in the allowed hosts (owner could allow: the manual translation is the best English source) | 2026-11-30 |

## Open questions
- Game over: when does it come (all five dead, or the last controlled one)? HP pokes of the others to FF did
  not count them as dead; the death needs the game's own death processing.
- Enemy choice: does poking 624E before the battle start pick the enemy? Enemy id list.
- Clean room warp (61FD-6201/004B plus a door transition).
- Critical path order past the main hall (gap board, first locked door for Emi, lighter use), boss rooms.
- What こころ (PRAY) does at a fresco; what the note in room 1F says.
- Whether CALL works outside battle (field menu has none).
