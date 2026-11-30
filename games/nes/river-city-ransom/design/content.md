# River City Ransom - content (variety lens)

What the game is filled with: its places, opponents, things and people, as a reasonable variety. The rules
behind the content are in [systems.md](systems.md), the screens in [interface.md](interface.md); the same shots
appear there, overlap is intended. Notation: [README.md](README.md).
Check: `python3 tools/lenses.py nes/river-city-ransom`. Shots by id; (start) = the `start` set.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 35 areas (00-22), about 20 distinct looks (verified: all entered) | 27 plain views | playbook Game structure |
| Opponents | gang members of about nine gangs; 15 named bosses in the text (verified: ROM text) | 2 gangs, 4 bosses | - |
| Items | food and drink in 11 shops, 13 books (verified: shop lists) | 12 shops | - |
| Equipment | none: there is nothing to wear; street weapons only | sticks | - |
| Abilities | 6 techniques (verified: book names) | on sale in three book stores | [README.md](README.md) |
| People | Alex, Ryan, Cyndi, Roxy, Slick/Simon, shopkeepers (verified) | Roxy, Cyndi, shopkeepers | - |

## 2. Environments

| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| School street | Cross Town High (00) | school clock, wall and gate | `env_crosstown`, `06_crosstown` (start) |
| Residential streets | Sticksville (01, 03) | trash pick-up wall, houses; trees and a U.S. Mail box | `env_sticksville`, `env_sticksville_mailbox` |
| Park | Sherman Park (04) | red earth, bench, toilet block | `env_sherman_park` |
| Building site | Sticksville girder (05) | MEN AT WORK fence, a red girder over a pit | `env_girder`, `boss_moose` |
| Malls | Grotto (02), Waterfront (06), Flatirons (11-12), Oak Hill (18-19) | awnings in red, green and white, shop doors | `mall_grotto`, `14_grotto_mall` (start), `env_waterfront_mall`, `env_flatirons_mall`, `env_oak_hill_mall` |
| Bridge and riverside | Capitol Avenue Bridge (07), below it (08) | railings over the river; lawn, stairs, booths | `dialogue_roxy`, `boss_benny_intro` |
| Downtown roads | 09, 0A, 10, 13 | trees, brick wall and hedge, an empty lot with pipes, a construction fence | `env_downtown_trees`, `env_brick_wall`, `env_field`, `env_construction` |
| Warehouse | W.S.L. Co. (0B-0C) | purple interior with crates; the front | `env_warehouse_inside`, `env_warehouse` |
| Tunnel | Armstrong Thru-way (0D-0F) | dark tunnel road; the tunnel mouth | `env_thruway`, `env_thruway_exit` |
| Factory | Vacant 3rd Wheel Factory (14-17) | olive and teal floors on levels, drops, vines | `env_factory_yard`, `env_factory_floors`, `env_factory_ledge`, `env_factory_back` |
| Suburb | Burb Village (1A-1B) | Health Club front | `env_burb_village` |
| High school | River City High (1D-22) | gym, green-floored halls, classroom, rooftop | `env_rch_gym`, `env_rch_hall`, `env_rch_hall_doors`, `env_rooftop`, `ending_cyndi` |

## 3. Opponents

| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Generic Dudes (Ralph and others) | Cross Town High | blue shirts, sticks | come in pairs, swing sticks, grab | `fight_generic_dudes`, `08_gang`, `10_ralph` (start) |
| Frat Guys | Sticksville | - | turf of area 01 | `13_sticksville` (start), `barf_message` |
| Moose (boss) | girder, Sticksville | big student | blocks the girder: "Hold it! Rocko says punks can't pass" | `boss_moose` |
| Benny (boss, with Clyde) | below the bridge | stick | taunts, fights, "I'm exhausted and all punched out." | `boss_benny_intro`, `boss_benny_fight`, `boss_benny_down`, `boss_benny_beaten` |
| Mojo (boss) | downtown lot | - | beaten: "Look for THOR in the factory's back room." | `boss_mojo_beaten` |
| Turk (boss, Zombies) | tunnel mouth | - | "I'm a Zombie too and you're a dead man!" | `boss_turk`, `boss_turk_fight` |
| Randy and Andy, the Dragon Twins (bosses) | RC High top floor (area 20) | two alike brawlers | jump kicks; "We are the infamous Dragon Twins." | `boss_twins_intro`, `boss_twins_fight`, `boss_twins_beaten`, `boss_twins_andy` |
| Simon (final boss) | rooftop (22) | stick, jump kicks | "Long time no see ALEX. Remember me?"; beaten: "My evil power is gone!" | `boss_simon_intro`, `boss_simon_fight`, `boss_simon_beaten` |
| Rocko, Blade, Thor, Ivan, Otis, Tex | later areas (ROM text) | - | not met in this run | none: their prerequisite bosses were not worked out (see Open questions) |

## 4. Items and equipment

| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Coffee .95 | drink | Rise & Shine Cafe | Will Power +2, Stamina (max) +4 (verified) | `17_drank`, `18_will_power`, `19_stamina` (start), `shop_cafe` |
| Donut .80 to Croissant 1.00 | bakery | Metro Bakery | eaten at once or carried (verified: Donut in Belongings) | `shop_bakery_menu`, `shop_buy_confirm`, `shop_bought`, `system_eat_donut` |
| Sushi: Egg 2.25 to Prawn 6.00 | food | Sushi Bar | sub-menu of the shop | `shop_sushi`, `shop_sushi_menu` |
| Salad Paris 2.35 to Veal Walle 36.00 | restaurant | Chez Walle's | - | `shop_chez_walles` |
| Chicken, Beverages, Fixin's | food | Hack's Chicken Shack | sub-menus | `shop_chicken` |
| Sauna 3.50 | service | Pop's Health Club | "ALEX was very uptight and the sauna was so relaxing." | `shop_sauna`, `system_sauna` |
| Scandal Rag 4.50 to Indian Lore 28.75 | books | Waterfront Books | raise values; Comic Times: Weapon +2 (verified) | `shop_books_waterfront`, `system_read_book`, `system_book_effect` |
| Technique books 26.95 to 78.25 | books | Flatirons Books, Oak Hill Book Store, Read All About IT | teach a technique | `shop_books_flatirons`, `shop_book_bought`, `shop_books_oak_hill`, `shop_read_all` |
| Stick | street weapon | dropped by Generic Dudes | swung with A, thrown with B | `weapon_pickup`, `weapon_throw`, `technique_grand_slam` |
| Crate | street weapon | lies by the brick wall downtown (area 0A) | lifted overhead, swung with A, thrown with B | `weapon_crate_pickup`, `weapon_crate_swing`, `weapon_crate_throw` |

## 5. Abilities

| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Stone Hands, Dragon Feet, Grand Slam, Acro Circus, Javelin Man, Fatal Steps | Alex (and Ryan) | 26.95-78.25 per book | special attacks (source: manual) | `inventory_belongings` (the six books), `shop_books_oak_hill`, `technique_stone_hands`, `technique_dragon_feet`, `technique_acro_circus` |

## 6. Characters and people

| Who | Role | Where | Shots |
|---|---|---|---|
| Alex | player 1 hero | everywhere | `start_crosstown` |
| Ryan | player 2 hero (2P mode) | mode select, second columns of Status and Belongings | `menu_mode`, `inventory_status` |
| Shin | name given by the hidden password | Status | `extra_mshin_status` |
| Roxy | Slick's girl, gives leads | Capitol Avenue Bridge | `dialogue_roxy` |
| Cyndi | the hostage | River City High classroom | `ending_cyndi`, `ending_ciao` |
| Slick / Simon | the villain: signs the letter as Slick, fought on the roof as Simon | rooftop | `cutscene_letter`, `ending_simon` |
| Staff | credits | staff roll | `credits_programmer`, `credits_director`, `ending_the_end` |
| Shopkeepers | one picture per shop | malls | `shop_chicken`, `shop_sauna` |

## Open questions
- Six bosses not met; street weapons other than sticks and crates (a chain lies in area 1B but students kept Alex from it; trash cans, rocks, tires).
