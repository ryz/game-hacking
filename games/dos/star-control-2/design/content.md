# Star Control II - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. The rules behind the content are in [systems.md](systems.md), the screens it appears on in
[interface.md](interface.md); the same shots appear there, overlap is intended. Notation: [README.md](README.md).
Check: `python3 tools/lenses.py dos/star-control-2`.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Star systems | 502 stars **(verified: star table)** | Sol, Epsilon Gruis, Alpha Tucanae, Alpha Centauri, Delta Gorno | `../tools/stars.tsv` |
| Planets and moons | several per system | Earth, Mercury, Luna | - |
| Alien races (people) | 18 races plus the humans (source: manual) | humans (Hayes), Ur-Quan Kzer-Za with the Talking Pet, Ilwrath, Slylandro probe | - |
| Ships | 25 in Super Melee **(verified: ship list)** | Nomad (flagship), Ilwrath Avenger, Slylandro Probe, Spathi Eluder, Pkunk Fury, Ur-Quan ships, the 14 Balanced Battle ships | `melee_ships`, `melee_edit` |
| Minerals | 8 classes **(verified: `cargo`)** | Base metals from Mercury | systems.md |
| Story scenes | intro, conversations, reports | intro text and paintings, moon base report | - |

## 2. Sample
### Environments
| Place | Look | Shots |
|---|---|---|
| Sol, outer system | dark field, nine orbits, the ship entering at the bottom | `env_sol_outer` |
| Sol, inner system | yellow Sun, coloured planets | `env_sol_inner` |
| Earth planet view | red slave shield, Starbase, Moon | `env_earth`, `earth_orbit` |
| Mercury | orange molten surface | `mercury_orbit`, `lander_surface` |
| Luna | grey cratered surface, the moon base | `moon_orbit`, `moon_base_lander`, `scan_bio_moon` |
| HyperSpace | red field | `hyperspace` |
| Epsilon Gruis | one planet, Spathi ships | `env_epsilon_gruis` |
| Alpha Tucanae | green star, Ur-Quan ships at planet II | `env_alpha_tucanae`, `urquan_encounter` |
| Alpha Centauri | white star, eight orbits | `env_alpha_centauri` |
| Delta Gorno | blue-white star, several planets | `env_delta_gorno` |
| Intro paintings | Vela II underground city | `cutscene_city`, `cutscene_precursors` |

### Opponents and people
| Who | What they do | Shots |
|---|---|---|
| Commander Hayes (human Starbase) | asks for radioactives, then for the moon base | `hayes_hail`, `hayes_reply`, `hayes_moon` |
| Ur-Quan Kzer-Za and its Talking Pet | drone warning at Earth; ships at Alpha Tucanae ask "Or are you a rogue?" | `urquan_drone`, `urquan_talk`, `urquan_reply` |
| Ilwrath Avenger | hails, then attacks with a flamethrower | `ilwrath_hail`, `ilwrath_flame` |
| Slylandro probe | "Submit or be destroyed!", fights | `slylandro_talk`, `combat_probe` |
| Spathi Eluder vs Pkunk Fury | Super Melee duel | `melee_battle`, `melee_close` |

### Ships (Super Melee costs, verified on the edit list)
Androsynth Guardian 15, Arilou Skiff 16, Chenjesu Broodhome 28, Chmmr Avatar 30, Druuge Mauler 17, Earthling
Cruiser 11, Ilwrath Avenger 10 (`melee_edit`); Orz Nemesis 23, Pkunk Fury 20, Shofixti Scout 5, Slylandro Probe
17, Spathi Eluder 18, Supox Blade 16, Syreen Penetrator 13 (`melee_ships`); two 186-point teams in `melee_teams`.

### Items
| Thing | Shots |
|---|---|
| Cargo classes and values (Common 1 ... Exotic 25) | `cargo` |
| Lander | `lander_target`, `lander_surface` |
| The abandoned Hierarchy moon base | `moon_report`, `scan_energy_moon`, `moon_landing_site` |

## Open questions
- Starbase modules and escort ship prices; more alien races in conversation (Spathi, Zoq-Fot-Pik, Melnorme,
  Syreen, Arilou) were not reached in budget.
