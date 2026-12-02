# Questron - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py apple2/questron`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** keyboard or joystick. Commands are chosen by their first letter and run at once; the joystick moves
  a highlight over the same list and button 0 executes it (verified: `menu_instructions`, `menu_instr_joy`).
  Arrows move RYZ one square. Yes/no prompts show `YES NO` with the choice in inverse; Y or N answers. Numbers
  (bets, food days) are typed and closed with Return; lists of goods are chosen by number, 0 cancels (verified:
  `shop_weapons`, `shop_food_buy`). Many messages wait a fixed time or for a key; a key pressed while a
  message waits only ends the wait (verified).
- **Layout:** in play the left column holds the command list with the last command in inverse, below it the
  four status lines; the right 3/4 is the map window centred on RYZ; the bottom four text lines carry messages,
  ending on `COMMAND` / `ENTER COMMAND` (verified: `gameplay_start`). Dungeons keep the command list, add a
  compass under it and put the status in a box under the view (verified: `dungeon_catacombs`). Shops,
  casinos and the inventory are full text screens framed by a character border (verified).
- **Text:** capitals only; inverse marks the selected command, prompt and important lines; flashing text marks
  events (MANTOR DIES, MESRON HAS CALLED) (verified: `boss_mantor_dies`).
- **Feedback:** every action prints its name ("MOVE", "TURN", "WALK", "PASS TURN", "SPRINKLE MAGIC POWDER.")
  then its result; errors are plain lines ("STAY OUT OF WALLS.", "NOT EQUIPPED FOR MOUNTAINS", "NOTHING TO
  ATTACK") (verified). Sounds accompany hits (source: program).
- **State visibility:** hit points, food, gold and time are always on screen; statistics, weapons, armour,
  items and spells need the Inventory screen; rank is shown there only (verified: `inventory_player`).
- **Help and onboarding:** the start menu has two pages of instructions and "Scenes from Questron", an attract
  show of play screens; the three story pages tell the goal (verified: `menu_scenes`, `cutscene_story1`).

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Loading banner and title show | transition | power-on -> menu | identity | castle, gate, walking figure, SSI and author banners | Return skips | animated | `boot_loading`, `title_gate`, `title_ssi`, `title_screen`, `title_credits`, `title_wieczorek` | - |
| QUESTRON MENU | menu | title -> scenes, instructions, play, drives | start | four numbered lines, copyright, Garriot licence | 1-4 | - | `menu_main` | - |
| Scenes from Questron | screen | menu -> menu | attract | captioned play screens | key | - | `menu_scenes`, `menu_scenes2` | - |
| Simple instructions | screen | menu | help | keyboard or joystick page | J, K, key | - | `menu_instructions`, `menu_instr_joy` | **Observation:** two short pages; the commands themselves are left to the manual |
| GAME START | menu | menu -> new, restart, view, delete | session | six numbered lines, drives and sound toggles | 1-6 | - | `menu_game_start` | - |
| Characters on this disk | list | GAME START | roster | 8 slots | key | - | `menu_view_chars` | - |
| Create a new character | prompt | GAME START -> story | naming | name prompt | text, Return | - | `menu_new_name` | - |
| Story pages | screen | new character -> disk prompt | story | three typed pages | key | - | `cutscene_story1`, `cutscene_story2`, `cutscene_story3` | - |
| Overworld | screen | game -> towns, castle, sea | play | map window, commands, status, messages | letters, arrows | message lines | `gameplay_start`, `env_grass`, `evil_sea` | - |
| Status lines | hud element | always | state | H.P., FOOD, GOLD, TIME | - | redrawn after actions | `gameplay_start`, `dungeon_catacombs` | - |
| Command list | hud element | always | verbs | the commands of the mode, the last one in inverse | first letter, joystick | - | `town_geraldtown`, `dungeon_catacombs` | **Observation:** the list changes with the mode (13 outside, 12-14 in towns and dungeons) and is always visible, so no command needs remembering |
| Enter prompt | prompt | stepping on a town, castle, cathedral, dungeon | entry | "NAME - WILL YOU ENTER? YES NO" | Y, N | locked gates explain why | `cathedral_gate`, `gate_catacombs`, `gate_death`, `gate_mantor` | - |
| Town view | screen | enter -> shops, Vacate | town | walled map, shop letters, people | letters, arrows | - | `town_geraldtown`, `town_hidden_port` | - |
| Shop screens | screen | Speak at a counter | trade | name banner, items and prices, gold | number, 0 cancel | "YOU HAVE PURCHASED" | `shop_weapons`, `shop_armour`, `shop_armour_buy`, `shop_food`, `shop_transport_buy`, `shop_magic`, `shop_weapons_evil` | - |
| Buy / sell choice | prompt | shop | mode | BUY SELL | arrows, Return, B, S | - | `shop_transport` | - |
| Bank | menu | Speak at the bank | savings | DEPOSIT WITHDRAW BALANCE | arrows, Return | - | `shop_bank` | - |
| Casino screens | screen | Speak at a table | gambling | game name, bet, cards or board, gold | Y, numbers | - | `gamble_blackjack_hand`, `gamble_double_play`, `gamble_roulette_play` | - |
| Inventory | screen | I | state | name, rank, statistics, weapons, armour, items, spells; the armed and worn ones flashing | key, waits | "MESRON HAS CALLED" when a rank is due | `inventory_player`, `inventory_hero`, `dungeon_inventory` | - |
| Choose list | menu | Arm, Wear, Hold item | choice | numbered list beside the map | digit | - | `start` set | - |
| Fight messages | message | monster beside RYZ, F | combat | attacker, hits, damage, blow | F | MISSED | `env_jungle`, `dungeon_fight2` | - |
| Dungeon view | screen | enter a dungeon | play | wire-frame corridor, compass, monster drawings | arrows, letters | - | `dungeon_death`, `dungeon_mantor_walk`, `dungeon_monster` | - |
| Disk prompts | prompt | mode changes, END | disk swap | "INSERT DISK n AND HIT 'ESC'" | Esc | I/O ERROR repeats it | `dungeon_climb` | - |
| Save screen | screen | END | save | "TO END: POWER OFF / TO CONTINUE: DISK I IN - HIT ESC" | Esc | - | `start` set | - |
| Map room pictures | screen | castle map room | world map | full-screen continent pictures | key | "CHEATER" without the gold (source) | `castle_maproom`, `castle_maproom2` | - |
| Death message | message | 0 hit points | failure | "YOU DIED. MESRON'S MAGIC GIVES YOU ANOTHER CHANCE" | - | - | `gameover_death` | - |
| Credits | screen | ending | end | names and roles in a star frame | none (the program stops) | - | `credits` | - |

## 3. Screen flow
- Power-on -> title show -> QUESTRON MENU -> (scenes | instructions | GAME START)
- GAME START -> new character -> name -> story pages -> "INSERT DISK I" -> overworld; or restart -> overworld
- Overworld -> town / cathedral / castle (enter prompt) -> Vacate -> overworld; END -> save screen -> continue or power off
- Overworld (Land of Evil) -> dungeon (enter prompt, disk 2) -> levels -> Mantor's castle -> exit square -> Questron at the Castle
- Castle (Mantor dead) -> victory march -> Mesron -> teleport -> "QUESTRON II" -> save -> credits

## 4. Elements in detail
- **Overworld screen** (`gameplay_start`): command list rows 1-13 left; status from row 16; the map window is 15
  by 11 squares with RYZ in the centre; the message area is four lines under the window. Monsters stand on the
  square beside RYZ while they attack (verified: `env_swamp`).
- **Dungeon screen** (`dungeon_catacombs`): view top right, compass with N, E, S, W lower left showing the
  facing, status box (H.P., FOOD, TIME, GOLD) under the view; monsters are drawn into the corridor
  (verified: `dungeon_death_guard`).
- **Shop screen** (`shop_weapons`): banner with the shop's own name, ITEMS/PRICE columns, gold in the bottom
  frame, the number prompt with the valid digits under the frame.

## Open questions
- The cathedral's own screens (donation, holy water) were not opened.
