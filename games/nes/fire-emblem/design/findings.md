# fire-emblem - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The first D-pad press after selecting a unit is swallowed
**Behavior:** after A selects a unit, its window shows; the first direction pressed only closes the window and
does not move the cursor. A route that counts squares ends one short (start set routes, 2026-11-30).
**Intended:** probably intended (closing the window), but it reads as a dropped input.
**Confidence:** (verified)
**Impact:** none for a player who watches the cursor; matters for automated routes.

## Select does nothing on a unit that has not moved; menu cursors do not wrap
**Behavior:** with the map cursor on a ready unit, Select is ignored; on an empty square or a moved unit it opens
the map menu. Up from LIST stays on LIST.
**Intended:** unclear.
**Confidence:** (verified, start set turns 1-3)
**Impact:** small; the player opens the menu from an empty square.

## CASTLE did not appear after Mars was placed by memory edit on a later turn
**Behavior:** with Gazack and the castle guards removed by editing memory on turn 4, Mars moved onto the gate
showed only Item / Standby; on turn 1 the same edit gives CASTLE (checkpoint ch1_castle).
**Intended:** not a game bug: some state our edit did not cover (unknown).
**Confidence:** (RAM)
**Impact:** none for play; noted for anyone warping units.

## Mars's Rapier does no damage to Mediuth
**Behavior:** level 1 Mars attacking Mediuth (Earth dragon) gets "No damage dealt."; the counter does 23.
**Intended:** yes: the final boss is meant to need the Falchion (source memory, not checked here).
**Confidence:** (verified for the Rapier)
**Impact:** the final chapter needs the Falchion.
