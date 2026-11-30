# MechWarrior - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/mechwarrior`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** keyboard (and mouse). In the strategy part arrows move a highlight or the hand pointer and keypad
  Enter (or the mouse button) confirms; the main Enter key does nothing there **(verified)**. In the cockpit the
  main Enter selects a target, arrows drive, Space/Tab fire, `j` jumps, Esc asks to retreat **(verified)**.
  Text fields (save name, planet name) take letters followed by keypad Enter **(verified)**.
  **Observation:** two different Enter keys for the two halves of the game are easy to confuse.
- **Layout:** strategy screens are full-screen pictures (town, Mech Complex, bar, house office) with a small
  framed menu laid over the lower middle; data screens (mech status, contract, star map) use a grey or
  green-on-black panel **(verified** `shop_mech_complex`, `system_contract`, `map_inner_sphere`**)**. The cockpit
  keeps the view in the upper half and three instrument panels below **(verified** `hud_cockpit`**)**.
- **Text:** one squared capital font everywhere; titles red, the highlighted line yellow, other lines white or
  grey; contracts green with red numbers; mech data red values on grey **(verified)**.
- **Feedback:** messages in a grey frame over the picture ("All systems are now functional", "There's nobody
  around right now") stay until a key **(verified** `system_repair_all`, `dialogue_recruit_nobody`**)**. Cockpit
  messages are red text at the bottom of the view ("Fusion reactor shut down") **(verified** `battle_reactor_shutdown`**)**.
- **State visibility:** the town screen shows planet and date banners; wealth only in Unit status, Travel and
  the shops **(verified)**. The cockpit shows heading, weapons with ammunition, radar, heat and throttle, and the
  locked target's damage **(verified)**.
- **Help:** none on screen; the manual covers the keys **(source** playbook Sources**)**.

## 2. Inventory
| Screen / element | Kind | Purpose | Shows | Accepts | Answers / leads to | Shots |
|---|---|---|---|---|---|---|
| Activision logo, story text | boot | introduction | "Activision presents", the Star League text | any key skips | title | `boot_activision`, `cutscene_story` |
| Title | title | credits | logo over a mech, credits cycling | any key | pilot ID | `title_screen` |
| Pilot ID | prompt | copy protection (cracked in this copy) | "Authorization confirmed!" | key | intro text | `boot_authorization` |
| Intro text over the town | cutscene | the hero's goal | crest description, five years | key | town | `cutscene_intro_text` |
| Town screen | hub | the six activities | planet and date banners, six icons, picture by climate | arrows, keypad Enter | each icon's screen | `env_town_oshika`, `env_town_luthien`, `env_town_tharkad` |
| Unit status (A icon) | status + menu | the company at a glance | commander, age, reputation, wealth, house attitudes; Crew / News Net / Done | up/down, keypad Enter | crew card, news | `inventory_unit_status` |
| Crew card | status | pilots and their mechs | portrait, name, gunnery, piloting, wage, mech, mech picture | arrows; Enter on MECH then up/down to assign | unit status | `inventory_crew`, `inventory_crew_lance` |
| News Net | text pages | story news | ComStar page with Previous / Next / Done | left/right | unit status | `menu_news_net`, `menu_news_empty` |
| Mech Complex | menu | mech business | Review mechs / Extra ammo / Buy mechs / Done | up/down | sub-screens | `shop_mech_complex` |
| Mechs of the Blazing Aces | list | the company's mechs and pilots | mech, pilot per line | up/down | mech status | `inventory_mechs_lance` |
| Mech status | data panel | one mech | type, condition, repair cost, weight, speed, jump, ammunition, picture; Repair / Repair all / Reload / Sell / Done | up/down | repair, sale | `inventory_mech_status_jenner` |
| Repair list | data panel | pick components | each component's condition, damaged ones red, cost of repair, wealth | up/down, keypad Enter | mech status | `system_repair_components` |
| Message frame | message | confirmation or refusal | one line in a grey frame | key | previous screen | `system_repair_all`, `dialogue_recruit_nobody`, `system_nonfunctional_warning` |
| Buy ammo | table | rearm | type, cost, in hold, wealth | up/down | Mech Complex | `shop_buy_ammo` |
| Mechs for sale | list | the planet's market | mech names | up/down | offer | `shop_mechs_for_sale` |
| Mech offer | data panel | a mech for sale | as mech status plus price and wealth; Buy / Damage levels / Done | up/down | list (bought mech gone) | `shop_locust_offer`, `shop_offer_battlemaster`, `shop_offer_shadowhawk` |
| Bar | menu over a picture | rumours and hiring | Order drink / Recruit crew / Leave | up/down | rumour, recruit | `dialogue_bar` |
| Rumour | text box | story clue | the barman's words | key | bar | `dialogue_drink_rumour` |
| Recruit offer | dialogue | hire a pilot | pitch, portrait, name, gunnery, piloting, pay; Yes / No | up/down | bar | `dialogue_recruit` |
| House office | menu | contracts | house name, crest, representative's portrait; Request mission / Leave | up/down | contract | `menu_house_office` |
| Mercenary contract | document | terms | house, mission, target planet, enemy force, fee, salvage; Accept / Next / Leave | left/right | town (accepted), next contract | `system_contract`, `system_contract_relief`, `system_contract_steiner`, `system_contract_garrison` |
| Star map | map + form | travel | planet, climate, population, description, house crest, cost, wealth; Travel / Planets / Cancel | name field, up/down | house list, jump | `map_inner_sphere`, `map_destination_luthien`, `map_destination_mallory` |
| House list, planet list | pop-up lists | pick a planet | Houses; a house's planets in two columns | arrows | star map | `map_house_list`, `map_planets_kurita`, `map_planets_davion` |
| DropShip launch | cutscene | going to battle | the DropShip lifting off | - | briefing | `cutscene_dropship_launch` |
| Briefing | map + status | before battle | battle map, crew status, mech status, "Your next mission" | key | cockpit | `map_briefing`, `map_briefing_relief`, `map_briefing_winfield` |
| Cockpit | HUD | battle | view, compass tape, crosshair, weapon list with ammunition, radar, heat bar, throttle, target screen, zoom label | cockpit keys | debriefing | `hud_cockpit`, `gameplay_jump`, `env_combat_kessel`, `env_combat_winfield` |
| Target box and target screen | HUD element | the locked enemy | green box in the view, enemy diagram on the right screen | Enter | - | `battle_target_lock`, `battle_enemy_sighted` |
| Weapon fire | feedback | firing | laser beams, the fired weapon's line turns red, ammunition count | space, tab | - | `battle_fire_srm`, `battle_alpha_strike`, `battle_enemy_down` |
| Cockpit message | message | warnings | "Fusion reactor shut down" in red | - | - | `battle_reactor_shutdown` |
| Retreat prompt | prompt | leave the battle | "Do you want to retreat (Y/N)" | y / n | debriefing | `battle_retreat_prompt` |
| Debriefing | result | after battle | portrait, crew and mech status, salvage, payment, employer's verdict with crest | key | town | `gameover_debrief_fail`, `system_debrief_victory` |
| Options | menu | settings and files | Save / Restore / Sound / Detail / Restart / Exit to DOS / Continue | up/down | sub-prompts, toggles in place | `options_menu`, `options_sound`, `options_detail_low` |
| Save name | prompt | save | "Enter a name for this game" | letters, keypad Enter | town | `save_name` |
| Restore list | list | load | 12 numbered slots with names | up/down, Esc | town | `save_restore_list` |

## 3. Screen flow
Boot (logo, story, title, pilot ID, intro) -> town. Town -> Unit (Crew, News Net) | Mech Complex (Review ->
Mech status -> Repair; Extra ammo; Buy -> Offer) | House office -> Contract (Accept -> town with launch icon) |
Travel (star map -> planet list -> jump -> new town) | Bar (Drink, Recruit) | Options (Save, Restore, toggles).
Launch -> DropShip -> briefing -> cockpit -> (retreat prompt) -> debriefing -> town.

## Open questions
- `r` (radar range) and `z` (zoom) showed no change on screen; their effect is not known.
- The Damage levels line on a mech offer was not opened.
