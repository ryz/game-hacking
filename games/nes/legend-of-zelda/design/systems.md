# legend-of-zelda - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Link walks the overworld screen by screen, fighting what appears with the sword (A) and one chosen B item,
collecting rupees, bombs and hearts that enemies drop **(verified: `17_kill` start set)**. Caves hold people who
give, sell or tell **(verified: `dialogue_sword`, `shop_items`, `dialogue_pay_hint`)**. Each of the nine Levels
(dungeons) holds an item, a map, a compass, a boss and a Triforce piece **(verified L1: `boss_aquamentus_dies`,
`system_triforce`; source for the rest)**; items open new parts of the world (bombs walls, candle bushes,
recorder the lake of Level 7) **(source)**. Rescuing Zelda in Level 9 ends the game and opens the Second Quest
**(verified: `ending_rescue`, `ending_another_quest`)**.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk | Four directions on an 8-pixel grid; turns happen only on grid lines **(verified)** | D-pad | about 1.5 pixels per frame **(verified)** | playbook Controls | `gameplay_start`, `08_start` (start set), `env_ow_desert` | shown |
| Player verbs | Sword | A swings the sword one tile ahead **(verified)** | A | wooden sword: one Octorok per hit **(verified: `24_fight`)** | - | `24_fight`, `gameplay_sword` | shown |
| Player verbs | Sword beam | With every heart full the swing also throws the sword as a beam across the screen **(verified)** | A at full hearts | same damage as the swing (RAM: Aquamentus lost the same amount) | - | `system_beam`, `16_beam`, `17_kill` | shown |
| Player verbs | B item | B uses the item chosen on the subscreen **(verified)** | B; Start, D-pad on the subscreen | - | items below | `system_bomb`, `system_boomerang`, `system_candle`, `system_arrow`, `system_recorder` | shown |
| Player verbs | Enter caves and stairs | Walking up into a dark opening enters a cave **(verified)** | walk | - | - | `09_to_cave`, `dialogue_sword` | shown |
| Player verbs | Pause | Select freezes the game, nothing is drawn **(verified)** | Select | - | - | none: the frame is identical to play | described |
| Characters and progression | Hearts | Life is a row of heart containers, each filled in halves **(verified)**; a heart container adds one and refills **(verified: 6 -> 7, `system_heart_pickup`)** | - | 3 at the start, 16 at most **(source)** | - | `hud_overworld`, `system_heart_container`, `system_heart_pickup` | shown |
| Characters and progression | Swords and rings | Wooden, white (needs 5 hearts), magical sword; blue and red ring cut damage **(source)**; the white sword offer seen **(verified)** | walk onto it | - | - | `dialogue_white_sword` | shown |
| Characters and progression | Triforce pieces | Eight pieces of Wisdom, one per Level 1-8; all eight open Level 9 **(source)**; taking one is held up and ends the Level **(verified: `system_triforce`)** | walk onto it | 8 **(source)** | - | `system_triforce`, `inventory_subscreen` | shown |
| Resources and economy | Rupees | Money, dropped by enemies and found; shown up to 255 **(source)** | - | KIT 87 **(verified HUD)** | - | `hud_overworld`, `shop_buy` | shown |
| Resources and economy | Shops | Walk onto an item to buy it if the rupees suffice; the rupees count down, the other wares vanish **(verified)** | walk | shield 160/130, key 100, candle 60, bombs 20, arrow 80 (two shops) **(verified)** | - | `shop_items`, `shop_buy` | shown |
| Resources and economy | Paid hints | An old woman sells a hint for 10, 30 or 50 rupees **(verified: offer)** | walk onto a price | 10 / 30 / 50 **(verified)** | - | `dialogue_pay_hint` | shown |
| Resources and economy | Arrows cost rupees | Each arrow shot takes one rupee; the bow and arrow need rupees to fire **(verified: 87 -> 86, `system_arrow`)** | B | 1 rupee per arrow **(verified)** | - | `system_arrow` | shown |
| Resources and economy | Bombs | Bought or found in packs, carried up to a capacity **(verified: 5 + 4 bought, shown 8 = the cap)** | B | capacity 8 at the start (RAM) | - | `system_bomb`, `shop_buy` | shown |
| Conflict | Damage to Link | Rocks and fireballs take half a heart and knock Link back; he flashes while invulnerable **(verified: `20_zora`)** | - | Octorok rock, Zora fireball: half a heart each **(RAM)** | - | `20_zora`, `25_swarm` | shown |
| Conflict | Damage to enemies | Enemies flash when hit; weak ones die in one blow and burst **(verified)**; bosses take several (RAM: Aquamentus has 6 sword hits) | A / B | Aquamentus 6 wooden-sword hits (RAM) | - | `24_fight`, `boss_aquamentus_hit`, `boss_aquamentus_dies` | shown |
| Conflict | Death | At zero hearts the screen turns red, Link spins, turns grey, GAME OVER **(verified)** | - | - | - | `26_dying`, `27_fall`, `28_game_over_text` | shown |
| Opponents | Overworld enemies | Appear in smoke when a screen is entered; Octoroks shoot rocks, Zoras surface and fire, Lynels on the mountain, Leevers in the sand, Ghini in the graveyard **(verified pictures; behaviour source except rocks/fireballs)** | - | - | content.md | `15_octoroks`, `22_bridge`, `env_ow_death_mountain`, `env_ow_desert`, `env_ow_graveyard` | shown |
| Opponents | Dungeon enemies | Each Level has its own mix: Stalfos, Goriyas, Ropes, Keese, Bubbles, Zols, Wizzrobes, Like Likes, Darknuts, Pols Voice, Lanmolas **(verified pictures)** | - | - | content.md | `enemy_stalfos`, `enemy_like_like`, `enemy_darknut` | shown |
| Opponents | Bosses | One per Level, in the room before the Triforce **(verified: level data)**; Aquamentus, Dodongo, Manhandla, Gleeok, Digdogger, Gohma **(verified pictures)**, Ganon in Level 9 **(source; not reached)** | - | - | content.md | `boss_aquamentus`, `boss_dodongo`, `boss_gleeok_four` | shown |
| Items and equipment | B items | Boomerang, bombs, bow and arrow, candle, recorder, food, potion, rod **(verified: five used)** | B | - | content.md | `system_boomerang`, `system_bomb`, `system_candle`, `system_arrow`, `system_recorder` | shown |
| Items and equipment | Passive items | Raft, ladder, power bracelet, magic key, book, rings: work by being carried **(source)** | - | - | - | `attract_treasures_late` | shown |
| Abilities and magic | Recorder warp | The recorder calls a whirlwind that carries Link to a Level entrance **(verified: whirlwind, screen change)** | B | - | - | `system_recorder` | shown |
| World and navigation | Overworld | 16 x 8 screens scrolling one screen at a time; terrains: forest, desert, lake, coast, mountains, graveyard **(verified: survey of all 128)** | walk off the edge | 128 screens **(verified)** | playbook Game structure | `env_ow_lake`, `env_ow_coast`, `env_ow_forest` | shown |
| World and navigation | Levels | Nine dungeons of single-screen rooms, each with its own wall colour **(verified)**; a minimap in the HUD **(verified)** | - | 9 **(source)** | - | `env_l1_first_room`, `env_level2`, `env_level9` | shown |
| World and navigation | Map and compass | The map draws the Level on the HUD minimap and the subscreen; the compass points at the Triforce **(verified display; pointer source)** | - | - | - | `inventory_level1` | shown |
| World and navigation | Caves | Single-screen rooms with an old man or woman between two fires and a line of text **(verified)** | walk in | 15 visible cave doors on the overworld; more hidden behind walls and bushes **(verified count of visible doors)** | - | `dialogue_grave_hint`, `dialogue_take_any`, `dialogue_letter` | shown |
| Goals and gating | Hints | Old men in caves and Levels give one line each about secrets and bosses **(verified)** | - | - | - | `dialogue_l4_hint`, `dialogue_l5_hint`, `dialogue_l6_hint` | shown |
| Goals and gating | Ending | Reaching Zelda in Level 9 starts the ending: thanks, staff roll, "another quest will start from here" **(verified)** | walk to Zelda | - | - | `gameplay_zelda`, `ending_rescue`, `ending_peace`, `credits_staff`, `ending_another_quest` | shown |
| Goals and gating | Second Quest | After the ending, or by registering the name ZELDA, a file starts the Second Quest; a sword marks it on the Select screen **(verified)** | name entry | - | - | `menu_q2_register`, `menu_q2_select` | shown |
| Chance | Drops and enemy moves | Drops and enemy paths are random **(source)**; in this emulator they follow input timing **(verified: different waits, different fights)** | - | - | - | `18_north_field` | shown |
| Failure and recovery | Continue | After death: CONTINUE (same file, 3 hearts), SAVE, RETRY **(verified screen)**; the death count is kept per file **(verified: RYZ 1)** | Select, Start | - | - | `gameover_continue`, `29_continue`, `31_saved` | shown |
| Saving and sessions | Battery save | Three files; the game is saved only from the CONTINUE screen (or the controller-2 shortcut) **(verified / source)** | Select, Start | 3 files **(verified)** | - | `30_choose_save`, `31_saved`, `menu_select` | shown |
| Saving and sessions | Elimination mode | Erases a file from the Select screen **(verified entry; erase source)** | Select, Start | - | - | `menu_select_empty` | shown |
| Pacing and difficulty | Early danger | The first screens north already have five to eight shooters; a new player is likely to die before Level 1 **(verified: the honest start set died in room 38)** | - | - | - | `25_swarm`, `26_dying` | shown |

## 3. How the systems feed each other
- Enemies drop rupees and bombs -> rupees buy shields, keys, candles, bombs, arrows and hints -> those open walls,
  bushes and doors -> new Levels -> items and heart containers -> stronger Link -> later Levels.
- Full hearts give the sword beam: careful play is rewarded with a ranged attack.
- The arrow costs rupees, so money is also ammunition.
- Triforce pieces gate Level 9; Level 9 gates the ending; the ending opens the Second Quest.

## Open questions
- Ganon's fight: the Level 9 room recorded as the boss room (the skull-shaped room, `gameplay_l9_skull`) showed
  no Ganon after a room warp; how he is triggered is open (playbook).
- Hidden caves (bomb walls, burnable bushes): money-making game, door repair, secret moblin rupees not shown.
- Potion, food, letter use; raft and ladder in use; magic rod and book not tried.
