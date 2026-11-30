# fire-emblem - interface (UI/UX lens)

Every screen, menu, prompt and element of the game, its conventions and its screen flow. The rules behind them
are in [systems.md](systems.md), the content they show in [content.md](content.md); the same shots appear
there. Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/fire-emblem`.
Facts carry a confidence tag as everywhere in this folder. A judgement is written as **Observation:**.
Shot ids are from the `main` set unless marked "start".

## 1. Conventions
- **Input:** one controller. A confirms, B cancels, D-pad moves the map cursor and the menu cursors; Select (or A
  on an empty square or on a unit that has already moved) opens the map menu (verified). Menu cursors stop at the
  ends, they do not wrap (verified: Up on LIST stays there). While a unit is being moved the cursor cannot leave
  its reachable squares (verified). Text pages advance only with A; B does nothing in messages (verified).
  **Observation:** the first D-pad press after selecting a unit only closes its window, and Select on a unit that
  has not moved does nothing; both make quick input feel dropped.
- **Layout:** the map fills the 256x240 screen; windows (unit window, menus, messages) are drawn over it in the
  corner away from the cursor (verified: menus appear top left or top right). Battles cut to a black screen:
  fighters on top, two panels below (name, level, class, weapon, HP bar, hit and defense bars) (verified).
- **Text:** white upper and lower case on black boxes with a light frame; item names are cut to 8 letters with a
  weapon icon (NiteCrst, Salamndr) (verified). Talk boxes carry a portrait; a ※ marks a new speaker's first line
  and a down arrow asks for A (verified).
- **Feedback:** every battle step is a message ("Abel's attack!", "9 damage dealt.", "Garda fell!", EXP);
  level gains are listed one per line; irreversible steps (wager, save) ask Yes / No with Yes preselected
  (verified).
- **State visibility:** the map shows units only; HP, level and items need the unit window (A) or the List;
  gold, map number and turn need Funds (verified). **Observation:** no permanent HUD.
- **Help and onboarding:** none in the game beyond the attract-mode class cards (verified `extra_attract_class`).

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Power-on logos | transition | power-on -> opening | publisher | Nintendo | none | | `boot_nintendo`, start `01_nintendo` | |
| Opening text | transition | logos -> title | story hook | sword and scrolling lines | none | | `cutscene_attract_text` | translation keeps "Falcion" |
| Title | screen | opening -> start menu / attract | title | sword, FIRE EMBLEM logo, (c)1990 | Start | | `title_screen`, start `03_screen` | |
| Attract class card | screen | title idle | teaches classes | sprite, stats, description | none | | `extra_attract_class` | the only in-game help |
| Start menu | menu | title -> file select | begin / load / copy / erase | Beginning (+ Load, Copy, Erase file with a save) | A, B | | `menu_beginning`, `menu_load_file` | |
| File select | list | start menu -> chapter | pick File 1 or 2 | file and saved map number | A | | `menu_file`, `menu_load_file1` | |
| Chapter title and talk | message | file -> map | story | chapter number and title bar, portrait, text | A per page | down arrow | `dialogue_ch1_intro`, `dialogue_ch4_intro`, `dialogue_ch8_intro`, `dialogue_ch24_intro`, `dialogue_ch25_intro` | |
| Map pan | transition | chapter start | shows the enemy | scrolling map | none | | `cutscene_prologue_pan` | |
| Map view | screen | everything returns here | play | terrain, units (blue army, red enemies), square cursor | D-pad, A, Select | moved units greyed | `env_ch1_start`, `env_ch8_start` | no HUD |
| Phase banner | message | turn change | whose phase | PLAYER (verified) / ENEMY | none | | none: the banner frame was not shot | |
| Unit window | screen | A on a unit | identify | name, class, level, HP, items with uses | A (status), B, D-pad | | `inventory_unit_window` | |
| Status page | screen | A again | statistics | portrait, 8 statistics, EXP | B | | `inventory_unit_status` | |
| Command menu | menu | unit moved | act | Attack, Visit, Talk, Staff, Castle, Arena, Convoy, Item, Standby (only what applies) | A, B | | `gameplay_command_attack`, `system_talk_command`, `system_staff_command`, `system_castle_command`, `system_arena_command`, `system_convoy_command` | context menu |
| Weapon list | list | Attack | choose weapon | weapons with uses | A | | `battle_weapon_select` | |
| Item list | list | Item | choose item | four items with uses | A | | `inventory_item_list` | |
| Item action | menu | item chosen | use / discard | Use, Discard (Equip for weapons) | A | discard message | `system_item_use`, `system_discard` | |
| Battle screen | screen | target chosen | show the fight | sprites, terrain window, panels, message line | A at the end | | `battle_terrain`, `battle_attack`, `battle_damage`, `battle_follow_up`, `battle_magic_fire`, `battle_magic_damage`, `battle_heal_chant`, `battle_heal_done` | |
| Battle result | message | end of battle | EXP and level | hits, EXP, level-up lines | A per page | EXP bar fills | `battle_exp`, `system_levelup` | |
| Promotion scene | screen | Use promotion item | class change | lightning, new sprite, message | A | | `system_promotion`, `system_promotion_done` | |
| Map menu | menu | Select | army functions | List, Storage, Funds, Suspend, Switch, End turn | A, B | | `menu_map` | cursor does not wrap |
| List | list | map menu | army roster | name, level, HP, class icon | A jumps the cursor to the unit | | `inventory_list`, start `12_army_list` | |
| Storage | list | map menu | convoy contents | items or "40 slots open" | B | | `inventory_storage` | |
| Funds | screen | map menu | money and progress | gold, map, turn | B | | `system_funds` | |
| Suspend | message | map menu | quit safely | Sheeda: hold RESET while turning the power off | A | | `save_suspend` | |
| Switch | menu | map menu | settings | Sound, Animation, Timer | A | | `options_switch` | |
| Village talk | message | Visit | reward | elder portrait, text | A | | start `22_village_elder`, start `23_village_gold` | |
| Shop | screen | Armory | buy | price list, gold, keeper | A, B | | `shop_armory` | |
| Convoy keeper | message | Convoy | storage service | keeper portrait, "This is the storage." | A | | `system_convoy_open` | |
| Arena | prompt | Arena | wager and fight | keeper, prize, Yes / No; then a battle | A | | `minigame_arena_intro`, `minigame_arena_wager`, `minigame_arena_fight`, `minigame_arena_counter` | |
| Talk scene | message | Talk | recruit | two portraits in turn | A | | `dialogue_talk_sheeda`, `dialogue_talk_navarre`, `dialogue_recruit_navarre`, `dialogue_ch2_oguma` | |
| Chapter clear | message | Castle | story, next | lord's talk, NEXT STORY | A | | `cutscene_ch1_clear`, `system_next_story` | |
| Save prompt | prompt | clear | save | Save your progress? Yes / No; "Your data has been saved" | A | | `save_prompt`, `save_done` | |
| Game over | message | Mars falls | end | "Mars fell!", Sheeda's talk | A | | `gameover_mars_fell`, `gameover_no_save` | |

## 3. Screen flow
- Power-on -> logos -> opening text -> title (idle: attract class cards)
  - Start -> start menu -> Beginning -> file select -> chapter title talk -> map pan -> map (player phase)
  - Start -> Load file -> file -> chapter talk -> map
- Map: A on a unit -> unit window -> (A) status | (D-pad, A) move -> command menu
  - Attack -> weapon -> target -> battle -> result -> map
  - Visit / Talk / Arena / Armory / Convoy -> talk or shop -> map
  - Staff -> staff -> target -> battle screen -> map; Item -> item -> Use/Discard
  - Castle -> clear talk -> NEXT STORY -> Save prompt -> next chapter talk
- Map: Select -> map menu -> List / Storage / Funds / Suspend / Switch / End turn -> enemy phase -> map
- Mars falls -> "Mars fell!" -> game over talk -> title

## 4. Elements in detail
- **Battle screen** (`battle_terrain`, `battle_attack`): enemy on the left, the player's unit on the right; each
  panel holds name and level, class and weapon (both cut to a few letters), an HP bar of ticks (white = left,
  blue = lost), hit and defense bars. The terrain window shows both terrain pictures and avoid bonuses before
  the first blow; the message line names each step.
- **Unit window** (`inventory_unit_window`): top left name, class (cut to six letters: "Social"), level, HP
  now/max; below it the items with icon and uses.
- **Map menu** (`menu_map`): six entries, top left, cursor dot.

## Open questions
- Phase banners (PLAYER / ENEMY) were seen but not shot.
- Switch settings: what Animation off and Timer change was not tested.
