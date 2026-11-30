# MechWarrior - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Oshika, April 3024: new game, Blazing Aces (G. Braver, Jenner), 1,036,000 C-bills; saved as game 1 'RYZ' | `pow,TITLE,!,space,w120,space,w120,space,w120,settle,up,w20,kpenter,w90,kpenter,w120,settle,type:ryz,w30,kpenter,w120,settle` | `5552fdb816fd` | 2026-11-30 |
