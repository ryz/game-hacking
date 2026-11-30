# Ishar: Legend of the Fortress - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Area name kept after a map-section change
**Behavior:** walking east off x=35 loads the next section (CONT2.FIC ...) and resets x to 00, but the
area-name scroll keeps the last region's name (FRAGONIR after the land crossing at y=22, ANGARAHN after
crossing through the void corners) (verified: `env_red_oaks`, `env_deep_forest`).
**Intended:** unclear: names are probably set by region squares the warps skipped.
**Confidence:** (verified) for what is shown; the cause (inferred).
**Impact:** none for play; captions here avoid naming regions outside section 1.

## Facing byte 13F7E is a copy
**Behavior:** poking 13F7E and turning left+right does not always leave that facing; the same WARP route faces
east at one square and west or south at another (RAM, preview peeks).
**Intended:** the real facing lives elsewhere; 13F7E is the copy written for the save.
**Confidence:** (RAM).
**Impact:** routes check the facing with `--peek 13F7C:3` and add turns.
