# Master of Orion - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids below are from `../shots/main/index.md` (set `main`) unless marked `start:` (set `start`, the honest
first turns).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Each turn is one year (2300 onwards) **(verified, `hud_main`, `map_galaxy` shows 2415)**. The emperor sets the
five production ratios of each colony (ships, defence, industry, ecology, technology), orders fleets and
transports between stars, spends research on six fields, designs ships, and deals with rival emperors through
diplomacy and spies; Next Turn then moves everything, resolves battles and research, and reports news
**(verified, `system_help_overlay`, `start:15_help1` to `start:18_help4`)**. Early turns are spent exploring and
colonising nearby stars; later ones in an arms race, wars and invasions; once two thirds of the stars are
colonised the High Council votes on an Emperor of the Galaxy **(verified, `system_council_convene`)**.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | New game set-up | Galaxy size, difficulty and number of opponents are cycled on buttons, then race, banner, name, home world | clicks, typing | defaults Huge / Simple / Five **(verified, `start:08_new_game_default`)**; Medium, Simple, Three used here **(verified, `menu_newgame`)** | - | `menu_newgame`, `menu_race`, `menu_banner`, `menu_name` | shown |
| Player verbs | Production ratios | Every colony splits its production into Ship, Defence, Industry, Ecology and Technology bars; a red bar is locked | drag bars, click title to lock | Sol year 2300: 44 production **(verified, `hud_main`)** | - | `system_help_overlay`, `hud_main` | shown |
| Player verbs | Ship building | The Ship bar builds the design chosen with SHIPS at the colony's star dock | SHIPS button cycles designs | - | - | `system_colony_ships` | shown |
| Player verbs | Fleet orders | A fleet at a star is sent by picking a destination star and the number of each ship type; the ETA is shown | F6 / click fleet, click star, ACCEPT | scouts and colony ship Sol -> Rhilus: ETA 3 turns **(verified, `start:21_fleet_eta`)** | - | `system_fleet_deploy`, `start:20_fleet_deploy` | shown |
| Player verbs | Population transport | TRANS sends population from a colony to another star, own or enemy (invasion) | TRANS, click destination | - | - | `system_transport` | shown |
| Player verbs | Relocation | RELOC moves a colony's ship production to another colony **(source: help page, `start:16_help2`)** | RELOC | - | - | none: with only Sol owned the button had no visible effect (`@turn130`) | described |
| Player verbs | Next Turn | `n` or the Next Turn button ends the year | key, click | - | - | `start:22_turn2` | shown |
| Characters and progression | Races | Ten races with one strength each: Humans expert traders and diplomats, Alkari superior pilots, Darloks supreme spies | Choose Race | ten **(verified, `menu_race`)** | - | `menu_race`, `menu_race_alkari`, `menu_race_darlok` | shown |
| Characters and progression | Leader personality | Each rival emperor has a name and a personality shown in the Report (Sharpclaw, honorable technologist) | Races > REPORT | - | - | `system_races_report` | shown |
| Characters and progression | Research | Six fields (Computers, Construction, Force Fields, Planetology, Propulsion, Weapons) share the research points by sliders; each field researches one project at a time | Tech screen sliders | 192 RP total in 2415 **(verified, `system_tech`)** | - | `system_tech`, `system_tech_construction`, `system_tech_forcefields`, `system_tech_planetology`, `system_tech_weapons` | shown |
| Characters and progression | Breakthrough and next project | A finished project is announced by the scientist; the player then picks the next project of that field from a short list with costs | click a line | a field one point short of its cost did not finish next turn; at twice its cost it finished at once **(RAM: save edit)**, so completion past the cost is likely a roll **(inferred)** | - | `system_research_breakthrough`, `system_research_choice` | shown |
| Characters and progression | Ship design | A design is a hull size (Small, Medium, Large, Huge), computer, shield, ECM, armour, engine, up to 4 weapons and 3 specials; cost and space follow from the parts | Design screen | Small Gunboat 7 BC, 48 space; Large Escort 235 BC, 1200 space, 100 hit points **(verified, `system_design`, `system_design_large`)** | - | `system_design`, `system_design_large`, `system_design_ecm` | shown |
| Resources and economy | Population and production | A colony's production follows its population and factories | - | Sol 50 pop / 44 production in 2300; 105 pop / 287 production in 2415 **(verified, `hud_main`, `env_galaxy_midgame`)** | - | `hud_main`, `system_planet_view` | shown |
| Resources and economy | Planetary reserve and spending | Income is planets plus trade; costs (ships, bases, spying, security) are percentages; the reserve can be transferred to colonies | Planets screen, TRANSFER | reserve 40 BC in 2415 (honest) **(verified, `system_planets`)** | - | `system_planets`, `system_planets_empire` | shown |
| Resources and economy | Planet quality | Planets have an environment, a size and notes (fertile, ultra poor, poor, hostile, artifacts) | - | Rhilus: terran, fertile, population growth +50% **(verified, `system_colonize`)** | - | `system_colonize`, `system_planets_empire`, `system_planet_view` | shown |
| Resources and economy | Ship maintenance | The fleet costs a yearly upkeep | - | 78 BC/year for 2 scouts and a colony ship; 286 BC/year with 22 fighters and 14 destroyers added **(verified, `inventory_fleet`, `inventory_fleet_war`)** | - | `inventory_fleet`, `inventory_fleet_war` | shown |
| Conflict | Space combat | When hostile fleets or planets meet at a star a notice opens a tactical battle; ships move and fire in turns, or AUTO resolves it | AUTO, PLANET, SCAN, MISSILES, SPECIAL, RETREAT, WAIT, DONE | - | - | `battle_alert`, `battle_tactical`, `battle_scan`, `battle_fire` | shown |
| Conflict | Ground invasion | Transports that land fight the planet's troops; each side loses troops until one is gone; the winner takes the planet and its factories | TRANS to an enemy planet | 60 Human troops lost to 90 Alkari (11 left); 190 won with 117 left, 36 factories captured **(verified, `battle_ground_defeat`, `battle_ground_capture`)** | - | `system_invasion_landing`, `battle_ground_combat`, `battle_ground_defeat`, `battle_ground_capture` | shown |
| Conflict | Diplomacy | An audience offers treaty, trade, threat, tribute and technology exchange | Races > AUDIENCE | trade 25 or 50 BC a year **(verified, `dialogue_trade`)** | - | `dialogue_audience`, `dialogue_diplomacy`, `dialogue_treaty`, `dialogue_trade`, `dialogue_meklar` | shown |
| Conflict | Espionage | Spies are placed per rival with a mission (hide, sabotage, espionage); security protects against enemy spies | Races screen | 25 spies on the Alkari shown as "25 SPIES" **(verified, `system_spies`)** | - | `system_spies`, `system_races` | shown (no spy report seen) |
| Opponents | Rival empires | Up to five AI emperors expand, fight and vote | - | three here: Alkari, Klackon, Meklar | - | `system_status`, `map_galaxy` | shown |
| Opponents | AI moods | Rivals greet, propose, or insult ("your race is pathetic and worthless") | - | - | - | `dialogue_audience`, `dialogue_klackon_threat` | shown |
| Opponents | Guardian | A monster guards Orion and attacks any fleet that arrives there | send a fleet to Orion | its ray killed ships from a fleet of 14 destroyers and 22 fighters **(verified, `boss_guardian_ray`)** | - | `battle_guardian_alert`, `boss_guardian`, `boss_guardian_ray` | shown |
| Items and equipment | Ship parts | Weapons, shields, ECM, computers, armour and specials come from research | Design screen | ECM: none or Jammer II **(verified, `system_design_ecm`)** | [content.md](content.md) | `system_design_ecm` | shown |
| Abilities and magic | none | No spells or character abilities; race traits fill the role | - | - | - | none: the game has no such system | described |
| World and navigation | Galaxy | Stars on a scrolling map; clicking empty space re-centres it; the Map screen shows the whole galaxy with colony flags | click, Map button | Medium galaxy: 48 stars **(RAM: save)** | - | `env_galaxy_midgame`, `env_galaxy_west`, `env_galaxy_south`, `env_galaxy_empire`, `map_galaxy`, `map_galaxy_empire` | shown |
| World and navigation | Parsec grid | Alt-M draws a 5x5 parsec grid over the map | Alt-M | - | - | `env_grid` | shown |
| World and navigation | Colonisation | A colony ship at a habitable unclaimed star asks "Build a new colony?"; the colony starts with 2 population | YES / NO, name | **(verified, `start:23_colonize` to `start:27_rhilus`)** | - | `system_colonize`, `cutscene_colony` | shown |
| Goals and gating | High Council | Once two thirds of the stars are colonised the council meets; the two most powerful emperors are nominated; votes follow population; two thirds elect | vote Yourself / rival / Abstain | convened with 33 of 48 stars owned **(RAM: save edit)**; 7 of 19 votes, later 10 of 13 for ryz **(verified, `system_council_choice`, `system_council_ryz`)** | - | `system_council_convene`, `system_council_nominate`, `system_council_votes`, `system_council_choice`, `system_council_no_majority`, `system_council_alkari`, `system_council_ryz` | shown |
| Goals and gating | Accepting a ruling | When a rival is elected the player may accept (exile ending) or refuse (war with the New Republic) | Yes / No | - | - | `system_council_accept`, `ending_exile`, `ending_exile_vow`, `ending_final_war` | shown |
| Goals and gating | Victory | Election by the council, or being the only empire left with planets, ends in the same victory sequence (honor guard, Imperium reformed) | - | conquest: every rival colony emptied in a save, one turn later the same sequence **(verified, preview `t130_conquest2`)** | - | `ending_victory`, `ending_victory_imperium`, `ending_victory_bridge` | shown |
| Chance | Random events | GNN reports events: comets, donations, and more (plague, supernova, pirates, rebellion, accidents, monsters per README) | ALT-EVENTS switches them off | comet destroyed by the Klackon fleet; merchant gives the Alkari 1100 BC **(verified, `system_event_comet`, `system_event_donation`)** | - | `system_event_comet`, `system_event_donation` | shown |
| Chance | Copy protection | A ship-identification question (manual pages 59-64) appears between turns | click one of 8 class names | all eight answers let play go on for at least two turns **(verified, preview)** | [findings.md](findings.md) | `extra_copy_protection` | shown |
| Failure and recovery | Elimination | Losing the last colony kills the emperor: GNN reports it, then a funeral | - | **(verified, `gameover_genocide`)** | - | `gameover_genocide`, `gameover_funeral`, `gameover_funeral2` | shown |
| Saving and sessions | Save slots and Continue | Six save slots (Game > Save / Load); F10 and quitting write the Continue file; the game also writes a numbered file every turn | Game menu, F10 | 6 slots **(verified, `save_dialog`)** | playbook | `options_game`, `save_dialog`, `start:29_save_dialog`, `start:31_load_check` | shown |
| Pacing and difficulty | Difficulty and galaxy size | Five difficulty levels (Simple first) and four galaxy sizes; first-turn help pages explain the screen | New Game dialog | - | - | `menu_newgame`, `system_help_overlay` | shown |
| Pacing and difficulty | News pacing | The GNN newscast opens the year's news after the turn's battles | - | - | - | `cutscene_gnn`, `cutscene_gnn_empire` | shown |

## 3. How the systems feed each other
- Population and factories make production; production splits into ships, defence, industry (more factories),
  ecology (growth) and research **(verified, help pages)**.
- Research unlocks ship parts and planet improvements; better ships win battles, colony ships and terraforming
  open more stars **(verified: research lists)**.
- More colonies mean more population, which is also the High Council's vote **(verified: votes rose with the
  population in the edited saves)**.
- Battles and invasions take planets (and their factories) from rivals; diplomacy and spies shift who fights whom.

## Open questions
- Spy reports (stolen technology, sabotage results): 25 spies on espionage gave no report in four turns.
- The Map screen's ENVIRONMENTS and MINERALS views did not change the picture on any click tried.
- What a wrong copy-protection answer does later (README: the Continue file is deleted).
- Breakthrough rule beyond the cost (chance per turn?) is inferred from two save edits.
