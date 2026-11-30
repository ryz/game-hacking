# Darklands - content (variety lens)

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
| Environments | cities, villages, castles, mines, monasteries, wilderness on a map of the Empire (source) | Schleswig places, Flensburg, the map, three battlefields | none |
| Opponents | animals, bandits, guards, raubritters, monsters, demons (source) | giant spiders, wild boars, town guards | none |
| Items | goods, weapons, armour, ingredients, potions, relics (source) | goods, weapons, ingredients, potions | none |
| Abilities | alchemical formulae and saints (source) | 4 formulae, 5 saints | none |
| People | party members, merchants, clergy, bankers, pilgrims | defaults, prelate, pilgrims | none |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Inn common room | Zieher, Schleswig | candle-lit tables, the pact by the fire | `cutscene_pact`, `gameplay_inn_options` |
| City square and fortress | Schleswig | Stadtplatz, the gate of Schloss Gottorf | `env_schleswig_stadtplatz`, `env_schleswig_schloss` |
| Churches | Schleswig | spires at sunset, the Dom with gargoyles, its nave | `env_schleswig_church`, `env_schleswig_dom`, `dialogue_dom_priest` |
| Streets, docks, grove | Schleswig | guild alleys, wharves, side street, grove | `env_schleswig_alleys`, `env_schleswig_wharves`, `env_schleswig_side_street`, `env_schleswig_grove` |
| Market and offices | Schleswig | Rathaus-markt, Medici office, Hanseatic hall | `gameplay_market`, `dialogue_medici`, `dialogue_hansa` |
| Second city | Flensburg | walls, fountain street | `gameplay_flensburg_arrival`, `env_flensburg_main_street` |
| Travel map | north Germany | hexes of grass, forest, water, roads | `map_travel` |
| Battlefields | forest, meadow with a fence, city gate road | three field looks | `battle_spiders_start`, `battle_boars_start`, `battle_guards_start` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Giant spiders | forest road SE of Schleswig | animal | drop from the trees; can be fought, prayed or potioned away | `dialogue_spiders`, `battle_spiders_melee` |
| Wild boars | road SE of Schleswig | animal, a sounder | charge the party; tusks and pork as reward | `battle_boars_melee` |
| Town guards | Flensburg gate | soldiers | beat the party; survivors are stripped | `battle_guards_melee`, `battle_defeat_result` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Torch, rope, lantern | goods | Goods Merchant (21, 81, 117 pf) | light, climbing (source) | `shop_goods` |
| Hand axe, long sword, short sword, dagger | weapons | Foreign Trader | arms | `shop_foreign` |
| Pure Gold, Mandragora, Nikel, Choleric/Sanguine/Melancholic Base | ingredients | pharmacists | alchemy | `shop_herbalist` |
| Cuirboulli, leather, short sword | armour, weapon | ryz's starting pack | worn after arming | `inventory_equipment`, `inventory_ryz_armed` |
| Plate, chainmail, military flail; club, brigandine | equipment | default characters | | `inventory_sheet_knight`, `inventory_sheet_gunther` |
| Noxious Aroma | potion | Hans's pack | a cloud that sickens: agility and fighting fall | `system_alchemical_distraction` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Gerard C's Noxious Aroma | Hans | Brimstone, 3 bases; low risk | sickening cloud | `system_alchemy_book` |
| al-Tamimi's Thunderbolt | Hans | Manganes, Orpiment, Aqua Regia, Choleric base; high risk | exploding vial | `system_formula_page`, `inventory_formulae` |
| St. Aidan and four more saints | Ebhard | divine favor | Aidan: woodwise, calms wild animals | `inventory_saints`, `system_saint_prayer` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| ryz, Gunther, Hans, Ebhard | the party | Schleswig | `menu_chargen_party`, `inventory_sheet_knight` |
| Pilgrims and their friar | travellers | road to Saint Mary's shrine | `dialogue_pilgrims`, `dialogue_escort_virtue` |
| A prelate of the Dom | clergy | Schleswig | `dialogue_dom_priest` |

## Open questions
Mines, castles, monasteries, raubritters and the supernatural opponents were not reached.
