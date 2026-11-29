# Resident Evil 3: Nemesis - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The start alley has no door
**Behavior:** R10D (the burning alley of the first control) has no door record; the way on is to climb the
dumpster at the alley end (cross) and walk forward: a scripted scene (zombie crowd, overhead shot, a door) carries
Jill into the warehouse (start set 15-24, checkpoint `s_warehouse`).
**Intended:** yes, a set piece.
**Confidence:** (verified)
**Impact:** none; warp tools cannot reach R10D from elsewhere.

## First cross after an item prompt is dropped
**Behavior:** at "Will you take the Ink Ribbon?" the first cross after the text finished did nothing; the second
took the ribbon (route of `s_saved`).
**Intended:** probably input lock while the prompt settles.
**Confidence:** (verified, one case)
**Impact:** routes need a second press.

## Poked inventory slots do not show, the item box does
**Behavior:** items written to 800D2134 stay invisible on the status screen; items written to the item box
(800D21DC) show in the box and can be taken out normally (`system_item_box_take`).
**Intended:** the status screen keeps its own copy.
**Confidence:** (verified)
**Impact:** capture recipe only.
