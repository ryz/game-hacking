# Ishar: Legend of the Fortress - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py PLATFORM/SLUG`.

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** mouse and keyboard side by side: the keypad moves (8/2/4/6, turns 1/3), 7 opens the tactics board,
  9 the disk menu; F(2n-1) opens member n's ACTION menu, F(2n) swings his weapon **(verified for n=1-3)**. Menus are
  clicked; a highlighted bar follows the pointer **(verified: `map_kendoria`)**. The language box answers only to
  keypad digits **(verified: `menu_language`)**.
- **Layout:** 320x200: 3D view top-left (256x130), right panel (area-name scroll, compass, tactics and disk
  icons, six arrow buttons), a row of ACTION/ATTACK buttons, five member slots at the bottom **(verified:
  `hud_party_three`)**. Menus and messages replace the member row or the lower half of the screen; shops and
  taverns replace the 3D view with a picture **(verified)**.
- **Text:** one capitals font in orange on black; prices and stats right-aligned **(verified)**.
- **Feedback:** votes open a box listing each voter's OK / AGAINST and the result **(verified:
  `system_dismiss_vote`)**; a hit turns the victim's portrait bloody **(verified: `battle_warriors`)**; a dead
  member's slot becomes a flaming skull **(verified: `system_kill`)**. First aid changes only the life bar.
- **State visibility:** life bars always; power, psychic and physical bars, experience and gold only on the
  portrait's third click **(verified: `inventory_stats`)**.
- **Help and onboarding:** none in game; keys only in the manual **(source)**.

## 2. Screen inventory
| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| Silmarils logo | screen | power-on -> intro | publisher | animated jewels | a key | - | `boot_silmarils` | - |
| Intro | transition | logo -> title | story | Krogh at a gate of skulls, the fortress in the sky | - | - | `cutscene_krogh`, `title_fortress` | - |
| Title | screen | intro -> language | title | "Ishar - Legend of the Fortress" | space | - | `title_screen` | - |
| Language box | menu | title -> game | language | four languages | keypad 1-4 | other keys ignored | `menu_language` | **Observation:** top-row digits do nothing, easy to miss |
| Main view and HUD | screen | game start | play | view, panel, five slots | keypad, mouse, F keys | - | `gameplay_first_view`, `hud_party_three` | - |
| ACTION menu | menu | F(2n-1) -> command | member commands | two columns of commands | click | highlight bar | `menu_action`, `menu_action_spell`, `menu_monk_action` | - |
| Orientation box | message | ACTION -> OK | where am I | facing letter and a place name | OK / EXIT | - | `system_orientation` | - |
| Island map | screen | ACTION > Map | overview | parchment map of Kendoria | click | - | `map_kendoria` | **Observation:** no marker for the party's position in the frames taken |
| Portrait cycle | hud element | click portrait | look at a member | portrait -> hands -> stats bars, experience, gold | click | - | `inventory_hands`, `inventory_stats` | - |
| Character sheet | screen | ACTION > Give item | inventory | class, level, experience, vitality, item grid, body | click, EXIT | - | `inventory_sheet`, `shop_bought` | - |
| Cast spell list | menu | ACTION > Cast spell | magic | known spells, WRITE RUNES, EXIT | click | - | `system_write_runes`, `system_monk_spell` | - |
| Tactics board | hud element | keypad 7 | formation | 5x5 grid in the panel | click | - | `system_tactics` | - |
| Target choice | prompt | Kill / Dismiss / First aid | pick a member | the member row | click a portrait | vote box or result | `system_kill`, `system_dismiss_vote` | **Observation:** no prompt text: the menu simply closes and waits for a portrait click |
| Vote box | message | Recruit, Dismiss | team decision | each voter's OK/AGAINST, result | OK, EXIT | - | `system_vote`, `system_vote_two`, `system_dismiss_vote` | - |
| Tavern | screen | walk into door | rest, rumours, hire | picture, Listen / Eat / Sleep / Recruit | click, EXIT | prices on the message line | `system_tavern`, `dialogue_tavern_rumour`, `system_tavern_meal`, `system_tavern_room`, `system_tavern_eat`, `system_tavern_sleep` | - |
| Recruit list and card | list | tavern > Recruit | hire | faces, card with class and stats | click face, OK | vote box | `system_recruit_list`, `system_recruit_card`, `system_recruit_monk` | - |
| Shop | screen | walk into door | buy | merchant, OK; then wares with prices | click ware, drop on portrait | ware name on the message line | `shop_offer`, `shop_wares`, `shop_item_armour` | **Observation:** buying has no OK step: the drop on a portrait pays at once |
| Disk menu | menu | keypad 9 | save, load, new, exit | four lines | click | fee prompt, name prompt | `save_disk_menu`, `save_fee`, `save_name` | **Observation:** the DISK icon itself did not answer to clicks |
| Game over | screen | party dead | end | Krogh over his crystal ball | - | - | `gameover_krogh` | - |

## 3. Screen flow
power-on -> logo -> intro -> title -> language -> main view;
main view -> ACTION menu (map, orientation, sheet, spells, target choice -> vote box) | keypad 7 tactics |
keypad 9 disk menu (fee -> name) | doors -> shop (wares) / tavern (listen, eat, sleep, recruit -> card -> vote) |
fight in the main view -> win, or game over.

## 4. Elements in detail
- **Right panel:** area-name scroll (FRAGONIR, ANGARAHN; kept after a section change), compass with the facing
  on top, tactics icon, DISK icon, six arrows (turn left, forward, turn right; side-step left, back, side-step
  right) **(verified)**.
- **Member slot:** ACTION and ATTACK buttons above, portrait (wounded: blood; dead: flaming skull), life bar,
  name **(verified: `battle_party_barbarian`, `system_kill`)**.

## Open questions
- What Write runes opens; whether the DISK icon answers to some other click.
