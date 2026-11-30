# MechWarrior - playbook

Everything an agent needs to play this game efficiently: read it before playing, add to it after every run.
Status of each fact: **verified** (seen in the emulator, with the route) or **source** (manual/FAQ/wiki, not yet
checked). Never delete a fact that turned out wrong: strike it and say what is true.

## Read first
- **Start:** `rom/mechwarrior.zip` (vault). Model `ega-2750` (kept: menus and combat run at a plausible speed,
  EGA 320x200 picture; the game's own launcher picks EGA with argument `1`). Boot goes through DOSBox Pure's
  "Go to Command Line": `cd mwarrior`, `cd mechwar`, `mw 1 S` (EGA, PC speaker). `run.bat` would add `MRESET` (a
  3-byte mouse-driver reset, `INT 33h`) and an AdLib/Tandy/MT-32 letter: not needed.
- **Copy protection:** none to answer. This 1996 repack ships NeverLock (`NEV_UNIV.EXE`, a Copyware
  protection remover) and the pilot-ID screen just says "AUTHORIZATION CONFIRMED! GLAD TO HAVE YOU ABOARD."
  (verified). The manual question and its answers are in `MW_MAIN.EXE` (strings "CODE CHECK", "WHISKEY DELTA TANGO" ...).
- **Checkpoints:** `title`, `start` (Oshika, April 3024), `unit`, `mechbay`, `contract1`, `bar`, `options`,
  `starmap`, `starmap_luthien`, `luthien`, `briefing1`, `mission1` (cockpit, real-time), `debrief_fail`.
  All 14 pass `cachecheck` ("same"), including the real-time cockpit and the debrief chain.
- **Town screen = 6 icons, a snapping hand pointer.** Arrow keys move the pointer from icon to icon (up from the
  top-left wraps to bottom-right); **keypad Enter (`kpenter`) or `mouse1` activates. Main Enter does NOT.**
  Icons: top-left "A" = unit status; mid-left mech = Mech Complex; bottom-left house crest = House office
  (contracts; gone once a contract is accepted); top-right DropShip = Travel (or launch to the mission once
  contracted); mid-right = Bar; bottom-right = Options (save/restore).
- **Macros** (from a freshly reached town screen, pointer on the top-left icon): `UNIT`, `MECHBAY`, `HOUSE`,
  `TRAVEL`, `BAR`, `OPTIONS`; `GO:planet` (jumps by typing the planet name, e.g. `GO:tharkad`, time passes);
  `SAVE:name` (save game, closes the menu; leaves the pointer on the Options icon); `CASH:n` (wealth poke).
- **Traps:** typed save names are DOS file names (`NAME.GAM`): a space ("RYZ START") silently saves nothing.
  Text typed right after `kpenter` without ~180 frames is lost. After any menu the pointer stays where it was,
  so the icon macros only work on a fresh screen. The start planet is **random by the frame of the keypress**
  (Mallory's World with one timing, Oshika with `NEWGAME`): never change the waits in `NEWGAME`.
- **Combat (open):** the first contract's enemy was never seen in the cockpit: waiting, chasing the compass marker
  and poking the object records (RAM map) all failed; doing nothing loses the mission after ~4,800 frames
  (`debrief_fail`). That is the main job of the capture run (ideas under Open questions).
- **State:** scouted, nothing captured. Save `saves/01_start.sav` (RYZ.GAM) exported and loaded back.

## Identity
| Field | Value |
|---|---|
| Title (EN / original) | MechWarrior (Japanese ports: Battletech: Ubawareta Seihai) |
| Platform / model used | DOS, `ega-2750` |
| Release (region, year) | North America, 1989 (Activision); ZIP is a 1996-dated repack with NeverLock |
| Developer / publisher | Dynamix (combat simulator, Paul Bowman) and Activision (role-playing part, Peter Fokos) / Activision (credits on the title screen, verified) |
| Genre | First-person mech combat simulator with a mercenary-company strategy layer |
| Players / save system | 1 player; 12 save slots, files `*.GAM` in the game folder (verified) |

Program layout (verified from the strings and by running each one): `MW.EXE` = launcher/shell (arguments:
graphics `1` EGA / `2` Tandy, sound letter `S` speaker, `T` Tandy, `A` AdLib, `R` MT-32; with no arguments it
starts straight away too); `MW_MAIN.EXE` = strategy/RPG part (loads `MW_EGA.EXE`/`MW_TANDY.EXE` graphics overlays and
`MW_*PICS.BIN`); `BTECH.EXE` = the 3D combat simulator (run alone it quits at once); `MW_CPICS.EXE` = picture helper;
`NEV_UNIV.EXE` = NeverLock 1991-96 crack tool, not part of the game.

## Boot sequence
- `BOOT` = `w120,down*9,enter,w120,type:cd mwarrior\n,w20,type:cd mechwar\n,w20,type:mw 1 S\n` (verified).
- `STORY` = `BOOT,w600`: the "BETWEEN THE FALL OF THE ANCIENT STAR LEAGUE..." page, after the Activision logo.
- `TITLE` = `BOOT,w1950`: the MechWarrior logo over a battlemech; credits cycle under it (Combat simulator Paul
  Bowman / Role-playing system Peter Fokos, then Design ...). Without a key the attract sequence keeps going.
- `NEWGAME` = `TITLE,space,w120,space,w120,space,w120`: pilot-ID screen (cracked: "authorization confirmed"),
  story text over the town ("...Only five years remain."), town screen on Oshika (verified). A key on the
  story page skips the title.
- There is no name entry: the commander is fixed as **G. Braver** (Gideon Braver Vandenburg), the unit as
  **Blazing Aces**, age 18 (verified). Owner's ryz rule does not apply.

## Controls
| Context | Key | Action | Status |
|---|---|---|---|
| Town | arrows | move the hand pointer between the 6 icons (wraps) | verified |
| Town / menus | `kpenter`, `mouse1` | activate icon / menu line | verified (`enter`, `space`, `insert`, `kp5`, `ctrl`, `alt` do nothing) |
| Menus | up / down (left/right for button rows) | move the highlight | verified (contract: Accept/Next/Leave with left/right) |
| Menus | `esc` | closes the restore list | verified |
| Name / planet fields | type letters, `kpenter` | save name; planet name on the star map | verified |
| Star map | after `kpenter` on the name field type a planet; then `down,kpenter` = TRAVEL | jump | verified |
| Cockpit | `up` / `down` (also keypad 8/2) | throttle up/down (bar bottom right) | up verified |
| Cockpit | `left` / `right` | turn (about 0.75 degree per frame held; keeps turning a moment) | verified |
| Cockpit | `space` | fire the selected weapon (SRM4 ammo 8 -> 7) | verified |
| Cockpit | `tab` | fire all weapons (heat bar rises red) | verified |
| Cockpit | `1`-`5` | select weapon line | `2` verified |
| Cockpit | `j` | jump jets | verified (view rises) |
| Cockpit | `z` | zoom (ZOOM X1 label on the HUD) | seen; zoom step not confirmed |
| Cockpit | `r` | radar range | source (no visible change seen) |
| Cockpit | `enter` | select target | source (blog, StrategyWiki snippet); nothing seen |
| Cockpit | `esc` then `y` | "DO YOU WANT TO RETREAT (Y/N)": leave the battle = failed mission | verified |

Input timing: default press (8/40) works in menus. Text typed less than ~120-180 frames after the prompt opens is lost.

## Game structure
- Start: April 3024 on a random planet with 1.0-1.1 million C-bills (1,036,000 with `NEWGAME`, 1,094,000 on the
  Mallory's World timing), a damaged-free Jenner (35 t, 118 kph, 150 m jump, SRM4 + 4 medium lasers) and no lancemates (verified).
- Town screen per planet: background by climate (desert Oshika, tropical Mallory's World/Luthien, arctic Tharkad
  seen), name and date banners, 6 icons (Read first).
- Unit (A): status window (commander, age, reputation RISKY, wealth, attitudes of Kurita/Steiner/Marik/Liao/Davion)
  + menu CREW (crew card: portrait, gunnery, piloting, wage, mech) / NEWS NET (ComStar news pages: Ander's Moon,
  the Vandenburg arrest warrant...) / DONE.
- Mech Complex: REVIEW MECHS (list "Mechs of the Blazing Aces", per mech MECH STATUS: type, condition, repair
  cost, weight, speed, jump, ammo; REPAIR / REPAIR ALL / RELOAD / SELL / DONE), EXTRA AMMO (Buy Ammo table: AC/5,
  LRM5, SRM2/4/6, machine gun packs), BUY MECHS ("Mechs for sale" list, e.g. Locust 1,731,000), DONE. Max 12 mechs.
- House office (the planet's ruling house): REQUEST MISSION -> MERCENARY CONTRACT page (house, mission type,
  target planet, enemy force heavy/medium/light, pay in K C-bills, salvage %) ACCEPT / NEXT / LEAVE.
- Bar: ORDER DRINK (rumours; story clues), RECRUIT CREW (a pilot offers himself: portrait, name, gunnery,
  piloting, pay, YES/NO; max 3 crew), LEAVE.
- Travel: Inner Sphere map of the five houses (blue Steiner, red Kurita, pink Marik, green Liao, yellow Davion),
  planet name/climate/population/description, cost, wealth, TRAVEL / PLANETS (house -> planet list) / CANCEL.
  Jumps cost C-bills and time (Tharkad: one month).
- Mission: once a contract is accepted the DropShip icon launches (DropShip take-off picture), then BTECH.EXE:
  briefing map (crew status, mech status, "Your next mission"), cockpit, debriefing (crew status, mech status %,
  salvage, payment, the employer's verdict with house crest).
- Monthly upkeep (crew and DropShip pay; crew leave after two unpaid months) (ROM text).
- Story: find the Dark Wing mercenaries and the Chalice of Herne within five years; story choices in dialogue
  (ACCEPT HER STORY, TRUST TASHA / TRUST KEARNEY, STRIKE NOW ...) and an ending on Ander's Moon (ROM text).

## Shot plan
Main set (ids; routes for the verified ones in `shots.txt`):
- boot: `boot_activision`, `cutscene_story` (Star League text), `title_screen`, `boot_authorization`
- `cutscene_intro_text` (crest text over the town), `env_town_oshika`, `env_town_luthien`, `env_town_tharkad`,
  `env_town_mallory` (climates)
- `inventory_unit_status`, `inventory_crew`, `menu_news_net`
- `shop_mech_complex`, `inventory_mech_status_jenner`, `shop_buy_ammo`, `shop_mechs_for_sale`, `shop_locust_offer`
- `dialogue_bar`, `dialogue_recruit`, `dialogue_drink_rumour` (to find)
- `menu_house_office`, `system_contract`
- `map_inner_sphere`, `map_planet_list_kurita`, `map_destination_luthien`
- `cutscene_dropship_launch`, `map_briefing`, `hud_cockpit`, `gameplay_cockpit_turn`, `gameplay_jump`,
  `battle_fire_srm`, `battle_alpha_strike`, `battle_retreat_prompt`, **enemy mech in view / hit / destroyed (open)**
- `gameover_debrief_fail`, debrief success (open), `save_name`, `save_restore_list`, `options_menu`
- Late: lance of 4 mechs (poke/buy with `CASH`), heavier mechs (Battlemaster, Marauder), story scenes (bar clues), ending (open).

## Strategy and walkthrough notes
- Money: `CASH:n` at the town screen (shows at once in Unit status and Travel; verified). Keep values realistic
  (1-3 million).
- Lance: buy mechs in the Mech Complex after a `CASH` poke; hire pilots at bars (max 3).
- Combat is the hard part (Read first). Defense missions fail on their own after ~80 s of game time.

## Naming
No name entry for the commander (G. Braver). Save names: up to 8 letters, no spaces (DOS file name).

## Shortcuts
| What | How (tokens / prefix / code) | Source | Status |
|---|---|---|---|
| Money | `CASH:2487350` (= `set:0b7e1=N:4`) | RAM search | verified |
| Jump anywhere | `GO:planetname` | play | verified (Luthien, Tharkad) |
| Copy protection | already removed in this repack | play | verified |
| Saved game edit | RYZ.GAM = RAM 0x0B798.. (wealth +0x49, year +0x35, month +0x33, age +0x47, name +0x3B) | save vs RAM | verified for wealth/year |

### Saves (rom/saves/mechwarrior/, never committed)
| Name | Contents (progress, party, items) | URL | SHA-1 | Status |
|---|---|---|---|---|
| 01_start | own export (game 1 "RYZ", Oshika April 3024) | - | see `saves/README.md` | loads via Options > Restore (verified) |
No downloadable saves found (GameFAQs refused).

## RAM map (for `game.json` "ram" watches and pokes)
| Address | Size | Meaning | How found |
|---|---|---|---|
| 0B798 | 1816 | start of the block written to `NAME.GAM` | save file vs RAM |
| 0B7CB | 1 | month, 0 = January (April = 3) | save file; RAM by offset |
| 0B7CD | 2 | year (3024) | search + save |
| 0B7D3 | 10 | commander name "G. BRAVER" | save file offset 0x3B |
| 0B7DF | 1 | age (18) | save file |
| 0B7E1 | 4 | wealth in C-bills | search; poke verified on screen |
| 30458 (+0x4A x6) | 16 | combat: player object copies, x and z as 32-bit, then 300 (height?) | moving scan in `work/scout/mechwarrior/objscan.py` |
| 30614 (+0x4A x6) | 16 | combat: another moving object (x, z, 4899, ...); pokes stick, it then heads for the player, but nothing was drawn | RAM scan; meaning open |
| 307D0 | 16 | combat: static object at the player's start (height 525) | dump |

## Emulation notes
- `ega-2750` kept: the town and menus answer at once, combat turns at about 0.75 degree per frame; nothing looks
  too fast. EGA reloads states exactly (cachecheck "same" for all, including the cockpit).
- Sound: PC speaker (`S`). No drift seen in the real-time chain (`mission1` -> `debrief_fail` reproduces).
- Screens: town and menus settle; the cockpit never settles (use `!` / fixed waits).

## Checkpoints
See `checkpoints.txt`. `mission1` and `debrief_fail` are real-time: shots there end in `!`.

## Sources
| Source | URL | Used for | Accessed |
|---|---|---|---|
| Wikipedia | https://en.wikipedia.org/wiki/MechWarrior_(1989_video_game) | release, story (Gideon Braver Vandenburg, Dark Wing), structure | 2026-11-30 |
| archive.org item | https://archive.org/details/msdos_MechWarrior_1989 | same ZIP layout; no manual in the item | 2026-11-30 |
| ROM text | `MW_MAIN.EXE`, `MW.EXE` strings | menus, planets, crew, copy-protection codes, save format | 2026-11-30 |
| Web search snippets (StrategyWiki controls page, a blog) | strategywiki.org/wiki/MechWarrior/Controls | cockpit keys J/space/tab/enter/esc | 2026-11-30 (StrategyWiki 403, GameFAQs 403, sarna.net and blogspot not reachable) |

## Open questions
- Seeing the enemy: try the contract's other missions (NEXT on the contract page; some may be attacks), go to the
  com unit the briefing map shows (cyan = player? red/white dots), follow the radar red dot instead of the compass
  marker, or decode BTECH's object table (the 0x30614 records may be the target, not the enemy).
- Mission success screens, salvage, payment; lancemate orders.
- `r`, `enter` and `z` steps in the cockpit; heat/damage display on the right panel.
- Is the start planet's random pick also random in wealth (seen 1,036,000 and 1,094,000)?
