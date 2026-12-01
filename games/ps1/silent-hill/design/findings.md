# Silent Hill - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The cafe door needs a second press
**Behavior:** with the knife and the map taken, the first cross at the cafe door often does nothing; one step
forward and cross again starts the radio scene (checkpoint `cafe_door`).
**Intended:** the door's trigger zone is small and wants Harry right against it (source: decompilation trigger box).
**Confidence:** (verified)
**Impact:** none for a player; routes must step forward before pressing.

## The Air Screamer's body blocks the aisle
**Behavior:** after the fight the creature lies over a table and Harry cannot walk the aisle between the window
booths and the door from the radio table (checkpoint `cafe_radio`); the route to the door poked his position.
**Intended:** unclear; another path along the counter probably exists.
**Confidence:** (verified) blocked on two tries, (inferred) for the other path.
**Impact:** a player may have to go around.

## Low health does not change the item ring picture at once
**Behavior:** health poked to 44.7 and 11.4 before opening the item screen gave the same picture as full health
(`hp_orange`/`hp_red` previews).
**Intended:** the status colour may live on the Status tab, or be refreshed only by damage.
**Confidence:** (RAM)
**Impact:** none known.
