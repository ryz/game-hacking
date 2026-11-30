# fire-emblem - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the game's own battery save: copy it next to your ROM as `<rom name>.sav` in any emulator, then Continue. `.state` = Mesen libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 02_chapter2 | `02_chapter2.sav` | File 1: chapter 2 (Pirates of Garda) start, saved by the game after clearing chapter 1 (seize set up by pokes); Mars, Jeigan, Kain, Abel, Doga, Gordon, Sheeda at level 1, 2000G (Oguma's group joins only when chapter 2 starts, so it is not in the file); loads through LOAD FILE as "FILE 1: MAP 2" (verified 2026-11-30) | `pow,TITLE,!,settle,NEWGAME,settle,poke:6AA0=06,poke:6AA1=05,poke:736F=2A,poke:7388=30,poke:7078=00,poke:730E=30,select,w30,a,w60,a,w60,a,w60,up,w20,up,w20,a,w60,settle,a,w400,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,a,w150,settle,b,w30,settle` | `db86c31cc343` | 2026-11-30 |
