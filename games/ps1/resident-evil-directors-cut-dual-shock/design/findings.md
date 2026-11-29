# Resident Evil: Director's Cut - Dual Shock Ver. - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The hall search unlocks the first doors only after a trip up the stairs
**Behavior:** after Barry's rescue Jill returns to the main hall; every 1F door then answers "I've got to search
this hall first!" and the typewriter table "There is no time to check it." (start set `22_no_time`,
`24_search_hall`). Checking the front door plays a short scene with Barry, but the doors stay shut; walking up
the stairs to the 2F landing and back down plays the search scene (Barry talks and leaves) and opens the hall
(start set `25_hall_2f`, `26_barry_search`). The 2F landing itself is closed off at that point (Jill cannot leave
it by any direction, checkpoint `s_hall_2f`).
**Intended:** a scripted "look around the hall" beat; the trigger is the stairs (and, from the room script, the
dining-room door or the typewriter table once Barry's walk is done).
**Confidence:** (verified) for the sequence; the exact trigger conditions (inferred) from the room script.
**Impact:** a new player can wander the hall for a while without a hint; nothing is lost.

## Items placed in slots from outside do not appear until moved through a box
**Behavior:** an item written straight into a slot stays invisible on the status screen and in the item box
screen; the same item put into the item box and taken out shows with its picture and name
(`system_item_box_take`).
**Intended:** the status screen keeps its own list, rebuilt when items move.
**Confidence:** (RAM).
**Impact:** none for a player; matters only for cheats and save editors.
