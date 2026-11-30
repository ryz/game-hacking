# Star Control II - interface (UI/UX lens)

Every screen, menu, prompt and permanent element of the game, what it is for and how it answers. The rules
behind them are in [systems.md](systems.md); the variety of content in [content.md](content.md).
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/star-control-2`.

## 1. Conventions
- **Input:** keyboard only here. Arrows move menu highlights and steer; Enter selects; Space backs out of a
  menu and, in flight, opens the flagship menu **(verified)**. Combat uses the Super Melee player-1 keys:
  `m` / `,` turn, `.` thrust, `/` fire, `n` special **(verified: `/` fires the ion bolt; `m` turns)**.
- **Layout:** a 320x200 screen with a large view on the left (space, planet, alien portrait) and a fixed status
  column on the right: CAPTAIN name, flagship name, FUEL, the flagship picture with its modules, CREW, the date,
  and the current menu at the bottom **(verified: `env_sol_outer`)**. A title bar names the system and the
  current planet or the HyperSpace coordinates.
- **Text:** the game's own fonts; alien speech appears over the portrait in the race's typeface (the Ilwrath's
  gothic letters, the Ur-Quan's plain capitals) **(verified: `ilwrath_hail`, `urquan_talk`)**.
- **Feedback:** menus answer at once; the first key after a screen change is often ignored (see playbook).
- **State visibility:** fuel, crew and date always visible; RU only on the cargo screen.
- **Help:** none on screen; the manual and a key card.

## 2. Inventory
| Element | Purpose | Shows | Accepts | Answers / leads to | Shots |
|---|---|---|---|---|---|
| Accolade logo, title, intro text | boot and story | logo, STAR CONTROL II, THE UR-QUAN MASTERS, story lines over a starfield and paintings | any key skips to the quiz | quiz | `boot_accolade`, `title_screen`, `title_subtitle`, `cutscene_battles`, `cutscene_urquan`, `cutscene_city`, `cutscene_precursors` |
| Star Map Trivia Quiz | copy protection | a star and its coordinates | typed answer, Enter | main menu | `quiz_starmap` |
| Main menu | start | Start New Game / Load Saved Game / Quit Game | arrows, Enter | Sol or load list | `menu_main` |
| Naming menu | identity | CAPTAIN / FLAGSHIP / EXIT MENU, "Enter a name" | Enter, typing | the names in the status column | `naming_captain` |
| Flagship menu | the hub in flight | STARMAP / MANIFEST / GAME / NAVIGATE | Space opens, arrows, Enter | each sub-screen | `env_sol_outer`, `menu_game` |
| Game menu | session | SAVE GAME / LOAD GAME / SETTINGS / QUIT GAME / EXIT MENU | arrows, Enter | save list, settings, quit prompt | `menu_game` |
| Save / Load list | saving | 10 numbered slots with names | arrows, Enter, typing | back to flight | `save_screen`, `load_screen` |
| Quit prompt | leaving | NO, PLAY! / YES, QUIT! / NEW GAME | arrows, Enter | - | `quit_menu` |
| Settings | options | MUSIC / SOUND / COMBAT / READING / NAMES, one-line state ("Music is ON") | arrows, Enter | toggles | `settings_menu` |
| Manifest | ship contents | CARGO / DEVICE / ROSTER | arrows, Enter | cargo list, roster | `manifest_menu` |
| Cargo list | hold | 8 elements with value and amount, Free, Bio, RU; DISCARD / EXIT MENU | arrows | - | `cargo` |
| Roster | escorts | ASSIGN / RECALL / EXIT MENU | arrows, Enter | crew transfer | `roster_menu` |
| System view | flight | sun, orbits, planets, ship; outer, inner and planet scales | thrust, turn | orbit when touching a planet | `env_sol_outer`, `env_sol_inner`, `env_earth`, `env_epsilon_gruis`, `env_alpha_tucanae`, `env_alpha_centauri`, `env_delta_gorno` |
| Orbit screen | planet work | rotating planet, surface map strip, lander bay with 12 crew dots; SCAN / STARMAP / MANIFEST / GAME / NAVIGATE | arrows, Enter | scans, dispatch | `earth_orbit`, `mercury_orbit`, `moon_orbit` |
| Scan screens | survey | orbit data in two columns; MINERAL / ENERGY / BIOLOGICAL maps (coloured dots); EXIT SCAN | Enter | back to the scan menu | `scan_data`, `scan_mineral`, `scan_energy_moon`, `scan_bio_moon` |
| Dispatch | landing site | the surface map with a cross and "Fuel Use" | arrows, Enter | lander descent | `lander_target`, `moon_landing_site` |
| Lander view | surface | the lander in the small window at the lower right (magnified surface, buildings, vehicles) while the big window keeps the planet | thrust, turn, Space | report or return | `lander_surface`, `moon_base_lander` |
| Report from surface | discoveries | typed report in the map strip, "(MORE)" pages, END OF REPORT | Enter | lander lifts off | `moon_report` |
| Conversation | diplomacy | alien portrait (animated), speech line, numbered answers in the blue box | Up/Down, Enter | next line, combat or departure | `hayes_hail`, `hayes_reply`, `hayes_moon`, `urquan_drone`, `urquan_talk`, `urquan_reply`, `ilwrath_hail`, `slylandro_talk` |
| Encounter segue | choice | "Encounter in Deep Space" / "Encounter at <planet>", alien ships; CONVERSE / ATTACK! / GAME | arrows, Enter | talk or fleet selection | `encounter`, `urquan_encounter` |
| Fleet selection | pick a ship | grid of the fleet, captain name and crew | Enter | combat | `fleet_select` |
| Combat screen | duel | arena (zooms with the distance), two side panels: ship picture, captain, CREW and BATT bars, ARM / DEF status | combat keys | victory or destruction | `combat_probe`, `ilwrath_flame`, `nomad_destroyed` |
| HyperSpace | travel | red field, star dots, coordinates in the title bar | thrust, turn | star system on contact | `hyperspace` |
| Starmap | galaxy map | stars, grid, fuel range circle, cursor with "Fuel:" cost | arrows, Insert/Delete, Enter | autopilot target | `starmap`, `starmap_zoom`, `starmap_target` |
| Super Melee main | the separate fighting game | two team grids with point totals, the pairing box, MELEE / LOAD / SAVE / EDIT / SETTINGS / QUIT GAME | arrows, Enter | battle | `melee_menu`, `melee_teams` |
| Super Melee edit | team building | ship list with point costs and the ship picture, TEAM NAME | arrows, Enter | team | `melee_edit`, `melee_ships` |
| Super Melee settings | players | SET PLAYERS: Human Keyboard #1/#2 or computer per team | arrows, Enter | - | `melee_settings` |
| Super Melee battle | duel | same combat screen with both ships' panels | both players' keys | next ship | `melee_battle`, `melee_close` |

## 3. Screen flow
Title -> quiz -> main menu -> (new game) naming -> Sol system view. System view <-> orbit (fly into planet /
NAVIGATE) -> scan -> dispatch -> lander -> report -> orbit. System view -> edge of the outer view -> HyperSpace
-> star system. Any flight view -> Space -> flagship menu -> Starmap / Manifest / Game. Alien contact ->
segue -> conversation or fleet selection -> combat -> back to flight, or (flagship destroyed) -> main menu.

## 4. Main screens element by element
- **Flight screen (`env_sol_outer`):** title bar (system name, planet or coordinates), the view, the status
  column (captain, ship name, fuel, ship picture, crew, date), menu box. **Observation:** the column never
  moves, so the player always sees fuel and crew; RU is missing from it.
- **Orbit (`mercury_orbit`):** the rotating planet above, the surface map strip, the lander bay at the left of
  the strip, the magnified surface window at the lower right. **Observation:** in this DOS version the
  lander drives only in the small lower-right window; the big window keeps the rotating planet.

## Open questions
- Starbase screens (Outfit Starship, Shipyard) not seen.
