# Etrian Odyssey - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** D-pad and A for everything on the upper screen, B back, Y the main menu; the stylus for names and the map
  **(verified)**. Presses during a printing line only complete it **(verified)**.
- **Layout:** the upper screen shows the world, menus and messages; the lower screen belongs to the map once it is
  given, in town too, and is black before **(verified)**. Clock top left, help line on top, party bar at the bottom.
- **Text:** one narrow font; yellow bar = cursor, bright green = chosen parent, grey = not available; red or yellow words
  in messages mark terms and tasks **(verified)**.
- **Feedback:** YES / NO before money, points and saves; a green box confirms the result and waits for A **(verified)**.
- **State visibility:** HP and TP of all five in town and fights, not while walking **(verified)**.
- **Help and onboarding:** each main menu entry explains itself the first time; the soldier shows three picture pages on
  mapping; a message on B1F reminds of unspent skill points even when all are spent **(verified)**.

## 2. Screen inventory
One row per screen, menu, prompt, dialog, message type and permanent on-screen element. Type: `screen`, `menu`,
`prompt`, `list`, `message`, `hud element`, `transition`.

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Boot and intro | screen | power-on -> title | maker, mood | Atlus logo, then the logo in the dark with lines of a poem | A, Start | skipped by a key | `01_nintendo`, `02_logo` | one line of poem at a time, no hint that it can be skipped |
| Title menu | menu | intro -> prologue, load, options | start | New Game, Load Game, Option | up, down, A | cursor starts on Load Game | `03_title` |  |
| Prologue | message | New Game -> guild name | story | picture and text box | A | letter by letter | `04_prologue_town` |  |
| Keyboard | screen | guild and adventurer names | type a name | result above, keys below | stylus | YES / NO after Enter | `05_guild_name`, `06_guild_name_confirm` | the only place where the stylus is required before the map |
| Dialogue box | message | people everywhere | talk | speaker's picture, three lines, A mark | A | important words in red or yellow | `07_guildmaster`, `17_shilleka`, `23_radha_hall`, `41_soldier`, `49_inn` | no names over the box |
| Choice in dialogue | prompt | events | decide | two to three lines in the box | up, down, A |  | `42_soldier_question` |  |
| Class and portrait | list | Register | make an adventurer | upper screen: result and hint; lower: list, description | D-pad, A | locked classes are grey | `08_class_list`, `09_portrait` |  |
| Place menu | menu | every place in town | services | list left, help line on top, money, party bar | up, down, A, B, Y | B jumps to Leave | `10_guild_menu`, `51_morning` | same layout in all places |
| Formation | screen | guild; Y, Party (present members only) | set rows | members left, front and back right, Confirm | A; Y status | starts empty; asks before it is taken; warns if nobody is in front | `11_formation` | all five are placed again to change one |
| Status | screen | Y, Status | look up | statistics, equipment, picture | left, right, A for skills |  | `12_status` |  |
| Custom | screen | Y, Custom | spend points | skills with level, effect of the next level | up, down, A | asks before a point is spent; says what was unlocked | `13_custom`, `14_learn_atk_up`, `15_learn_fire` | a refusal names the missing skills |
| Plaza | menu | town | travel | seven places, a small picture of the chosen one, help line | up, down, A |  | `16_plaza`, `47_plaza_return` |  |
| Buy list | list | shop, apothecary | buy | price, icon, letters of the classes that can use it, effect | A | asks with the price; goods out of reach are grey | `18_weapons`, `19_buy_scramasax`, `20_armor`, `22_medicine` | does not compare with what is worn |
| Sell list | list | shop | sell | one line per piece with its price | A, Y | Y sells every copy of the marked item, not the whole bag; the Map and keys (price 0) are grey | `48_sell` | equal items are not stacked: eight Medica are eight lines |
| Equip | screen | Y, Equip | change gear | statistics with an arrow for the change, four places, owned pieces | A |  | `21_equip` | here the comparison is shown |
| Mission list | list | Radha Hall | accept | title, text, YES / NO | A | accepted ones turn grey | `24_mission_accept`, `25_map_obtained` |  |
| Forest Entrance | menu | plaza | enter | Labyrinth, Geomagnetic Field, Return to town | A |  | `26_forest_entrance` |  |
| Stratum and floor names | transition | entering | place | name of the stratum over both screens, floor number and motto as a banner | - | timed | `27_first_stratum`, `28_floor_name` |  |
| First-person view | hud element | Labyrinth | walk | clock, prompt of the square, encounter gauge | D-pad, A, Y | gauge changes from blue to red | `29_first_control`, `30_forest_path`, `31_clearing`, `32_gauge`, `46_stairs_up` | HP is not visible while walking |
| Map, full | hud element | lower screen, always | orientation | drawn floor, party arrow, grid letters, red border of the mission | touch, X, L, R |  | `29_first_control`, `44_map_task` |  |
| Map, zoomed | screen | X or touch | draw | pen, eraser, brush, paint eraser, bin, icon list | stylus | at once | `43_map_lesson`, `45_map_drawing` |  |
| Battle command | menu | fight | give orders | member's picture, six commands, enemies, party bar, turn number | up, down, A, B, Y | commands that cannot be used are grey; the cursor remembers each member's last command; B = member before, Y = the member's HP, TP, ATK, DEF, conditions; an active Boost shows a red B **(verified)** | `33_fight_start`, `34_command`, `37_turn_two` | the menu hides the enemies on the left |
| Battle target and skill | list | command | choose | enemy name and HP bar; skill with TP and text | left, right, A |  | `35_target`, `36_fire_skill` | HP bar without a number |
| Result | screen | fight won | reward | level, EXP bar and gain per member, finds | A |  | `38_result` |  |
| New entry | message | after a fight | codex | one box per new monster and item | A |  | `39_new_monster` | six boxes after the first fight |
| Skill in the menu | screen | Y, Skills | heal | skills with cost, then the party bar as target | A | "Used Cure." | `40_cure` | the cursor stays, a second A casts again |
| Inn questions | prompt | inn | sleep, save | price or question, YES / NO; progress bar | A | save starts on NO, sleep on YES | `50_sleep`, `52_save_question`, `53_saving`, `54_saved` |  |

## 3. Screen flow
```
power-on -> logos -> title -> New Game -> prologue -> guild name -> Explorers Guild (register, formation)
                           -> Load Game -> where the game was saved (inn)
Verda Plaza -> inn | apothecary | shop | pub | guild | Radha Hall -> back to the plaza
            -> Forest Entrance -> stratum name -> Labyrinth <-> fight -> result -> new entries
Labyrinth, stairs up on B1F -> Verda Plaza
Y anywhere outside fights -> main menu -> Items, Skills, Status, Equip, Custom, Party, Quests
```

## 4. Elements in detail
- **Encounter gauge:** half of a round lamp at the right edge of the view, a third up from the bottom; dark blue after a
  fight, then green and yellow tones, dark red one step before the first fight **(verified)** (`32_gauge`).
- **Party bar:** five fields in two rows that repeat the formation: front row above, back row below; HP and TP as number
  and bar; the active member's field is lit **(verified)** (`34_command`).
- **Map tools:** pen (walls), eraser, brush (floors), paint eraser, bin; icons Event, Treasure, Item point, Monster,
  Door, Pit, Warp, stairs up and down, and Memo **(verified)** as a list (`45_map_drawing`).

## Open questions
- Option menu, Y INFO in fights, Quests screen, L and R on the map: not opened yet.
