# Little Samson - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/little-samson`.
Shots are named by id (set `main` unless a `start` id is given).

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** NES pad. Menus: Up/Down move a small cursor, Start confirms; A does not confirm on the stage select
  (it only spins the hand) **(verified)**. Password grid: D-pad moves, A enters a symbol, B deletes **(code)**,
  Start checks **(verified)**. In play: A jump, B attack, Start the switch screen (also a pause); Select does
  nothing **(verified)**.
- **Layout:** full-screen play view with no status strip: the hero's life bar floats top left, a boss's bar top
  right **(verified: `hud_boss_bars`)**. Menus are drawn on the title logo or inside ornate frames (blue for
  passwords, red for game over) **(verified)**.
- **Text:** capitals only, white on black, very few words: PUSH START BUTTON, START / PASSWORD, EASY / NORMAL,
  PASSWORD PRESS START, GAME OVER, CONTINUE / END **(verified)**. No dialogue anywhere seen; the story is told
  in wordless scenes **(verified: intro, `start` `21_castle_dusk`, `22_meets_samson`)**.
- **Feedback:** a hit makes the hero blink; bars shrink by segments; a boss's bar fills up segment by segment when
  the fight begins **(verified)**.
- **State visibility:** only the active hero's life is always visible; the other heroes' life and the lives
  count need the switch screen **(verified: `system_switch_menu`)**. **Observation:** lives are never on the
  play screen, so a player learns them only by pausing.
- **Help and onboarding:** none on screen; each opening stage introduces one hero alone **(verified: `start` set)**.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Logo / title | screen | power-on -> intro, Start -> title menu | identity | logo, Taito / Takeru 1992, licence; PUSH START BUTTON blinks | Start | | `boot_logo`, `title_screen`, `start` `01_power_on`, `05_title` | |
| Intro | transition | logo (idle) -> logo | story set-up | mountain with a falling light, throne room, the green warlord at the castle | Start skips | | `intro_mountain`, `intro_throne`, `intro_field`, `start` `02_intro_mountain`, `03_intro_throne`, `04_intro_field` | wordless |
| Title menu | menu | title -> difficulty or password | new game or continue | START / PASSWORD with a cursor | Up/Down, Start | | `menu_title`, `start` `06_menu` | |
| Difficulty | menu | START -> stage select | choose EASY / NORMAL | two lines on the logo | Up/Down, Start | | `menu_difficulty`, `start` `07_difficulty`, `08_normal` | |
| Stage select | menu | difficulty, stage clear -> opening stage | pick an opening stage | four stage pictures in frames, a hand pointer, brick wall | Up/Down, Start | the chosen picture is framed in colour | `map_stage_select`, `map_stage_select_ko`, `start` `09_stage_select`, `10_choose_kikira`, `23_stage_select_again` | pictures, no names |
| Password entry | prompt | PASSWORD -> stage | resume | 4 slots on top, 32 symbols in a 4x8 grid, cursor | D-pad, A, B, Start | | `save_password_empty`, `save_password_entry` | |
| Password shown | message | boss beaten -> next stage | record progress | the 4 symbols, PASSWORD PRESS START | Start | | `save_password_shown` | |
| Play view | screen | stage start -> boss | the game | stage, hero, enemies, life bar(s) | A, B, D-pad, Start | blink on hit | `env_samson_start`, `env_l07`, `gameplay_l11_run`, `start` `11_kikira_start` | |
| Hero life bar | hud element | always in play | active hero's life | vertical stack of segments, top left | | shrinks by 2-point segments | `hud_boss_bars`, `env_l0c` | |
| Boss life bar | hud element | boss fight | boss's life | vertical stack(s), top right; a second column for a second form | | fills at start, shrinks on hits | `hud_boss_bars`, `boss_l1a_beast` | |
| Switch screen | menu | Start in play -> play | change hero, see all bars | four bars labelled L D G M (the active label blinks), P=lives, play view darkened with four white corner dots | Left/Right, Start | the chosen hero appears in place | `system_switch_menu`, `system_switch_kikira`, `system_switch_gamm`, `system_switch_ko` | **Observation:** letters, not names (L = Little Samson, D = dragon, G = golem, M = mouse) |
| Stage clear scene | transition | opening stage end -> stage select | story beat | castle at dusk, then the new hero meeting Samson | none | | `start` `21_castle_dusk`, `22_meets_samson` | |
| Skull castle scene | transition | password JR6P / after level 11 -> level 12 | story beat | the skull castle rising in a purple sky | none | | `cutscene_skull_castle` | |
| Game over | message | last life lost -> continue | failure | GAME OVER in a red frame | none (timed) | | `gameover_screen` | |
| Continue | menu | game over -> stage or title | retry | CONTINUE / END | Up/Down, Start | | `gameover_continue` | |

## 3. Screen flow
```
power-on -> logo -> intro (loops) --Start--> title (PUSH START BUTTON)
title --Start--> START / PASSWORD
  START -> EASY / NORMAL -> stage select -> opening stage -> clear scene -> stage select ... (four times)
     -> later stages -> boss -> password shown -> next stage ... -> final hall
  PASSWORD -> password entry -> stage of that password (all heroes, 3 lives)
play --Start--> switch screen --Start--> play
last life lost -> GAME OVER -> CONTINUE / END
```

## 4. Elements in detail
- **Play view** (`env_l0b`): the whole 256x240 picture is the stage. Top left: the active hero's life bar, a
  column of orange segments (one per 2 points). When a boss is near, its bar appears at the top right and fills
  up (`hud_boss_bars`); bosses with a second form show a second column (`boss_l1a_beast`). Nothing else is drawn:
  no score, no timer, no lives.
- **Switch screen** (`system_switch_menu`): the play view darkens; four bars side by side with L D G M under them,
  the active hero's letter blinking; P=03 below; four white dots mark the frame corners. Left/Right moves the
  blink, Start returns with the chosen hero (`system_switch_gamm`).

## Open questions
- Whether a hero whose bar is empty can be chosen on the switch screen.
- The ending and credits screens (not reached).
