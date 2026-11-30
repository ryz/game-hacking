# Master of Orion - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids are from set `main` unless marked `start:`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** mouse first: every screen is a set of buttons along the bottom or in framed panels **(verified)**.
  Keys: `n` Next Turn (and New Game in the main menu), `c` Continue Game, F1 help, F6 fleet deployment, F10
  quick-save, Alt-M parsec grid, Space/Esc close messages **(verified, playbook Controls)**. Names are typed
  (emperor, colony) and confirmed with Enter **(verified, `menu_name`, `start:26_colony_name`)**.
- **Layout:** 320x200. The main screen is the galaxy view on the left and the selected star's panel on the
  right, with eight buttons along the bottom (Game, Design, Fleet, Map, Races, Planets, Tech, Next Turn)
  **(verified, `hud_main`)**. Full-screen pages (Planets, Fleet, Races, Tech, Design, Map) use a brown panel
  style with an OK button bottom right **(verified)**.
- **Text:** small bitmap fonts; green for headings and positive values, red for warnings and locked bars,
  yellow for the player's names on the map, each race's colony names in its banner colour **(verified,
  `env_galaxy_midgame`)**.
- **Feedback:** big events get a full-screen scene with a one-line caption (colony landing, ground combat,
  breakthrough, council) **(verified)**; news come through the GNN newscast with an icon (comet, donation,
  planets, genocide) **(verified, `system_event_comet`)**. Choices are lists with bullet points (diplomacy,
  council) **(verified)**.
- **State visibility:** the star panel always shows population, bases, production and the five ratio bars;
  the year appears only on the Map and status screens **(verified, `map_galaxy`, `system_status`)**.
  **Observation:** the main screen does not show the year or the reserve; the player must open Map or Planets.
- **Help and onboarding:** four help overlay pages explain the main screen on the first turn
  **(verified, `start:15_help1` to `start:18_help4`)**; F1 brings the same overlay back later **(verified,
  preview)**.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Intro | transition | ORION.EXE -> main menu | company logos and a short battle scene | MicroProse, Simtex, title, fighters | Esc skips | - | `boot_microprose`, `boot_simtex`, `title_logo`, `cutscene_attack`, `cutscene_attack2` | - |
| Main menu | menu | intro -> New Game / Continue / Load | start or resume | four entries, version line | `n`, `c`, clicks | Continue and Load greyed without saves (scout) | `menu_main` | - |
| New Game dialog | prompt | main menu -> Choose Race | galaxy size, difficulty, opponents | three cycling buttons, Cancel, Ok | clicks | - | `menu_newgame` | each click cycles one value: no list to see all choices |
| Choose Race | list | New Game -> Choose Banner | pick one of ten races | list, portrait, one-line strength | hover, click | portrait and text follow the pointer | `menu_race`, `menu_race_alkari`, `menu_race_darlok` | - |
| Choose Banner | list | -> Your Name | colour | six colours, flag | click | - | `menu_banner` | - |
| Your Name / Home World | prompt | -> galaxy | emperor and home star names | suggested name, text field | typing, Backspace, Enter | - | `menu_name` | - |
| Help overlay | message | first turn, F1 | explains the main screen | callout boxes | Space | - | `system_help_overlay` | - |
| Main screen | screen | hub | galaxy, selected star, buttons | map, star panel, ratio bars | clicks, keys | - | `hud_main`, `env_galaxy_midgame`, `env_galaxy_west`, `env_galaxy_south`, `env_galaxy_empire` | - |
| Parsec grid | hud element | Alt-M | distances | grid lines | Alt-M | - | `env_grid` | - |
| Planet close-up | screen | click the planet picture in the star panel | details of one planet | environment, size, factories, waste, population, growth | click | - | `system_planet_view` | - |
| SHIPS / RELOC / TRANS | hud element | star panel | ship to build, relocation, transports | current design picture | click | TRANS switches to a destination map | `system_colony_ships`, `system_transport` | - |
| Fleet Deployment | screen | F6, click fleet | send ships | ship types with counts and arrows, ETA | click star, ACCEPT, CANCEL | "ETA 3 TURNS" | `system_fleet_deploy` | - |
| Colonise prompt | prompt | colony ship arrives | found a colony | planet, environment, growth note | YES / NO | - | `system_colonize` | - |
| Colony landing | transition | YES -> colony name | celebrates | "In the year 2302 the Humans form a new colony" | Space | - | `cutscene_colony` | - |
| Game menu | menu | Game -> Save/Load/Quit, sound | file and sound options | six buttons, OK | click | - | `options_game` | - |
| Save Game / Load Game | list | Game menu | six slots | lamps: green used, red empty (Load) | click slot, Ok | - | `save_dialog`, `start:30_save_slot`, `start:31_load_check` | typing a slot name showed nothing here (open) |
| Galaxy Map | screen | Map | whole galaxy | colony flags per race, year, legend | COLONIES / ENVIRONMENTS / MINERALS, OK | - | `map_galaxy`, `map_galaxy_empire` | the two other views showed no change in this capture |
| Research | screen | Tech | research allocation | six field tabs, known list, sliders, levels, total RP, description | tabs, sliders | - | `system_tech`, `system_tech_construction`, `system_tech_forcefields`, `system_tech_planetology`, `system_tech_weapons` | - |
| Breakthrough | message | Next Turn | announces a new technology | scientist, tech name, effect | Space | - | `system_research_breakthrough` | - |
| Research choice | list | after a breakthrough | pick the next project | list with costs | click / Enter | - | `system_research_choice` | - |
| New Ship Design | screen | Design | build a design | parts, weapons table, size, icon, cost, space | clicks, BUILD, CLEAR, CANCEL | pop-up lists per part | `system_design`, `system_design_large`, `system_design_ecm` | - |
| Fleet screen | list | Fleet | all fleets by station | counts per design, upkeep | SPECS, SCRAP, OK | - | `inventory_fleet`, `inventory_fleet_war` | - |
| Planets screen | list | Planets | all colonies | table, spending, income, reserve | TRANSFER, arrows, OK | - | `system_planets`, `system_planets_empire` | - |
| Races screen | screen | Races | contacts | portraits, treaty, relation bar, spies, missions, security | STATUS, REPORT, AUDIENCE, OK | - | `system_races`, `system_spies` | - |
| Racial Stats | screen | Races > STATUS | comparison | six bar graphs | click | - | `system_status` | - |
| Race report | screen | Races > REPORT, portrait | intelligence | leader, personality, report age, alliances, wars, known techs | click | - | `system_races_report` | - |
| Audience | dialogue | Races > AUDIENCE, portrait | talk | ambassador picture, text, option list | click | - | `dialogue_audience`, `dialogue_meklar`, `dialogue_diplomacy`, `dialogue_treaty`, `dialogue_trade`, `dialogue_klackon_threat` | - |
| GNN newscast | message | Next Turn | news | presenter, icon, text | Space | - | `cutscene_gnn`, `cutscene_gnn_empire`, `system_event_comet`, `system_event_donation`, `gameover_genocide` | - |
| Ship identification | prompt | between turns | copy protection | ship picture, manual pages, 8 names | click | - | `extra_copy_protection` | - |
| Space Combat notice | message | Next Turn | a battle is about to start | attacker and defender | CONTINUE | - | `battle_alert`, `battle_guardian_alert` | - |
| Tactical combat | screen | notice | fight | ships, planet, ship stack counts, command bar | AUTO, PLANET, SCAN, MISSILES, SPECIAL, RETREAT, WAIT, DONE | SCAN shows a planet card | `battle_tactical`, `battle_scan`, `battle_fire`, `boss_guardian`, `boss_guardian_ray` | - |
| Ground combat | transition | transports land | invasion | troops per side, armour, shields, result line | none (animated) | "Humans Capture Rhilus" | `system_invasion_landing`, `battle_ground_combat`, `battle_ground_defeat`, `battle_ground_capture` | - |
| High Council | screen | Next Turn | election | candidates, vote tallies, text line, choice list | click | - | `system_council_convene`, `system_council_nominate`, `system_council_votes`, `system_council_choice`, `system_council_no_majority`, `system_council_alkari`, `system_council_accept`, `system_council_ryz`, `ending_final_war` | - |
| Endings | transition | council, conquest, defeat | end of game | captioned scenes | Space | - | `ending_exile`, `ending_exile_vow`, `ending_victory`, `ending_victory_imperium`, `ending_victory_bridge`, `gameover_funeral`, `gameover_funeral2` | - |

## 3. Screen flow
- Power-on -> intro (Esc) -> main menu -> New Game dialog -> Choose Race -> Choose Banner -> Your Name ->
  Home World -> main screen with help overlay **(verified, set `start`)**.
- Main screen <-> Game menu (Save / Load / Quit, sound), Design, Fleet, Map, Races (Status, Report, Audience),
  Planets, Tech; star panel -> planet close-up, SHIPS, TRANS; F6 -> Fleet Deployment **(verified)**.
- Next Turn -> (in order seen) colonise prompts and landings, combat notices -> tactical combat, ground combat,
  GNN news, breakthroughs and research choices, council, ship-identification question -> main screen
  **(verified, order inferred from several routes)**.

## 4. Elements in detail
Main screen (`hud_main`): top right the star name; below it the planet picture with environment and maximum
population; POP and BASES; PRODUCTION total and spare; the five ratio bars (Ship, Def, Ind, Eco, Tech) with
their current output word (NONE, 2.3/Y, CLEAN, T-FORM, RP); the design being built with SHIPS, RELOC, TRANS;
along the bottom the eight buttons **(verified)**.
Tactical combat (`battle_tactical`): the active stack framed in red, numbers next to each stack, a no-entry sign
for illegal moves; bottom bar with the active ship's name and the commands **(verified)**.

## Open questions
- Save slot names: clicking the field and typing showed no text; the save itself worked.
- Map screen ENVIRONMENTS / MINERALS views; Game > Quit (the screen went black on the frame looked at).
