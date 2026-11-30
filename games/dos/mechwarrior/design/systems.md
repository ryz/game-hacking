# MechWarrior - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/mechwarrior`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).
Shot ids are those of the `main` set (`../shots/main/index.md`); the `start` set repeats the early ones in play order.

## 1. Core loop
On a planet the player looks after the company (repair, rearm, buy mechs, hire pilots), takes a mercenary
contract from the ruling house, flies to the battle by DropShip and fights it in the first-person cockpit; the
debriefing pays the fee and salvage or nothing, and the company returns to a town screen with time passed
**(verified** `system_contract_relief`, `cutscene_dropship_launch`, `battle_enemy_down`, `system_debrief_victory`**)**.
Between contracts it jumps between planets of the five houses, which costs money and weeks, reads the news and
the barman's rumours, and follows the story clues toward the Dark Wing and the Chalice of Herne within five years
**(verified** `map_destination_luthien`, `menu_news_net`, `dialogue_drink_rumour`, `cutscene_intro_text`**)**.
What changes between loops: money, the lance (mechs and pilots), house attitudes and reputation, the date.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Town icons | Six icons per planet: unit, Mech Complex, house office, travel/launch, bar, options **(verified)** | arrows, keypad Enter | - | [interface.md](interface.md) | `env_town_oshika` | shown |
| Player verbs | Drive the mech | Throttle up/down, turn left/right, jump jets **(verified)** | arrows, `j` | turning about 0.37 degree per frame held **(RAM** combat bot timing**)** | playbook Controls | `hud_cockpit`, `gameplay_jump`, `env_combat_kessel` | shown |
| Player verbs | Target | `Enter` locks the nearest enemy: green box in the view, its damage diagram on the right screen **(verified)** | Enter | - | - | `battle_target_lock` | shown |
| Player verbs | Fire | `Space` fires the selected weapon, `Tab` fires all (alpha strike) **(verified)** | space, tab, 1-5 | SRM4 ammunition 8 per load **(verified)** | - | `battle_fire_srm`, `battle_alpha_strike` | shown |
| Player verbs | Retreat | `Esc` asks "Do you want to retreat (Y/N)"; Y ends the battle as a failure **(verified)** | esc, y | - | - | `battle_retreat_prompt`, `gameover_debrief_fail` | shown |
| Characters and progression | Commander | G. Braver, age 18, fixed name, gunnery and piloting "poor" at the start **(verified)** | none | - | - | `inventory_unit_status`, `inventory_crew` | shown |
| Characters and progression | Hired pilots | One pilot may offer himself per bar visit: name, gunnery, piloting, pay; Yes hires **(verified)**; up to 3 lancemates **(source** ROM text**)** | bar: Recruit crew, Yes/No | pay 400 each **(verified)** | - | `dialogue_recruit`, `dialogue_recruit_nobody`, `inventory_crew_lance` | shown |
| Characters and progression | Pilot assignment | On the crew card the MECH line cycles through the company's mechs; a mech taken by another pilot shows red **(verified)** | up/down on the card, keypad Enter | - | - | `inventory_crew_lance`, `inventory_mechs_lance` | shown |
| Characters and progression | Reputation and house attitudes | Unit status shows reputation (RISKY at the start) and each house's attitude (Neutral) **(verified)**; they change with contract results **(inferred)** | none | - | - | `inventory_unit_status` | shown |
| Resources and economy | C-bills | Start 1,036,000 **(verified)**; spent on mechs, repairs, ammunition, jumps, wages; earned by contracts and salvage | - | Locust 1,731,000, Shadow Hawk 4,046,000, Rifleman 6,482,000, Battlemaster 10,010,000 **(verified)** | [content.md](content.md) | `shop_mechs_for_sale`, `shop_locust_offer`, `shop_offer_battlemaster`, `shop_offer_shadowhawk` | shown |
| Resources and economy | Repairs | Repair picks damaged components (engine, heat sinks, actuators, weapons) with a running cost; Repair all fixes everything at once **(verified)** | Repair / Repair all | Shadow Hawk: 1,291,100 for all on Tharkad **(verified)** | [findings.md](findings.md) | `system_repair_components`, `system_repair_all` | shown |
| Resources and economy | Ammunition | Extra ammo table: cost and stock in hold per type (AC/5, LRM5, SRM2/4/6, machine gun) **(verified)** | Extra ammo | - | - | `shop_buy_ammo` | shown |
| Resources and economy | Upkeep and time | Jumps take weeks (Oshika to Tharkad via Luthien: April to May) and wealth falls by more than the jump price **(verified** route `lance_crew`**)**: wages and DropShip upkeep each month **(source** ROM text**)** | - | Luthien jump 45,000, Mallory's World 20,000 **(verified)** | - | `map_destination_luthien`, `map_destination_mallory` | shown |
| Conflict | Real-time 3D battle | The lance fights in a first-person cockpit; the enemy walks the terrain in real time **(verified)** | cockpit keys | relief mission: enemy on the horizon after about 60 s **(verified)** | - | `battle_enemy_sighted`, `battle_target_lock` | shown |
| Conflict | Damage | Hits mark the target's diagram (sections turn yellow, red) **(verified** combat bot sheets**)**; a mech whose armour is gone falls and the battle is won **(RAM)** | - | - | - | `battle_target_lock`, `battle_enemy_down` | shown |
| Conflict | Heat | Every shot heats the mech (bar on the radar panel); three alpha strikes in a few seconds shut the reactor down **(verified)** | fire rate | - | - | `battle_alpha_strike`, `battle_reactor_shutdown` | shown |
| Opponents | Enemy mechs | Contracts state the enemy force as heavy, medium and light mechs **(verified)** | - | 1 light; 1 medium; 1 heavy + 1 medium **(verified)** | [content.md](content.md) | `system_contract`, `system_contract_relief`, `system_contract_steiner`, `battle_enemy_sighted` | shown |
| Items and equipment | BattleMechs | Each mech has type, condition, repair cost, weight, speed, jump capacity, ammunition, weapons **(verified)**; a company holds up to 12 **(source** ROM text**)** | Review mechs, Buy, Sell | Jenner 35 t 118 kph jump 150 m **(verified)** | [content.md](content.md) | `inventory_mech_status_jenner`, `inventory_mechs_lance` | shown |
| Abilities and magic | none | No abilities beyond the mech's weapons and jump jets **(verified)** | - | - | - | none: the game has none | described |
| World and navigation | Inner Sphere travel | Star map of the five houses; type a planet name or pick it from a house's list; Travel jumps **(verified)** | name field, Planets, Travel | - | - | `map_inner_sphere`, `map_house_list`, `map_planets_kurita`, `map_planets_davion` | shown |
| World and navigation | Planets and climates | Each planet has a climate (desert, tropical, arctic) that sets the town picture; battles take place on the contract's target planet with its own colours **(verified)** | - | - | [content.md](content.md) | `env_town_oshika`, `env_town_luthien`, `env_town_tharkad`, `env_combat_winfield` | shown |
| Goals and gating | Contracts | The house office offers contracts in turn (Next): type, target planet, enemy force, fee in K C-bills, salvage share; Accept turns the travel icon into the launch **(verified)** | Accept / Next / Leave | Oshika: 120K and 170K; Tharkad: 530K and 320K **(verified)** | - | `menu_house_office`, `system_contract`, `system_contract_relief`, `system_contract_steiner`, `system_contract_garrison` | shown |
| Goals and gating | Mission check | A lance with a nonfunctional mech is not launched: "It's difficult to win a battle with a nonfunctional mech." **(verified)** | - | - | - | `system_nonfunctional_warning` | shown |
| Goals and gating | Story | Find the Dark Wing and the Chalice within five years; clues from the news and bar rumours **(verified** text**)**; ending on Ander's Moon **(source** ROM text**)** | bar, news | 5 years | - | `cutscene_story`, `cutscene_intro_text`, `menu_news_net`, `menu_news_empty`, `dialogue_drink_rumour` | shown |
| Chance | Start planet, offers | The start planet depends on the moment of the first key (Oshika or Mallory's World seen) **(verified)**; recruits and contracts differ by planet **(verified)** | - | - | playbook | `env_town_oshika` | shown |
| Failure and recovery | Lost or abandoned battle | Retreat or time running out: no salvage, no payment, the employer's insult; the company is back in town two months later **(verified)** | - | Jenner 99 % after the failure **(verified)** | - | `gameover_debrief_fail`, `battle_retreat_prompt` | shown |
| Failure and recovery | Victory | A won battle pays the fee and salvage: "A most excellent victory!" **(verified)** | - | salvage 40,000 on the relief contract **(verified)** | - | `system_debrief_victory` | shown |
| Saving and sessions | Save and restore | Options: save under a typed name (a DOS file name, no spaces) into 12 slots; restore from the list **(verified)** | Options | 12 slots | playbook | `save_name`, `save_restore_list`, `options_menu` | shown |
| Saving and sessions | Settings | Options toggle sound and detail (high/low) **(verified)** | Options | - | - | `options_sound`, `options_detail_low` | shown |
| Pacing and difficulty | First contracts | The start mech (Jenner) and a poor pilot face one mech in the first contracts; better pay asks for bigger forces **(verified)** | - | - | - | `system_contract`, `system_contract_steiner` | shown |

## 3. How the systems feed each other
- Contracts pay C-bills and salvage -> C-bills buy mechs, repairs and ammunition -> a bigger, healthier lance takes
  better-paid contracts against bigger forces.
- Bar visits give pilots (one per visit) and rumours -> pilots fill mechs -> rumours and the news point to the story.
- Travel costs money and time -> the five-year limit and monthly upkeep push the player to take contracts.
- Heat limits the fire rate -> a pilot who fires too often shuts down in front of the enemy.

## Open questions
- How gunnery and piloting rise (experience from battles?) and what they change in combat.
- How house attitudes and reputation change, and what they open.
- Whether lancemates take orders in battle (no command key seen).
- Exact monthly upkeep: wealth fell 180,000 on the Luthien jump (45,000 fare) and 480,800 on the Tharkad jump.
