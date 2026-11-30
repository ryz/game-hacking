# Questron II (DOS) - interface (UI/UX lens)

Every screen, menu, prompt and permanent element, with the shots that show them. Rules behind them:
[systems.md](systems.md); the things shown: [content.md](content.md). Notation: [README.md](README.md).

## 1. Conventions
- **Input:** keyboard only, no mouse (verified, START.EXE text). Commands by first letter from a fixed list;
  arrows or the keypad move; lists open as a small window in the top-left corner and take arrows + Enter or
  Esc (verified, `menu_arm`). Yes/No prompts start on No (verified, `system_exit_town`).
- **Layout (play screen, 320x200):** command list on the left with H.P., Food and Gold under it, map window
  13 by 8 squares on the right with the hero in the middle, four message lines at the bottom (verified,
  `hud_overworld`). The command list changes with the place: End Game and Load Game outdoors, Exit and Loot
  in towns (verified, compare `gameplay_start` and `env_folman_green`).
- **Text:** shops and story pages take over the right panel or the whole screen with framed text (verified,
  `shop_grocer`, `cutscene_intro_1`). Typed amounts and names use a blinking block cursor.
- **Feedback:** every command is echoed ("Command: East"); errors in red ("You can't go that way", "You don't
  get away"); good news in yellow ("You escaped!", "Killed it!") (verified, `battle_boar`, `battle_won`).
- **Frames:** Landor's play screen has a holly border, Redstone Castle a cyan chain border, the card room a
  green table with a red frame (verified, `env_redstone_castle`, `minigame_cards`).
- **Observation:** the numbers in the left panel are redrawn only after the next step or command, so a
  purchase shows the old gold for a moment (`shop_spell_bought`).

## 2. Inventory of screens
| Screen / element | Purpose | Shows | Accepts | Leads to | Shots |
|---|---|---|---|---|---|
| Book title | power-on | the Questron II cover, a burning candle | any key | main menu | `title_book` |
| Main menu | start | Demo, Instructions, Restart, Create, Purge, View a character (initials in red) | letter | each item | `menu_main` |
| Instructions | help | keypad movement, first-letter commands | any key | main menu | `menu_instructions` |
| Demo | attract | the game playing itself, "Press a key to end demo" | any key | main menu | `menu_demo` |
| View a character | roster | a hero's name, rank, time, attributes, weapons | keys | main menu | `menu_view` |
| Restart (roster) | load | "Start a Character": Load..., the 8 slots | arrows, Enter | play | `menu_roster` |
| Create | new hero | "new save game disk?" then the name and "Is this OK?" | Yes/No, typing | intro | `menu_new_disk`, `system_name` |
| Intro pages | story | Mesron's voice, the journey to Landor | space | play | `cutscene_intro_1`, `cutscene_intro_2` |
| Play screen | the game | command list, H.P./Food/Gold, map, messages | letters, arrows | everything | `gameplay_start`, `hud_overworld` |
| Inventory | status | three pages: weapons, armour, items, with name, rank, time, attributes, magic | space | play | `inventory_weapons`, `inventory_armor`, `inventory_items`, `inventory_adventurer` |
| Arm / Wear / Use / Cast lists | choose | "Arm with...", "Wear...", "Use...", "Cast..." and the carried things | arrows, Enter, Esc | play | `menu_arm`, `menu_wear`, `menu_use`, `menu_cast`, `menu_cast_missile` |
| Game Speed list | options | Fastest to Slowest | arrows, Enter | play | `options_speed` |
| Xamine message | look | the ground or town name | - | play | `system_examine` |
| Enter prompt | places | "NAME. Will you enter? No Yes" | y/n | the place | `dialogue_enter_folman`, `dialogue_enter_ontaga`, `dialogue_enter_redstone` |
| Shop menu | trade | shop name, "Which will you do?" Leave / Buy / Sell | arrows, Enter | item list | `shop_leather` |
| Shop item list | buy | Item / Cost columns, "You may buy: N", "How many will you buy?" | arrows, number | "Sold!" | `shop_leather_buy`, `shop_might_mace`, `shop_silver_spider`, `shop_spell_bought` |
| Grocer | food | the pack offer, "How much gold will you spend?" | number | "Sold! Come again soon!" | `shop_grocer`, `shop_grocer_sold`, `shop_ham_hall` |
| Inn | rest | the price, "Accept this offer?", a rumour | y/n | play | `shop_inn`, `shop_inn_rumour` |
| Card room | gambling | Friendly Card: Blackjack / High - Low | arrows, Enter | card table | `minigame_cards` |
| Card table | gambling | dealer's and player's cards, gold, bet, framed questions | y/n, bet | next hand | `minigame_blackjack_ask`, `minigame_blackjack_bet`, `minigame_blackjack_hand`, `minigame_highlow_bet`, `minigame_highlow_card` |
| Townsfolk line | talk | one line in the message area | - | play | `dialogue_townsfolk` |
| Loot answer | theft | "The merchant won't let you" | - | play | `system_loot` |
| Exit / End Game / Load Game prompts | leave, save | "Are you sure? No Yes" | y/n | overworld / saved | `system_exit_town`, `save_end_game`, `system_load_game` |
| Manual check | copy protection | a numbered question from the booklet, "Enter a number 1-5" | 1-5 | the town | `system_manual_check` |
| Fight messages | combat | "Attacked by 1 NAME", "Hits: N Damage: N", "Hit with Dagger for 7" | f, arrows | play | `battle_boar`, `battle_hit`, `battle_won`, `battle_grub`, `battle_priest` |
| Spell aim prompt | magic | "Cast spell at what?" | direction | result | `battle_missile` |
| Death and resurrection | failure | "You have died...", then a framed page "Mesron resurrects you from the winds of time." | - | play | `gameover_died`, `gameover_resurrect`, `gameover_restart` |
| Hall of Maps | maps | the offer, then a full-screen white-on-black map with its name | y/n, key | play | `shop_hall_of_maps`, `map_twilight_tomb` |
| Hall of Visions page | story | Mesron's portrait on the left, his speech on the right | key | play | `cutscene_hall_of_visions` |

## 3. Screen flow
Title -> main menu -> (Create -> name -> intro pages | Restart -> roster) -> play screen. Play screen <->
lists (Arm, Wear, Use, Magic, Game Speed), inventory pages, enter prompts -> town play screen -> shop panels,
card table, inn; Exit -> overworld. Death -> resurrection page -> play. End Game -> save -> play.

## Open questions
- Dungeon (3-D) view, Board/Dismount messages, Purge: not reached in this run.
