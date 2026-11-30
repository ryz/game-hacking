# MechWarrior - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Oshika, April 3024: new game, Blazing Aces (G. Braver, Jenner), 1,036,000 C-bills; saved as game 1 'RYZ' | `pow,TITLE,!,space,w120,space,w120,space,w120,settle,up,w20,kpenter,w90,kpenter,w120,settle,type:ryz,w30,kpenter,w120,settle` | `5552fdb816fd` | 2026-11-30 |
| 02_oshika_june | `02_oshika_june.sav` | Game RYZJUNE: Oshika, June 3024, after retreating from the first battle (Jenner 99 %, 1.0 M C-bills, contract lost) | `pow,TITLE,!,space,w120,space,w120,space,w120,settle,down,w20,down,w20,kpenter,w90,kpenter,w120,settle,kpenter,w120,left,w20,kpenter,w120,settle,kpenter,w120,settle,w300,settle,w300,settle,space,w4500,right:30,w60,right:25,w120,right:30,z,w20,up:40,w300,right:15,w300,right:35,w200,right:90,w30,enter,w20,right:8,tab,w60,esc,w60,y,w900,settle,kpenter,w300,settle,SAVE:ryzjune,settle` | `9b2186f3c22c` | 2026-11-30 |
