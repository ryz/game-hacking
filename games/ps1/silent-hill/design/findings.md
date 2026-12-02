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

## Old Silent Hill stays empty until the scene outside the cafe has played
**Behavior:** the town overlay (map 10, map2_s00) sets "no enemy spawn" while event flag 146 is clear; the flag
is set by the scene outside the cafe ("Where could Cheryl have gone?"). With it set, dogs spawn from one of
three spawn tables (RAM 800F1CAC, chosen by zone flags 172-174) as soon as Harry is near their points
(`battle_dog_prowl`, `battle_dog_bite`). The capture of 2026-12-01 walked only Bachman Rd near the cafe, where
table 0 has no dog points: that is why it met nothing.
**Intended:** yes.
**Confidence:** (source: decompilation map2_s00.c) + (verified with warp saves).
**Impact:** none for a player.

## A save position on a roof is accepted
**Behavior:** a save whose x/z lies over a building loads Harry standing on the roof (y -6.0) in Old Silent
Hill; the camera then frames the street below without him (warp saves at (-52, 50) and (-58, 52)).
**Intended:** the game only ever saves at notebooks, so it never meets this.
**Confidence:** (RAM) y read back after CONTINUE.
**Impact:** warp saves must use ground points (spawn or map points from the decompilation).

## Examining needs the exact trigger point
**Behavior:** cross does nothing a unit or two away from an object (clock tower door, boiler, piano, hand
statue), even facing it; standing on the event's map point (decompilation `map_points.h`) and facing the
object, cross works at once (`system_tower_locked`, `system_piano_keys`).
**Intended:** probably (small trigger boxes).
**Confidence:** (verified) four objects.
**Impact:** a player has to walk right up to objects; routes should aim for the map point.
