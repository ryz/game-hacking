# Amberstar - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## A goblin at 0 LP stays on the battle grid
**Behavior:** at `@battle` with a raised weapon damage ryz hits the goblin next to him for 42 LP; its life points
read 0 afterwards, yet four goblins are still drawn on the grid and in the view at the next round.
**Intended:** a monster at 0 LP is removed (probably once the round's events finish).
**Confidence:** (RAM) for the LP value; the removal was not seen.
**Impact:** none known; needs one more round to settle.

## Deep water kills a lone hero without warning
**Behavior:** on the world map the hero can walk onto open sea; after about ten squares of swimming ryz (4 LP)
dies and the death text follows (`gameover`).
**Intended:** swimming costs LP (the SWI ability), so a weak hero drowns (inferred).
**Confidence:** (verified) for the death; the LP loss per square was not measured.
**Impact:** an early trap for a player who wanders off the coast.
