# final-fantasy - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Which kinds exist depends on the game, its genre and structure: keep the kinds this game has, drop the rest,
add its own (vehicles, tracks, puzzles, levels, minigames ...). For each kind say how many there are in total
if known, then show a sample that spans the range: early and late, common and rare, plain and strange, one of
each visual family. A complete table belongs in its own document (items.md, enemies.md) and is linked here.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 8 towns, 4 castles, about 15 dungeons, overworld terrains (source) | 7 towns, 3 castles, 10 dungeons, 3 terrains | playbook "Warp table" |
| Opponents | 128 formations (RAM: formation index), about 130 monsters (source) | 20 monster kinds, 10 bosses | - |
| Items | key items, potions, camping items | see 4 | playbook RAM map (item order) |
| Equipment | 40 weapons, 40 armor (RAM: ids 01-28 hex) | Corneria stock and mid-game gear | playbook RAM map |
| Abilities / spells | 8 levels x 4 white and 4 black spells (source) | levels 1-5 | `magic_ebo`, `magic_cubi` |
| Characters and people | 6 classes + 6 promoted; kings, sages, shopkeepers | classes, King, shopkeepers | - |
| Vehicles | ship, canoe, airship | all three | - |
| Minigames | 15-puzzle | it | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Overworld grassland and coast | around Corneria | forest rings, rivers, snowy mountains | `first_control`, `env_coast` |
| Desert | east, around the Mirage Tower | plain sand | `env_desert`, `airship_desert` |
| Volcano | Gurgu Volcano on the overworld | cone in a crater lake | `env_volcano` |
| Town, green | Corneria, Pravoka, Elfland, Crescent Lake, Onrac, Gaia, Lefein | stone paths, rivers; Elfland and Lefein animated | `env_corneria_town`, `env_pravoka`, `env_elfland`, `env_crescent`, `env_onrac`, `env_gaia`, `env_lefein` |
| Town, rotting | Melmond | dead yellow ground, graves | `env_melmond` |
| Castle | Elf Castle, Castle of Ordeals | grey stone halls with pillars | `env_elfcastle`, `env_ordeals` |
| Temple | Temple of Fiends | white columns, ruined floor | `env_tof` |
| Caves | Marsh Cave (green), Matoya (purple), Earth Cave (brown), Sarda (olive), Titan's Tunnel (blue), Cardia and Bahamut (teal), Ice Cave (grey) | one tile set, a palette per cave | `env_marshcave`, `env_matoya`, `env_earthcave`, `env_sarda`, `env_titan`, `env_cardia`, `env_bahamut`, `env_icecave` |
| Lava cave | Gurgu Volcano B1 | red lava floor that hurts | `env_gurgu` |
| Tower | Mirage Tower | orange sky, brick walls | `env_mirage` |
| Battle backdrops | per area | forest, cave, lava, ice, marsh, temple, tower, sea, desert strips | `battle_imps`, `enc_earth`, `enc_gurgu`, `enc_ice`, `enc_marsh`, `enc_tof`, `enc_mirage`, `enc_sea`, `enc_desert` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Imp | around Corneria | goblin | weak first foe, groups of up to six | `battle_imps` |
| Asp | Earth Cave | snake | groups of six | `enc_earth`, `battle_2hits` |
| Zombie, Ghoul | Marsh Cave, Temple of Fiends | undead | Ghoul paralyses (source) | `enc_marsh`, `enc_tof` |
| WzOgre, GrOgre, Hyena | Gurgu Volcano | ogres, beast | WzOgre casts (source) | `enc_gurgu` |
| Cocktrice, Mummy | Ice Cave | bird, undead | Cocktrice turns to stone (source) | `enc_ice` |
| Tyro, Wyvern | desert | dinosaur, dragon | - | `enc_desert` |
| Sahag | sea | fish-men | groups of six | `enc_sea` |
| Chimera | Mirage Tower | many-headed beast | breathes fire (source) | `enc_mirage` |
| Garland (boss) | Temple of Fiends | dark knight | the first boss | `boss_garland` |
| Pirates (boss) | Pravoka | pirates | nine in a group | `boss_pirates` |
| Astos (boss) | Northwest Castle | dark elf | casts RUB (source) | `boss_astos` |
| Vampire (boss) | Earth Cave B3 | vampire | - | `boss_vampire` |
| Lich (boss) | Earth Cave B5 | fiend of earth | - | `boss_lich` |
| Kary (boss) | Gurgu Volcano B5 | fiend of fire | - | `boss_kary` |
| Kraken (boss) | Sea Shrine (at sea here) | fiend of water | - | `boss_kraken` |
| Tiamat (boss) | Flying Fortress (Mirage Tower here) | fiend of wind | - | `boss_tiamat` |
| Chaos (boss) | Temple of Fiends, 2000 years ago | final boss | wiped a level-1 party (verified) | `boss_chaos`, `party_perished` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Wooden staff, Small dagger, Wooden nunchucks, Rapier, Iron hammer | weapons | Corneria, 5-10 G | first weapons | `shop_weapon_list` |
| Flame sword, Silver sword/hammer/knife | weapons | mid game | stronger blades; Flame sword fire-elemental (source) | `equip_weapon`, `battle_item` |
| Cloth, Wooden armor, Chain armor | armor | Corneria, 10-80 G | body armor | `shop_armor_list` |
| Silver armor, ProCape, Cap, Silver gauntlet | armor | mid game | - | `equip_armor` |
| Heal, Pure, Soft | potions | item shops | restore HP; cure poison; cure stone (source) | `shop_item_list`, `battle_drink` |
| Tent, Cabin, House | camping | item shops | rest and save on the overworld (source) | `shop_item_list`, `menu_items` |
| Lute, Key, Canoe | key items | story | open doors, travel on rivers | `menu_items` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| CURE, HARM, FOG, RUSE | white magic L1 | 100 G, one L1 charge | heal; hurt undead; armor up; evade up | `shop_wmagic_list`, `battle_cure` |
| FIRE, SLEP, LOCK, LIT | black magic L1 | 100 G, one L1 charge | damage; sleep; lower evade; damage | `shop_bmagic`, `battle_fire` |
| LAMP ... LIFE, ICE ... WARP | levels 2-5 | - | the mid-game lists | `magic_ebo`, `magic_cubi`, `battle_wmagic_list` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Fighter, Thief, Black Belt, Red Mage, White Mage, Black Mage | the six classes | party creation | `class_select`, `party_done` |
| Knight, Master, White Wizard, Black Wizard | promoted classes | after Bahamut | `classup_menu` |
| King of Corneria | quest giver | Corneria Castle | none: in the start set (`26_king`) |
| Shopkeepers, innkeeper, clinic | services | every town | `shop_weapon`, `inn_welcome`, `shop_clinic` |

## Open questions
- Sea Shrine, Waterfall, Dwarf Cave, Flying Fortress, deeper dungeon floors: not reached (warps reach first
  floors only); Kraken and Tiamat were fought elsewhere with forced formations.
