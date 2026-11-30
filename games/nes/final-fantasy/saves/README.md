# Final Fantasy - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the game's own battery save: copy it next to your ROM as `<rom name>.sav` in any emulator, then Continue. `.state` = Mesen libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Corneria Inn save right after a new game: ryz Fighter, cond Black Belt, ebo White Mage, cubi Black Mage, all L1, 370 G, no items | `pow,TITLE,settle,NEWGAME,settle,up:16*3,left:16*2,w120,settle,LOC:04:0C,up:16,w120,a,w120,a,w120,a,w120,a,w120,settle` | `067851ab5a0a` | 2026-11-30 |
