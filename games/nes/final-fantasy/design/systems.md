# final-fantasy - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Walk the overworld and dungeons, fight random encounters in a side-view battle screen for experience and gold,
return to a town to rest at the Inn (which also saves), and spend the gold on weapons, armor and spells
(verified, `start` set). Each story step gives a key item or a vehicle that opens the next part of the world:
bridge, ship, canal, canoe, airship (source; the vehicles verified with pokes: `ship_pravoka`, `canoe_river`,
`airship_flying`). Four fiends guard the four orbs; with all four lit the party travels into the past to face
Chaos (source; fiends and Chaos verified as forced fights `boss_lich` ... `boss_chaos`).

## 2. Systems
| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk | the party moves one tile per step on overworld, towns and dungeons; only the leader is drawn | D-pad | 16 frames per tile (RAM) | playbook Controls | `first_control`, `env_corneria_town` | shown |
| Player verbs | Talk / examine | A faces a person or square; an empty square answers "Nothing here." | A | - | - | `nothing_here` | shown |
| Player verbs | Main menu | Start opens ITEM, MAGIC, WEAPON, ARMOR, STATUS with orbs, gold and the party | Start, A/B | - | interface.md | `menu_main` | shown |
| Player verbs | Party order | Select swaps marching and battle order (front members are attacked more: source) | Select, A | - | - | `party_order` | shown |
| Player verbs | Battle commands | each living member picks FIGHT, MAGIC, DRINK, ITEM or RUN, then the round plays out | A/B, D-pad | - | interface.md 4 | `battle_imps`, `battle_wmagic_list`, `battle_drink`, `battle_item`, `battle_run` | shown |
| Characters and progression | Party creation | four boxes, each any of six classes (Fighter, Thief, Bl.Belt, RedMage, Wh.Mage, Bl.Mage), four-letter names | Up/Down cycles the class, A names | default classes Fighter, Thief, Bl.Belt, RedMage (verified) | - | `class_select`, `name_entry`, `party_done` | shown |
| Characters and progression | Statistics | STR, AGL, INT, VIT, LUCK give DAMAGE, HIT %, ABSORB, EVADE % | - | Fighter L1: STR 20, AGL 5, INT 1, VIT 10, LUCK 5; with Rapier DAMAGE 19, HIT 15, ABSORB 4 (Wooden armor), EVADE 45 (verified, start `21_status_ryz`) | - | `status_ryz` | shown |
| Characters and progression | Experience and levels | every survivor gets the same EXP per fight; levels 1-50 (source) | - | 40 EXP to level 2 (verified); first fight 7 EXP each (verified, start `34_victory`) | - | `battle_reward`, `status_ryz` | shown |
| Characters and progression | Level up | stats rise at a level up with a message per member | - | not captured: a poked EXP total did not trigger it (RAM) | findings.md | none: level-up message not reached in budget | described |
| Characters and progression | Class change | Bahamut promotes every class once the Rat's Tail is brought: Knight, Ninja, Master, RedWizard, WhWizard, BlWizard (source) | talk to Bahamut | - | - | `classup_menu`, `env_bahamut` | shown (poked) |
| Resources and economy | Gold | earned per fight, spent at shops, Inn and Clinic | - | start 400 G (verified); Imps fight 30 G (verified) | - | `menu_main`, `battle_reward` | shown |
| Resources and economy | Shops | Buy (and Sell) per shop type; price shown before "Gold OK?" | A, Yes/No | weapons 5-10 G, armor 10-80 G, L1 spells 100 G, Heal 60, Pure 75, Tent 75 at Corneria (verified) | interface.md | `shop_weapon`, `shop_weapon_list`, `shop_armor_list`, `shop_wmagic_list`, `shop_bmagic`, `shop_item_list`, `shop_clinic` | shown |
| Resources and economy | Inn | pay to sleep: HP and spell charges restored and the game saved | Yes/No | 30 G in Corneria (verified) | - | `inn_welcome`, `save_reset` | shown |
| Resources and economy | Clinic | revives a dead member for gold; with nobody dead: "You do not need my help now." | - | - | - | `shop_clinic` | shown |
| Conflict | Turn order | all members choose, then everyone acts in an order mixed by agility and chance (source) | - | - | - | `battle_2hits`, `battle_cure` | shown |
| Conflict | First strike / ambush | an encounter can open with "Chance to strike first": the enemies skip the first round (verified, start set: no damage in round 1) | - | - | - | none: shown in the start set (`27_encounter`) | shown (start set) |
| Conflict | Physical attack | hit count, damage and "Critical hit!!"; a Black Belt hits several times ("2Hits!") | FIGHT + target | 21 and 62 (critical) damage on Imps at L1, 77 at L22 (verified) | - | `battle_2hits` | shown |
| Conflict | Dead target | an attack on a monster that died earlier in the round is "Ineffective" (no retargeting) | - | - | findings.md | `battle_2hits` | shown |
| Conflict | Running | RUN may fail; success shows "Close call...." and returns to the map (verified) | RUN | - | - | `battle_run` | shown |
| Conflict | Status and healing | potions (DRINK) and spells restore HP ("HP up!") or cure poison and stone | DRINK, MAGIC | Heal 14, Pure 5 carried in the mid-game save | - | `battle_drink`, `battle_cure` | shown |
| Opponents | Random encounters | a step on encounter terrain can start a fight with a formation of the area | - | the grass ring around Corneria has none (RAM); about one fight per 15 forest steps in the start route (verified) | - | `battle_imps`, `enc_earth`, `enc_ice`, `enc_sea` | shown |
| Opponents | Bosses | fixed fights: Garland, Pirates, Astos, Vampire, the four fiends, Chaos | - | - | content.md 3 | `boss_garland`, `boss_chaos` | shown |
| Items and equipment | Equipment | four weapon and four armor slots per member; bought items must be equipped in the menu (E-) | WEAPON/ARMOR, EQUIP / TRADE / DROP | - | - | `equip_weapon`, `equip_armor` | shown |
| Items and equipment | Usable equipment | some weapons and armor cast a spell when used with ITEM in battle (source) | ITEM | - | - | `battle_item` | shown |
| Items and equipment | Key items and consumables | Lute, Crown, Key, Canoe ...; Tent, Cabin, House, Heal, Pure, Soft | ITEM | - | - | `menu_items` | shown |
| Abilities and magic | Spell shops | spells are bought one by one per member; the class decides who can learn ("Sorry, You can't learn that.") | choose member, then spell | 100 G at level 1 (verified) | - | `shop_bmagic`, `shop_wmagic_list` | shown |
| Abilities and magic | Spell charges | charges per spell level (not MP), restored at an Inn | - | Wh.Mage and Bl.Mage: 2 level-1 charges at L1 (verified) | - | `magic_ebo`, `magic_cubi`, `battle_fire` | shown |
| World and navigation | Overworld | one wrapping 256 x 256 tile map: grass, forest, desert, marsh, mountains, sea (RAM) | - | - | content.md 2 | `env_desert`, `env_coast`, `env_volcano` | shown |
| World and navigation | Vehicles | ship (sea), canoe (rivers), airship (lands on grass) | walk on, A to take off or land | - | - | `ship_pravoka`, `canoe_river`, `airship_landed`, `airship_flying`, `airship_desert` | shown |
| World and navigation | Towns, castles, dungeons | entered by stepping on their tile; rooms behind doors stay blank until entered (verified) | - | 8 towns, 4 castles, about 15 dungeons (source) | content.md 2 | `env_pravoka`, `env_tof`, `env_earthcave` | shown |
| Goals and gating | Story chain | each fiend and key item opens the next area: bridge after Garland, ship after the Pirates, canal (TNT), canoe, airship (Floater) (source) | - | - | playbook "Game structure" | `bridge_title`, `boss_garland` | shown |
| Goals and gating | Orbs | four orbs on the menu light up as the fiends fall (source) | - | - | - | `menu_main` | shown (unlit) |
| Chance | Battle rolls | hits, criticals, damage, running and the formations are random; the encounter table advances one step per walking step (RAM) | - | - | playbook RAM map | `battle_run` | shown |
| Failure and recovery | Party perished | when all four die the game ends: "ryz party perished", back to the title | - | - | - | `party_perished` | shown |
| Saving and sessions | Inn save | the Inn writes the battery save ("Hold RESET while you turn POWER off!!"); Continue loads it on the overworld outside the town (verified) | - | - | - | `save_reset` | shown |
| Saving and sessions | Tent, Cabin, House | camping items save on the overworld (source) | ITEM | Tent 75 G (verified) | - | none: not used | described |
| Pacing and difficulty | Early game | at L1 a group of six Imps takes three rounds and costs about a third of the Fighter's HP (verified, start set) | - | - | - | none: shown in the start set | described |
| Minigames | 15-puzzle | hold A and press B 55 times aboard the ship: a sliding puzzle (prize: source) | D-pad, A | - | - | `puzzle_15` | shown |

## 3. How the systems feed each other
- Fights -> EXP (levels, stats) and gold -> weapons, armor, spells -> faster fights.
- Fights drain HP and spell charges -> Inn (gold) -> full party and a save.
- Bosses -> key items and vehicles -> new areas with stronger formations and better shops.

## Open questions
- Level-up screen and its stat gains (not reached: findings.md).
- Inn prices in later towns; Tent/Cabin/House saving; Respond Rate effect.
