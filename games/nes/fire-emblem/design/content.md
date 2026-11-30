# fire-emblem - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. The rules behind the content are in [systems.md](systems.md), the screens it appears on in
[interface.md](interface.md); the same shots appear there, overlap is intended. Notation: [README.md](README.md).
Check: `python3 tools/lenses.py nes/fire-emblem`. Shot ids are from the `main` set unless marked "start".

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments (chapter maps) | 25 chapters (verified: titles in [README.md](README.md)) | 14 maps | README.md chapter list |
| Opponents | 24 classes shared by both sides (RAM: class names 01-18) | pirates, thief, hunter, fighter, mercenary, Gazack, Mediuth | section 3 |
| Items and equipment | 91 item names (RAM: ids 01-5C read through the unit window) | section 4 | section 4 |
| Abilities / spells | tomes and staves are items (verified) | Fire, Live | section 5 |
| Characters and people | the Aritian army and recruits, village elders, shop and arena keepers, kings | section 6 | |
| Minigames | the arena (verified) | `minigame_arena_fight` | |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Island coast and villages | chapter 1 Talis | plains, forests, sea, villages, a small castle | `env_ch1_start`, start `09_first_control` |
| Coastal town | chapter 2 Garda | walls and shops by the sea | `env_ch2_start` |
| Mountains | chapter 3 Devil Mountain | peaks and hills, a narrow pass | `env_ch3` |
| Lea with rivers | chapters 4 and 5 | rivers and bridges across open plain | `env_ch4_start`, `env_ch5` |
| Castle interior | chapter 6 Aritia | grey stone walls, stairs, courtyards | `env_ch6` |
| Walled port | chapter 8 Warren | town walls among mountains | `env_ch8_start` |
| Fortress on the plain | chapter 10 Princess Minerva | stone fortress with forests | `env_ch10` |
| River and forest | chapter 13 Wooden Cavalry | a river with two bridges between forests | `env_ch13` |
| Desert | chapter 15 Land of Sorcery | sand and a river | `env_ch15` |
| Lakes | chapter 16 Battle of Aritia | lakes and streams | `env_ch16` |
| Temple towers | chapter 23 The Dark Pontifex | round towers and walls | `env_ch23` |
| Hills before the shrine | chapter 24 Mamkute Kingdom | brown hills and forests | `env_ch24` |
| Dragon king's castle | chapter 25 The Chosen One | throne hall, stone floors | `env_ch25` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Garda thief | chapter 1 | Thief, sword | runs for the villages (verified) | start `15_opening`, `battle_attack` |
| Garda pirate | chapter 1 | Pirate, axe; walks on water (verified) | counters with an Iron axe | start `26_jeigan_attack`, start `28_enemy_attack` |
| Gazack | chapter 1 boss, level 5, HP 24 (RAM) | Pirate, Steel axe | waits by Talis castle | `boss_gazack` |
| Arena fighter | chapter 4 arena | Fighter LV1, Iron axe | arena opponent | `minigame_arena_fight` |
| Navarre | chapter 3 | Mercenary LV3, Killing edge (RAM) | joins when Sheeda talks to him | `dialogue_recruit_navarre` |
| Mediuth (Medeus) | chapter 25 boss | Mamkute LV20 with the Earth stone, HP 45 (RAM): turns into the Earth dragon | dragon fire, 23 damage; Mars's Rapier does nothing (verified) | `boss_medeus_human`, `boss_medeus_transform`, `boss_medeus_breath` |
| Chapter 25 guard | chapter 25 | generals, paladins, heroes, clerics, bishops, mamkute at level 10 (RAM) | | `env_ch25` |

## 4. Items and equipment
Item names as the game writes them, read from the unit window with each id poked in (RAM, 2026-11-30):
01-04 swords (Silver, Iron, Steel, Armorkiller order as listed), 05 Rapier, 06 Dragonkiller, 07 Killing edge,
08 Miracle, 09 Thunder sword, 0A Devil sword, 0B Falchion, 0C Iron lance, 0D Knight killer, 0E Silver lance,
0F Javelin, 10 Gradius, 11-14 bows (Iron, Steel, Crossbow, Silver), 15 Parthia, 16 Rain, 17 Stone, 18 Firegun,
19 Thunder, 1A Elephant, 1B-1C axes (Iron, Steel), 1D Hammer, 1E Devil axe, 1F Hand axe, 20 Wyvern, 21
Gargoyle, 22-26 stones (Mage, Divine, Fire, Salamander, Earth), 27-28 Shenlong, Neptune, 29 Dark dragon, 2A
Magic?, 2B Fire, 2C Thunder, 2D Blizzard, 2E Elfire, 2F Volgnon, 30 Tron, 31 Worm, 32 Aura, 33 Excalibur, 34
Maph, 35 Starlight, 36 Live, 37 Relive, 38 Recover, 39 Helarn, 3A Warp, 3B Hamerne, 3C Reblow, 3D MShield,
3E Reserve, 3F Ohm, 40 Vulnerary, 41 Holy water, 42-44 keys (Door, Bridge, Thief), 45 No equip, 46 Dragon
shield, 47 Talisman, 48 Boots, 49 Manual, 4A Secret book, 4B Power ring, 4C Telescope, 4D Speed ring, 4E Luck
charm, 4F Angel robe, 50 Knight crest, 51 Hero proof, 52 Bishop ring, 53 Orion bolt, 54 Dragon whip, 55-5B orbs
and cards (Earth, Time, Dark, Star, Member card, Silver card, Light orb), 5C Fire Emblem. (The order within the
first groups is as the window listed them; ids not individually confirmed are marked (inferred).)

| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Rapier | sword | Mars's own | Mars's starting weapon, 28 uses (verified) | `boss_medeus_attack` |
| Iron lance, Javelin | lances | cavaliers' start | melee / thrown (verified) | `inventory_unit_window`, `battle_weapon_select` |
| Iron sword 320G, Steel 550G, Hand axe 450G | weapons | Garda armory (verified) | | `shop_armory` |
| Knight crest | promotion item | (RAM poke here) | Social knight to Paladin at level 10 (verified) | `inventory_item_list`, `system_promotion_done` |
| Salamander (stone) | dragon stone | (RAM poke) | discarded in the test | `system_discard` |
| Fire | tome | (RAM poke) | 5 damage to a thief (verified) | `battle_magic_fire` |
| Live | staff | (RAM poke) | heals; 9 HP restored (verified) | `battle_heal_done` |
| Earth stone | dragon stone | Mediuth | Earth dragon form (verified) | `boss_medeus_transform` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Fire (tome) | mages | one use per cast | magic damage (verified) | `battle_magic_fire`, `battle_magic_damage` |
| Live (staff) | clerics | one use per heal | restores HP (verified) | `battle_heal_chant` |
| Dragon fire | Mamkute in dragon form | the stone's uses | breath attack (verified) | `boss_medeus_breath` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Mars | Lord, the hero; the game ends when he falls | all chapters | `gameover_mars_fell`, start `21_visit_command` |
| Jeigan | Paladin, the strong veteran | chapter 1 | start `26_jeigan_attack`, start `33_jeigan_kill` |
| Abel, Kain | Social knights (cavaliers) | chapter 1 | `inventory_unit_status`, start `19_kain_attack` |
| Doga, Gordon | Armor knight, archer | chapter 1 | start `32_doga_attack`, start `31_gordon_arrow` |
| Sheeda | Pegasus knight, princess of Talis | chapter 1 | `dialogue_ch1_sheeda`, start `27_sheeda_attack` |
| Oguma | mercenary of Talis, joins with 3 men | chapter 2 | `dialogue_ch2_oguma` |
| Navarre | swordfighter, recruit by talk | chapter 3 | `dialogue_talk_navarre` |
| Caesar | mercenary | chapter 8 | `dialogue_ch8_intro` |
| King of Talis | Sheeda's father | chapter 1 clear | `cutscene_ch1_clear` |
| Village elder | gives gold | chapter 1 village | start `22_village_elder` |
| Armory, convoy and arena keepers | shops and the arena | chapters 2 and 4 | `shop_armory`, `system_convoy_open`, `minigame_arena_intro` |
| Gato | sage who greets Mars | chapter 25 | `dialogue_ch25_intro` |
| Durhua | named in the chapter 24 opening | chapter 24 | `dialogue_ch24_intro` |

## Open questions
- Vendors (item shops), secret shops and the other promotion items were not reached.
- Player-side Mamkute (Chiki) and the dragon stones' real use were not shown.
- Bosses between Gazack and Mediuth were not fought (Camus, Gharnef, Michalis): chapter maps only.
