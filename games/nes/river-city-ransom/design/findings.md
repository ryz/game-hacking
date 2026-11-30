# river-city-ransom - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Poked enemy Stamina 0 does not knock a student out
**Behavior:** writing 0 into an enemy's Stamina leaves him standing and frozen in place; he neither fights nor
falls (route `@pw_max,WARP:08,w480,poke:04C1=00,poke:04C2=00`).
**Intended:** knock-outs are decided when a hit lands, not by the value alone.
**Confidence:** (RAM)
**Impact:** none in play; cheat tools must lower Stamina and then land a hit.

## Area 05 dead end on the girder
**Behavior:** after Moose is beaten Alex stops at the right end of the girder (x about 0x1F6) and the area does
not scroll on (fight bot route in the playbook, Bosses).
**Intended:** unclear: the way on to Waterfront Mall (06) may need Rocko or an exit not found here.
**Confidence:** (inferred)
**Impact:** none for the catalogue (the WARP reaches area 06).
