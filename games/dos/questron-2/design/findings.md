# Questron II (DOS) - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Encounters follow the step count, not the place
**Behavior:** pacing east and west from four distant squares (43,48; 30,22; 59,14; 12,25) after the same start
met the same Sovan Priest at the same step (37), whatever the wait before pacing (13 to 251 frames); later
encounters (Slasher Boar at 44, Grub Snuffler at 110) came at the same counts too (`work/plan` scans, shots
`battle_priest`, `battle_grub`).
**Intended:** unclear; the manual implies regional creatures.
**Confidence:** (verified) for Landor's west and north; not tested on the second continent.
**Impact:** a player who reloads and walks the same number of steps meets the same creatures.

## Death returns the hero with full supplies
**Behavior:** killed with 163 food and 200 gold, the hero was resurrected by a lake with 200 H.P., 200 food
and 200 gold (`gameover_died`, `gameover_restart`).
**Intended:** probably the state of the last save (here the new character); not checked with a later save.
**Confidence:** (verified) for one death; (inferred) for the rule.
**Impact:** death costs position and progress since the save, not money.

## The panel shows the old gold after a purchase
**Behavior:** after buying three Magic Missiles the left panel still read 1873 gold until the next command
(1783 afterwards) (`shop_spell_bought`, `menu_cast_missile`).
**Intended:** a redraw left out of the shop screen.
**Confidence:** (verified).
**Impact:** cosmetic.

## The Gold Key does nothing at the castle door south of the Hall of Maps
**Behavior:** Use Item, Gold Key next to the closed door at square (16,22) of Redstone Castle: "Nothing
happens"; walking into it: "You can't go that way". Both Halls were reached by moving the hero inside for
this catalogue, so the way in for a player is not known.
**Intended:** the rumours say "The gold key will unlock the Hall of Visions".
**Confidence:** (verified) behaviour; (source) intent.
**Impact:** open: the right door or the right approach is still to be found.
