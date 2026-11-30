# Questron II (DOS) - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic. The same shots also appear in [interface.md](interface.md) (the screens) and in
[content.md](content.md) (the variety of what fills the game). Notation: [README.md](README.md). Shots are
named by id; file names are in `../shots/main/index.md` and `../shots/start/index.md`.
Check: `python3 tools/lenses.py questron-2`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: why), `open` (not understood).

## 1. Core loop
One hero walks Landor's overworld from town to town (verified, `env_overworld_forest`). Creatures step up
beside him every few dozen steps; he fights them one round per Fight command, flees by walking away, or
ignores harmless ones (verified, `battle_boar`, `battle_priest`). Gold from fights buys food (eaten one pack
per step outdoors), armour, weapons and spells in town shops, and can be gambled (verified, `shop_grocer`,
`minigame_cards`). The plot advances through special places: the Hall of Visions in Redstone Castle raises
the hero's rank and attributes and names the next goal, the Wand of Power (verified,
`cutscene_hall_of_visions`); cathedrals, tombs, dungeons and a second continent follow (source: rumours,
place list).

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Move | arrows move one square; the map scrolls round the hero; blocked squares say "You can't go that way" (verified) | arrows | one square per press | playbook Controls | `gameplay_start`, `hud_overworld` | shown |
| Player verbs | Arm, Wear | choose the weapon in hand and the armour worn from those carried (verified) | `a`, `w`, list | - | | `menu_arm`, `menu_wear` | shown |
| Player verbs | Use Item | use a carried item: Gold Key, Book of Magic; the key at a locked castle door gave "Nothing happens" (verified) | `u`, list | - | findings | `menu_use` | shown |
| Player verbs | Xamine | names the ground underfoot ("Field") or the town ("You are in Folman.") (verified) | `x` | - | | `system_examine` | shown |
| Player verbs | Speak | talk to a person or a shop counter next to the hero; shops open their menu, townsfolk give a line (verified) | `s` | - | | `dialogue_townsfolk`, `shop_leather` | shown |
| Player verbs | Loot | rob a shop counter; at Ham Hall "The merchant won't let you" (verified); rumours say looting can succeed but brings a fight (source: rumour) | `l` in towns | - | | `system_loot` | shown |
| Player verbs | Board, Dismount, Climb | transport and dungeon ladders; outdoors with nothing near: "Command: Board", Climb "What?" (verified) | `b`, `d`, `c` | - | playbook | none (no transport or dungeon reached) | described |
| Player verbs | Enter / Exit a place | step onto a place's symbol: "NAME. Will you enter?"; Exit leaves a town without walking out and leaves the hero on its symbol (verified) | step, `y`/`n`, `e` | 15 places on Landor | content.md | `dialogue_enter_folman`, `dialogue_enter_ontaga`, `dialogue_enter_redstone`, `system_exit_town` | shown |
| Player verbs | Game Speed, sound | how long messages stay; sound on/off (verified, menu) | `g`, `o` | five speeds | | `options_speed` | shown |
| Characters and progression | Creation | name only; every new hero starts with Charisma, Strength, Agility, Stamina, Intelligence 15, 200 H.P., Food, Gold, rank Plebe (verified) | name, Yes | 15 each | | `system_name`, `inventory_weapons` | shown |
| Characters and progression | Rank and plot advancement | no experience points: the Hall of Visions appoints the Plebe an Adventurer and adds Agility +5, Strength +5 (verified) | Speak in the Hall | +5 / +5 | | `cutscene_hall_of_visions`, `inventory_adventurer` | shown |
| Characters and progression | Time | a counter on the inventory page (0 at the start, 19 after the first fight and shopping) (verified); the manual says enemies grow stronger and politics change as it rises (source) | - | | | `inventory_adventurer` | described |
| Characters and progression | Roster | up to 8 characters on the save disk; Restart lists them (verified) | `r` | 8 slots | | `menu_roster`, `menu_view` | shown |
| Resources and economy | Food | one pack eaten per step outdoors and about one per few steps in towns (verified, 200 -> 185 in about 40 steps); starvation at 0 (source) | buy | 1 gold buys 2 packs (Folman, Ontaga) | | `shop_grocer`, `shop_grocer_sold`, `shop_ham_hall` | shown |
| Resources and economy | Gold | from fights (Slasher Boar 11 gold) and gambling; spent in shops, inns, the Hall of Maps (verified) | | start 200 | | `battle_won`, `shop_hall_of_maps` | shown |
| Resources and economy | Shops | Leave / Buy / Sell menus; stock depends on the town: Folman Rawhide 60 and Studded Leather 140, Ontaga Might & Mace only a Dagger 25, Silver Spider Magic Missile 30 "You may buy: 6" (verified) | `s`, list, amount | prices above | content.md | `shop_leather_buy`, `shop_might_mace`, `shop_silver_spider`, `shop_spell_bought` | shown |
| Resources and economy | Inn | a room for 9 gold; the innkeeper adds a rumour (verified) | Yes/No | 9 gold (Ontaga) | | `shop_inn`, `shop_inn_rumour` | shown |
| Resources and economy | Bank | "Put money in the bank, in case of death" (source: rumour) | - | - | | none (no bank found in Folman or Ontaga) | described |
| Conflict | Fight rounds | Fight strikes the adjacent creature once ("Hit with Dagger for 7" / "Missed"), then the creature answers ("Hits: 1 Damage: 2") (verified) | `f` | Dagger 5-7 per hit; boar 0-2 per round | | `battle_hit`, `battle_won` | shown |
| Conflict | Fleeing | walking away is a roll: "You escaped!" or "You don't get away" (verified) | arrows | - | | `battle_boar` | shown |
| Conflict | Death and resurrection | at 0 H.P. "You have died..."; "Mesron resurrects you from the winds of time" and the hero stands by a lake with H.P., Food and Gold 200 again (verified) | - | | findings | `gameover_died`, `gameover_resurrect`, `gameover_restart` | shown |
| Opponents | Encounters | a creature appears beside the hero after a number of steps; which one follows the step count, not the region or waits (verified: the same Sovan Priest at step 37 in four regions) | walking | first at about 37-46 steps | playbook | `battle_priest`, `battle_grub` | shown |
| Opponents | Harmless creatures | Sovan Priests and Beggars "stand before you" and do not attack (verified); the manual warns against fighting them (source) | | | | `battle_priest` | shown |
| Items and equipment | Weapons and armour | one weapon armed, one armour worn, more carried; listed by name on inventory pages (verified) | Arm, Wear | | | `inventory_armor`, `inventory_items` | shown |
| Abilities and magic | Spells | bought by the cast in shops (Magic Missile 30 gold each), chosen with Magic, aimed at an adjacent creature: "Cast spell at what?" (verified) | `m`, list, direction | Manual: Magic Missile, Fireball, Sonic Whine, Time Sap (source) | | `menu_cast`, `menu_cast_missile`, `battle_missile` | shown |
| World and navigation | Landor | 90 by 90 squares: grass, forest (walkable), red mountains (need rope and hooks), grey rocks, sea (verified: map file and walks) | | 11 towns, 3 cathedrals, 1 castle | content.md | `env_overworld_mountains`, `env_overworld_rocks`, `env_overworld_lakes`, `env_overworld_island` | shown |
| World and navigation | The Realm of the Sorcerers | the second continent (8 towns, Twilight Cathedral, two dungeons, a fortress) (source: place list in START.EXE) | | | | none (not reached: the crossing is unknown) | described |
| World and navigation | Maps for sale | the Hall of Maps sells a tomb map for 1000 gold (verified) | Speak, Yes | 1000 | | `env_hall_of_maps`, `shop_hall_of_maps`, `map_twilight_tomb` | shown |
| Goals and gating | Hall of Visions | in Redstone Castle; Mesron raises the rank and sends the hero after the Wand of Power, "in the tomb" (verified; rumours source) | Speak | | | `env_hall_of_visions`, `cutscene_hall_of_visions` | shown |
| Goals and gating | Manual check | entering a town can ask a question from the booklet ("Who wrote the letter on the Evil Book of Magic?", answer 1, Morle) (verified) | 1-5 | | findings | `system_manual_check` | shown |
| Chance | Gambling | Friendly Card: Blackjack and High - Low against the house, bets typed in (verified) | bet, Yes/No | bet 20 tried | | `minigame_blackjack_hand`, `minigame_highlow_card`, `minigame_highlow_bet`, `minigame_blackjack_bet` | shown |
| Failure and recovery | Losing | death costs the position and what was carried since the save, see above (inferred: stats return to 200) | | | | `gameover_restart` | shown |
| Saving and sessions | End Game / Load Game | End Game writes the hero to the save disk and play goes on; Load Game returns to the saved hero (verified prompts) | `e`, `l` outdoors | | | `save_end_game`, `system_load_game` | shown |
| Pacing and difficulty | Early game | the first fight with the Dagger takes about 32 rounds; armour and gold come slowly (verified, start set) | | | | `battle_won` | shown |

## 3. How the systems feed each other
- Fights -> gold -> food, armour, spells -> longer walks and safer fights.
- Walking -> food eaten and encounters -> gold or flight.
- Plot places (Hall of Visions) -> rank and attributes -> better stock in shops (inferred: Might & Mace sold only a Dagger to a Plebe).

## Open questions
- Monster hit points and the encounter table; how rank changes shop stock.
- How to reach the Realm of the Sorcerers (ships? Bay View and Santor are marked differently in the place table).
- Where the tombs and dungeons are entered; the Gold Key's lock.
