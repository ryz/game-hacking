# WIN BACK - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the core's save memory, 296,960 bytes: EEPROM (2 KiB), four Controller Paks (32 KiB each), SRAM (32 KiB), FlashRAM (128 KiB), in that order. Rename it to the game's `.srm` for RetroArch's Mupen64Plus-Next core; other emulators want the part the game uses as its own file (.eep, .mpk, .sra, .fla). `.state` = Mupen64Plus-Next libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 00_note | `00_note.sav` | Controller Pak with WinBack's own note as the game creates it when Start is pressed on the title (no game saved yet); used as the sav: prefix of every checkpoint after the title, see playbook Emulation notes | `pow,TITLE,start,w180` | `ca333b76a2e6` | 2026-12-08 |
