# River City Ransom - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. The same shots
also appear in [interface.md](interface.md), which looks at the screens themselves, and in
[content.md](content.md), which shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/river-city-ransom`.
Shots are named by id: `main` set unless marked (start) for the `start` set (`../shots/start/`).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Alex walks east through a chain of side-view city screens, each the turf of a named student gang (verified:
area banners in `13_sticksville` (start)). Gang members come at him in twos; he punches, kicks, jumps, picks up
their dropped weapons and throws them, and each beaten student leaves coins (verified: `08_gang`, `09_fight`,
`10_ralph` (start), `weapon_pickup`, `weapon_throw`). The money buys food and books in malls; food and books
raise the status values and books teach techniques, so the next gangs and bosses fall faster (verified:
`17_drank`, `18_will_power`, `19_stamina` (start), `system_book_effect`). Gang bosses guard the way and give the
next lead when beaten (verified: `boss_mojo_beaten`). The loop ends at River City High with the rescue of
Cyndi and the fight with Slick (verified: `ending_cyndi`; Slick not reached here).

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Walk | eight directions on a band of depth; up/down changes depth (verified) | D-pad | - | playbook Controls | `06_crosstown` (start), `env_crosstown` | shown |
| Player verbs | Run | double-tap left or right (verified) | double-tap | - | playbook | `12_run` (start) | shown |
| Player verbs | Punch, kick | A punches, B kicks the way Alex faces (verified) | A, B | - | - | `09_fight` (start), `boss_benny_fight`, `boss_turk_fight` | shown |
| Player verbs | Jump | A+B; with a direction a forward jump; needed to climb ledges between areas (verified) | A+B | - | playbook (`LEDGE`) | none: the jump frames of the ledge are mid-transition (black) | described |
| Player verbs | Pick up and throw a weapon | standing on a dropped weapon, A or B picks it up; A swings it, B throws it (verified) | A, B | - | - | `weapon_pickup`, `weapon_throw`, `11_second` (start), `weapon_crate_pickup`, `weapon_crate_swing`, `weapon_crate_throw` | shown |
| Player verbs | Shop | walk up into an open shop door; list, Yes/No, B leaves (verified) | Up, A, B | - | interface.md | `15_cafe`, `16_confirm`, `20_anything_else` (start), `shop_book_bought` | shown |
| Player verbs | Pause menu | Start: Belongings, Password, Level, Status, Help (verified) | Start | - | interface.md | `22_pause` (start), `menu_pause` | shown |
| Characters and progression | Status values | Punch, Kick, Weapon, Throwing, Agility, Defense, Strength, Will Power 0-63; Stamina and Max Power to 127; new game 15 each, 63/63 (verified) | - | new game 15 / 63 | [README.md](README.md) | `23_status` (start), `inventory_status`, `extra_mshin_status` | shown |
| Characters and progression | Growth by eating | each food raises named values: Coffee gives "WILL POWER 2 Up." and "STAMINA 4 Up." (Max Power 62 -> 66) (verified) | buy in a shop | Coffee .95 | - | `17_drank`, `18_will_power`, `19_stamina` (start) | shown |
| Characters and progression | Growth by reading | books raise a value when read from Belongings: Comic Times "WEAPON 2 Up." (verified) | Belongings, USE | Comic Times 6.50 | - | `system_read_book`, `system_book_effect` | shown |
| Characters and progression | Techniques | six techniques, each from a book of its name (Stone Hands, Dragon Feet, Grand Slam, Acro Circus, Javelin Man, Fatal Steps) (verified: books on sale, learned by reading in the scout) | read the book | 26.95-78.25 | [README.md](README.md) | `shop_books_flatirons`, `shop_books_oak_hill`, `shop_read_all`, `inventory_belongings` | shown |
| Characters and progression | Recovery | food eaten in a shop or later from Belongings; the sauna calms (verified: "ALEX ate the Donut.", sauna message) | USE, shop | Sauna 3.50 | - | `system_eat_donut`, `system_sauna` | shown |
| Resources and economy | Money | beaten students drop coins worth cents to dollars; the first Generic Dude gave $0.50 (verified: $20.00 -> $20.50); cap $999.99 (source) | walk over coins | $20.00 at start | - | `07_money` (start), `hud_money` | shown |
| Resources and economy | Shops and prices | malls hold cafes, bakeries, sushi, restaurants, book stores, a chicken shack, a sauna; prices .80 to 78.25 (verified) | - | see content.md | content.md | `shop_bakery_menu`, `shop_chez_walles`, `shop_sushi_menu`, `shop_chicken` | shown |
| Conflict | Real-time brawling | students grab, swing sticks and knock Alex down; Stamina is the health bar (verified) | - | - | - | `fight_generic_dudes`, `boss_benny_down` | shown |
| Conflict | Last words | a beaten student says a short line before he goes ("BARF!", "This blows my day.") (verified) | - | - | - | `barf_message`, `10_ralph` (start) | shown |
| Opponents | Gangs | each area belongs to one gang (Generic Dudes, Frat Guys, Home Boys ...), two on screen at a time (verified: banner, RAM slots) | - | 2 enemy slots | content.md | `08_gang` (start), `env_sticksville` | shown |
| Opponents | Bosses | named bosses guard places and speak before and after the fight; beaten ones do not return (verified: Moose, Benny, Mojo, Turk; RAM progress bits) | - | - | content.md | `boss_moose`, `boss_benny_intro`, `boss_benny_beaten`, `boss_turk`, `boss_twins_intro`, `boss_twins_fight`, `boss_simon_fight` | shown |
| Items and equipment | Belongings | eight slots of carried food and books, used from the pause menu (verified) | Belongings | 8 slots | - | `inventory_belongings_items`, `menu_belonging_use`, `24_belongings` (start) | shown |
| Items and equipment | Weapons on the street | sticks (and chains, rocks, trash cans, tires: source) dropped by students or lying around (verified: sticks) | A, B | - | - | `weapon_pickup` | shown |
| Abilities and magic | Stone Hands | a punch becomes a flurry of punches (own animation), punch damage counted on Punch (verified: state compare with the technique bit off/on; code bank 8 $897A) | A | - | playbook Techniques | `technique_stone_hands` | shown |
| Abilities and magic | Dragon Feet | a kick becomes rapid kicks (own animation) (verified) | B | - | playbook | `technique_dragon_feet` | shown |
| Abilities and magic | Grand Slam | a weapon swing becomes a wide arc (own animation), damage counted on Weapon (verified) | A with a weapon | - | playbook | `technique_grand_slam` | shown |
| Abilities and magic | Acro Circus | punches and kicks in a jump hit harder, and Alex turns over in the air (RAM/code: in-air attack power, flip flag) | A+B, then A or B | - | playbook | `technique_acro_circus` | shown |
| Abilities and magic | Javelin Man | changes how a thrown object of one kind flies; a thrown stick looked the same with and without it (code: bank 13 $A94D; verified: identical frames) | B | - | playbook | none: the object kind it acts on was not found | described |
| Abilities and magic | Fatal Steps | acts when Alex is on a knocked-down student (code: bank 14 $92D2); not caught on screen | - | - | playbook | none: no knocked-down student with Stamina left was reached | described |
| World and navigation | Linked areas | 35 areas from Cross Town High to the River City High rooftop, joined at their edges; some exits need a ledge jump (verified: all 35 entered) | walk | 35 areas | playbook Game structure | `env_girder`, `env_thruway`, `env_rooftop` | shown |
| World and navigation | Malls | four malls (Grotto, Waterfront, Flatirons, Oak Hill) plus Burb Village; shops behind doors (verified) | Up | - | content.md | `14_grotto_mall` (start), `env_waterfront_mall`, `env_flatirons_mall`, `env_oak_hill_mall` | shown |
| Goals and gating | Leads | bosses and Roxy tell where to go next ("Look for THOR in the factory's back room.") (verified) | - | - | - | `boss_mojo_beaten`, `dialogue_roxy` | shown |
| Goals and gating | Final boss and ending | Simon on the rooftop appears only after the Dragon Twins are beaten; beating him ends the game: "Thanks to ALEX & RYAN that was the end of evil Simon!", staff roll, THE END (verified) | - | - | playbook Bosses | `boss_simon_intro`, `boss_simon_beaten`, `ending_simon`, `credits_programmer`, `credits_director`, `ending_the_end` | shown |
| Goals and gating | Boss order | a boss spawns only when the bosses it depends on are beaten (code: bank 9 $B717; verified for Simon after the Twins) | - | - | playbook Bosses | `boss_twins_beaten` | shown |
| Goals and gating | Rescue | Cyndi is held on the top floor of River City High; Slick waits on the roof (verified: text, classroom) | - | - | - | `ending_cyndi`, `ending_ciao`, `04_letter` (start) | shown |
| Chance | Gang behaviour | which student attacks and when follows frame timing (inferred: routes with different waits meet different fights) | - | - | - | none: chance has no screen of its own | described |
| Failure and recovery | Knock-out | Stamina 0 or a fall from the girder: "ALEX has lost all of his power.", half the money lost, back to the last mall (verified: $612.45 -> $306.20) | - | half the money | - | `gameover_ko` | shown |
| Saving and sessions | Password | a 33-character password per player in the pause menu keeps values, money, belongings, techniques and bosses beaten, not the place (verified) | grid entry | 33 characters | playbook Shortcuts | `save_password`, `27_password` (start), `extra_mshin_status`, `save_wrong_password` | shown |
| Pacing and difficulty | Skill level and message speed | Novice/Advanced and Slow/Normal/Fast, before play and from the pause menu (verified) | Level | - | - | `options_speed_level` | shown |
| Pacing and difficulty | Early danger | a fresh Alex (values 15) loses most of his Stamina to two Generic Dudes; running away is safer (verified: fight bot, Stamina 63 -> 6) | - | - | - | `09_fight` (start) | shown |

## 3. How the systems feed each other
- Fights -> coins -> shops -> food and books -> higher values and techniques -> easier fights and bosses.
- Bosses -> progress (beaten bosses stay beaten, kept in the password) -> leads to the next area.
- Knock-out -> half the money -> back to a mall (shops at hand to recover).

## Open questions
- Javelin Man and Fatal Steps on screen.
- Thor, Blade, Rocko, Ivan, Otis and Tex not met (their prerequisite bits not worked out).
- Exact damage formula (values vs. hits) not measured.
