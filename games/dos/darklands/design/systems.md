# Darklands - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
The party leaves a city through its gate, walks the hex map of Germany toward a place, and is interrupted by text
events (pilgrims, wild animals) whose choices lead to skill checks, prayers, potions or a real-time battle
**(verified)** `dialogue_pilgrims`, `dialogue_spiders`, `battle_boars_start`. In cities it chooses illustrated
text pages (inn, market, churches, gate) to buy, rest, learn and earn **(verified)** `gameplay_main_street`.
Fights raise the skills used ("Edged Wpns changed from 17 to 21") and good deeds raise Virtue **(verified)**
`battle_skill_up`, `dialogue_escort_virtue`. What changes between loops: money, equipment, skills, fame, local
reputation, the date and the party's age **(source)** (manual).

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Text-page choices | every place and event is a page of prose with "You decide to..." choices; greyed ones are unavailable | click a line, or hover + Up/Down + Enter | lines greyed when nobody qualifies (e.g. "call upon a saint for aid" at the gate) | [interface.md](interface.md) | `dialogue_first_choice`, `gameplay_city_gate`, `dialogue_dom` | shown |
| Player verbs | Leaving a city | the gate offers walking out, hiding in the crowd, an alchemical distraction, a saint, a fight, the wall or staying | gate choice | walking out at day worked unchallenged (verified `s_out`) | | `gameplay_city_gate`, `system_alchemical_distraction` | shown |
| Player verbs | Inn | food and news, rest (2 groschen a night), residence for study/work/prayer, stables, storing items, party changes | inn choice | relax: 2 gr for a meal and eight hours sleep (verified, frame text) | | `gameplay_inn_options` | shown |
| Player verbs | Church | the Dom offers Mass, a priest, donating a relic for favor, sanctuary | church choice | relic and sanctuary greyed without a relic / pursuers (inferred) | | `gameplay_church_menu`, `dialogue_dom`, `dialogue_dom_priest` | shown |
| Player verbs | Banks and guilds | Medici: letters of credit and tasks; Hanseatic League: special services, fame, chat | page choice | not used | | `dialogue_medici`, `dialogue_hansa` | shown |
| Player verbs | Camp | on the map (c) each member picks an activity (relax, alchemy work, guard ...) for a day; living off the land may anger the lord | per member, then "Spend a day" | risk grows with the days camped (frame text) | | `system_camp` | shown |
| Characters and progression | Life-path creation | name, gender, family background, then five-year occupations that age the character and give EPs for attributes and skills | lists and keypad +/- | ryz: Nobility, 5 years Recruit, age 15 -> 20 (verified `menu_chargen_skills`) | | `menu_chargen_name`, `menu_chargen_family`, `menu_chargen_attributes`, `menu_chargen_occupation`, `menu_chargen_skills` | shown |
| Characters and progression | Party | up to 4 members in Create a New World (5th refused here); default characters can be added from the roster | Add to the Party, Begin the Adventure | 4 (verified) | | `menu_party_screen`, `menu_chargen_party` | shown |
| Characters and progression | Attributes | End, Str, Agl, Per, Int, Chr and divine favor, each current/maximum; Str also sets the load limit | none directly | ryz 14 End 19 Str; Str 6 gives a "Light Load 00/05" limit (RAM) | | `inventory_sheet_knight`, `inventory_sheet_gunther` | shown |
| Characters and progression | Skills by use | skills rise when used in battle or events | fighting | Edged Wpns 17 -> 21 (spiders), 17 -> 18 (boars) (verified) | | `battle_skill_up` | shown |
| Characters and progression | Virtue | good deeds raise Virtue | event choices | escorting pilgrims: 52 -> 58 (verified) | | `dialogue_escort_virtue` | shown |
| Resources and economy | Money | florins, groschen and pfennige: 1 fl = 20 gr, 1 gr = 12 pf | | start 0 fl 9 gr 10 pf = 118 pf (verified `map_party_info`) | | `map_party_info`, `shop_goods` | shown |
| Resources and economy | Shops | merchants list offers with price, quality and weight; P buys the hovered line, B barters for another member | hover + P, B, L | torch 21 pf, rope 81 pf, lantern 117 pf; bases 9-12 pf (verified) | | `shop_goods`, `shop_foreign`, `shop_herbalist` | shown |
| Resources and economy | Tolls | some gates take a toll | pay or other choice | Flensburg 8 pf (verified) | | `gameplay_flensburg_toll` | shown |
| Resources and economy | Time | travel, camp and inn days pass; date and canonical hour shown in Party information | | New World starts 28 June 1400, Quickstart 26 August (verified) | | `map_party_info` | shown |
| Conflict | Real-time battle with pause | isometric field, starts paused, Space runs and pauses; members fight on their own | Space, orders by key (E W F H G Q U O P D S L X, source) | | | `battle_spiders_start`, `battle_boars_start`, `battle_guards_start` | shown |
| Conflict | Damage and condition | End (bar and number) falls under blows, a member at 0 End is knocked down; at 0 Str he dies (skull) | | weakened party (Str 1) all dead in about 1200 frames (RAM) | | `battle_spiders_melee`, `battle_boars_melee`, `battle_all_dead` | shown |
| Conflict | Battle results | a small "BattleResults" box closes the fight: defeat, all dead | Enter | | | `battle_defeat_result`, `battle_all_dead` | shown |
| Opponents | Event animals and people | the road spawns animals (giant spiders, wild boars) and city guards can be fought | | boars and spiders beaten by the starting party (verified) | [content.md](content.md) | `dialogue_spiders`, `battle_guards_melee` | shown |
| Items and equipment | Equipment slots | weapon, vital armour, limb armour, shield, missile weapon; items in the pack do nothing until armed | Equipment list: click, A arms | new characters start with nothing armed (verified) | | `inventory_equipment`, `inventory_ryz_armed` | shown |
| Abilities and magic | Alchemy | formulae need ingredients and an alchemist's work day; success depends on the formula's risk and skill | camp > Alchemy work > Use this formula, batches | Noxious Aroma: low risk, needs Brimstone and three bases; 0% success with no ingredients (verified) | | `system_alchemy_book`, `system_formula_page`, `inventory_formulae` | described: no potion brewed (ingredients not sold in Schleswig) |
| Abilities and magic | Potions in use | a carried potion can be used in events (hovering shows who carries what) | event choice | Hans: Noxious Aroma (1) (verified) | | `system_alchemical_distraction` | shown |
| Abilities and magic | Saints | each member knows saints; prayer spends divine favor (DF) for a success chance shown before praying | event "call on a saint", sheet Saints | St. Aidan: Success 0 with DF 84 -> 79 spent (verified) | | `inventory_saints`, `dialogue_boars_saint`, `system_saint_prayer` | shown |
| World and navigation | Cities | menus of places: Stadtplatz, Schloss, Rathaus-markt, churches, guild alleys, inn, wharves, side street, grove, gates | page choice | | | `gameplay_main_street`, `env_schleswig_stadtplatz`, `env_schleswig_schloss`, `env_schleswig_church`, `env_schleswig_dom`, `env_schleswig_alleys`, `env_schleswig_wharves`, `env_schleswig_side_street`, `env_schleswig_grove`, `gameplay_market`, `env_flensburg_main_street` | shown |
| World and navigation | Travel map | hex map of Germany; click a place and the party walks; day and night | click, keypad | | | `map_travel` | shown |
| World and navigation | Arriving at a walled city | the gate by day or night, the wall, or elsewhere; tolls | page choice | | | `gameplay_flensburg_arrival` | shown |
| Goals and gating | Open goals | no fixed ending; raubritters, dragons, mines, the Templars and Baphomet (source) | | | | none: not reached in this run | described |
| Chance | Events and battles | road events and battle outcomes depend on timing | | same route, same result (emulator) | | `dialogue_pilgrims`, `dialogue_spiders` | described |
| Failure and recovery | Losing a battle | survivors are stripped of gear and dumped in a forest | | (verified `guards_lost`) | | `dialogue_defeat_forest` | shown |
| Failure and recovery | Game over | the whole party dead: "Death strikes swiftly", a tomb scene, then the program ends | | | | `gameover_death`, `gameover_tomb` | shown |
| Saving | Save slots | Alt+S on the map with a comment; The Story Continues lists place, date and comment | Alt+S, t | 100 slots (source) | | `save_comment`, `save_load_list` | shown |
| Pacing | Opening | logo with gargoyles and an intro of a night town; Space skips | Space | | | `boot_version`, `boot_mps_labs`, `boot_gargoyles`, `cutscene_night_town`, `cutscene_pact` | shown |
| Pacing | Story pages | prose pages with a picture, Enter shows the choices | Enter | | | `battle_aftermath`, `dialogue_first_choice` | shown |

## Open questions
- Prayer success: St. Aidan stayed at 0% for Ebhard even with more favor spent and religious training raised: what
  sets the chance (virtue, the saint's subject, the situation)?
- Copy protection: never met.
