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

## The first C-Up in cover is swallowed
**Behavior:** with Jean-Luc's back to a wall (stage 1, the first container), the first press of C-Up does not
change the weapon; the second selects the sub-machine gun, the third the shotgun, the fourth the rocket
launcher (verified in Max Power, `act_smg_fire`, `act_shotgun_fire`, `act_rocket_aim`).
**Intended:** unknown; possibly the first press only opens the weapon change.
**Confidence:** verified for this one position; not tested in the open.
**Impact:** a weapon change under fire costs one press more than expected.

## A low crate gives no wall cover
**Behavior:** A in front of the low wooden crate of stage 1 does not put Jean-Luc's back to it; he stays
standing. Z crouches behind it, and R then stands him up to aim over the top (verified, `sys_cover_low`,
`sys_aim_over_low`; his position was forced to the crate, the presses are real).
**Intended:** probably: the tutorial teaches the wall (A), the corner (R) and the crouch (Z), and has no
lesson for low cover (game text).
**Confidence:** verified for this one crate; other low objects (railings, desks) not tried.
**Impact:** behind low cover the player has no pose that says "safe", and standing up to aim shows the whole
upper body.

## A stage's result screen has two forms
**Behavior:** a stage cleared in the story ends with the results, TOTAL POINTS and SAVE?; the same stage
cleared in Trial ends without the save question and returns to the stage list (RAM: the capture run switched
a Trial stage to the story form in memory to reach `stage_clear_results`, `save_prompt`, `save_file_list`).
**Intended:** yes.
**Confidence:** both forms are verified on screen (`stage_clear_trial`: the last line is TOTAL BEST POINTS, then
the stage list with the new record, `menu_trial_record`).
**Impact:** Trial cannot be used to make progress in the story.

## Nothing confirms a save
**Behavior:** after a file is chosen on FILE SELECT the screen goes black for some seconds and the next
stage's opening scene starts; the line "GAME SAVED." from the game's text did not appear (verified,
`save_file_list`; the file is there afterwards: `save_load_file_list`).
**Intended:** unknown; the line may belong to another path (overwriting, or saving from OPTION).
**Confidence:** verified once, on an empty file.
**Impact:** the player has to trust the write.

## The soldier in black behind the first containers
**Behavior:** after the first soldier of stage 1 is shot, walking on past the container brings a soldier in
black to arm's length; Jean-Luc's life went from 100 to 0 in about three seconds (verified once, set `start`:
`32_soldier_ambush`, `33_killed`).
**Intended:** probably: the game teaches approaching corners with the weapon up.
**Confidence:** seen once; what he hits with (a burst at close range, a blow) is not established.
**Impact:** running on after the first kill ends the first attempt.

## The last stage holds two fights, and its forced clear leads nowhere
**Behavior:** stage 31 opens on Dan at the world-map screens; when he is beaten a long scene plays in which he
explains his betrayal, then Cecile attacks in the same room with a full BOSS bar; when she falls the game
shows STAGE-31 CLEAR and SAVE? like any stage (verified: `cutscene_dan_falls_stage31`, `boss_stage31_cecile`,
`cutscene_cecile_falls_stage31`, `stage_clear_stage31`; both fights were ended by memory changes in a stage
entered through Trial). After that screen nothing follows: the picture stays black, the stage counter
reads 32, and Jean-Luc can still be moved in the unseen room (RAM).
**Intended:** no. In real play an ending and credits must follow (staff names and MISSION COMPLETE are in the
cartridge's text); what starts them was not found. A second version of Cecile's entrance exists for a
mission in which the satellite has fired three times (`cutscene_cecile_space_junk_stage31`), so the last
stage reads story markers that a stage entered through Trial does not carry.
**Confidence:** the black screen is verified on three routes; the cause is inferred.
**Impact:** none for players; for this reference the ending is still missing.
