# Populous (DOS) - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py populous`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact. Shot files: `M:` = `../shots/main/`, `S:` = `../shots/start/`.

## 1. Conventions
- **Input:** mouse first: left button raises land and presses buttons, right button lowers land; every power and
  view also has a key (`q` `s` `k` `v` `f` `w` `p`, F1-F8 views, `g` Game Setup, `b`/shift+`b` options) **(verified,
  playbook Controls)**. Dialog check boxes are clicked; OK / CANCEL buttons at the bottom of each dialog
  **(verified)**. Text fields (deity name, world name, file name) take typed text ended by Enter or a button
  **(verified)**.
- **Layout:** 320x200. The play screen is fixed: Book of Worlds top left, the manna bar running diagonally top
  right, the shield top right, the close-up map in the centre, the icon panel bottom left, game-control icons
  bottom right **(verified, M: populous_dos_eu_hud_hud_play_screen.png)**. Every menu is a brown panel with a grey
  bevelled frame drawn over the play screen **(verified)**.
- **Text:** one capital-only bitmap font in orange on brown, the selected field in a grey bar; archaic wording
  ("Deity please type in thy name", "Well done mortal") **(verified, S: populous_dos_eu_02_menu_deity_name.start.png)**.
- **Feedback:** interventions answer at once on the close-up (land changes, rocks, water); the manna marker
  drops left **(verified)**. No confirmation is asked before a power, Surrender or Armageddon **(verified)**.
  **Observation:** Armageddon and Flood can end the game in one key with no warning (findings.md).
- **State visibility:** manna only as the marker position on the bar, never as a number; population only as the
  dots on the Book of Worlds; numbers appear only in the end-of-world table **(verified)**.
- **Help and onboarding:** a Tutorial world (F1 on the title); everything else is in the manual and the
  reference card **(source)**.

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Title | screen | power-on -> name prompt | choose a mode | logo, both deities, credits, three buttons | F1 / F2 / F3 | - | M: populous_dos_eu_title_title_screen.png; S: populous_dos_eu_01_title_title_screen.start.png | EGA picture in a VGA game |
| Deity name | prompt | title -> shield check | player's name | input bar | text + Enter | - | M: populous_dos_eu_menu_menu_deity_name.png; S: populous_dos_eu_02_menu_deity_name.start.png, populous_dos_eu_03_menu_name_typed.start.png | - |
| Deity verification check | prompt | name -> World to Conquer / game | copy protection: the world name of a shield | shield picture, input bar | text + Enter | any answer is accepted in this release (verified) | M: populous_dos_eu_menu_menu_shield_check.png; S: populous_dos_eu_04_menu_shield_check.start.png | - |
| World to Conquer | menu | shield check / NEW GAME / conquered message -> play | show the world's rules; type another world name | name, battle number, landscape, his reactions and rating, building rule, swamps, water, population and powers YOU / HIM | START GAME, NEW GAME + name | unknown name: "NO SUCH WORLD" (scout) | M: populous_dos_eu_menu_menu_world_to_conquer.png, populous_dos_eu_menu_menu_world_hurtoutord.png, populous_dos_eu_menu_menu_world_desert.png; S: populous_dos_eu_05_menu_world_genesis.start.png | the whole difficulty of a world on one page |
| Play screen | screen | START GAME -> menus, end tables | the game | section 4 | mouse, keys | - | M: populous_dos_eu_hud_hud_play_screen.png, populous_dos_eu_gameplay_gameplay_genesis_start.png; S: populous_dos_eu_06_gameplay_first_control.start.png | - |
| Game Setup | menu | `g` -> options, save, load, end | players, mode, side, control, game type; sub-actions | two columns of check boxes, six actions | click, OK / CANCEL | - | M: populous_dos_eu_menu_menu_game_setup.png; S: populous_dos_eu_15_menu_game_setup.start.png | - |
| Options for Evil / Good | menu | `b` / shift+`b` -> play | which powers each side may use, aggression, rate | nine check boxes, two sliders | click | - | M: populous_dos_eu_options_options_evil.png, populous_dos_eu_options_options_good.png | Armageddon is off unless ticked here |
| Set Game Options | menu | Game Setup > Game Options -> Game Setup | world rules in custom games | water, swamps, can build, build up and down, build near towns | click | - | M: populous_dos_eu_options_options_game.png | - |
| Save Game / Load Game | prompt | Game Setup -> play | file dialog | drive list A-L, folder, file name | click, text | - | M: populous_dos_eu_save_save_dialog.png, populous_dos_eu_save_load_dialog.png; S: populous_dos_eu_16_save_save_dialog.start.png, populous_dos_eu_17_save_save_name.start.png | the FILE NAME field needs a click before typing (verified) |
| Game Won / Game Lost | message | end of a world -> NEW GAME / TRY IT AGAIN | result | battles won, knights, towns, castles for YOU and HIM, score | button | - | M: populous_dos_eu_ending_ending_game_won.png, populous_dos_eu_ending_ending_custom_won.png, populous_dos_eu_gameover_gameover_surrender.png, populous_dos_eu_gameover_gameover_flood.png, populous_dos_eu_gameover_gameover_armageddon.png | - |
| Conquered message | message | Game Won (Conquest) -> World to Conquer | announce the next world | the Evil deity's face, "Well done mortal you conquered Genesis now battle at Hurtoutord" | CONTINUE | - | M: populous_dos_eu_ending_ending_conquered.png | the only full-screen picture after the title |
| Paint Map | screen | Game Setup > Paint Map (custom only) -> play | edit the world | the play screen, landscape set changed by `=` | keys F1-F9, `=` `-` | from Conquest the option does nothing (verified) | M: populous_dos_eu_gameplay_env_paint_grass.png and the other env_paint shots | - |

## 3. Screen flow
```
power-on -> DOS prompt (route TITLE) -> Title
Title -F1-> name -> shield -> Tutorial world
Title -F2-> name -> shield -> World to Conquer -START GAME-> Play
                                     ^ NEW GAME + name      |
Title -F3-> name -> shield -> Custom Play                    |
Play -g-> Game Setup -> Game Options | Save | Load | Next map | Restart | Surrender -> Game Lost
Play -b / shift+b-> Options for Evil / Good
Play -> (one side wiped out) -> Game Won -> Conquered message -> World to Conquer (next world)
                             -> Game Lost -> TRY IT AGAIN
```

## 4. Elements in detail (play screen)
- **Book of Worlds** (top left): the whole 64x64 world in miniature; land colour by landscape, people as dots;
  a click moves the close-up there **(verified, S: populous_dos_eu_11_map_book_view.start.png)**.
- **Manna bar** (top, diagonal): eight icons, raise land to armageddon; a marker slides right as manna grows
  **(source; marker movement verified by RAM pokes)**.
- **Shield** (top right): four quarters; shows the followed walker or settlement (leader, weapons, strength bars)
  **(verified that it changes with F6/F8; meaning of the quarters: source)**.
- **Close-up map** (centre): 8x8 squares in isometric view, the only place where land is shaped and powers act
  **(verified)**.
- **Icon panel** (bottom left): powers (volcano, earthquake, knight, papal magnet ...), scroll arrows, raise /
  lower, query `?`, behaviour icons **(verified by click for three powers; rest source)**.
- **Game-control icons** (bottom right): FX, music, pause (zz), balance (options), message **(source)**.

## Open questions
- Exact click areas of the behaviour, zoom and control icons; what the shield quarters show for a settlement.
