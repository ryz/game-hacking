# final-fantasy - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** one controller. A confirms, B goes back; a hand cursor marks the choice in every list; Start opens
  the main menu on the map, Select the party order (verified). Name entry is a letter grid (capitals, digits,
  lowercase) with SELECT / NAME at the bottom (verified, `name_entry`). Menus react slowly after a screen change:
  presses sent within about half a second of a new screen are dropped (verified while playing).
- **Layout:** 256 x 240. Every menu and battle uses blue boxes with white frames; shops put the text box top
  left, the keeper and party in the middle, the item list right, the choice box bottom left and gold bottom right
  (verified, shop shots). Battles: enemies left, party right, a name/HP box per member on the far right, command
  and message boxes below (verified).
- **Text:** white capitals and lowercase on blue; short, terse prompts ("Gold OK?", "Who will take it?");
  item names are cut to six or seven letters with an icon for the type (verified, `shop_weapon_list`).
- **Feedback:** battle results appear as stacked boxes: actor, target, hits, damage, outcome ("Terminated",
  "Ineffective", "HP up!", "Critical hit!!") (verified); shops answer "Thank you! What else?" (verified).
- **State visibility:** on the map nothing is shown; gold, HP and charges need the main menu (verified). In
  battle HP is always visible, spell charges are not (verified).
- **Help and onboarding:** none in game beyond the prologue text; the manual explains classes (source).

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Prologue | screen | power-on -> title (Start) | story setting | four paragraphs typed on blue | Start | - | `prologue` | - |
| Title menu | menu | prologue -> party creation / map | start or continue | Continue, New Game, Respond Rate, copyright | Up/Down, A | - | `title_screen` | **Observation:** no logo here; the logo comes with the bridge scene |
| Party creation | screen | New Game -> name entry -> map | classes and names | four class boxes with sprites | Up/Down, A | - | `class_select`, `party_done` | - |
| Name entry | prompt | class box -> party creation | name a member | letter grid, name box | D-pad, A, B | four letters at most | `name_entry` | - |
| Map view | screen | - | exploration | the leader on the map | D-pad, A, Start, Select | "Nothing here." | `first_control`, `env_corneria_town` | **Observation:** no HUD at all |
| Bridge scene | transition | first crossing of the bridge -> map | title card | "And so, their journey begins...", logo, sky | - | - | `bridge_title` | - |
| Message box | message | talk / examine | dialogue | text box at the top | A | - | `nothing_here` | - |
| Main menu | menu | Start -> sub-screens | party overview | orbs, gold, name/level/HP/charges per member, command list | A/B | - | `menu_main`, `classup_menu` | - |
| Item screen | list | main menu | key items and consumables | items with counts | A | "You have nothing." when empty (verified, start set) | `menu_items` | - |
| Magic screen | list | main menu -> member | spells | spells by level with charges left/max | A | - | `magic_ebo`, `magic_cubi` | - |
| Weapon / Armor screen | list | main menu | equip | EQUIP TRADE DROP, four slots per member, E- prefix | A, D-pad | - | `equip_weapon`, `equip_armor` | **Observation:** buying does not equip: a new player can fight with a new weapon in the bag |
| Status screen | screen | main menu -> member | statistics | class, level, EXP, EXP for next level, stats | B | - | `status_ryz` | - |
| Party order | screen | Select on the map | marching order | four members | A, D-pad | - | `party_order` | - |
| Shop | screen | shop door | trade | keeper, list, prices, gold | Buy/Sell/Exit, Yes/No, member | "Sorry, You can't learn that.", "You already know that spell." | `shop_weapon`, `shop_weapon_list`, `shop_armor_list`, `shop_item_list` | - |
| Magic shop | screen | shop door | learn spells | "Who will learn the spell?", member list, then spell list | member, spell, Yes/No | refuses wrong class | `shop_bmagic`, `shop_wmagic_list` | **Observation:** asks for the member first, unlike the item shops |
| Clinic | screen | clinic door | revive | keeper text | - | "You do not need my help now." | `shop_clinic` | - |
| Inn | screen | inn door | rest and save | welcome text, price, save reminder | Yes/No | "Hold RESET while you turn POWER off!!" | `inn_welcome`, `save_reset` | - |
| Battle command menu | menu | encounter | choose actions | enemy names, FIGHT MAGIC DRINK ITEM RUN, HP boxes | A/B, D-pad | - | `battle_imps`, `enc_earth`, `boss_garland` | - |
| Battle spell list | list | MAGIC | pick a spell | spells by level with charges | A/B | - | `battle_wmagic_list` | - |
| Battle drink / item lists | list | DRINK / ITEM | potions; usable gear | Heal and Pure counts; equipment | A/B | - | `battle_drink`, `battle_item` | - |
| Battle messages | message | each action | report results | actor, target, hits, damage, effect | - (timed) | "Ineffective", "Close call...." | `battle_2hits`, `battle_cure`, `battle_fire`, `battle_run` | **Observation:** messages are timed, set by Respond Rate (source) |
| Victory boxes | message | last enemy down | rewards | "Monsters perished", EXP up, GOLD | A | - | `battle_perished`, `battle_reward` | - |
| 15-puzzle | screen | ship, hold A + B | minigame | 4 x 4 tiles over the logo | D-pad | - | `puzzle_15` | - |
| Game over | message | all members dead | end | "ryz party perished", zero HP | - | back to the title | `party_perished` | - |

## 3. Screen flow
- Power-on -> prologue -> title menu -> (New Game) party creation -> name entry x4 -> map; (Continue) -> map.
- Map -> Start: main menu -> item / magic / weapon / armor / status; Select: party order.
- Map -> door: shop / magic shop / clinic / inn -> map. Map -> encounter -> battle -> victory boxes -> map, or
  -> game over -> title.

## 4. Elements in detail
- **Battle screen:** top left the enemy window with the area's backdrop strip (forest, cave, lava, ice, sea,
  desert, temple: `enc_earth`, `enc_gurgu`, `enc_ice`, `enc_sea`, `enc_desert`, `enc_tof`), top centre the party
  in a narrow window (the actor steps forward), right four name/HP boxes, bottom left the enemy-name list, bottom
  centre the commands (verified).
- **Main menu:** top left the four orbs, below the gold, right a 2 x 2 grid of members (name, level, HP
  current/max, charges per spell level as `n/n/n/n`), bottom left the command list (verified, `menu_main`).

## Open questions
- Sell flow in shops and the TRADE / DROP commands of the equipment screens were not opened.
