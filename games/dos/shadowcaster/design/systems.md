# ShadowCaster - systems (game-design lens)

The index of everything the game lets the player do and every rule that shapes play: one row per feature,
system or mechanic, with the rule in one line, where the details live and which shots show it. Read it to see
what the game is made of; follow the links for numbers. The same shots also appear in
[interface.md](interface.md), which looks at the screens themselves, and in [content.md](content.md), which
shows the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/shadowcaster`.
Shots are named by id (set `main`, file names in `../shots/main/index.md`).

Status: `shown` (a shot shows it at work), `described` (known, no shot: say why), `open` (not understood).

## 1. Core loop
Kirt walks real-time first-person levels, fights what comes at him with fists, kicks and form abilities, picks
up items and touches obelisks that grant new metaforms **(verified: `battle_boleth_punch`, `system_obelisk`,
`system_maorin_morph`)**. Each form trades Power for a different body: claws and cat sight, spells, shock,
fire, flight, stone **(verified: the `system_forms_*` and ability shots)**. Score rises with every kill
(200 after the first Boleth) **(verified: `battle_boleth_punch` -> checkpoint `boleth`)**. Between loops the
level changes (the CD version splits Garden Ruins into a courtyard part and the garden beyond, with a cutscene
between them) **(verified: `cutscene_ruins`, `gameplay_ruins2_arrival`)** and new forms open new ways through
water, darkness, lava and walls **(source)**.

## 2. Systems

| Group | System / mechanic | Rule in one line | Player's inputs | Numbers known | Details | Shots | Status |
|---|---|---|---|---|---|---|---|
| Player verbs | Move | hold the left button: walk toward the pointer, faster the further it is from the view's centre; or arrow keys **(verified)** | mouse1 held, arrows, keypad | `left:60` turns about 90 degrees, but turns accelerate (`left:120` is more than 180) **(verified)** | playbook Controls | `gameplay_first_control`, `env_garden_corridor` | shown |
| Player verbs | Attack | Space or the right button uses the selected hand or ability; held at least ~20 frames **(verified)** | F3/F4 hand, F5/F6 ability, Space | 10 punches killed the first Boleth **(verified)** | | `battle_boleth_punch`, `battle_maorin_leap` | shown |
| Player verbs | Touch / open / pick up | with nothing selected, Space or right-click touches the thing in front: obelisk, door **(verified)**; a right-click on a distant item names it in the text bar **(verified: `item_potion_named`)** | right-click, Space | | | `system_obelisk`, `gameplay_door_open`, `item_potion_named` | shown |
| Player verbs | Take an item | walking onto the vial put it into the side panel above the gold box **(verified: `item_potion_taken`; whether the walk or the left click took it is not settled)** | walk, mouse1 | | | `item_potion_taken` | shown |
| Player verbs | Eat / drink | consume an item on the portrait **(source)**; right- and left-clicks of the carried vial on the portrait did nothing here **(verified: not achieved)** | | | findings | none: not achieved in the budget | open |
| Player verbs | Mega mode | Tab enlarges the view to the left part of the screen and folds the side panel **(verified)** | Tab | | | `system_mega_mode` | shown |
| Characters and progression | Metaforms | touching an obelisk grants a form (Maorin in the Garden Ruins courtyard) **(verified)**; six forms besides Kirt **(verified by poke: `system_forms_*`)** | click a form icon in the bottom-right panel | morph costs 1-6 Power (Maorin 1, Caun 1, Opsis 1, Kahpa 2, Ssair 4, Grost 6, measured from 83 with waits in between) **(RAM)** | content.md 5 | `system_obelisk`, `system_maorin_morph`, `system_forms_caun`, `system_forms_opsis`, `system_forms_kahpa`, `system_forms_ssair`, `system_forms_grost`, `cutscene_maorin` | shown |
| Characters and progression | Life per form | each form has its own Life; the human's is 25 at the start, the Maorin's 35 **(verified: `hud_life` "32 of 35")**; other forms scale by percentage **(RAM)** | | Kirt 25, Maorin 35 | | `hud_life` | shown |
| Characters and progression | Score | kills add score, shown under the portrait **(verified: 0 -> 200 for the first Boleth)**; difficulty scales it **(source)** | | Jumping Boleth 200 on Mortal **(verified)** | | `battle_boleth_punch`, `menu_options` | shown |
| Resources and economy | Power | one pool shared by all forms, spent on morphing, staying morphed and abilities; only the human regains it **(source)**; the bar's click says "Remaining power: N of M points" **(verified)** | click the Power bar | 25 of 25 at the start **(verified: `hud_power`)**; ability costs in content.md 5 **(RAM)** | | `hud_power` | shown |
| Resources and economy | Money | none: no shops or currency **(source)** | | | | none: the game has none | described |
| Conflict | Melee | hands, kicks, claws and tails hit only at close range; walking (mouse1) while attacking keeps closing in **(verified: kick from a distance did not land)** | | Boleth bite 3 Life (25 -> 22), Floro 1 (23 -> 22) **(RAM)** | | `battle_boleth_punch`, `battle_boleth_leap`, `system_ssair_tail`, `battle_floro_punch` | shown |
| Conflict | Missiles and spells | Opsis throws fire missiles and cold blasts, Ssair breathes fire, Kahpa sends an electric shock **(verified)** | F5/F6 + Space | see content.md 5 | | `system_opsis_fire`, `system_opsis_cold`, `battle_ssair_fire`, `system_kahpa_shock` | shown |
| Conflict | Damage types and resistances | monsters resist physical, electric, fire, cold, mind damage by kind **(source: cluebook monster table)** | | Jumping Boleth resists electric and fire 5, Floro cold 2 and fear 8 **(source)** | content.md 3 | none: resistances are not shown on screen | described |
| Opponents | Behaviour | the Jumping Boleth leaps down the corridor at Kirt as soon as play starts **(verified)**; Floros stand still and strike when Kirt is beside them **(verified: `battle_floro_close`, Life 23 -> 22)** | | detect / attack distances in content.md 3 **(source)** | | `battle_boleth_leap`, `battle_floro_close` | shown |
| Items and equipment | Hands and inventory | two hands hold weapons or items, eight inventory boxes per form; the Inventory Overview shows every form's hands and boxes **(verified screen, source rule)** | click the gold-outlined box | 8 boxes **(source)** | | `inventory_overview`, `item_potion_taken` | shown |
| Abilities and magic | Form abilities | F5 / F6 select the first and second ability of the current form; Space uses it; most cost Power **(verified)** | F5, F6, Space | costs in content.md 5 **(RAM)** | | `system_cat_sight`, `battle_maorin_leap`, `system_opsis_fire`, `system_opsis_cold`, `system_kahpa_shock`, `system_ssair_tail`, `battle_ssair_fire` | shown |
| World and navigation | Levels and parts | Garden Ruins (Level 1) has a walled courtyard with the obelisk and, behind its east door, an alcove with a black sparkling floor; stepping on it ends the part: the game quits to its batch loop, which plays a cutscene and restarts the game in the garden beyond, still "Level 1" on the automap **(verified)** | walk onto the floor | | findings | `gameplay_door`, `gameplay_door_open`, `env_teleporter_pad`, `cutscene_ruins`, `cutscene_zardaz`, `gameplay_ruins2_arrival` | shown |
| World and navigation | Automap | F2 shows the tiles walked so far, with an overview map, "LEVEL 1", and a RETURN bar **(verified)** | F2, click RETURN | | | `map_automap`, `map_automap_explored` | shown |
| World and navigation | Doors | right-click (touch) a wooden door to open it **(verified: checkpoint `door`)** | right-click / Space | | | `gameplay_door`, `gameplay_door_open` | shown |
| World and navigation | Compass | the letter between the Power and Life bars shows the facing (N, NE, E ...) **(verified)** | | | interface.md 4 | `env_garden_courtyard`, `env_garden_open` | shown |
| World and navigation | Cat sight | the Maorin's second ability turns the view red to reveal hidden symbols and traps **(verified view, source purpose)** | F6, Space | 2 Power **(RAM)** | | `system_cat_sight` | shown |
| Goals and gating | Obelisks and forms | forms are granted at obelisks; the next obstacles ask for a given form (water: Kahpa, lava: Grost, fire walls: Maorin) **(source)** | | | | `system_obelisk`, `cutscene_maorin` | shown |
| Goals and gating | Quest items | keys and triggers open the way (Silver Triangle Key in a Garden Ruins chest, for the pedestal before the Zardaz statue) **(source: cluebook)** | | | | none: not reached in the budget | described |
| Chance | Hits and damage | monster accuracy and damage are ranges (Jumping Boleth 25%, 4-16) **(source)**; frame timing decides outcomes in the emulator **(verified)** | | | | none: rolls are hidden | described |
| Failure and recovery | Death | Life 0: the portrait turns to a skull, the view darkens, then the Option Screen returns with RETURN greyed out; the lost game cannot be resumed, only loaded or started anew **(verified: `gameover_dying`, `gameover_options`; source rule)** | LOAD / NEW | about 80 frames from the skull to the Option Screen **(verified)** | | `gameover_dying`, `gameover_options` | shown |
| Saving and sessions | Save / load | four slots with a thumbnail and a typed comment, from the Option Screen at any time (F1) **(verified)** | F1, SAVE, slot, type, Esc, YES | 4 slots | | `save_comment`, `save_saved` | shown |
| Pacing and difficulty | Difficulty | five levels, Wimp to Hero, chosen on the Option Screen; scales the score **(verified names, source rule)** | difficulty icon | Mortal default **(verified)** | | `options_difficulty` | shown |
| Pacing and difficulty | Intro and cutscenes | the CD intro (ADPLAY) plays logos, credits and a narrated story; between level parts a narrated cutscene and a card for the next form **(verified)** | | | | `boot_origin`, `boot_raven`, `title_screen`, `cutscene_credits`, `cutscene_grandfather`, `cutscene_gargoyle`, `cutscene_ruins`, `cutscene_zardaz`, `cutscene_maorin` | shown |

## 3. How the systems feed each other
- Kills give score; the cluebook advises clearing Garden Ruins in human form, whose Power regenerates, before
  relying on forms **(source)**.
- Obelisks give forms -> forms cost Power -> Power comes back only as the human (and from power pools and
  potions) **(source)** -> the player alternates between Kirt and the forms.
- Forms open terrain (water, lava, walls, darkness) -> new levels and items **(source)**.
- Life lost in one form carries over by percentage to the others **(RAM)**.

## Open questions
- Whether walking over an item or clicking it takes it; how to drink the Health Potion (clicks on the portrait
  did nothing in this run).
- Caun F6 and Kahpa F6 cost Power (6 each) without a visible effect in the open courtyard; Grost F5 cost 25 with
  nothing visible (likely needs a wall or a target).
- Abilities beyond the two per form on F5/F6 (Caun has six by the manual): how to select them.
- Flooded Palace and later levels: not reached (the teleporter E of the cluebook map is in the garden part).
