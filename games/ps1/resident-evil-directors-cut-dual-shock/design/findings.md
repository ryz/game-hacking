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

## A weapon written into a slot can still be equipped after the next room load
**Behavior:** an item poked into slot 1 (`poke:800C8784=0307`, shotgun with 7 shells) shows as the knife's
picture with the count 7 on the status screen, but once a door has been passed EQUIP on that slot arms the
shotgun: Jill fires it and the count drops 7, 6, 5 (`gameplay_shotgun_fire`, `battle_hunter_slash`). Writing the
equipped-weapon bytes (800C5126 = weapon id, 800C8689 = slot) without the menu leaves Jill unarmed.
**Intended:** the status screen draws from its own copy of the list, refreshed on room load.
**Confidence:** (RAM).
**Impact:** none for a player; a shortcut for captures (no item-box route needed).

## Warped rooms keep story-gated creatures away
**Behavior:** rooms whose creatures sit inside a flag test in the init script (Yawn's attic: `04 00 00 01`, then
`04 00 10 01`) show no creature after a door warp; holding the test byte at 0 while the room loads (RAM
0x8014FAAD, file offset 0x2D6AD + 0x80122400) did not bring Yawn either. Crows, wasps, adders and sharks also
stayed away in their rooms.
**Intended:** the creatures belong to story moments (Richard's poisoning, the painting puzzle).
**Confidence:** (RAM) for the test; the reason for the others (inferred).
**Impact:** none for a player; these creatures need the real story flags (flag array not found yet).

## Zombies do not feed on a dead Jill
**Behavior:** in seven deaths by zombies (five rooms, one to three zombies) the killer stands over the body until
the white fade; no zombie kneels to feed, although the game has a feeding pose (Kenneth's zombie).
**Intended:** unclear; the feeding pose is used for the scripted Kenneth scene only.
**Confidence:** (verified) for the seven deaths.
**Impact:** none.
