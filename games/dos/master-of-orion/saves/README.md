# Master of Orion - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Year 2300, turn 1 at Sol: Human, blue, emperor ryz, Medium galaxy, 3 opponents, Simple (F10 Continue file SAVE7.GAM) | `pow,BOOT,w1280,w300,esc,w200,settle,NEWGAME,SP*5,settle,f10,w120,settle` | `c71827c9e282` | 2026-11-30 |
| 02_turn130 | `02_turn130.sav` | About 130 turns in (no orders given): Sol only, contact with Alkari and Meklar, AI colonies nearby (F10 Continue file SAVE7.GAM; the game's per-turn SAVE8-117.GAM files were left out of the ZIP) | `pow,BOOT,w1280,w300,esc,w200,settle,NEWGAME,SP*5,settle,T5*26,settle,f10,w120,settle` | `9d089f0b0f59` | 2026-11-30 |
