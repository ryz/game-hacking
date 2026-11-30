# sweet-home - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/sweet-home`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** Famicom pad. A opens the field menu and confirms, B shows the HP list in the field (verified,
  `hud_hp_list`), Start pauses (verified, `menu_pause`), Select does nothing seen (verified). The cursor is a dot
  (●) moved with the D-pad; menus ignore presses for a few frames after they open (verified: routes need
  20-40 frames). No shortcuts. **Observation:** the dropped presses make the menus feel sluggish.
- **Layout:** field view fills the screen (room drawn in a frame, larger rooms scroll); windows with a white
  double border open over it: command menu top right, item list top left, messages bottom (verified,
  `menu_items`, `system_lighter_used`). Battles: picture on top, command window bottom left, HP of all five bottom
  right (verified, `battle_menu`).
- **Text:** hiragana and katakana only, no kanji; the speaker's name sits on the top border of the message box
  (verified, `07_lady_mamiya`). Messages type out letter by letter and wait for A; battle messages advance by
  themselves (verified, `battle_fight`).
- **Feedback:** every tool use prints "Xを つかった。" (used X) and then the result or "しかし なにもおこらなかった。"
  (but nothing happened) (verified, `system_key_nothing`). Hits flash the screen red (verified, `system_hit_flash`).
  Irreversible actions ask twice (give up, verified via the playbook) or once (save, verified, `menu_save`).
- **State visibility:** HP of all five only on request (B) or in battle; prayer points only in the pray gauge;
  status conditions announced by a message (verified, `system_poisoned`). No map, no clock.
  **Observation:** the player must remember where each member was left; the CHANGE list does not say.
- **Help and onboarding:** the crew's own dialogue: Asuka explains frescoes in the intro, Kazuo says to look for
  another exit, Asuka hints at teaming up (verified, `06_enter`, `10_kazuo_exit`). The rest is in the manual.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Title | screen | power-on -> name prompt or saved game | start | logo, PRESS START, copyright 1989 ITE/Capcom | Start | | `title_screen`, `01_title` | static, no demo |
| Name prompt | prompt | title (new game) -> intro or keyboard | rename Kazuo | "かずお ぷれいやーの なまえを かえますか?" はい/いいえ over a hiragana keyboard | A, left/right | | `menu_name_prompt`, `02_name_prompt` | only Kazuo is asked |
| Intro | transition | name prompt -> entrance hall | story | van, narration boxes, door, Lady Mamiya, rubble | none (runs alone) | | `intro_van`, `intro_door`, `intro_lady_mamiya`, `intro_trapped`, `03_van` ... `10_kazuo_exit` | about 90 s, cannot be skipped |
| Field view | screen | intro, door, change | explore | the room, the members in it | D-pad, A, B, Start | | `env_entrance`, `env_fountain_room` | |
| HP list (たいりょく) | list | field B -> field | check health | name and HP of all five | B/A to close | | `hud_hp_list`, `12_hp_list` | |
| Pause (ストップ!) | message | field Start -> field | pause | small box | Start | | `menu_pause` | |
| Field menu | menu | field A -> sub-menus | all actions | こうたい CHANGE / どうぐ ITEMS / はなす TALK / なかま TEAM UP / しらべる LOOK / セーブ SAVE / ぎぶあっぷ GIVE UP | D-pad, A, B | | `menu_field`, `13_field_menu` | seven entries, one window |
| Change list | list | field menu -> field (other member) | switch character | the five names | A | the view jumps to that member's room | `menu_change`, `14_change_list`, `system_death_change` | first press moves two entries (verified) |
| Item list | list | field menu ITEMS -> use/trade | tools and items | owner on the border, tool, two item lines, separator, weapon line | A | | `menu_items`, `16_vacuum_menu` | |
| Use / trade | menu | item list -> message | つかう use / こうかん trade | two words | A | "Xを つかった。" | `menu_item_use`, `system_lighter_used` | |
| Talk / look result | message | field menu -> field | talk, examine | "だれもいない...." nobody here / "なにもないか...." nothing | A | | `menu_talk`, `menu_look` | |
| Team-up message | message | field menu TEAM UP -> field | form a team | the partner's line | A | | `system_team_up` | |
| Save prompt | prompt | field menu SAVE -> continue prompt | save | "でーたを せーぶします。よろしいですか?" はい/いいえ | A | | `menu_save`, `25_save_prompt` | |
| Continue prompt | prompt | save -> field or title | quit after saving | "げーむを つづけますか?" はい/いいえ | A | | `save_continue`, `26_saved` | |
| Give-up prompt | prompt | field menu GIVE UP -> title | erase the save | あきらめない / あきらめる, then two yes/no (playbook) | A | | `menu_giveup` | |
| Fresco close-up | screen + menu | field LOOK at a fresco -> field | study a fresco | the painting large; しらべる LOOK / どうぐ TOOL / もどる BACK / こころ PRAY in a 2x2 grid | D-pad, A | | `system_fresco_closeup`, `22_fresco`, `dialogue_fresco_look`, `system_camera_tool` | |
| Photo text | screen | fresco TOOL camera -> close-up | reveal hidden text | white text on black | A | | `system_camera_photo` | |
| Room event message | message | entering a room -> field | story, voices | speaker on the border or none | A | | `dialogue_ice_voice`, `boss_mamiya_bedroom`, `dialogue_hall_arrival`, `19_hall_arrival` | |
| Status message | message | field -> field | status change | "あきこ は どくに おかされた!" | A | | `system_poisoned`, `system_medkit_cured` | |
| Encounter announcement | message | step in an encounter zone -> battle menu | name the enemy | enemy picture, "Xだ!!" | A | | `battle_wisp`, `battle_zombie`, `boss_lady_mamiya` | |
| Battle menu | menu | battle -> round | choose an action | たたかう FIGHT / こころ PRAY / どうぐ TOOL / にげる RUN / よぶ CALL; HP column | D-pad, A | | `battle_menu` | |
| Battle messages | message | round -> battle menu | report the round | attack, damage, effects | none (auto) | | `battle_fight`, `battle_enemy_attack`, `battle_run`, `battle_win` | auto-advance |
| Pray gauge | hud element | PRAY -> round | timing input | prayer points "15/15", a bar 0-4 | A to stop | | `battle_pray_gauge`, `battle_pray_result` | |
| Battle tool list | list | TOOL -> round | use a tool in battle | the member's tool and items | A | | `battle_tool` | |
| Call list | list | CALL -> round | summon a member | the other four names | A | | `battle_call` | |
| Hit flash | transition | heavy hit | feedback | whole screen red for a few frames | | | `system_hit_flash` | |
| Death scene | screen | HP below 0 -> change list | permanent death | the victim pulled into a brick wall, "X は しんでしまった!" | A | | `system_death_scene`, `system_death_message` | |
| Tool-use messages | message | item use -> field | result | "Xを つかった。", result line | A | | `system_vacuum_used`, `17_vacuum_used`, `system_medkit_used`, `system_key_nothing`, `system_rope_burning` | |

## 3. Screen flow
- Power-on -> title -> (new game) name prompt -> intro -> entrance hall (field)
  - (with a save) title -> Start -> the saved room directly (verified, playbook)
- Field: A -> field menu -> change / items -> use or trade / talk / team up / look (-> fresco close-up -> look,
  tool, back, pray) / save -> continue? / give up -> title; B -> HP list; Start -> pause
- Field step in an encounter zone -> announcement -> battle menu <-> round messages -> win (experience) or run ->
  field; death -> death scene -> change list -> field
- Entering some rooms -> event message or Lady Mamiya scene -> field

## 4. Elements in detail
- **Field view:** the room inside a light-grey frame; small rooms are centred on black, large ones scroll with
  the selected member (verified, `env_main_hall_stairs`, `env_bedroom`). Members left in the room stand where
  they were (verified, `env_entrance`).
- **Battle screen:** top: a 192x112 picture of the enemy in front of a backdrop; bottom left: the acting member's
  name on the border and the 2x2+1 command grid; bottom right: the five names and HP (verified, `battle_menu`).
  The HP column redraws only after the round (verified: a poked HP showed the old value).
- **Fresco close-up:** the painting fills the top half, the command box the bottom (verified, `22_fresco`).

## Open questions
- Level-up message, trade dialogue, CALL result and the game-over screen were not seen.
