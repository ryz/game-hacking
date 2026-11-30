# Star Control II - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/star-control-2`.
Shots are named by id (file names in `../shots/main/index.md`; start set: `../shots/start/index.md`).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
The player flies the flagship through a star system, scans a planet from orbit, sends the lander down to pick
up minerals and returns them to the ship **(verified: `scan_mineral`, `lander_surface`, `cargo`)**; minerals are
sold at the Earth Starbase for Resource Units that buy modules, fuel and escort ships **(source: manual; the
Starbase was not reached here)**. Between stars the ship crosses HyperSpace, burning fuel **(verified:
`hyperspace`, `starmap_target`)**, and meets alien ships whose encounters open as a conversation or as
real-time ship combat **(verified: `urquan_encounter`, `encounter`, `combat_probe`)**. Conversations are the
story engine: what the aliens tell and what the player answers opens new goals **(verified: Hayes, moon base)**.

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Flagship menu | Space opens STARMAP / MANIFEST / GAME / NAVIGATE wherever the ship flies | Space, arrows, Enter | 4 entries | [interface.md](interface.md) | `menu_game`, `manifest_menu`, `quit_menu` | shown |
| Player verbs | Manifest | Cargo hold, devices, crew roster (ASSIGN / RECALL escorts) | menu | hold 500 units at start **(verified: `cargo`)** | - | `cargo`, `manifest_menu`, `roster_menu` | shown |
| Player verbs | Devices | DEVICE lists special artifacts; empty at the start, choosing it does nothing **(verified)** | menu | 0 devices | - | `manifest_menu` | shown |
| Player verbs | Naming | The captain and the flagship are named at the start (captain ryz, flagship NOMAD in capitals) | typing | - | - | `naming_captain` | shown |
| Player verbs | Conversation | Alien speech in the top window, numbered player answers below; the choice steers the talk | Up/Down, Enter | 2-4 answers per menu | - | `hayes_reply`, `hayes_moon`, `urquan_reply`, `slylandro_talk` | shown |
| Player verbs | Copy protection | Star Map Trivia Quiz: name a star from its coordinates (answer: its constellation, e.g. Ptolemae for the orange dwarf at 215.6 : 044.0) **(verified: start set `10_quiz_answer`)** | typing | 502 stars | `../tools/stars.tsv` | `quiz_starmap` | shown |
| Characters and progression | Flagship outfit | 16 module slots, 11 drive slots, 8 turning-jet slots; at start 1 ion-bolt gun, 1 crew pod, 1 storage bay, 1 fuel tank, 1 thruster, 1 turning jet **(RAM)** | Starbase (not reached) | crew 50, fuel 10 | playbook RAM map | `env_sol_outer` (HUD picture) | described: outfitting needs the Starbase |
| Resources and economy | Fuel | HyperSpace travel costs fuel by distance; the Starmap shows the cost to the cursor (1.7 to a star west of Sol) and the range circle | Starmap cursor | 10 at start; 0.3 per landing on Luna **(verified: `moon_landing_site`)** | - | `starmap`, `starmap_target`, `moon_landing_site` | shown |
| Resources and economy | Minerals | 8 element classes worth 1 to 25 RU per unit (Common 1, Corrosive 2, Base metal 3, Noble 4, Rare earth 5, Precious 6, Radioactive 8, Exotic 25) **(verified: `cargo`)** | lander pickup | 13 Base metals from one Mercury trip **(verified)** | - | `cargo`, `scan_mineral` | shown |
| Resources and economy | Resource Units | Currency earned at the Starbase | - | 0 at start | - | `cargo` (0 RU) | described: Starbase not reached |
| Resources and economy | Crew | The lander takes 12 crew down; crew killed on the surface is lost (50 -> 42 after a lander loss in the start run) **(verified: start set `24_lander_back`)** | - | 50 at start | - | `lander_surface` | shown |
| Conflict | Ship combat | Real-time top-down duel, one ship per side, crew = hit points, battery powers weapons; the arena zooms in when ships close | thrust, turn, fire, special | Nomad: 51 crew in the panel | [findings.md](findings.md) | `fleet_select`, `combat_probe`, `ilwrath_flame`, `melee_battle`, `melee_close` | shown |
| Conflict | Fleet selection | Before each fight the player picks a ship from the fleet grid (only the flagship at start) | Enter | - | - | `fleet_select` | shown |
| Conflict | Combat automation | Settings > COMBAT: +RESOLVE / -RESOLVE / CYBORG; the panel line ARM / DEF reads OFFLINE, ARM turns ACTIVE while firing **(verified)** | settings | - | - | `settings_menu`, `combat_probe` | shown |
| Opponents | Encounters | Alien ships fly in star systems and HyperSpace; touching them opens the segue screen CONVERSE / ATTACK! / GAME | flying | - | - | `encounter`, `urquan_encounter` | shown |
| Opponents | Hostile scripted attack | After the moon base talk an Ilwrath Avenger hails ("And Now, YOU DIE!") and attacks at Earth; its flamethrower kills the unupgraded Nomad in about 360 frames **(verified)** | - | Nomad 51 -> 0 crew | [findings.md](findings.md) | `ilwrath_hail`, `ilwrath_flame`, `nomad_destroyed` | shown |
| Items and equipment | Lander | Lands where the cross is put on the surface map; picks up minerals and energy finds by driving over them; Space returns | arrows, Space | 12 crew aboard | - | `lander_target`, `lander_surface`, `moon_base_lander` | shown |
| Abilities and magic | none | No spells; ship specials exist only in combat (Super Melee ships' special key) | - | - | - | none: ship specials not filmed in a separate shot | described |
| World and navigation | System flight | Outer view of the system, inner view near the sun, planet view with moons and stations; flying into a planet enters orbit | Up, Left, Right | 16 headings | playbook | `env_sol_outer`, `env_sol_inner`, `env_earth`, `moon_orbit` | shown |
| World and navigation | HyperSpace | Red space between the stars; a star is entered by flying into it | Up, Left, Right | 502 stars | `../tools/stars.tsv` | `hyperspace` | shown |
| World and navigation | Starmap | Whole-galaxy map with the fuel range circle, zoom, cursor for autopilot | Insert/Delete, arrows, Enter | 2 zoom steps used | - | `starmap`, `starmap_zoom`, `starmap_target` | shown |
| World and navigation | Planet scans | Orbit data (orbit, atmosphere, temperature, gravity, day, tilt), then MINERAL / ENERGY / BIOLOGICAL maps | menu | Luna: 1 energy signature, several life readings | - | `scan_data`, `scan_mineral`, `scan_energy_moon`, `scan_bio_moon` | shown |
| Goals and gating | Opening chain | Hayes asks for radioactives, then for the Hierarchy moon base; the lander finds the base abandoned and reports ("we have discovered an alien base") | lander, talk | report 4 pages | [findings.md](findings.md) | `hayes_hail`, `moon_report`, `hayes_moon` | shown |
| Goals and gating | Starbase | Opens after the moon base and the Ilwrath fight (source); this run lost the fight, so Outfit Starship / Shipyard are not seen | - | - | - | none: fight not won in budget | open |
| Chance | Planet hazards | Lander losses happen on hostile worlds (Mercury: the lander did not return in the start run) | - | - | - | `lander_surface` | described: the loss itself not filmed |
| Failure and recovery | Flagship destroyed | When the Nomad's crew reaches 0 it explodes and the game returns to the title menu (no separate game-over screen) **(verified)** | - | about 840 frames from the first hit to the menu | - | `nomad_destroyed`, `menu_main` | shown |
| Saving and sessions | Save / load | Ten named slots from the Game menu, anywhere outside combat | typing | 10 slots | - | `save_screen`, `load_screen` | shown |
| Pacing and difficulty | Calendar | Every action advances the date (FEB 17 2155 at start; days pass in conversations and HyperSpace) **(verified)** | - | - | - | `env_sol_outer`, `hyperspace` | shown |
| Pacing and difficulty | Super Melee | Separate program: two fleets bought with points fight ship against ship | menus, two keyboard players or computer | 25 ships, 186 points per Balanced Battle team | - | `melee_menu`, `melee_teams`, `melee_edit`, `melee_ships`, `melee_settings` | shown |

## 3. How the systems feed each other
- Scans show where minerals are -> lander picks them up (risking crew) -> Starbase turns them into RU -> RU buy
  modules, fuel and escorts -> more fuel and guns let the ship reach and survive farther systems.
- Conversations give the story goals (moon base, alien alliances) and warnings; some end in combat.
- Fuel limits the reachable stars (Starmap range circle); the calendar keeps running during travel.

## Open questions
- Starbase menus (Outfit Starship, Shipyard, module prices): blocked by the Ilwrath fight here.
- What exactly ends the Ilwrath fight in the player's favour with the starting gun (its crew value was not
  found in memory; see playbook).
