# Master of Orion - content (variety lens)

What fills the game, as a reasonable sample: races, places, opponents, technologies and ship parts, people.
Not a full set. The same shots also appear in [systems.md](systems.md) and [interface.md](interface.md).
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.
Shot ids are from set `main` unless marked `start:`.

## 1. Kinds of content
| Kind | Total | Sample here |
|---|---|---|
| Races | 10 **(verified, `menu_race`)** | Human, Alkari, Klackon, Meklar, Darlok |
| Stars per galaxy | Medium: 48 **(RAM: save)** | Sol, Rhilus, Laan, Celtsi, Kakata, Ajax, Orion |
| Planet environments | terran to radiated, plus notes (fertile, poor, hostile, artifacts) **(verified, `system_planets_empire`)** | terran Sol and Rhilus |
| Technologies | six fields, many per field | about 25 names on the research screens |
| Ship hulls | 4 (Small, Medium, Large, Huge) **(verified, `system_design`)** | Small, Large |
| Random events | comet, donation, plague, supernova, pirates, rebellion, accidents, monsters **(source: README, STARMAP.EXE text)** | comet, donation |
| Endings | council victory, conquest victory, exile, final war, death **(verified)** | all five seen |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Galaxy near Sol | main screen | purple nebula, the Human home star | `env_galaxy_midgame`, `hud_main` |
| Galaxy west | main screen re-centred | two nebulae, Meklar colonies | `env_galaxy_west` |
| Galaxy south | main screen re-centred | Alkari stars Nordia, Altair, Neptunus | `env_galaxy_south` |
| Human space | main screen re-centred | Human colonies Kakata and Ajax | `env_galaxy_empire` |
| Whole galaxy | Map screen | colony flags of four races | `map_galaxy`, `map_galaxy_empire` |
| Terran planet | planet close-up, colony landing | blue planet with sun; landing on a grey shore | `system_planet_view`, `cutscene_colony` |
| Deep space battlefield | tactical combat | black starfield with a planet at the edge | `battle_tactical`, `boss_guardian` |
| Alkari world | ground combat | domed city under clouds | `battle_ground_combat` |
| Council chamber | High Council | arched hall with a hologram pedestal | `system_council_convene` |
| Audience hall | diplomacy | ring-lit chamber, the emperor seen from behind | `dialogue_audience` |
| Human capital | defeat ending | streets with banners and a procession | `gameover_funeral` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Alkari (Sharpclaw) | neighbours of Sol | bird people | colonise Rhilus and Laan, defend with lasers, run for council | `dialogue_audience`, `battle_fire`, `system_council_alkari` |
| Meklar (CB-715) | west | cyborgs | greet politely | `dialogue_meklar` |
| Klackon | south-west | insects | destroy a comet, insult the Humans, abstain in the vote | `dialogue_klackon_threat`, `system_event_comet` |
| Guardian | Orion | giant monster ship | fires a death ray at any fleet at Orion | `boss_guardian`, `boss_guardian_ray` |
| Alkari troops | Rhilus | rows of soldiers in titanium armour | defend against invasions | `battle_ground_combat`, `battle_ground_defeat` |

## 4. Items and equipment (technologies and ship parts)
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| ECM Jammer Mark III | computer tech | research breakthrough | adds 3 levels to defence against missiles **(verified)** | `system_research_breakthrough` |
| Reserve fuel tanks | construction / special | research | extends ship range by 3 parsecs **(verified)** | `system_tech_construction`, `system_design` |
| Class I-V deflector shields, planetary shield | force fields | research | absorb damage from attacks **(verified)** | `system_tech_forcefields` |
| Soil enrichment, terraforming, eco restoration | planetology | research | raise planet size and growth **(verified)** | `system_tech_planetology` |
| Nuclear missile, lasers, gatling laser, mass driver | weapons | research | ship and base weapons; mass driver halves deflector shields **(verified)** | `system_tech_weapons` |
| Jammer II | ship part (ECM) | design list | cost 13, size 15, power 22 **(verified)** | `system_design_ecm` |
| Duralloy and titanium combat armour, personal deflector shield | ground equipment | research | armour of ground troops **(verified)** | `battle_ground_capture` |
| Scout, Fighter, Destroyer, Bomber, Colony Ship | starting designs | game start | starting ship designs **(verified)** | `inventory_fleet`, `system_colony_ships` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Race traits | each race | none | Humans: trade and diplomacy; Alkari: pilots; Darlok: spies **(verified)** | `menu_race`, `menu_race_alkari`, `menu_race_darlok` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| ryz | the player's emperor (Human) | everywhere | `menu_name`, `system_council_ryz`, `ending_victory` |
| Human scientist | announces breakthroughs | research | `system_research_breakthrough`, `system_research_choice` |
| GNN presenter | robot newsreader | newscast | `cutscene_gnn`, `cutscene_gnn_empire`, `system_event_donation`, `gameover_genocide` |
| Sharpclaw | Alkari emperor, honorable technologist | audience, council | `system_races_report`, `system_council_votes` |
| Council delegates | rival emperors on screens | High Council | `system_council_nominate`, `system_council_choice` |

## Open questions
- Space monsters other than the Guardian (amoeba, crystal) and the other events were not met.
- Six of the ten races were seen only in the race list.
