# Sweet Home - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/sweet-home.nes` (Japanese original, no patch), model ntsc. `python3 tools/play.py --name sweet-home
  start sweet-home --route @start` (entrance hall, Kazuo in control, all five alive, default names).
- **Text is Japanese** (hiragana only). Glosses for every menu below ("Menus"). The name keyboard has no Latin
  letters, so "ryz" cannot be typed: the routes answer No to "change Kazuo's name?" and keep the default names.
- **Macros:** `TITLE` (w120: static title), `NEWGAME` (Start, No to renaming, the whole self-running intro, ~5400
  frames), `GLASS` (Kazuo steps aside, CHANGE to Asuka, she walks up and vacuums the glass shards), `HALL`
  (Asuka walks through the north door into the main hall).
- **Checkpoints:** `title`, `start`, `s_glass`, `s_hall` (main hall, arrival message on screen), `s_room1f`
  (first room left of the hall, painting), `s_fresco1` (fresco close-up and its menu), `s_team` (Kazuo + Asuka
  teamed up), `battle_doll` (forced encounter: cursed doll, Asuka alone). All pass `tools/cachecheck.py`.
- **Menu input:** open the field menu with A, wait `w20`-`w40`, then `down:4,w20` per entry. The CHANGE
  (こうたい) character list jumps two entries on its first press: from Kazuo, `up:4` picks Akiko, `down:4`
  Taguchi, `down:4,w20,down:4` Asuka, three `down:4` Emi (verified via 6179).
- **Messages type out and wait for A.** Pressing A while a box still types is lost: wait `w120`-`w150` before
  the A that closes it. Walking into a trigger square stops the walk and opens a message, so `up:200` does not
  mean "walked 200 frames": read x/y (6025/6027) after each walk.
- **Forced battle:** in a room with encounters (main hall 00 and others, list in RAM map) `poke:617D=00,
  poke:04A2+sel=00` (Asuka: 04A5) and take a step: the battle opens at once. The enemy is random (maggots in one
  route, cursed doll in another): vary waits or find the enemy byte (624E, untested as a poke).
- **Death:** poke the fighter's HP low (`poke:6197=03` for Asuka) and let the enemy hit: a death scene (the
  victim dragged into a brick wall) then "あすか は しんでしまった!" (Asuka has died!) and the CHANGE list.
  Verified once with the maggots (route in "Shortcuts").
- **Traps:** HP and prayer points are stored one lower than shown (stored 149 = "150"). Poking 0050 (game
  state) to 02/03 breaks the screen: no game-over shortcut found. GIVE UP erases the battery save.
- **Open:** game-over screen (all five dead?), the route past the floor gap north of the hall, boss rooms
  (Lady Mamiya), enemy id poke, Game Genie codes (code sites blocked from here).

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
- **Field menu (A):** こうたい CHANGE (pick the character to control) / どうぐ ITEMS / はなす TALK ("だれもいない" =
  nobody here) / なかま TEAM UP (with an adjacent character: "あすか いっしょに いこう!") / しらべる LOOK
  ("なにもないか..." = nothing) / セーブ SAVE ("でーたを せーぶします。よろしいですか? はい/いいえ", then
  "げーむを つづけますか?" = continue playing?) / ぎぶあっぷ GIVE UP (あきらめない don't / あきらめる give up, then
  two yes/no: "data will all be erased", "really?"; erases the save and returns to the title). All verified.
- **Items (どうぐ):** window titled with the character, the tool, two item lines, a separator, the weapon line.
  An item -> つかう USE / こうかん TRADE (hand it to a teammate, source for the meaning). Verified layout.
- **Battle:** たたかう FIGHT / こころ PRAY (heart; gauge, costs prayer points, shown "15/15") / どうぐ TOOL / にげる
  RUN / よぶ CALL (summon a member not in the battle; list of the others). Right column: HP of all five.
- **Fresco close-up:** しらべる LOOK ("フレスコが ある..." = there is a fresco) / どうぐ TOOL / もどる BACK / こころ PRAY.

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
| Room warp | per-character room 61FD-6201, current 004B; no clean warp found yet | Data Crystal | not tried |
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
| 046C-0470 / 0472-0476 | 5 / 5 | x / y of all five (standing positions) | dump; inferred |
| 6194-6198 | 5 | current HP, shown +1; negative after death | Data Crystal; verified |
| 6199-619D | 5 | max HP (149, 99, 119, 99, 99 at start) | verified |
| 61C6-61CA | 5 | current prayer points, shown +1 (14 = "15") | verified (pray cost 2) |
| 6255-6259 | 5 | tool slot: 05 lighter, 04 first-aid kit, 01 camera, 02 vacuum, 03 key | verified |
| 625A-625E, 625F-6263, 6264-6268 | 5 each | item 1, item 2, weapon | Data Crystal |
| 616A-616E | 5 | team: 00 alone, 01 leads a team of two, 02 of three, FF follows | Data Crystal; verified (Kazuo 01, Asuka FF) |
| 616F-6173 | 5 | partner id | verified (Kazuo -> 03) |
| 617D | 1 | steps to the next encounter (30 at start); 617F = -1 while a step is counted | Data Crystal; code bank 13 $ABD2 |
| 04A2-04A6 | 5 | encounter zone per character (index into the room's table; 0 = zone with encounters in the hall) | code; verified |
| 624E / 6250, 6252 | 1 / 2 | enemy type / enemy HP | Data Crystal; read only |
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
| s_team | Kazuo and Asuka teamed up (message closed) |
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
