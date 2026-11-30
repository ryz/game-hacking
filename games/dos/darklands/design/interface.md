# Darklands - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** mouse first. Text choices are clicked; Up/Down move the highlight only while the pointer hovers the
  list; red first letters are hotkeys on option screens (title Q/C/T, shop P/B/L, alchemy U/D/M/F) **(verified)**.
  Keys and buttons need long presses (20 frames) **(verified)**. Click zones of some pages sit lower than the drawn
  lines (city gate: about 16 pixels) **(verified)** `gameplay_city_gate`.
- **Layout:** the left column always shows the party: name, a shield or weapon icon, three bars and numbers
  (End, Str, divine favor) **(verified)**; the rest is a framed page with a picture and prose, or a full-width
  map or battlefield.
- **Text:** prose pages start with an illuminated capital; choices start with "..." and greyed lines cannot be
  taken **(verified)** `dialogue_dom`.
- **Feedback:** hovering a choice can pop up a small box (who carries a potion, which saint) **(verified)**
  `system_alchemical_distraction`, `dialogue_boars_saint`; changes of skills or virtue replace the party column
  briefly **(verified)** `battle_skill_up`, `dialogue_escort_virtue`.
- **State visibility:** party condition always; money, date, place in F6 Party information; equipment, formulae
  and saints on the character sheet (F1-F4).
- **Help:** none in game; the manual and reference card **(source)**.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Version box, logo, gargoyles | transition | power-on -> title | credits | version 483.07, MPS Labs | Space skips | | `boot_version`, `boot_mps_labs`, `boot_gargoyles` | |
| Opening | transition | logo -> title | mood | night town | Space | | `cutscene_night_town` | |
| Title menu | menu | boot -> quickstart, new world, load | start | three stone buttons | Q, C, T, click | | `title_menu` | Enter does nothing here |
| Party screen | menu | title C -> creation, adventure | build the party | options and roster | letters, click | 5th member refused | `menu_party_screen`, `menu_chargen_party` | |
| Character creation | screen | party screen -> roster | make a character | name, attributes, skills, EPs gauge | lists, keypad +/- | | `menu_chargen_name`, `menu_chargen_family`, `menu_chargen_attributes`, `menu_chargen_occupation`, `menu_chargen_skills` | |
| Story page | screen | anywhere | narrate | picture + prose | Enter | | `cutscene_pact`, `battle_aftermath`, `dialogue_defeat_forest` | |
| Choice page | menu | cities, events | decide | prose + "..." lines | click, hover + keys | greyed lines | `dialogue_first_choice`, `gameplay_inn_options`, `gameplay_main_street`, `gameplay_church_menu`, `dialogue_dom`, `dialogue_dom_priest`, `gameplay_city_gate`, `gameplay_market`, `dialogue_medici`, `dialogue_hansa`, `dialogue_pilgrims`, `dialogue_spiders`, `gameplay_flensburg_arrival`, `gameplay_flensburg_toll` | |
| Place picture | screen | choice -> its page | show a place | illustration, first lines | Enter | | `env_schleswig_stadtplatz`, `env_schleswig_schloss`, `env_schleswig_church`, `env_schleswig_dom`, `env_schleswig_alleys`, `env_schleswig_wharves`, `env_schleswig_side_street`, `env_schleswig_grove`, `env_flensburg_main_street` | |
| Hover pop-up | message | choice line | who can do it | member and potion or saint | hover | | `system_alchemical_distraction`, `dialogue_boars_saint` | |
| Shop | screen | market -> market | buy, sell | purse, buyer, offers, buyer's pack | hover + P, B, L | | `shop_goods`, `shop_foreign`, `shop_herbalist` | clicking a line does not buy |
| Travel map | screen | city exit -> events, cities | travel | hex map, sun/moon dial | click, keypad, C, F6, F10 | | `map_travel` | |
| Party information (F6) | screen | anywhere | status | fame, time, date, location, reputation, wealth, notes, map | Esc/Enter | | `map_party_info` | |
| Menu bar (F10) | menu | map | game options | Game and Party menus | arrows, click | | `system_menu_bar`, `system_menu_party` | |
| Save comment (Alt+S) | prompt | map | name a save | comment box | typing, Enter | | `save_comment` | |
| Load list | list | title T | load or delete | place, date, comment | click, L | | `save_load_list` | |
| Camp | screen | map C -> alchemy, map | plan a day | members' activities | click | | `system_camp` | |
| Alchemy book | screen | camp -> formula | brew | formulae, ingredients, success | U, D, M, F | 0% without ingredients | `system_alchemy_book` | |
| Character sheet (F1-F4) | screen | anywhere | inspect | figure, attributes, skills, load | Equipment, Formulae, Saints buttons | | `inventory_sheet_knight`, `inventory_sheet_gunther`, `inventory_ryz_armed` | |
| Equipment / formulae / saints lists | list | sheet | items and knowledge | pack, formulae, saints | click, A arms | | `inventory_equipment`, `inventory_formulae`, `inventory_saints`, `system_formula_page` | |
| Saint page | prompt | event "call on a saint" | prayer | saint, saint's day, success, DF remaining | M more, L less, P pray, D don't | success 0 greys Pray | `system_saint_prayer` | |
| Battlefield | screen | event -> results | fight | isometric field, party column | Space, keys | damage numbers over figures | `battle_spiders_start`, `battle_spiders_melee`, `battle_boars_start`, `battle_boars_melee`, `battle_guards_start`, `battle_guards_melee` | |
| Battle results box | message | battle -> page | outcome | "BattleResults - defeat / all dead" | Enter | | `battle_defeat_result`, `battle_all_dead` | |
| Skill change message | message | battle, events | progress | "Edged Wpns changed from 17 to 21" in the party column | none | | `battle_skill_up`, `dialogue_escort_virtue` | |
| Death screens | transition | all dead -> DOS | game over | reaper, "Death strikes swiftly", tomb | none | | `gameover_death`, `gameover_tomb` | quits to DOS |

## 3. Screen flow
power-on -> version box -> MPS Labs -> (opening) -> title
title -> Quickstart -> pact pages -> inn choice
title -> Create a New World -> party screen -> creation -> party screen -> Begin -> pact pages -> inn choice
title -> The Story Continues -> load list -> travel map
inn choice -> main street -> places (market -> shops; churches -> Dom; gate -> travel map)
travel map -> events (choice pages) -> battle -> results -> story page -> travel map; camp -> alchemy
any -> F1-F4 sheet, F6 party information, F10 menu bar

## 4. Elements in detail
- Party column (left, 60 pixels): per member name, a shield (armed: weapon icon in battle), three vertical bars
  with numbers below: endurance, strength, divine favor **(verified)** `battle_boars_melee`; a dead member shows a
  skull **(verified)** `battle_all_dead`.
- Map dial (top right of the map): sun by day, moon by night **(verified)** `map_travel`.
