# MechWarrior - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Repair price of a mech changes between offer and purchase
**Behavior:** the Shadow Hawk offered on Oshika in April 3024 lists a repair cost of 1,499,566 (`shop_offer_shadowhawk`);
bought there and repaired on Tharkad in May 3024, Repair all charged 1,291,100 (`system_repair_all`, wealth 2,163,480 to 872,380).
**Intended:** probably repair prices that depend on the planet (a capital's better facilities) or on the date.
**Confidence:** (verified) both numbers; the cause (inferred).
**Impact:** repairing at a capital may be cheaper; worth checking before paying.

## Enemies that do not come to the player
**Behavior:** in the first two Kessel contracts the player who stands still never gets attacked: in Defense of field
com unit no enemy is drawn before the mission fails after about 80 s (`gameover_debrief_fail`); in Temporary relief of
forces a medium mech appears on the horizon after about 60 s and walks across the field without closing in or firing
(`battle_enemy_sighted`, combat bot sheets).
**Intended:** unclear; defence missions may expect the player to move to the defended object.
**Confidence:** (verified) behaviour; (inferred) intent.
**Impact:** a new player who waits sees an empty desert and a failure; the first fight has to be sought out.

## Copy protection removed in this copy
**Behavior:** the pilot-ID check answers "Authorization confirmed!" without a question (`boot_authorization`).
**Intended:** the original asks a code from the manual (ROM text "CODE CHECK"); this 1996 repack carries NeverLock.
**Confidence:** (verified).
**Impact:** none for play.
