# Ishar: Legend of the Fortress - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Aramir walks the island of Kendoria one square at a time in a first-person view, meets fights in real time,
and returns to villages to spend gold on food, rest, equipment and saves **(verified: set `main`)**. Companions
are hired in taverns and the party votes on every hire and expulsion **(verified: `system_vote`,
`system_vote_two`, `system_dismiss_vote`)**. Each member carries his own gold, so recruits are also a source of
money **(source: CRPG Addict snippet)**. What changes between loops: the party, its equipment and the part of
the island reached.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Step movement | Move one square, side-step, turn 90 degrees; walls, water and forest block **(verified)** | keypad 8/2/4/6, 1/3, arrow buttons | one step per 40-frame press **(verified)** | ../playbook.md Controls | `gameplay_first_view`, `env_angarahn_forest` | shown |
| Player verbs | ACTION menu | Per member: give item, give money, kill, dismiss, recruit, cast spell (casters), pick lock, orientation, first aid, map **(verified: `menu_action`)** | F1/F3/F5 (F(2n-1)), mouse | - | interface.md | `menu_action`, `menu_action_spell`, `menu_monk_action` | shown |
| Player verbs | Orientation | A box names the facing and a place: "E : OSGHIROD" from the start **(verified: `system_orientation`)** | ACTION > Orientation | - | - | `system_orientation` | shown |
| Player verbs | First aid | Heals the chosen member a little, no message: Aramir's life 5 -> 6 **(RAM: 14142)** | ACTION > First aid, click a portrait | +1 life per use (one try) **(RAM)** | - | none: nothing on screen changes but the life bar by a pixel | described |
| Player verbs | Pick lock | Offered in every ACTION menu; tried on the locked house door east of x=11 y=3A, nothing happened within 100 frames **(verified)** | ACTION > Pick lock | - | - | none: no result seen | open |
| Characters and progression | Fixed hero, hired companions | Aramir (Warrior) starts alone; companions with class, race, level, strength, constitution, agility, intelligence are hired in taverns (Kyrian Ranger in Angarahn, "Unknown" Occult Monk in the second village) **(verified)** | Recruit, vote | Kyrian STR 16 CON 19 AGI 12 INT 9; Unknown STR 10 CON 10 AGI 4 INT 19 **(verified)** | - | `system_recruit_card`, `system_recruit_monk`, `inventory_sheet`, `inventory_stats` | shown |
| Characters and progression | Experience | Fights give experience to the members: Aramir 350 after the three warriors **(verified: `inventory_stats`)** | fight | 350 for the first fight **(verified)** | - | `inventory_stats`, `shop_bought` | shown |
| Characters and progression | Party votes | Hiring and expelling go to a vote of the other members; a member can refuse (Aramir voted against dismissing Kyrian, expulsion rejected) **(verified)** | Recruit, Dismiss | one voter with two members, two with three **(verified)** | - | `system_vote`, `system_vote_two`, `system_dismiss_vote` | shown |
| Characters and progression | Killing a member | Kill + a portrait kills a companion at once, no vote with a party of two; the slot becomes a flaming skull **(verified: `system_kill`)** | ACTION > Kill, click a portrait | - | - | `system_kill` | shown |
| Characters and progression | Tactics board | 5x5 grid in the right panel with the members' places **(verified)** | keypad 7 | - | - | `system_tactics` | shown |
| Resources and economy | Gold per member | Each member carries his own gold; meals 500, rooms 900 in the Angarahn tavern, a save 1000 **(verified)** | Give money, Eat, Sleep | start gold 2000 (Aramir); 1200 left after the first fight and a save **(verified: start set `30_saved`)** | - | `system_tavern_meal`, `system_tavern_room`, `save_fee`, `shop_wares` | shown |
| Resources and economy | Food and rest | Eat and Sleep in a tavern answer with a picture and a line ("After a good meal, al right you'll feel!", "A good night rest makes you feel the best...") **(verified)** | tavern Eat / Sleep, OK | 500 / 900 **(verified)** | - | `system_tavern_eat`, `system_tavern_sleep` | shown |
| Resources and economy | Shop | Click a ware to see its name, drop it on a portrait to buy; gold is taken at once (dagger 900: thousands 2 -> 1) **(verified, RAM 1414E)** | click ware, click portrait | 320, 900, 1800, 1200, 500, 300 **(verified)** | content.md | `shop_offer`, `shop_wares`, `shop_item_armour`, `shop_bought` | shown |
| Conflict | Real-time melee | Enemies walk up and strike continuously; each ATTACK press swings once **(verified)** | ATTACK (F2, F4, ...) | 3 warriors: about 8 swings; the barbarian: about 12 **(verified)** | - | `battle_warriors`, `battle_won`, `battle_barbarian`, `battle_party_barbarian` | shown |
| Opponents | Fixed guards and groups | A group of three warriors south of the first house; a barbarian holding the bridge at y=11; both wait on their square **(verified)** | - | Aramir alone dies to the barbarian in about 200 frames **(verified)** | content.md | `battle_warriors`, `battle_barbarian` | shown |
| Items and equipment | Hands and body | Each member has two hands and a body grid on the character sheet; Aramir starts with a sword **(verified)** | click portrait, sheet | armour pieces carry a bonus: leather armour (+2), light helmet (+1) **(verified)** | content.md | `inventory_hands`, `inventory_sheet`, `shop_item_armour` | shown |
| Abilities and magic | Rune spells | Casters list known spells (the monk: MAGIC MISSILE 1) and can WRITE RUNES; Kyrian (Ranger) has an empty list **(verified)** | ACTION > Cast spell | - | - | `system_write_runes`, `system_monk_spell` | shown (casting effect not captured) |
| World and navigation | One island in six map sections | Kendoria is stored as six 54x90 maps (CONT1-6.FIC) side by side; walking east off x=35 enters the next section at x=00 **(verified, RAM 14F4A)** | walking | map cell = x*90+y **(RAM)** | ../playbook.md RAM map | `env_red_oaks`, `env_deep_forest` | shown |
| World and navigation | Magic gates | Two posts with a veil: stepping in moves the party elsewhere on the map (x=11 y=43 -> x=14 y=0E) **(verified)** | walk into it | - | - | `system_magic_gate`, `system_gate_arrival` | shown |
| World and navigation | Map and doors | ACTION > Map shows Kendoria; shops and taverns open by walking into their door, ordinary houses stay shut **(verified)** | Map, walking | - | - | `map_kendoria`, `gameplay_house_door`, `env_village2_door` | shown |
| World and navigation | Signposts | Signboards nailed to trees by the coast and a lake **(verified)**; reading them not found | - | - | - | `env_signpost`, `env_lake_sign` | described |
| Goals and gating | Find Jarel's companions, defeat Krogh | Tavern rumour: one of Lord Jarel's mates lives in the village **(verified: `dialogue_tavern_rumour`)**; goal per Wikipedia **(source)** | Listen | - | - | `dialogue_tavern_rumour`, `cutscene_krogh` | shown |
| Chance | Fights | Outcome depends on timing (frame-exact routes repeat) **(verified)** | - | - | - | none: no screen of its own | described |
| Failure and recovery | Party death | When the party dies Krogh's face over a crystal ball ends the game **(verified: `gameover_krogh`)**; reload a save | Load | - | - | `gameover_krogh` | shown |
| Saving and sessions | Paid saves | Disk menu: save (fee 1000 gold, named file), load by name, new game, exit **(verified)** | keypad 9 | 1000 gold **(verified)** | - | `save_disk_menu`, `save_fee`, `save_name` | shown |
| Pacing and difficulty | Early danger | A lone hero barely survives the first group (5 of 12 life left) and loses to the bridge barbarian: hiring comes first **(verified)** | - | - | - | `battle_won`, `battle_barbarian` | shown |

## 3. How the systems feed each other
- Fights give experience; companions make fights survivable; companions cost votes and bring their own gold.
- Gold buys food, rest, equipment and every save, so saving competes with equipment (1000 a save).
- Killing a companion takes his gold (source) and costs a fighter; the vote system lets companions refuse.

## Open questions
- Pick lock result; whether the units part of gold is kept with the thousands; casting a spell at an enemy (no
  visible effect in the frames taken); reading signposts; the region-name rule (the scroll kept the last name
  after a section change).
