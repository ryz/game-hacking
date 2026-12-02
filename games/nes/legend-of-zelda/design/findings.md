# legend-of-zelda - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The CONTINUE screen ignores the D-pad
**Behavior:** on CONTINUE / SAVE / RETRY only Select moves the heart; down does nothing and Start then picks
CONTINUE (`30_choose_save` start set, route `@s_gameover,select`).
**Intended:** probably Select by design, as on the Select screen; unusual for a menu with a vertical list.
**Confidence:** (verified)
**Impact:** a player pressing down and Start continues without saving.

## The ending can be reached without Ganon (room warp)
**Behavior:** warping straight into Zelda's room in Level 9 (`gameplay_zelda`) and walking up to her runs the full
ending, staff roll and "another quest" screen (`ending_rescue` .. `ending_another_quest`); the ring of fire does
not stop Link. Forcing the ending mode directly instead stalls in the room.
**Intended:** the room is normally reached only after Ganon dies.
**Confidence:** (verified) for the warp; normal play cannot get there without the Ganon fight (source).
**Impact:** none in normal play; a cataloguing shortcut.

## Heart containers are not held up
**Behavior:** walking onto Aquamentus's heart container adds the heart at once without the held-up pose that the
sword and Triforce get (`system_heart_pickup`).
**Intended:** likely intended (small pickups are not held).
**Confidence:** (verified)
**Impact:** none.
