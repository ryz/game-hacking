# Sweet Home - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the game's own battery save: copy it next to your ROM as `<rom name>.sav` in any emulator, then Continue. `.state` = Mesen libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Game start: entrance hall (room 55) after the intro, all five alive, default names, saved via field menu SAVE | `pow,TITLE,settle,NEWGAME,settle,a,settle,w20,down*5,w20,a,w60,a,w120,settle,a,w120,settle,a,w60,settle` | `6f3bde241b52` | 2026-11-30 |
| 02_first_fresco | `02_first_fresco.sav` | Asuka in the first room on the left after examining the first fresco; glass cleared; all five alive, default names | `pow,TITLE,settle,NEWGAME,settle,GLASS,settle,HALL,settle,right:40,w120,settle,a,w30,right:40,w150,settle,left:80,w30,settle,up:60,w30,settle,w200,settle,up:150,w60,settle,up:4,w10,a,w20,down:4,w20,down:4,w20,down:4,w20,down:4,w20,a,w120,settle,down:4,w20,a,w60,settle,a,w40,down:4,w20,down:4,w20,down:4,w20,down:4,w20,down:4,w20,a,w120,a,w150,a,w100,settle` | `33ca2a1b6f0d` | 2026-11-30 |
