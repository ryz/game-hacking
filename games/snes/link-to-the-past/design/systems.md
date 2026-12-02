# The Legend of Zelda: A Link to the Past - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
ryz walks a top-down overworld in real time, cuts and fights his way past soldiers and monsters, and enters
houses, caves and dungeons through their doors **(verified)** (`env_lw_house_day`, `env_kakariko`,
`env_eastern_entrance`). Dungeons hold the item that opens the next part of the world and a boss with a prize
**(source)**. Items picked from the menu go on the Y button and change what the overworld lets him do
(hookshot, hammer, mirror, flippers) **(verified)** (`menu_items`, `item_hookshot`). Halfway the world flips: the
Dark World is the same map turned bleak, with its own dungeons **(verified)** (`env_dw_pyramid`, `map_dw`).

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk | 8 ways at about 1.5 pixels per frame **(RAM)** | D-pad | 16 px in about 11 frames **(RAM)** | playbook Controls | `11_first_control`, `env_rain_house` | shown |
| Player verbs | Sword slash | B swings the sword in front of ryz; cuts bushes and grass, hits enemies **(verified)** | B | - | | `gameplay_sword_slash`, `24_cut_bush`, `battle_castle_soldier` | shown |
| Player verbs | Spin attack | hold B to charge, release for a circular slash; taught by the uncle **(verified)** | hold B, release | - | | `gameplay_spin_charge`, `19_uncle_sword` | shown |
| Player verbs | Action button | A opens chests (from below only), talks, reads, lifts, pulls; with the Pegasus Boots, hold A to dash **(verified)** | A | - | | `13_lamp`, `gameplay_pegasus_dash` | shown |
| Player verbs | Use item | Y uses the item chosen in the item menu **(verified)** | Y | - | section Items | `item_bow`, `item_hookshot` | shown |
| Player verbs | Swim | with Zora's Flippers deep water can be swum **(source)** | D-pad, B | - | | none: the swim attempt from the river cave did not reach the water | described |
| Characters and progression | Hearts | life in hearts; 3 at the start; heart containers from bosses and four heart pieces add one each **(source)**, 3 at the start **(verified)** | - | 8 points per heart **(RAM)** | | `07_file_named`, `hud_dungeon` | shown |
| Characters and progression | Magic meter | items such as the rods, canes, cape, powder and medallions drain the green meter **(source)** | - | full = 128 points **(RAM)** | | `hud_dungeon`, `item_byrna` | shown |
| Characters and progression | Sword, shield, armour tiers | four swords, three shields, three tunics, shown in EQUIPMENT **(verified)** (`menu_items`) | - | sword 1-4, shield 1-3, armour 0-2 **(RAM)** | | `menu_items`, `21_sword_shield` | shown |
| Characters and progression | Abilities ("DO" panel) | lift, read, talk, pull, run, swim are listed and grow with gloves, boots, flippers **(verified)** | - | LIFT.2 with the Power Glove **(verified)** | | `menu_items` | shown |
| Resources and economy | Rupees | currency, picked up from grass, enemies, chests; spent in shops and games **(source)** | - | counter to 999 **(source)** | | `hud_dungeon`, `shop_kakariko` | shown |
| Resources and economy | Shops | items sit on a counter with the price under each; touch and press A to buy **(verified)** prices | A | Kakariko: red potion 150, shield 10, bombs 50; Potion Shop: red 120, green 60, blue 160; Dark World shop: 500, 10, 30 **(verified)** | | `shop_kakariko`, `shop_potion`, `shop_dark_world` | shown |
| Resources and economy | Bombs and arrows | counted on the HUD; refills from shops and drops **(verified)** | - | 11 bombs, 22 arrows in the mid-game kit **(verified)** | | `hud_dungeon`, `item_bomb` | shown |
| Conflict | Real-time melee | enemies touch or strike ryz, he flinches and is knocked back **(verified)** | B, shield | a blue soldier's blow took 8 points (1 heart) twice in a row **(RAM)** | | `battle_soldier_hit`, `battle_soldiers_two` | shown |
| Conflict | Drops | defeated enemies may leave hearts, rupees, magic jars **(verified)** (a heart) | walk over | - | | `battle_heart_drop` | shown |
| Opponents | Soldiers | green and blue soldiers patrol the castle and the fields, chase ryz on sight **(verified)** | - | castle and garden soldiers had 4 or 6 hit points at the start **(RAM)** | content.md | `26_soldiers`, `battle_castle_soldier` | shown |
| Opponents | Traps and hazards | fire bars, laser-eye statues, rats and keese in dungeons **(verified)** | - | - | content.md | `env_skull_woods_fire`, `env_desert_laser`, `env_sewers` | shown |
| Opponents | Bosses | one per dungeon; Ganon at the end in the Pyramid **(verified)** for Ganon | sword, items | - | content.md | `boss_ganon`, `boss_ganon_trident`, `dialogue_ganon` | shown |
| Items and equipment | Y items | 20 menu slots: bow, boomerangs, hookshot, bombs, mushroom/powder, fire and ice rods, three medallions, lamp, hammer, flute/shovel, net, book, bottles, two canes, cape, mirror **(verified)** slots, **(source)** effects | Start, D-pad, Y | - | content.md | `menu_items`, `menu_item_select`, `item_hammer`, `item_somaria`, `item_cape`, `item_boomerang`, `item_bomb_blast` | shown |
| Abilities and magic | Medallions | Bombos (fire), Ether (lightning, freezes), Quake (earthquake) hit everything on screen and open two dungeons **(verified)** effects, **(source)** dungeons | Y | magic cost **(source)** | | `item_bombos`, `item_ether`, `item_ether_freeze`, `item_quake` | shown |
| World and navigation | Two worlds | Light World and Dark World share one map shape; the Magic Mirror takes ryz from the Dark World to the same spot in the Light World **(verified)** | mirror (Y) | - | | `system_mirror_flash`, `system_mirror_warp`, `system_mirror_portal`, `map_lw`, `map_dw` | shown |
| World and navigation | Bunny form | in the Dark World without the Moon Pearl ryz is a pink bunny who cannot attack **(verified)** picture, **(source)** rule | - | - | | `system_bunny` | shown |
| World and navigation | Doors and interiors | houses, caves, shops and dungeons are entered through door tiles; leaving puts ryz back outside **(verified)** | walk | 129 overworld doors, 19 holes **(verified)** (`tools/entrances.py`) | playbook Shortcuts | `env_kakariko_inn`, `env_kakariko`, `16_passage` | shown |
| World and navigation | Darkness and light | the Lamp lights dark rooms and torches; dark caves show only lit parts **(verified)** message, **(source)** rule | Y | - | | `13_lamp`, `env_old_man_cave` | shown |
| World and navigation | Maps | X shows the world map (mode 7) outdoors and the floor map in a dungeon; floors stay blank without the dungeon map **(verified)** | X | - | | `map_lw`, `map_dw`, `map_dungeon_eastern` | shown |
| Goals and gating | Story chain | uncle -> sword -> Zelda -> Sanctuary; three pendants -> Master Sword -> Agahnim -> Dark World; seven crystals -> Ganon **(source)**, first steps **(verified)** | - | - | playbook Game structure | `18_uncle_wounded`, `20_uncle_last`, `dialogue_priest`, `17_zelda_calls` | shown |
| Goals and gating | Keys | small keys per dungeon on the HUD, a big key for the big chest and the boss door **(verified)** counter | - | - | | `hud_dungeon` | shown |
| Chance | Drops and enemy moves | what an enemy leaves and where it walks vary with timing **(inferred)** from route changes | - | - | | none: a rule without its own screen | described |
| Failure and recovery | Death and Game Over | at zero hearts the screen turns red, ryz falls, then Save And Continue / Save And Quit / Do Not Save And Continue **(verified)** | Up/Down, A | - | | `gameover_dying`, `gameover_menu` | shown |
| Saving and sessions | Save and Quit | Select opens Continue Game / Save and Quit once the uncle's sword is owned; three files **(verified)** | Select | - | playbook Read first | `27_select_menu`, `menu_save`, `28_saved`, `menu_player_select` | shown |
| Saving and sessions | Start point | Continue with Zelda rescued offers ryz's House or the Sanctuary (plus the Mountain Cave later) **(verified)** | Up/Down, A | - | | `menu_start_location` | shown |
| Pacing and difficulty | Prologue | a short guided night: house, rain, uncle, castle, sewers; no free roaming until Zelda is safe **(verified)** to the castle garden | - | - | | `14_rain_outside`, `23_castle_garden` | shown |
| Minigames | Treasure chest games, archery | pay rupees, open one chest or shoot targets for prizes **(source)** | A, Y | - | | `minigame_chest_game`, `minigame_dw_chest_game`, `minigame_archery` | shown |

## 3. How the systems feed each other
- Dungeons give items; items open overworld paths (hookshot over gaps, hammer pegs, flippers water) and
  dungeon doors (medallions) **(source)**.
- Fights and grass give rupees, hearts and magic; rupees buy potions and bombs; bottles carry potions **(source)**.
- Bosses give heart containers and pendants or crystals; those gate the Master Sword and Ganon's Tower **(source)**.
- The mirror and portals tie the two worlds: a spot reached in one world opens the same spot in the other **(source)**.

## Open questions
- Damage tables per enemy and per sword tier, magic costs per item: not measured (only the soldier's 1 heart).
- Swimming, the Pegasus dash into trees, the flute's bird, the Book of Mudora: no shot.
- Fire Rod and Ice Rod: the shots taken did not show the projectile; a frame scan nearer an enemy is open.
