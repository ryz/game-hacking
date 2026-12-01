# ShadowCaster - interface (UI/UX lens)

Every screen, menu, prompt and on-screen element of the game, described as an interface: what it is for, what
it shows, what it accepts, how it answers. Read it to study how the game talks to the player. The same shots
also appear in [systems.md](systems.md), which looks at the rules, and in [content.md](content.md), which shows
the variety of what fills the game; overlap is intended.
Notation: [README.md](README.md). Check: `python3 tools/lenses.py dos/shadowcaster`.
Shots are named by id (set `main`; the early game in play order is the set `start`).

Facts carry a confidence tag as everywhere in this folder. A judgement (clear, slow, easy to miss) is written
as **Observation:** with the reason, never as a fact.

## 1. Conventions
- **Input:** mouse first, keyboard for everything in play. Left button held walks toward the pointer, whose
  arrow shape shows the direction; right button or Space acts; F-keys select hands (F3/F4) and abilities
  (F5/F6), F1 Option Screen, F2 automap, Tab Mega mode **(verified)**. In play a press must be held about 20
  frames to count; the Option Screen takes short clicks **(verified)**. **Observation:** the long press makes
  quick taps feel ignored, a likely source of "the click did nothing" for new players.
- **Layout:** 320x200 VGA. In play: view top left (about 208x135), Power bar (blue) and Life bar (red) above it
  with the compass between, portrait and score top right, side panel (inventory pick-up box) under the
  portrait, the action bar under the view (two icons, left hand, right hand, two abilities), the form panel
  bottom right (3x2 form icons), a one-line text bar at the very bottom **(verified: `gameplay_first_control`)**.
- **Text:** small capitals in a pale font in the text bar and on the Option Screen; cutscene captions in the
  same font at the foot of the picture **(verified: `hud_life`, `cutscene_grandfather`)**.
- **Feedback:** hits show as the hand or claw swing and the monster's reaction; the portrait shows wounds and
  turns into a skull at death **(verified: `gameover_dying`)**; the selected hand or ability gets a white
  border **(verified: `system_opsis_cold`)**; irreversible choices ask "Are you sure?" (NEW, saving)
  **(verified: `menu_new_confirm`)**.
- **State visibility:** Life, Power, facing, score and the current form are always on screen; exact numbers need a
  click on a bar ("Remaining health: 32 of 35 points.") **(verified: `hud_life`, `hud_power`)**.
- **Help and onboarding:** none in the game beyond the item names in the text bar; controls are in the manual and
  the reference card **(source)**.

## 2. Screen inventory

| Screen / element | Type | Reached from -> leads to | Purpose | Shows | Accepts | Feedback and errors | Shots | Observation |
|---|---|---|---|---|---|---|---|---|
| CD intro (ADPLAY) | transition | power-on through `ADPLAY` (SHADOW.BAT) -> the game | logos, credits, story | ORIGIN and Raven logos, credits, title, rendered cutscenes with captions **(verified)** | nothing needed; loops **(verified)** | | `boot_origin`, `boot_raven`, `title_screen`, `cutscene_credits`, `cutscene_grandfather`, `cutscene_gargoyle` | |
| Attract demo | screen | RAVEN started with no save -> Option Screen after ~1,200 frames | show play | the first corridor with the Boleth **(verified)** | F1 opens the Option Screen early **(verified)** | | `menu_options` (the demo frame stays in its view) | |
| Option Screen | menu | demo, F1 in play, death -> NEW, RETURN, LOAD, SAVE, QUIT | the game's only menu | four slots (red, orange, blue, green), NEW/QUIT/RETURN/LOAD/SAVE, sound, music and difficulty icons, a picture of the current view, score, comment box **(verified)** | clicks | unavailable buttons greyed (RETURN, SAVE without a game) **(verified)** | `menu_options`, `gameover_options` | everything on one screen |
| "Are you sure?" | prompt | NEW, saving -> YES / NO | confirm | two buttons in a small box **(verified)** | click | | `menu_new_confirm` | |
| Difficulty list | menu | the difficulty icon -> ACCEPT / CANCEL | pick a skill level | Wimp, Weakling, Mortal, Champion, Hero; "Please pick a level." **(verified)** | click, ACCEPT | | `options_difficulty` | the prompt "pick a level" means difficulty, not a stage |
| Save comment | prompt | SAVE, a slot -> "Are you sure?" | name a save | text cursor in the comment box; "Please type in a comment. Press <Esc> when finished." **(verified)** | typing, Esc | | `save_comment` | |
| Saved | message | YES after the comment -> RETURN | confirm | slot thumbnail, comment, "Game was saved." **(verified)** | | | `save_saved` | |
| Play screen | screen | NEW, RETURN, LOAD | play | see section 4 | mouse, keys | | `gameplay_first_control`, `env_garden_corridor` | |
| Text bar | message | clicks on bars, items | numbers and names | "Remaining health: N of M points.", "Remaining power: ...", "HEALTH POTION" **(verified)** | | | `hud_life`, `hud_power`, `item_potion_named` | |
| Action bar | hud element | always in play | hands and abilities | two hand boxes and two ability boxes; the selected one has a white border **(verified)** | F3-F6, clicks | | `system_opsis_cold`, `system_kahpa_shock` | icons change with the form |
| Form panel | hud element | after the first obelisk | morph | one icon per owned form; as another form the first icon is Kirt **(verified)** | click an icon | the portrait and action bar change after ~300 frames **(verified)** | `system_maorin_morph`, `system_forms_caun` | |
| Portrait and score | hud element | always in play | who and how well | the current form's face, wounds, skull at death; score below **(verified)** | items dropped on it (eat/drink, source) | | `system_forms_grost`, `gameover_dying` | |
| Mega mode | screen | Tab -> Tab | bigger view | the view fills the left of the screen, the panels fold into a strip **(verified)** | Tab | | `system_mega_mode` | |
| Inventory Overview | screen | click the gold-outlined box -> click | all forms' hands and boxes | one row of portraits and hands, eight boxes each **(verified)** | click | | `inventory_overview` | |
| Automap | screen | F2 -> RETURN bar | where have I been | walked tiles with their floor pictures, the player mark, an overview map, "LEVEL 1", the current view small **(verified)** | click RETURN (F2 does not close it) **(verified)** | | `map_automap`, `map_automap_explored` | F2 opens but does not close it |
| Part change | transition | the black sparkling floor -> cutscene -> next part | move between parts | the Raven exit logo, a narrated cutscene and the next form's card **(verified)** | | | `env_teleporter_pad`, `cutscene_ruins`, `cutscene_zardaz`, `cutscene_maorin` | the CD version leaves and restarts the program here |
| Death | transition | Life 0 -> Option Screen | end of this game | skull portrait, darkened view **(verified)** | | | `gameover_dying`, `gameover_options` | no "You Have Died!" text was seen in this run |

## 3. Screen flow
- Power-on -> CD intro (ADPLAY, loops) -> [SHADOW.BAT starts RAVEN] -> attract demo -> Option Screen
  **(verified for each step by its own boot route)**
  - NEW -> "Are you sure?" -> YES -> play (Garden Ruins corridor)
  - LOAD -> slot -> YES -> play; SAVE -> slot -> comment -> Esc -> "Are you sure?" -> "Game was saved."
  - difficulty icon -> list -> ACCEPT
- Play -> F1 Option Screen (RETURN back) / F2 automap (RETURN bar back) / Tab Mega mode / gold box ->
  Inventory Overview -> click back
- Play -> sparkling floor -> exit logo -> cutscene and form card -> play in the next part
- Play -> Life 0 -> skull -> Option Screen (RETURN greyed)

## 4. Elements in detail
Play screen (`gameplay_first_control`):
- **View** (top left): the 3D world, the pointer as an arrow (walking direction) or a cross.
- **Power bar** (blue, top left) and **Life bar** (red, top middle); the **compass** letter between them
  (N, NE, E ...). A click on a bar writes the exact numbers in the text bar (`hud_life`, `hud_power`).
- **Portrait** (top right): the current form; wounds; skull at death (`gameover_dying`).
- **Score** under the portrait: 0 at the start, 200 after the first Boleth (`battle_boleth_punch`).
- **Side panel** under the score: picked-up items appear above the gold-outlined box (`item_potion_taken`); the
  box opens the Inventory Overview.
- **Action bar** (under the view): six boxes; hands three and four, abilities five and six, with the selected
  one framed white (`system_kahpa_shock`).
- **Form panel** (bottom right, 3x2): Maorin, Caun, Opsis / Kahpa, Ssair, Grost as Kirt (`system_forms_caun`
  shows the panel as Caun with Kirt first).
- **Text bar** (bottom): names and numbers.

## Open questions
- Size gems beside the portrait (manual): the click spot was not found.
- Whether the "You Have Died!" text appears on any path (not on the Boleth death of `gameover_dying`).
