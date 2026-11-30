# Questron II - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | ryz just created (Plebe, 200 HP/food/gold, dagger, rawhide), saved with End Game on the start square south of Folman | `pow,TITLE,settle,space,w60,settle,c,w60,enter,w60,type:ryz,w20,enter,w60,right,enter,w60,space,w300,settle,space,w120,settle,space,w120,settle,e,w60,y,w300,settle` | `886f77aff7b1` | 2026-11-30 |
