# WinBack: Covert Operations - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

## The save note is created on the title, before anything is played
**Behavior:** pressing Start on PRESS START with an empty Controller Pak in controller 1 writes the game's
9-page note at once; with the note present the same press shows "SYSTEM DATA ON CONTROLLER PAK 1 HAS BEEN
LOADED." (checkpoints `title` -> `modes`; the note table of `../saves/00_note.sav`).
**Intended:** yes: options, records and unlocks live in the same note as the story files.
**Confidence:** (verified)
**Impact:** a Pak with fewer than 9 free pages cannot be used at all; pulling the Pak after the title makes
STORY offer LOAD GAME and then report "WINBACK GAME DATA NOT FOUND. INSERT ORIGINAL CONTROLLER PAK." (verified:
the same situation arose here from an emulator state without the Pak's contents).

## Unlock codes last only if saved by hand
**Behavior:** the button codes for Trial, Max Power, Sudden Death and all versus characters add their modes
for the session; they are kept across power cycles only after OPTION > CONTROLLER PAK > SAVE (verified:
`../saves/01_unlocked.sav` made that way shows all three modes from power-on, checkpoint `u_modes`; whether
they would also be written by a later story save is not known).
**Intended:** unclear.
**Confidence:** (verified) for the hand save; (inferred) that nothing else writes them: the Pak was unchanged
after a code and a new game start.
**Impact:** a player who enters a code and switches off loses it.

## Several codes fit into one title visit only by going back
**Behavior:** each code ends with Start, which also opens the mode menu; B returns to PRESS START, where the
next code can be typed (verified: four codes in a row). The title itself times out into the demo after a few
seconds, so a code has to be typed briskly.
**Intended:** unclear.
**Confidence:** (verified)
**Impact:** convenience only.
