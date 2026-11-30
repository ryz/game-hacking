# MechWarrior - content (content lens)

What fills the game, as a reasonable variety: the kinds of content, how many of each where known, and a sample
that spans the range. The same shots also appear in [systems.md](systems.md) and [interface.md](interface.md);
overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/mechwarrior`.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | planets of five houses (dozens per house in the lists **(verified)**), three town climates and per-planet battle terrain | 3 towns, 2 battlefields | `map_planets_kurita`, `map_planets_davion` |
| Opponents | enemy BattleMechs, light to heavy | 1 medium mech fought | - |
| Equipment | BattleMechs (Jenner, Locust, Shadow Hawk, Rifleman, Battlemaster seen; ROM text names more) and their weapons and ammunition | 5 mechs | - |
| Abilities / spells | none | - | - |
| Characters and people | commander, hired pilots, barmen, house representatives | 4 pilots, 2 representatives, the barman | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Desert town | Oshika (Kurita) | red rock, a DropShip and a ringed planet in the sky | `env_town_oshika` |
| Tropical town | Luthien (Kurita capital), Mallory's World | stone tower, green valley, blue sky | `env_town_luthien`, `map_destination_mallory` |
| Arctic town | Tharkad (Steiner capital) | ice, cyan domes | `env_town_tharkad` |
| Desert battlefield | Kessel | white sky, ochre ground, red ridges | `env_combat_kessel`, `battle_enemy_sighted` |
| Green battlefield | Winfield | blue sky, green plains | `env_combat_winfield`, `map_briefing_winfield` |
| Interiors | Mech Complex, bar, house office | fixed pictures shared by all planets **(verified** same bar on Oshika, Luthien, Tharkad**)** | `shop_mech_complex`, `dialogue_bar`, `menu_house_office` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Medium enemy mech | Kessel, Temporary relief of forces | humanoid mech, dark on the horizon | walks across the field in front of the player, never closes in the first minutes **(verified)**; falls when destroyed | `battle_enemy_sighted`, `battle_target_lock`, `battle_enemy_down` |
| Light enemy mech | Kessel, Defense of field com unit | - | never came into view in about 80 s; the mission fails by itself **(verified)** | `gameover_debrief_fail` |
| Heavy and medium mechs | Winfield, water factory | - | not met (stated on the contract) | `system_contract_steiner` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Jenner | 35 t mech | start | 118 kph, jump 150 m, SRM4 and four medium lasers **(verified)** | `inventory_mech_status_jenner`, `hud_cockpit` |
| Locust | 20 t mech | Oshika market, 1,731,000 | 129 kph, no jump, machine gun **(verified)** | `shop_locust_offer` |
| Shadow Hawk | 55 t mech | Oshika market, 4,046,000 | sold nonfunctional; 86 kph, jump 90 m, AC/5, LRM5, SRM2 **(verified)** | `shop_offer_shadowhawk`, `system_repair_components` |
| Rifleman | 60 t mech | Oshika market, 6,482,000 | 64 kph, AC/5 **(verified** route `mechs4`**)** | `inventory_mechs_lance` |
| Battlemaster | 85 t mech | Oshika market, 10,010,000 | 64 kph, SRM6, machine gun **(verified)** | `shop_offer_battlemaster` |
| Ammunition | packs | Extra ammo | AC/5, LRM5, SRM2/4/6, machine gun **(verified)** | `shop_buy_ammo` |

## 5. Abilities and spells
None: the game has no abilities beyond the mechs' weapons and jump jets (row kept for the template).

| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| (none) | - | - | - | none: the game has none |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| G. Braver | commander, the player | everywhere | `inventory_crew`, `system_debrief_victory` |
| T.D. Bente | pilot for hire, "put a mech under me" | Oshika bar | `dialogue_recruit`, `inventory_crew_lance` |
| Tim Seers, Taris Ren | pilots for hire | Luthien and Tharkad bars | `inventory_crew_lance` |
| Barman | rumours (Gray Death Legion, skull-and-wings pirates) | every bar | `dialogue_drink_rumour`, `dialogue_bar` |
| House Kurita representative | contracts | Oshika | `menu_house_office` |

## Open questions
- Enemy mech types are not named on screen in battle; the medium mech's type is unknown.
- Other planets' battle terrains (arctic, tropical) were not entered in combat.
