# eye-of-the-beholder - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/eye-of-the-beholder`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** mouse first. Left click picks, places and presses; right click on a hand, book or holy symbol
  acts with it **(verified)**. The keyboard covers movement (keypad 7 8 9 / 4 5 6, cursor up), `c` Camp, `i`
  inventory, `p` inventory <-> info page, F1-F4 select a character, `g` take from the floor, Enter and cursor
  keys in lists **(verified)**. The launcher START.EXE is a DOS text screen answered with digits and `y`
  **(verified, `boot_launcher`)**. Esc skips the intro **(verified)**.
- **Layout:** 320x200. The Adventure screen keeps the same regions everywhere: 3-D view top left (176x120),
  four portrait boxes top right (two hands and an HP bar each), movement arrows and compass bottom left, a
  three-line message area at the bottom, CAMP at the bottom right **(verified, `hud_adventure`)**. Camp menus,
  the spell menu and the equipment screen replace the view or the portraits but keep the rest **(verified,
  `menu_camp`, `inventory_ryz`)**.
- **Text:** a small bitmap font, capitals in the message area; menu titles cyan, the item under the pointer
  red; level-up and turn-undead messages in colour (magenta, red) **(verified, `system_levelup`,
  `battle_zombie`)**.
- **Feedback:** every action prints a line ("Rock taken.", "CUBI casts Magic Missile.", "You can't go that
  way."); damage numbers appear on the attacked portrait, the attacker's own hits and misses on his hand
  **(verified, `battle_kobold_attack`, `battle_hit`, `battle_zombie_hit`)**. Irreversible actions ask "Are you
  sure...?" (Save, Quit) **(verified, `save_prompt`, `system_quit_prompt`)**. Saving gives no "saved"
  message **(verified)**.
- **State visibility:** HP bars always; food only on the equipment screen; spells left only in the spell menu;
  experience and level only on the info page **(verified)**. Facing on the compass; no position, no map.
- **Help and onboarding:** none in the game; the rulebook and reference card **(source)**.

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Launcher: graphics, sound, mouse | prompt | power-on -> intro | hardware set-up | text questions | digits, y/n | - | `boot_launcher`, `boot_launcher_mouse` | |
| Intro logos | transition | launcher -> intro story | credits | Westwood, SSI, AD&D | Esc | - | `boot_westwood`, `boot_ssi`, `boot_add` | |
| Intro title and story | transition | -> title menu | story set-up | the lords, the crystal ball, the throne room | Esc skips | - | `title_intro`, `cutscene_lords`, `cutscene_champions`, `cutscene_master`, `cutscene_solution`, `cutscene_throne` | |
| Title menu | menu | intro -> load / Character Generation / DOS | start | three lines | cursor+Enter, click | - | `title_menu` | |
| Character Generation | screen | title -> Adventure screen (PLAY) | make four characters | four boxes, a text panel | click a box | - | `menu_chargen`, `system_party_done` | |
| Race, class, alignment lists | list | box -> next list | choose | the allowed choices only | cursor+Enter, click; BACK | - | `system_race`, `system_class`, `system_alignment` | **Observation:** only legal classes and alignments are offered, so no error messages are needed |
| Faces and abilities | screen | alignment -> name | portrait, rolls | faces row, abilities, AC, HP, LVL; Reroll Modify Faces Keep | click | - | `system_faces`, `system_faces_more` | |
| Modify | screen | Modify -> abilities | set abilities by hand | + - OK on the selected ability | click | - | `system_modify` | |
| Adventure screen | screen | PLAY, Load -> everything | play | view, portraits, arrows, compass, messages, CAMP | all | messages | `hud_adventure`, `gameplay_first_view` | |
| 3-D view | hud element | - | the world | walls, doors, monsters, items on the floor | clicks on items, walls; throw | - | `env_l1_corridor_east`, `item_rock_taken`, `item_rock_thrown` | |
| Portrait box | hud element | - | a character | name, face, two hands, HP bar; damage splash; grey when unconscious, skull when dead | click (inventory), right-click hands | - | `battle_kobold_attack`, `battle_knocked_out`, `battle_dead` | |
| Message area | message | - | log | three lines, newest at the bottom | - | - | `battle_magic_missile` | |
| Spell menu | menu | right-click book/symbol -> cast | choose a spell | level tabs 1ST-5TH, memorized spells, ABORT SPELL | click | target prompt for healing | `battle_spell_menu`, `battle_cleric_menu`, `battle_cure_target`, `battle_cure_done` | |
| Equipment screen | screen | portrait / `i` -> info page | items | name, HP and FOOD bars, body slots, backpack, arrows to the next character | click to take and place | - | `inventory_ryz`, `inventory_condi`, `inventory_cubi`, `inventory_premade` | |
| Item on the pointer | hud element | backpack, floor -> body slot, backpack, floor, throw | carry one item | the item's icon replaces the arrow; "<item> taken." in the message area | click to place, drop or throw | - | `item_backpack_take`, `item_on_pointer`, `item_picked_up`, `item_backpack_put` | **Observation:** one item at a time; the pointer carries it between the equipment screen and the 3-D view |
| Character info page | screen | `p` / button | statistics | class, alignment, race, six abilities, AC, EXP and level per class | arrows, `p` | - | `inventory_ryz_info`, `inventory_ebo_info`, `inventory_cubi_info`, `inventory_levelup` | |
| Camp menu | menu | `c`, CAMP -> submenus | rest, spells, options | seven buttons | click | - | `menu_camp` | |
| Memorize / Pray | screen | Camp | pick spells | level buttons, spells with counts, "n of m Remaining", Clear, Exit | click | - | `system_memorize`, `system_pray_pick`, `system_pray` | |
| Rest | message | Camp | heal, regain spells | "Resting party." then "All characters are fully rested." | - | - | `system_rest` | |
| Scribe Scrolls | message | Camp | copy scrolls | "You don't have any scrolls to be scribed." | - | - | `system_scribe` | |
| Preferences | menu | Camp | toggles | Tunes, Sounds, Bar Graphs, Mouse ON/OFF | click toggles | label changes | `options_prefs`, `options_tunes_off` | |
| Game Options | menu | Camp | files | Load, Save, Drop Character, Quit Game | click | - | `menu_game_options` | |
| Save / Quit confirm | prompt | Game Options | confirm | "Are you sure you wish to SAVE the game?" / "...exit the game?" Yes No | click | - | `save_prompt`, `system_quit_prompt` | |
| Drop Character refusal | message | Game Options | - | "You cannot have less than four characters." | - | refusal | `system_drop_prompt` | |
| Level-up message | message | a kill | progress | "RYZ has gained a level of experience." in magenta | - | - | `system_levelup` | |
| Game over | screen | all down | end | defeat text in the lower half | key | - | `gameover_defeat` | |
| Pre-generated party | screen | title > Load (shipped save) | ready party | ALLABAR, ARIEL, VALANAW, TENMIYANA | - | - | `extra_premade` | |

## 3. Screen flow
Power-on -> launcher (graphics, sound, mouse) -> intro (Esc) -> title menu -> Character Generation (box ->
race -> class -> alignment -> face -> Reroll/Modify/Faces/Keep -> name; four times; PLAY) -> Adventure screen
<-> Camp (Rest, Memorize, Pray, Scribe, Preferences, Game Options (Load, Save, Drop, Quit), Exit) <->
equipment screen <-> info page; spell menu in place of the arrows; game over -> title.

The `start` set walks this flow in order: `01_launcher_graphics`, `02_launcher_sound`, `03_launcher_mouse`,
`04_intro_westwood`, `05_intro_ssi`, `06_intro_add`, `07_intro_title`, `08_intro_lords`,
`09_intro_champions`, `10_intro_master`, `11_intro_solution`, `12_intro_throne`, `13_intro_commission`,
`14_intro_ring`, `15_intro_city`, `16_intro_gate`, `17_intro_trap`, `18_intro_cavein`, `19_title_menu`,
`20_chargen`, `21_race`, `22_class`, `23_alignment`, `24_faces`, `25_face_chosen`, `26_reroll`, `27_name`,
`28_ryz_done`, `29_condi_class`, `30_condi_done`, `31_ebo_class`, `32_party_done`, `33_first_view`,
`34_camp`, `35_memorize`, `36_pray_pick`, `37_pray`, `38_rest`, `39_game_options`, `40_save_prompt`,
`41_saved` **(verified)**.

## 4. Elements in detail
Adventure screen (`hud_adventure`): view 0-176 x 0-120; portraits at x 180-320, two rows of two (front rank on
top); each box: name, face, hand 1 and hand 2 icons (weapon, spell book, holy symbol), an HP bar; movement
arrows at the bottom left (turn left, forward, turn right / step left, back, step right); the compass shows
the facing letter; three message lines; CAMP **(verified)**.

## Open questions
- Keyboard spell casting (1-5, `<` `>` from the reference card) not tried; `m` and `u` did nothing.
