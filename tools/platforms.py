"""Platform registry: one entry per supported system. Everything platform-specific lives here, so another system
(GBA, ...) is added by writing one Backend subclass and one PLATFORMS entry; the tools above it
(emu.py, play.py, shoot.py, intake.py) only use the Backend interface.

Backend interface (what the tools rely on):
  keys                       set of button names usable in tokens
  extensions                 ROM file extensions
  native_size                (w, h) of a screenshot at scale 1 (default model)
  identify(data) -> dict     header facts for game.json (title, model guess, ...)
  open(rom, model, seed, turbo, sav) -> self      load the ROM, power on
  input(keys)                set held buttons (list, [] = release)
  frames(n)                  run n frames
  screen() -> bytes          PNG of the current frame, native size
  screen_png(path)           write it
  save_state(path) / load_state(path)
  peek(addr, n, bank=None) -> bytes, poke(addr, data)
  ram_search(expr) / ram_search_reset()   cheat-search style narrowing (optional)
  gameshark(code), apply_game_genie(rom, code), poke_bank()   the platform's cheat formats (optional)
  regs() -> dict             at least {"pc": "..."} for logs
  close()
"""
import os, re, sys, zlib

FLAT = 3          # a frame this many times wider than high has non-square pixels (DOS 640x200)
ASPECTS = ("rowdouble", "coldouble", "native")


def nonsquare(w, h):
    """'flat' for a frame whose pixels are too wide to show 1:1 (width >= 3 x height: DOS 640x200), 'tall' for one
    whose pixels are too narrow (higher than wide: PlayStation 320x480 interlaced), None otherwise."""
    if (w, h) == (256, 384):        # Nintendo DS: two 256x192 screens one above the other, square pixels
        return None
    if w >= FLAT * h:
        return "flat"
    if h > w:
        return "tall"
    return None

HERE = os.path.dirname(os.path.abspath(__file__))


class Backend:
    keys = set()
    extensions = ()
    native_size = (0, 0)
    emulator = "emulator"      # named in saves/README.md: who can load the .state files
    ENDIAN = "le"              # default byte order of multi-byte values (RAM watches, set:); "be" on the 68000

    def ram_search(self, expr, wide=False):
        raise NotImplementedError("RAM search is not available on this platform")

    def ram_search_reset(self):
        raise NotImplementedError("RAM search is not available on this platform")


# ------------------------------------------------------------------ Game Boy / Game Boy Color (gbemu-cli)
GB_CART = {0x00: "ROM", 0x01: "MBC1", 0x02: "MBC1+RAM", 0x03: "MBC1+RAM+BATTERY", 0x05: "MBC2",
           0x06: "MBC2+BATTERY", 0x0F: "MBC3+TIMER+BATTERY", 0x10: "MBC3+TIMER+RAM+BATTERY", 0x11: "MBC3",
           0x12: "MBC3+RAM", 0x13: "MBC3+RAM+BATTERY", 0x19: "MBC5", 0x1A: "MBC5+RAM", 0x1B: "MBC5+RAM+BATTERY",
           0x1C: "MBC5+RUMBLE", 0x1D: "MBC5+RUMBLE+RAM", 0x1E: "MBC5+RUMBLE+RAM+BATTERY", 0x20: "MBC6",
           0x22: "MBC7+SENSOR+RUMBLE+RAM+BATTERY", 0xFC: "POCKET CAMERA", 0xFE: "HuC3", 0xFF: "HuC1+RAM+BATTERY"}
GB_RAM = {0: 0, 1: 2, 2: 8, 3: 32, 4: 128, 5: 64}     # KiB


class GameBoy(Backend):
    """gbemu-cli (headless SameBoy). Models: dmg (grey), cgb, sgb (256x224 with border), agb."""
    keys = {"a", "b", "start", "select", "up", "down", "left", "right"}
    extensions = (".gb", ".gbc", ".sgb")
    native_size = (160, 144)
    emulator = "SameBoy"
    BIN = os.path.join(HERE, "gbemu-cli", "build", "gbemu")

    @staticmethod
    def identify(data):
        h = data[0x134:0x150]
        cgb = h[0x143 - 0x134]
        title_len = 11 if cgb in (0x80, 0xC0) else 16
        title = bytes(h[:title_len]).split(b"\x00")[0].decode("ascii", "replace").strip()
        chk = 0
        for b in data[0x134:0x14D]:
            chk = (chk - b - 1) & 0xFF
        sgb = data[0x146] == 0x03
        return {
            "header_title": title,
            "cgb_flag": "cgb_only" if cgb == 0xC0 else "cgb_enhanced" if cgb == 0x80 else "dmg",
            "sgb": sgb,
            "cart_type": GB_CART.get(data[0x147], "0x%02X" % data[0x147]),
            "rom_kib": 32 << data[0x148] if data[0x148] < 9 else None,
            "ram_kib": GB_RAM.get(data[0x149]),
            "region": "Japan" if data[0x14A] == 0 else "Overseas",
            "version": data[0x14C],
            "header_checksum_ok": chk == data[0x14D],
            "platform": "gbc" if cgb in (0x80, 0xC0) else "gb",
            # default capture model: colour for CGB games, the original grey DMG for the rest
            "model": "cgb" if cgb in (0x80, 0xC0) else "dmg",
        }

    # ---- cheat formats (GB/GBC). GameShark: write every frame; Game Genie: ROM patch.
    @staticmethod
    def gameshark(code):
        """'TTVVAAAA' -> (bank or None, addr, value). Type 01 = the mapped bank; 8n/9n = RAM bank n of the
        address's banked region (cart RAM A000-BFFF, CGB WRAM D000-DFFF). Address low byte first: 0109A2C0 =
        write 09 to C0A2. (EnHacklopedia "Hacking Gameboy"; SameBoy Core/cheats.c GB_import_cheat.)"""
        c = code.replace("-", "").strip()
        if len(c) != 8:
            raise ValueError("GameShark code must be 8 hex digits: %r" % code)
        t, v, lo, hi = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(c[6:8], 16)
        bank = None if t == 0x01 else (t & 0x0F)
        return bank, hi << 8 | lo, v

    @staticmethod
    def game_genie(code):
        """'ABC-DEF[-GHI]' -> (addr, value, compare or None). value = AB, addr = (F^F)CDE,
        compare = ror(GI, 2) ^ 0xBA (H unused). Same as SameBoy Core/cheats.c GB_import_cheat."""
        d = [int(x, 16) for x in code.replace("-", "").strip()]
        if len(d) not in (6, 9):
            raise ValueError("Game Genie code must be 6 or 9 hex digits: %r" % code)
        value = d[0] << 4 | d[1]
        addr = (d[5] ^ 0xF) << 12 | d[2] << 8 | d[3] << 4 | d[4]
        cmp_ = None
        if len(d) == 9:
            g = d[6] << 4 | d[8]
            cmp_ = (((g >> 2) | (g << 6)) & 0xFF) ^ 0xBA
        return addr, value, cmp_

    @classmethod
    def apply_game_genie(cls, rom, code):
        """Patch a ROM bytearray like the device would: the address in bank 0, or in every switchable bank (the
        device patches whatever bank is mapped), only where the compare byte matches. Returns patched offsets."""
        addr, value, cmp_ = cls.game_genie(code)
        if addr >= 0x8000:
            raise ValueError("Game Genie address %04X is not ROM" % addr)
        if addr < 0x4000:
            offs = [addr]
        else:
            offs = [b * 0x4000 + (addr - 0x4000) for b in range(1, max(2, len(rom) // 0x4000))]
        done = []
        for o in offs:
            if o < len(rom) and (cmp_ is None or rom[o] == cmp_):
                rom[o] = value
                done.append(o)
        return done

    def poke_bank(self, bank, addr, data):
        """Write RAM bank n of a banked region (GameShark 8n/9n): cart RAM A000-BFFF, WRAM D000-DFFF."""
        if 0xA000 <= addr < 0xC000:
            self.g.mem_write(None, list(data), region="cart_ram", offset=bank * 0x2000 + (addr - 0xA000))
        elif 0xD000 <= addr < 0xE000:
            self.g.mem_write(None, list(data), region="wram", offset=bank * 0x1000 + (addr - 0xD000))
        else:
            self.poke(addr, data)

    def open(self, rom, model="cgb", seed=1, turbo=True, sav=None):
        sys.path.insert(0, os.path.join(HERE, "gbemu-cli", "cli", "py"))
        from gbemu import GBEmu
        if not os.path.exists(self.BIN):
            raise SystemExit("gbemu-cli missing: run sh tools/setup_emu.sh")
        self.g = GBEmu(self.BIN)
        self.g.load_rom(os.path.abspath(rom), model=model, seed=seed, sav=sav and os.path.abspath(sav))
        if turbo:
            self.g.cmd("turbo", on=True)
        return self

    def input(self, keys):
        self.g.input_set(list(keys))

    def frames(self, n):
        if n > 0:
            self.g.run_frames(n)

    def screen(self):
        return self.g.screenshot()

    def screen_png(self, path):
        self.g.screenshot_png(os.path.abspath(path), scale=1)

    def save_state(self, path):
        self.g.snapshot_save(path=os.path.abspath(path))

    def load_state(self, path):
        self.g.snapshot_load(path=os.path.abspath(path))

    def peek(self, addr, n, bank=None):
        return bytes(self.g.mem_read(addr, n, bank=bank))

    def battery(self, size):
        """The cartridge RAM (battery save) as an emulator .sav file: `size` bytes from offset 0."""
        return bytes(self.g.mem_read(0, size, region="cart_ram", offset=0))

    def poke(self, addr, data):
        self.g.mem_write(addr, list(data))

    def ram_search(self, expr, wide=False):
        return self.g.mem_search(expr, wide=wide, max_results=64)

    def ram_search_reset(self):
        self.g.mem_search_reset()

    def regs(self):
        r = self.g.regs()
        return {"pc": r["pc"], "bank": r["banks"]["rom"]}

    def close(self):
        self.g.close()


# ------------------------------------------------------------------ libretro cores (in-process, tools/lrcore.py)
class Libretro(Backend):
    """Shared part of the backends that run a Mesen libretro core patched with retro_mesen_peek/poke/pc
    (tools/mesen-debug.patch, tools/mesen-s-debug.patch). Subclasses set SO, ADDR_MASK, PC_FORMAT, SEARCH and
    call _open() with the core options; a core with other debug symbols overrides _bind (Sms)."""
    SO = None
    ADDR_MASK = 0xFFFF
    PC_FORMAT = "%04x"
    SEARCH = []                 # RAM search ranges (addr, size)

    def _open(self, rom, options, sav):
        import ctypes, tempfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh" % self.emulator)
        # A private empty save directory: the core must never pick up a battery file from an earlier run.
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.c = lrcore.Core(self.SO, os.path.abspath(rom), system_dir=self.tmp, save_dir=self.tmp, options=options)
        self._bind(self.c.L)
        if sav:
            data = open(sav, "rb").read()
            ram = self.c.memory(lrcore.MEM_SAVE_RAM)
            if ram is None:
                raise SystemExit("this cartridge has no battery RAM; %s cannot be loaded" % sav)
            ctypes.memmove(ram, data, min(len(data), len(ram)))
        self.c.size = self.native_size
        self._search = None
        return self

    def _bind(self, L):
        import ctypes
        L.retro_mesen_peek.restype, L.retro_mesen_peek.argtypes = ctypes.c_uint8, [ctypes.c_uint32]
        L.retro_mesen_poke.restype, L.retro_mesen_poke.argtypes = None, [ctypes.c_uint32, ctypes.c_uint8]
        L.retro_mesen_pc.restype = ctypes.c_uint32

    def input(self, keys):
        self.c.keys = set(keys)

    def frames(self, n):
        if n > 0:
            self.c.run(n)

    def image(self):
        """The current frame as a PIL image (subclasses crop or convert here)."""
        return self.c.image()

    aspect = None                   # game.json "aspect", set by emu.open_game

    def shaped(self):
        """The frame every tool writes: image() with the game's aspect rule (game.json "aspect", owner's rule
        2026-11-21, decided per game). A flattened frame (width >= 3 x height, e.g. DOS 640x200, shown 4:3 on
        a real monitor) is row-doubled with "rowdouble" (lossless, 640x400); a tall frame (higher than wide,
        e.g. PlayStation 320x480 interlaced) is column-doubled with "coldouble" (lossless, 640x480; owner's
        decision 2026-12-01, Silent Hill); "native" keeps both; with no decision a warning asks for one
        (shoot.py --publish refuses). Other frames are never touched."""
        im = self.image()
        kind = nonsquare(im.width, im.height)
        if kind == "flat" and self.aspect == "rowdouble":
            return im.resize((im.width, im.height * 2), 0)      # 0 = Image.NEAREST: each row twice
        if kind == "tall" and self.aspect == "coldouble":
            return im.resize((im.width * 2, im.height), 0)      # each column twice
        if kind and self.aspect is None and not getattr(self, "_aspect_warned", False):
            self._aspect_warned = True
            sys.stderr.write("warning: %dx%d frame has non-square pixels (%s): ask the owner, then set game.json "
                             "\"aspect\" to \"%s\" or \"native\"\n"
                             % (im.width, im.height, kind, "rowdouble" if kind == "flat" else "coldouble"))
        return im

    def screen(self):
        import io
        b = io.BytesIO()
        self.shaped().save(b, "PNG")
        return b.getvalue()

    def screen_png(self, path):
        self.shaped().save(os.path.abspath(path), "PNG")

    def save_state(self, path):
        open(os.path.abspath(path), "wb").write(self.c.serialize())

    def load_state(self, path):
        self.c.unserialize(open(os.path.abspath(path), "rb").read())

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the mapped address space only (no bank argument)")
        return bytes(self.c.L.retro_mesen_peek((addr + i) & self.ADDR_MASK) for i in range(n))

    def poke(self, addr, data):
        for i, b in enumerate(bytes(data)):
            self.c.L.retro_mesen_poke((addr + i) & self.ADDR_MASK, b)

    def battery(self, size):
        """The battery RAM as an emulator .sav file (the core's real size; `size` is only the header's guess)."""
        import lrcore
        ram = self.c.memory(lrcore.MEM_SAVE_RAM)
        if ram is None:
            raise SystemExit("this cartridge has no battery RAM")
        return bytes(ram)

    # ---- RAM search (cheat-search style): the first call takes a snapshot and applies the filter with
    # old == new; later calls keep the addresses where the expression holds. Names: new, old.
    def _snapshot(self, wide):
        out = {}
        for base, size in self.SEARCH:
            data = self.peek(base, size)
            for i in range(size - (1 if wide else 0)):
                out[base + i] = data[i] | (data[i + 1] << 8 if wide else 0)
        return out

    def ram_search(self, expr, wide=False, max_results=64):
        import re
        if not re.fullmatch(r"[\s\w+\-*/%<>=!&|^()~]+", expr) or "__" in expr:
            raise ValueError("search expression may only use new, old, numbers and operators: %r" % expr)
        code = compile(expr, "<search>", "eval")
        now = self._snapshot(wide)
        if self._search is None or self._search[0] != wide:
            base = getattr(self, "_base", None)          # snapshot from ram_search_reset, else start here
            self._search = (wide, dict(base[wide]) if base else dict(now))
        old = self._search[1]
        keep = {a: v for a, v in now.items()
                if a in old and eval(code, {"__builtins__": {}}, {"new": v, "old": old[a]})}
        self._search = (wide, keep)
        rows = [{"addr": self.PC_FORMAT % a, "value": v} for a, v in sorted(keep.items())[:max_results]]
        return {"count": len(keep), "results": rows}

    def ram_search_reset(self):
        """Start a new search from the RAM as it is now (the next find compares against this)."""
        self._search = None
        self._base = {False: self._snapshot(False), True: self._snapshot(True)}

    def regs(self):
        return {"pc": self.PC_FORMAT % self.c.L.retro_mesen_pc()}

    def close(self):
        import shutil
        self.c.close()
        shutil.rmtree(self.tmp, ignore_errors=True)


# ------------------------------------------------------------------ NES / Famicom (Mesen libretro core)
NES_GG = "APZLGITYEOXUKSVN"


class Nes(Libretro):
    """Mesen (libretro core, in-process through tools/lrcore.py). Models: ntsc (NES/Famicom, 60 Hz), pal, dendy.
    Cartridge games (.nes, iNES/NES 2.0 header); Famicom Disk System images are not set up (they need the BIOS).
    Memory is the CPU address space: 0000-07FF RAM, 6000-7FFF cartridge RAM (battery save), 8000-FFFF the PRG
    banks mapped right now. peek has no side effects; poke writes RAM and cartridge RAM (not PRG ROM, not I/O registers)."""
    keys = {"a", "b", "start", "select", "up", "down", "left", "right"}
    extensions = (".nes",)
    native_size = (256, 240)
    emulator = "Mesen libretro core"
    SO = os.path.join(HERE, "mesen", "Libretro", "mesen_libretro.so")
    MODELS = {"ntsc": "NTSC", "pal": "PAL", "dendy": "Dendy"}
    SEARCH = [(0x0000, 0x0800), (0x6000, 0x2000)]

    def _wram(self, addr, n):
        """The core's battery RAM for 6000-7FFF (8 KiB carts), or None. Read/written directly so that peeks and
        pokes work while the game keeps the cartridge RAM disabled (MMC3 does; the bus then reads open bus and
        drops writes - found with Wizardry II, 2026-11-18)."""
        if not (0x6000 <= addr and addr + n <= 0x8000):
            return None
        import lrcore
        ram = self.c.memory(lrcore.MEM_SAVE_RAM)
        return ram if ram is not None and len(ram) == 0x2000 else None

    def peek(self, addr, n, bank=None):
        ram = self._wram(addr, n) if bank is None else None
        if ram is not None:
            return bytes(ram[addr - 0x6000:addr - 0x6000 + n])
        return Libretro.peek(self, addr, n, bank)

    def poke(self, addr, data):
        data = bytes(data)
        ram = self._wram(addr, len(data))
        if ram is None:
            return Libretro.poke(self, addr, data)
        for i, v in enumerate(data):
            ram[addr - 0x6000 + i] = v

    @staticmethod
    def identify(data):
        if data[:4] != b"NES\x1a":
            raise SystemExit("not an iNES file (no 'NES\\x1a' header); headerless dumps need a header first")
        f6, f7 = data[6], data[7]
        nes2 = (f7 & 0x0C) == 0x08
        mapper = (f6 >> 4) | (f7 & 0xF0 if nes2 or not any(data[12:16]) else 0)
        prg, chr_ = data[4], data[5]
        region, ram_kib, submapper = "NTSC", 8 if f6 & 2 else 0, None
        if nes2:
            mapper |= (data[8] & 0x0F) << 8
            submapper = data[8] >> 4
            prg |= (data[9] & 0x0F) << 8
            chr_ |= (data[9] & 0xF0) << 4
            region = ("NTSC", "PAL", "Multi", "Dendy")[data[12] & 3]
            nv = data[10] >> 4
            ram_kib = (64 << nv) // 1024 if nv else 0
        elif data[9] & 1:
            region = "PAL"
        return {
            "format": "NES 2.0" if nes2 else "iNES",
            "mapper": mapper,
            "submapper": submapper,
            "prg_kib": prg * 16,
            "chr_kib": chr_ * 8,                      # 0 = CHR RAM
            "battery": bool(f6 & 2),
            "ram_kib": ram_kib,                       # battery RAM for play.py export (iNES: 8 KiB assumed)
            "mirroring": "four-screen" if f6 & 8 else "vertical" if f6 & 1 else "horizontal",
            "trainer": bool(f6 & 4),
            "region": region,
            "platform": "nes",
            "model": {"PAL": "pal", "Dendy": "dendy"}.get(region, "ntsc"),
        }

    # ---- cheat formats (NES). Game Genie: ROM patch; there is no GameShark, use freeze:ADDR=HEX for RAM.
    @staticmethod
    def gameshark(code):
        raise ValueError("no GameShark on the NES: hold a RAM value with freeze:ADDR=HEX instead of gs:%s" % code)

    @staticmethod
    def game_genie(code):
        """6 or 8 letters -> (addr 8000-FFFF, value, compare or None). (nesdev wiki "Game Genie".)"""
        c = code.replace("-", "").strip().upper()
        if len(c) not in (6, 8) or any(ch not in NES_GG for ch in c):
            raise ValueError("NES Game Genie code must be 6 or 8 letters of %s: %r" % (NES_GG, code))
        n = [NES_GG.index(ch) for ch in c]
        addr = 0x8000 | (n[3] & 7) << 12 | (n[5] & 7) << 8 | (n[4] & 8) << 8 | (n[2] & 7) << 4 | (n[1] & 8) << 4 \
            | (n[4] & 7) | (n[3] & 8)
        if len(c) == 6:
            return addr, (n[1] & 7) << 4 | (n[0] & 8) << 4 | (n[0] & 7) | (n[5] & 8), None
        value = (n[1] & 7) << 4 | (n[0] & 8) << 4 | (n[0] & 7) | (n[7] & 8)
        cmp_ = (n[7] & 7) << 4 | (n[6] & 8) << 4 | (n[6] & 7) | (n[5] & 8)
        return addr, value, cmp_

    @classmethod
    def apply_game_genie(cls, rom, code):
        """Patch a ROM bytearray. 8-letter codes: every 8 KiB PRG bank at that address where the compare byte
        matches (what the device does while that bank is mapped). 6-letter codes have no compare byte, so they
        are only exact without bank switching (PRG <= 32 KiB); for bigger games use the 8-letter form."""
        addr, value, cmp_ = cls.game_genie(code)
        head = 16 + (512 if rom[6] & 4 else 0)
        size = rom[4] * 0x4000
        if cmp_ is None:
            if size > 0x8000:
                raise ValueError("6-letter Game Genie code %s on a bank-switched game: the bank is unknown. Use "
                                 "the 8-letter code, or rom_variants \"bytes\" with the file offset" % code)
            offs = [(addr - 0x8000) % size]
        else:
            offs = [o for o in range(addr & 0x1FFF, size, 0x2000) if rom[head + o] == cmp_]
        for o in offs:
            rom[head + o] = value
        return [head + o for o in offs]

    def open(self, rom, model="ntsc", seed=1, turbo=True, sav=None):
        if (model or "ntsc") not in self.MODELS:
            raise SystemExit("NES model %r unknown (have: %s)" % (model, ", ".join(sorted(self.MODELS))))
        # fixed power-on state: RAM all zeros (Mesen default, set explicitly), no overscan crop, default palette
        return self._open(rom, {
            "mesen_region": self.MODELS[model or "ntsc"], "mesen_ramstate": "All 0s (Default)",
            "mesen_overscan_left": "None", "mesen_overscan_right": "None", "mesen_overscan_up": "None",
            "mesen_overscan_down": "None", "mesen_palette": "Default", "mesen_ntsc_filter": "Disabled",
            "mesen_nospritelimit": "disabled", "mesen_overclock": "None"}, sav)

# ------------------------------------------------------------------ SNES / Super Famicom (Mesen-S libretro core)
SNES_GG = "DF4709156BC8A23E"
SNES_REGION = {0: "Japan", 1: "North America", 2: "Europe", 3: "Sweden/Scandinavia", 4: "Finland", 5: "Denmark",
               6: "France", 7: "Netherlands", 8: "Spain", 9: "Germany", 10: "Italy", 11: "China", 12: "Indonesia",
               13: "South Korea", 15: "Canada", 16: "Brazil", 17: "Australia"}
SNES_CHIP = {0x00: "ROM", 0x01: "ROM+RAM", 0x02: "ROM+RAM+BATTERY", 0x03: "DSP", 0x04: "DSP+RAM",
             0x05: "DSP+RAM+BATTERY", 0x13: "SuperFX", 0x14: "SuperFX+RAM", 0x15: "SuperFX+RAM+BATTERY",
             0x1A: "SuperFX+RAM+BATTERY", 0x25: "OBC1+RAM+BATTERY", 0x32: "SA-1+RAM", 0x34: "SA-1+RAM",
             0x35: "SA-1+RAM+BATTERY", 0x43: "S-DD1", 0x45: "S-DD1+RAM+BATTERY", 0x55: "S-RTC+RAM+BATTERY",
             0xE3: "Super Game Boy", 0xE5: "BS-X", 0xF3: "CX4", 0xF5: "ST018/SPC7110+RAM+BATTERY",
             0xF6: "ST010/ST011+BATTERY", 0xF9: "SPC7110+RTC+RAM+BATTERY"}


class Snes(Libretro):
    """Mesen-S (libretro core, in-process through tools/lrcore.py). Models: ntsc (SNES/Super Famicom, 60 Hz), pal.
    Cartridge games (.sfc; .smc with or without the 512-byte copier header), special chips included.
    Memory is the 24-bit CPU address space BB:AAAA written as six hex digits: 7E0000-7FFFFF work RAM (the first
    8 KiB also at 00:0000-1FFF), ROM and battery RAM where the cartridge maps them (LoROM RAM 70:0000-,
    HiROM RAM 30:6000-). peek has no side effects; poke writes work RAM, battery RAM and ROM, never registers."""
    keys = {"a", "b", "x", "y", "l", "r", "start", "select", "up", "down", "left", "right"}
    extensions = (".sfc", ".smc")
    native_size = (256, 224)
    emulator = "Mesen-S libretro core"
    SO = os.path.join(HERE, "mesen-s", "Libretro", "mesen-s_libretro.so")
    MODELS = {"ntsc": "NTSC", "pal": "PAL"}
    ADDR_MASK = 0xFFFFFF
    PC_FORMAT = "%06x"
    SEARCH = [(0x7E0000, 0x20000)]

    @staticmethod
    def header(data):
        """(file offset of the internal header at xxFFC0, copier header size) by the best checksum/plausibility
        score among LoROM, HiROM and ExHiROM."""
        skip = 512 if len(data) % 1024 == 512 else 0
        best = (-1, None)
        for base in (0x7FC0, 0xFFC0, 0x40FFC0):
            o = skip + base
            if o + 0x40 > len(data):
                continue
            h = data[o:o + 0x40]
            score = 0
            chk, comp = h[0x1E] | h[0x1F] << 8, h[0x1C] | h[0x1D] << 8
            if chk ^ comp == 0xFFFF and chk + comp == 0xFFFF:
                score += 8
            mode = h[0x15] & 0x2F
            if (base == 0x7FC0 and mode in (0x20, 0x22, 0x23)) or (base == 0xFFC0 and mode == 0x21) or \
                    (base == 0x40FFC0 and mode == 0x25):
                score += 4
            if all(0x20 <= c < 0x7F or c >= 0xA0 for c in h[:21]):
                score += 2
            if h[0x3D] >= 0x80:                         # reset vector points into ROM
                score += 2
            if h[0x17] < 0x0E and h[0x18] < 0x09:
                score += 1
            if score > best[0]:
                best = (score, o)
        if best[1] is None:
            raise SystemExit("too small for a SNES ROM")
        return best[1], skip

    @classmethod
    def identify(cls, data):
        o, skip = cls.header(data)
        h = data[o:o + 0x40]
        title = bytes(h[:21]).decode("shift_jis", "replace").strip()
        mode = h[0x15]
        chk, comp = h[0x1E] | h[0x1F] << 8, h[0x1C] | h[0x1D] << 8
        body, p2 = data[skip:], 1
        while p2 * 2 <= len(body):
            p2 *= 2
        total = sum(body[:p2])                          # sizes that are not a power of two: the rest is mirrored
        if len(body) > p2:
            total += sum(body[p2:]) * (p2 // (len(body) - p2))
        total &= 0xFFFF
        region = SNES_REGION.get(h[0x19], "0x%02X" % h[0x19])
        pal = 2 <= h[0x19] <= 12 or h[0x19] == 17
        return {
            "header_title": title,
            "mapping": {0: "LoROM", 1: "HiROM", 2: "LoROM (S-DD1)", 3: "LoROM (SA-1)", 5: "ExHiROM"}.get(
                mode & 0x0F, "0x%02X" % mode),
            "fast_rom": bool(mode & 0x10),
            "cart_type": SNES_CHIP.get(h[0x16], "0x%02X" % h[0x16]),
            "rom_kib": 1 << h[0x17] if h[0x17] < 0x10 else None,
            "ram_kib": (1 << h[0x18]) if 0 < h[0x18] < 0x10 else 0,
            "region": region,
            "version": h[0x1B],
            "copier_header": bool(skip),
            "header_checksum_ok": chk ^ comp == 0xFFFF and chk == total,
            "platform": "snes",
            "model": "pal" if pal else "ntsc",
        }

    # ---- cheat formats (SNES). Pro Action Replay AAAAAAVV: RAM codes are held like the device (gs: token);
    # Game Genie XXXX-XXXX and ROM-address PAR codes are ROM patches.
    @staticmethod
    def gameshark(code):
        """Pro Action Replay 'AAAAAAVV' -> (None, addr, value), for the gs: token (written every frame)."""
        c = code.replace("-", "").replace(":", "").strip()
        if len(c) != 8:
            raise ValueError("Pro Action Replay code must be 8 hex digits AAAAAAVV: %r" % code)
        return None, int(c[:6], 16), int(c[6:], 16)

    @staticmethod
    def game_genie(code):
        """'XXXX-XXXX' -> (24-bit CPU address, value, None). Same decoding as Mesen-S Core/CheatManager.cpp."""
        c = code.replace("-", "").strip().upper()
        if len(c) != 8 or any(ch not in SNES_GG for ch in c):
            raise ValueError("SNES Game Genie code must be XXXX-XXXX with letters of %s: %r" % (SNES_GG, code))
        raw = 0
        for ch in c:
            raw = raw << 4 | SNES_GG.index(ch)
        addr = ((raw & 0x3C00) << 10) | ((raw & 0x3C) << 14) | ((raw & 0xF00000) >> 8) | ((raw & 0x03) << 10) | \
            ((raw & 0xC000) >> 6) | ((raw & 0xF0000) >> 12) | ((raw & 0x3C0) >> 6)
        return addr, raw >> 24, None

    @classmethod
    def rom_offset(cls, rom, addr):
        """File offset of a CPU address that maps to ROM, by the cartridge's mapping (LoROM / HiROM / ExHiROM)."""
        o, skip = cls.header(rom)
        mode = rom[o + 0x15] & 0x0F
        bank, a = addr >> 16, addr & 0xFFFF
        if mode in (1, 5):                              # HiROM / ExHiROM: banks C0-FF (and 40-7D), 8000+ in 00-3F
            if a < 0x8000 and not (0x40 <= bank <= 0x7D or bank >= 0xC0):
                raise ValueError("%06X is not ROM" % addr)
            off = (bank & 0x3F) << 16 | a
            if mode == 5 and bank < 0x80:
                off += 0x400000
        else:                                           # LoROM: 32 KiB per bank at 8000-FFFF
            if a < 0x8000:
                raise ValueError("%06X is not ROM" % addr)
            off = (bank & 0x7F) << 15 | (a & 0x7FFF)
        if off >= len(rom) - skip:
            off %= len(rom) - skip                      # mirrored
        return skip + off

    @classmethod
    def apply_game_genie(cls, rom, code):
        """Patch a ROM bytearray at the code's address (no compare byte on this console). Returns the offset."""
        addr, value, _ = cls.game_genie(code)
        off = cls.rom_offset(rom, addr)
        rom[off] = value
        return [off]

    def image(self):
        """The core always sends 239 lines (478 in hi-res/interlace). Nearly every game shows 224 lines, at rows
        7-230 with black above and below: those frames are cropped to 256x224 (512x448). A game that really
        uses the 239-line overscan mode has picture in the margins and keeps the full frame."""
        im = self.c.image()
        k = im.height // 239
        if im.height == 239 * k and k in (1, 2):
            top, bottom = im.crop((0, 0, im.width, 7 * k)), im.crop((0, 231 * k, im.width, im.height))
            if not top.getbbox() and not bottom.getbbox():
                im = im.crop((0, 7 * k, im.width, 231 * k))
        return im

    def open(self, rom, model="ntsc", seed=1, turbo=True, sav=None):
        if (model or "ntsc") not in self.MODELS:
            raise SystemExit("SNES model %r unknown (have: %s)" % (model, ", ".join(sorted(self.MODELS))))
        # fixed power-on state: RAM all zeros (the core's default is random), no overscan crop, no filters
        return self._open(rom, {
            "mesen-s_region": self.MODELS[model or "ntsc"], "mesen-s_ramstate": "All 0s",
            "mesen-s_overscan_vertical": "None", "mesen-s_overscan_horizontal": "None",
            "mesen-s_ntsc_filter": "Disabled", "mesen-s_blend_high_res": "disabled",
            "mesen-s_overclock": "None", "mesen-s_superfx_overclock": "100%"}, sav)


# ------------------------------------------------------------------ Master System / Mark III (Genesis Plus GX core)
SMS_REGION = {3: "Japan", 4: "Export", 5: "Japan (Game Gear)", 6: "Export (Game Gear)", 7: "International (Game Gear)"}
SMS_SIZE = {0xA: 0x2000, 0xB: 0x4000, 0xC: 0x8000, 0xD: 0xC000, 0xE: 0x10000, 0xF: 0x20000, 0x0: 0x40000,
            0x1: 0x80000, 0x2: 0x100000}         # header size code -> checksum range


class Sms(Libretro):
    """Genesis Plus GX (libretro core, in-process through tools/lrcore.py), patched by tools/gpgx-debug.patch.
    Models: ntsc (Master System sold outside Japan, 60 Hz), ntsc-j (Japanese Master System / Mark III: FM sound
    unit, power-on RAM $F0, the region Japanese games check), pal (50 Hz). No BIOS: the cartridge starts at once.
    Keys: b1 (button 1, start/fire in most games), b2 (button 2), pause (the console's Pause button, an NMI).
    Memory is the Z80 address space: C000-DFFF work RAM (mirrored at E000-FFFF; FFFC-FFFF are the Sega mapper
    registers), 0000-BFFF the ROM pages mapped right now, or cartridge RAM at 8000-BFFF while the game maps it.
    peek has no side effects; poke writes RAM only (work RAM, mapped cartridge RAM)."""
    keys = {"b1", "b2", "pause", "up", "down", "left", "right"}
    extensions = (".sms",)
    native_size = (256, 192)
    emulator = "Genesis Plus GX libretro core"
    SO = os.path.join(HERE, "gpgx", "genesis_plus_gx_libretro.so")
    MODELS = {"ntsc": "ntsc-u", "ntsc-j": "ntsc-j", "pal": "pal"}
    PAD = {"b1": "b", "b2": "a", "pause": "start", "up": "up", "down": "down", "left": "left", "right": "right"}
    SEARCH = [(0xC000, 0x2000)]
    SRAM = 0x8000          # Sega mapper: two 16 KiB cartridge RAM pages (most battery games use the first 8 KiB)

    @staticmethod
    def header(data):
        """File offset of the 'TMR SEGA' header (7FF0, 3FF0 or 1FF0), or None (most Japanese cartridges)."""
        for o in (0x7FF0, 0x3FF0, 0x1FF0):
            if data[o:o + 8] == b"TMR SEGA":
                return o
        return None

    @classmethod
    def identify(cls, data):
        o = cls.header(data)
        info = {"header": bool(o is not None), "rom_kib": len(data) // 1024, "ram_kib": cls.SRAM // 1024,
                "battery": "not in the header (the backend exports the 32 KiB cartridge RAM window)",
                "platform": "sms", "model": "ntsc"}
        if o is None:
            return info
        h = data[o:o + 16]
        region = h[15] >> 4
        if region >= 5:
            raise SystemExit("the header says this is a Game Gear cartridge; only the Master System is set up")
        size = SMS_SIZE.get(h[15] & 0x0F)
        chk = None
        if size and size <= len(data):
            chk = (sum(data[:min(size, 0x7FF0)]) + sum(data[0x8000:size])) & 0xFFFF
        code = "%x%02x%02x" % (h[14] >> 4, h[13], h[12])
        info.update({
            "product_code": code.lstrip("0") or "0",
            "version": h[14] & 0x0F,
            "region": SMS_REGION.get(region, "0x%X" % region),
            "header_checksum_ok": chk == (h[10] | h[11] << 8),
            "model": "ntsc-j" if region == 3 else "ntsc",
        })
        return info

    # ---- cheat formats (Master System). Pro Action Replay 00AA-AAVV: RAM, held (gs: token). Game Genie
    # XXX-XXX[-XXX] (the Game Gear device; same code layout as the Game Boy one): ROM patch.
    @staticmethod
    def gameshark(code):
        """Pro Action Replay '00AA-AAVV' -> (None, addr, value). Same decoding as Genesis Plus GX decode_cheat."""
        c = code.replace("-", "").strip()
        if len(c) != 8:
            raise ValueError("Pro Action Replay code must be 00AA-AAVV: %r" % code)
        return None, int(c[2:6], 16), int(c[6:8], 16)

    @staticmethod
    def game_genie(code):
        return GameBoy.game_genie(code)

    @classmethod
    def apply_game_genie(cls, rom, code):
        """Patch a ROM bytearray. With a compare byte: every 16 KiB page at that address where it matches (what
        the device does while the page is mapped). Without one, only games without paging (<= 48 KiB) are exact."""
        addr, value, cmp_ = cls.game_genie(code)
        if addr >= 0xC000:
            raise ValueError("Game Genie address %04X is not ROM" % addr)
        if cmp_ is None:
            if len(rom) > 0xC000:
                raise ValueError("Game Genie code %s without a compare byte on a paged game: the page is unknown. "
                                 "Use the 9-digit code, or rom_variants \"bytes\" with the file offset" % code)
            offs = [addr]
        else:
            offs = [o for o in range(addr & 0x3FFF, len(rom), 0x4000) if rom[o] == cmp_]
        for o in offs:
            rom[o] = value
        return offs

    def _bind(self, L):
        import ctypes
        L.retro_gamedb_peek.restype, L.retro_gamedb_peek.argtypes = ctypes.c_uint8, [ctypes.c_uint16]
        L.retro_gamedb_poke.restype, L.retro_gamedb_poke.argtypes = ctypes.c_int, [ctypes.c_uint16, ctypes.c_uint8]
        L.retro_gamedb_pc.restype = ctypes.c_uint16
        L.retro_gamedb_sram.restype = ctypes.c_void_p

    def _sram(self):
        import ctypes
        return (ctypes.c_ubyte * self.SRAM).from_address(self.c.L.retro_gamedb_sram())

    def open(self, rom, model="ntsc", seed=1, turbo=True, sav=None):
        if (model or "ntsc") not in self.MODELS:
            raise SystemExit("Master System model %r unknown (have: %s)" % (model, ", ".join(sorted(self.MODELS))))
        # fixed setup: no BIOS, no borders or filters, the hardware sprite limit, FM unit as the region has it
        self._open(rom, {
            "genesis_plus_gx_system_hw": "auto", "genesis_plus_gx_region_detect": self.MODELS[model or "ntsc"],
            "genesis_plus_gx_vdp_mode": "auto", "genesis_plus_gx_bios": "disabled",
            "genesis_plus_gx_overscan": "disabled", "genesis_plus_gx_left_border": "disabled",
            "genesis_plus_gx_blargg_ntsc_filter": "disabled", "genesis_plus_gx_lcd_filter": "disabled",
            "genesis_plus_gx_render": "single field", "genesis_plus_gx_ym2413": "auto",
            "genesis_plus_gx_no_sprite_limit": "disabled"}, None)
        if sav:
            data = open(sav, "rb").read()
            self._sram()[:len(data[:self.SRAM])] = data[:self.SRAM]
        return self

    def input(self, keys):
        self.c.keys = {self.PAD[k] for k in keys}

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the mapped address space only (no bank argument)")
        f = self.c.L.retro_gamedb_peek
        return bytes(f((addr + i) & 0xFFFF) for i in range(n))

    def poke(self, addr, data):
        for i, b in enumerate(bytes(data)):
            if not self.c.L.retro_gamedb_poke((addr + i) & 0xFFFF, b):
                raise ValueError("%04X is not RAM right now (ROM page)" % ((addr + i) & 0xFFFF))

    SRAM_TRAILER = b"GAMEDB-SMS-SRAM-1"

    def save_state(self, path):
        """The core's state leaves out the cartridge RAM (a game's battery saves, its format signature): it is
        appended here, so a run continued from a cached checkpoint saves and loads like one from power-on."""
        open(os.path.abspath(path), "wb").write(self.c.serialize() + bytes(self._sram()) + self.SRAM_TRAILER)

    def load_state(self, path):
        data = open(os.path.abspath(path), "rb").read()
        if not data.endswith(self.SRAM_TRAILER):
            raise SystemExit("%s is a state without this platform's cartridge RAM (a Master System state made "
                             "before 2026-11-19?): delete it, the route rebuilds it" % path)
        end = len(data) - len(self.SRAM_TRAILER)
        self.c.unserialize(data[:end - self.SRAM])
        self._sram()[:] = data[end - self.SRAM:end]

    def battery(self, size):
        """The cartridge RAM (32 KiB, the Sega mapper's two pages) as a .sav file; Genesis Plus GX loads it."""
        return bytes(self._sram())

    def regs(self):
        return {"pc": "%04x" % self.c.L.retro_gamedb_pc()}


# ------------------------------------------------------------------ Mega Drive / Genesis (Genesis Plus GX core)
MD_GG = "ABCDEFGHJKLMNPRSTVWXYZ0123456789"
MD_REGION = {"J": "Japan", "U": "North America", "E": "Europe"}


class MegaDrive(Sms):
    """Genesis Plus GX (the Master System core, same build) running Mega Drive / Genesis cartridges.
    Models: ntsc (Genesis, North America, 60 Hz), ntsc-j (Japanese Mega Drive, 60 Hz), pal (European Mega Drive,
    50 Hz); the model is the console region the game reads from the version register. No TMSS boot ROM.
    Keys: a b c start up down left right, plus x y z mode on games whose header lists the six-button pad (the core
    gives those games a six-button pad, every other game a three-button one, as the header's I/O field says).
    Memory is the 68000 address space (24 bits): FF0000-FFFFFF work RAM (64 KiB), A00000-A03FFF Z80 RAM (8 KiB,
    mirrored), 000000-3FFFFF ROM, cartridge RAM where the game maps it (usually 200000-20FFFF). peek has no side
    effects and refuses I/O and VDP addresses; poke writes work RAM, Z80 RAM and mapped cartridge RAM only.
    Multi-byte values are big-endian (68000): set:FF0010=300:2:be, find --wide compares big-endian words."""
    keys = {"a", "b", "c", "start", "x", "y", "z", "mode", "up", "down", "left", "right"}
    extensions = (".md", ".gen", ".bin")
    native_size = (320, 224)
    PAD = {"a": "y", "b": "b", "c": "a", "start": "start", "x": "l", "y": "x", "z": "r", "mode": "select",
           "up": "up", "down": "down", "left": "left", "right": "right"}
    SEARCH = [(0xFF0000, 0x10000)]
    SRAM = 0x10000         # the core's whole cartridge RAM buffer (SRAM, EEPROM): 64 KiB
    SRAM_TRAILER = b"GAMEDB-MD-SRAM-1"
    PC_FORMAT = "%06x"
    ENDIAN = "be"

    @staticmethod
    def header(data):
        return 0x100 if data[0x100:0x104] == b"SEGA" or data[0x101:0x105] == b"SEGA" else None

    @classmethod
    def identify(cls, data):
        if len(data) % 0x4000 == 0x200 and data[8:10] == b"\xaa\xbb":
            raise SystemExit("this is an interleaved .smd dump: convert it to a plain .md/.bin first")
        info = {"rom_kib": len(data) // 1024, "ram_kib": cls.SRAM // 1024, "platform": "md", "model": "ntsc"}
        if cls.header(data) is None:
            info.update({"header": False, "battery": "no header (the backend exports the 64 KiB cartridge RAM)"})
            return info

        def text(a, n):
            return bytes(data[a:a + n]).decode("ascii", "replace").strip("\x00 ")
        word = lambda a: data[a] << 8 | data[a + 1]
        long_ = lambda a: word(a) << 16 | word(a + 2)
        chk = sum(word(a) for a in range(0x200, len(data) - 1, 2)) & 0xFFFF
        io = text(0x190, 16)
        reg = text(0x1F0, 3)
        if reg and set(reg) <= set("JUE"):
            regions = [MD_REGION[c] for c in "JUE" if c in reg]      # old style: letters (E alone = Europe)
        elif reg[:1] and reg[0] in "0123456789ABCDF" and len(reg.split()[0]) == 1:
            bits = int(reg[0], 16)          # new style, one hex digit: bit 0 Japan, 2 Americas, 1 and 3 PAL
            regions = [n for b, n in ((1, "Japan"), (4, "North America"), (10, "Europe")) if bits & b]
        else:
            regions = [MD_REGION[c] for c in "JUE" if c in reg]
        battery = "not in the header (the backend exports the 64 KiB cartridge RAM)"
        if data[0x1B0:0x1B2] == b"RA":
            battery = "header: %s RAM %06X-%06X" % ("battery" if data[0x1B2] & 0x40 else "volatile",
                                                      long_(0x1B4), long_(0x1B8))
        info.update({
            "header": True,
            "console": text(0x100, 16),
            "header_title": text(0x150, 48) or text(0x120, 48),
            "title_domestic": text(0x120, 48),
            "product_code": text(0x180, 14),
            "io": io,
            "six_button": "6" in io,
            "region": ", ".join(regions) or reg,
            "battery": battery,
            "header_checksum_ok": chk == word(0x18E),
            "model": "ntsc" if "North America" in regions or not regions else
                     "ntsc-j" if "Japan" in regions else "pal",
        })
        return info

    # ---- cheat formats (Mega Drive). Pro Action Replay AAAAAA:VVVV: RAM, held (gs: token; an even address takes the
    # word VVVV, an odd one the byte VV). Game Genie ABCD-EFGH: a word patch at an even ROM address (rom: variant).
    @staticmethod
    def gameshark(code):
        c = code.strip().upper()
        if not re.fullmatch(r"[0-9A-F]{6}:[0-9A-F]{2,4}", c):
            raise ValueError("Pro Action Replay code must be AAAAAA:VVVV: %r" % code)
        addr, v = int(c[:6], 16), int(c[7:], 16)
        if addr & 1:
            if v > 0xFF:
                raise ValueError("Pro Action Replay %s: a word value needs an even address" % code)
            return None, addr, bytes([v])           # odd address: the byte
        return None, addr, bytes([v >> 8, v & 0xFF])  # even address: the word, high byte included

    @staticmethod
    def game_genie(code):
        """'ABCD-EFGH' -> (addr, word, None). Same decoding as Genesis Plus GX decode_cheat."""
        c = code.strip().upper()
        if len(c) != 9 or c[4] != "-":
            raise ValueError("Mega Drive Game Genie code must be ABCD-EFGH: %r" % code)
        addr = data = 0
        for i, ch in enumerate(c[:4] + c[5:]):
            if ch not in MD_GG:
                raise ValueError("Game Genie code %r: %r is not a Game Genie letter" % (code, ch))
            n = MD_GG.index(ch)
            if i == 0:
                data |= n << 3
            elif i == 1:
                data |= n >> 2
                addr |= (n & 3) << 14
            elif i == 2:
                addr |= n << 9
            elif i == 3:
                addr |= (n & 0xF) << 20 | (n >> 4) << 8
            elif i == 4:
                data |= (n & 1) << 12
                addr |= (n >> 1) << 16
            elif i == 5:
                data |= (n & 1) << 15 | (n >> 1) << 8
            elif i == 6:
                data |= (n >> 3) << 13
                addr |= (n & 7) << 5
            else:
                addr |= n
        return addr & 0xFFFFFE, data, None          # a word: the core patches the even address

    @classmethod
    def apply_game_genie(cls, rom, code):
        addr, value, _ = cls.game_genie(code)
        if addr + 1 >= len(rom):
            raise ValueError("Game Genie address %06X is past the end of the ROM" % addr)
        rom[addr:addr + 2] = bytes([value >> 8, value & 0xFF])
        return [addr]

    def _bind(self, L):
        import ctypes
        Sms._bind(self, L)
        L.retro_gamedb_peek68k.restype, L.retro_gamedb_peek68k.argtypes = ctypes.c_int, [ctypes.c_uint32]
        L.retro_gamedb_poke68k.restype, L.retro_gamedb_poke68k.argtypes = ctypes.c_int, [ctypes.c_uint32, ctypes.c_uint8]
        L.retro_gamedb_pc68k.restype = ctypes.c_uint32

    def open(self, rom, model="ntsc", seed=1, turbo=True, sav=None):
        if (model or "ntsc") not in self.MODELS:
            raise SystemExit("Mega Drive model %r unknown (have: %s)" % (model, ", ".join(sorted(self.MODELS))))
        # fixed setup: Mega Drive hardware whatever the file extension, no TMSS, no add-on or lock-on cartridge,
        # no borders or filters, the hardware sprite limit
        self._open(rom, {
            "genesis_plus_gx_system_hw": "mega drive / genesis",
            "genesis_plus_gx_region_detect": self.MODELS[model or "ntsc"],
            "genesis_plus_gx_vdp_mode": "auto", "genesis_plus_gx_bios": "disabled",
            "genesis_plus_gx_add_on": "none", "genesis_plus_gx_lock_on": "disabled",
            "genesis_plus_gx_overscan": "disabled", "genesis_plus_gx_left_border": "disabled",
            "genesis_plus_gx_blargg_ntsc_filter": "disabled", "genesis_plus_gx_lcd_filter": "disabled",
            "genesis_plus_gx_render": "single field", "genesis_plus_gx_no_sprite_limit": "disabled",
            "genesis_plus_gx_overclock": "100", "genesis_plus_gx_force_dtack": "enabled",
            "genesis_plus_gx_addr_error": "enabled"}, None)
        if sav:
            data = open(sav, "rb").read()
            self._sram()[:len(data[:self.SRAM])] = data[:self.SRAM]
        return self

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the mapped address space only (no bank argument)")
        f, out = self.c.L.retro_gamedb_peek68k, bytearray()
        for i in range(n):
            v = f((addr + i) & 0xFFFFFF)
            if v < 0:
                raise ValueError("%06X is not memory (I/O, VDP or open bus)" % ((addr + i) & 0xFFFFFF))
            out.append(v)
        return bytes(out)

    def poke(self, addr, data):
        for i, b in enumerate(bytes(data)):
            if not self.c.L.retro_gamedb_poke68k((addr + i) & 0xFFFFFF, b):
                raise ValueError("%06X is not RAM (work RAM, Z80 RAM, mapped cartridge RAM)" % ((addr + i) & 0xFFFFFF))

    def _snapshot(self, wide):
        out = {}
        for base, size in self.SEARCH:
            data = self.peek(base, size)
            for i in range(size - (1 if wide else 0)):
                out[base + i] = (data[i] << 8 | data[i + 1]) if wide else data[i]      # 68000: big-endian
        return out

    def battery(self, size):
        """The core's cartridge RAM buffer (64 KiB, unwritten bytes FF) as a .sav; Genesis Plus GX loads it as .srm."""
        return bytes(self._sram())

    def regs(self):
        return {"pc": "%06x" % self.c.L.retro_gamedb_pc68k()}


# ------------------------------------------------------------------ DOS (DOSBox Pure libretro core)
def _retrok():
    k = {"backspace": 8, "tab": 9, "enter": 13, "esc": 27, "space": 32, "quote": 39, "comma": 44, "minus": 45,
         "period": 46, "slash": 47, "semicolon": 59, "equals": 61, "leftbracket": 91, "backslash": 92,
         "rightbracket": 93, "backquote": 96, "delete": 127, "kpperiod": 266, "kpdivide": 267, "kpmultiply": 268,
         "kpminus": 269, "kpplus": 270, "kpenter": 271, "up": 273, "down": 274, "right": 275, "left": 276,
         "insert": 277, "home": 278, "end": 279, "pageup": 280, "pagedown": 281, "rshift": 303, "shift": 304,
         "rctrl": 305, "ctrl": 306, "ralt": 307, "alt": 308}
    k.update({chr(c): c for c in range(ord("a"), ord("z") + 1)})
    k.update({str(d): 48 + d for d in range(10)})
    k.update({"kp%d" % d: 256 + d for d in range(10)})
    k.update({"f%d" % d: 281 + d for d in range(1, 13)})
    return k


class Dos(Libretro):
    """DOSBox Pure (libretro core, in-process through tools/lrcore.py, patched with tools/dosbox-pure-debug.patch:
    settable clock, frame sync, program counter). A game is a ZIP of its DOS files (mounted as C:).
    Model: MACHINE[-CYCLES], machine one of svga vga ega cga tandy pcjr hercules, cycles = instructions per
    millisecond (fixed, so a route does not depend on the host); default svga-7800.
    Keys are keyboard keys (KEYS) plus mouse1/mouse2/mouse3; the mouse moves with emu.mouse(dx, dy).
    The emulated clock starts at EPOCH on every power-on and follows the emulated frames.
    Memory is the physical address space (segment * 16 + offset): 00000-9FFFF conventional, 100000+ extended.
    The size of the picture follows the video mode (text 640x400 or 720x400, 320x200 games as 320x200, ...)."""
    KEYS = _retrok()
    keys = set(KEYS) | {"mouse1", "mouse2", "mouse3"}
    extensions = (".zip",)
    native_size = (640, 400)
    emulator = "DOSBox Pure libretro core"
    SO = os.path.join(HERE, "dosbox-pure", "dosbox_pure_libretro.so")
    MACHINES = ("svga", "vga", "ega", "cga", "tandy", "pcjr", "hercules")
    EPOCH = 631152000           # 1990-01-01 00:00:00 UTC
    FRAME_USEC = 16667          # virtual host time per emulated frame
    PC_FORMAT = "%05x"
    SEARCH = [(0x00500, 0x9FB00)]
    SHIFTED = dict(zip('!@#$%^&*()_+{}|:"<>?~', "1234567890-=[]\\;',./`"))
    NAMES = {" ": "space", "\n": "enter", "'": "quote", ",": "comma", "-": "minus", ".": "period", "/": "slash",
             ";": "semicolon", "=": "equals", "[": "leftbracket", "\\": "backslash", "]": "rightbracket",
             "`": "backquote"}

    @staticmethod
    def identify(data):
        import io, zipfile
        try:
            names = zipfile.ZipFile(io.BytesIO(data)).namelist()
        except zipfile.BadZipFile:
            raise SystemExit("not a ZIP file: a DOS game is registered as a ZIP of its files")
        exe = sorted(n for n in names if n.lower().endswith((".exe", ".com", ".bat")))
        return {"platform": "dos", "model": "svga-7800", "files": len(names), "programs": exe[:40]}

    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, shutil, tempfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh dos" % self.emulator)
        machine, _, cycles = (model or "svga-7800").partition("-")
        if machine not in self.MACHINES or not (cycles or "7800").isdigit():
            raise SystemExit("unknown DOS model %r (MACHINE[-CYCLES], machines: %s)" % (model, " ".join(self.MACHINES)))
        # A private save directory: DOSBox Pure keeps the files a game writes in <content name>.pure.zip there.
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.savezip = os.path.join(self.tmp, os.path.splitext(os.path.basename(rom))[0] + ".pure.zip")
        self._sav0 = open(sav, "rb").read() if sav else None       # the save ZIP this power-on starts with
        options = {"dosbox_pure_machine": machine, "dosbox_pure_cycles": cycles or "7800",
                   "dosbox_pure_savestate": "on", "dosbox_pure_conf": "false", "dosbox_pure_midi": "disabled"}
        self._boot = (os.path.abspath(rom), options)
        self._search = None
        self._power_on()
        return self

    @staticmethod
    def _files(zipbytes):
        """{name: content} of a save ZIP (None or empty = no files), for comparing two disks."""
        import io, zipfile
        if not zipbytes:
            return {}
        z = zipfile.ZipFile(io.BytesIO(zipbytes))
        return {n: z.read(n) for n in z.namelist() if not n.endswith("/")}

    def _disk(self):
        """The files the game has written so far, as DOSBox Pure's save ZIP (None = nothing written)."""
        self.c.L.retro_gamedb_flush()           # the core itself writes the ZIP only a second after a change
        return open(self.savezip, "rb").read() if os.path.exists(self.savezip) else None

    def _power_on(self, disk=None):
        """Power on with `disk` as the save ZIP (None = the one this session was opened with)."""
        import ctypes
        import lrcore
        rom, options = self._boot
        disk = self._sav0 if disk is None else disk
        if disk:
            open(self.savezip, "wb").write(disk)
        elif os.path.exists(self.savezip):
            os.remove(self.savezip)
        self.c = lrcore.Core(self.SO, rom, system_dir=self.tmp, save_dir=self.tmp, options=options,
                             frame_usec=self.FRAME_USEC, epoch=self.EPOCH, private=True)
        self.c.L.retro_gamedb_pc.restype = ctypes.c_uint32
        self.c.L.retro_gamedb_readb.restype, self.c.L.retro_gamedb_readb.argtypes = ctypes.c_uint8, [ctypes.c_uint32]
        self.c.size = self.native_size
        # _log: everything done since power-on, kept until the core can make a real savestate (see save_state)
        self._down, self._ran, self._log, self._launch = set(), 0, [], None

    def input(self, keys):
        keys = set(keys)
        for k in sorted(self._down - keys):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], False)
        for k in sorted(keys - self._down):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], True)
        self._down = keys
        self.c.keys = {k for k in keys if k.startswith("mouse")}
        if self._log is not None:
            self._log.append(["i", sorted(keys)])

    def mouse(self, dx, dy):
        """Relative mouse motion, reported to the game during the next frame."""
        self.c.mouse = [dx, dy]
        if self._log is not None:
            self._log.append(["m", [dx, dy]])

    def type_text(self, text, hold=4, gap=4):
        """Type text on the US keyboard (shift for capitals and symbols)."""
        for ch in text:
            shift = ch.isupper() or ch in self.SHIFTED
            base = self.SHIFTED.get(ch, ch.lower())
            key = self.NAMES.get(base, base)
            if key not in self.KEYS:
                raise ValueError("cannot type %r" % ch)
            if shift:
                self.input(["shift"])
                self.frames(2)
            self.input(["shift", key] if shift else [key])
            self.frames(hold)
            self.input([])
            self.frames(gap)

    WARMUP = 4                  # frames a just-opened machine runs before its first state load

    def frames(self, n):
        # Until a program runs, everything is logged (_log) and run in steps of at most 10 frames: the log
        # stops at the first step that ends with a program running. From then on it is the "launch" stored
        # with every state. It must end there and not later: replaying more than the launch on load would
        # repeat what the route did to the disk (found 2026-11-18: a second copy of a created character).
        while n > 0 and self._log is not None:
            step = min(n, 10)
            self.c.run(step)
            self._ran += step
            self._log.append(["f", step])
            n -= step
            if self.c.L.retro_gamedb_running():
                self._launch, self._log = self._log, None
        if n > 0:
            self.c.run(n)
            self._ran += n

    BOOTLOG = b"GAMEDB-DOS-BOOTLOG-1\n"
    STATE = b"GAMEDB-DOS-STATE-3\n"

    def save_state(self, path):
        """The core saves and loads states only while a DOS program runs, not in DOSBox Pure's start menu or at
        the DOS prompt, and its state holds the machine but not the files the game wrote. Two file kinds:
        - before the first real state (BOOTLOG): the list of inputs since power-on. Loading it powers the machine
          on again and replays them (same route = same frames, so the result is the same).
        - a real state (STATE): the inputs that got the program running, the files written so far (DOSBox Pure's
          save ZIP) and the core's state. Loading it into a machine where no program runs, or whose written
          files differ, powers on with those files, replays the launch inputs and then loads the core's state.
          So a state made after an in-game save still has that save on disk wherever it is loaded."""
        import base64, json
        if self._log is not None:
            data = self.BOOTLOG + json.dumps(self._log).encode() + b"\n"
        else:
            try:
                raw = self.c.serialize()
            except RuntimeError:
                raise RuntimeError("no savestate here: the DOS program has ended (DOS prompt or start menu)")
            disk = self._disk()
            head = {"launch": self._launch, "disk": base64.b64encode(disk).decode() if disk else None}
            data = self.STATE + json.dumps(head).encode() + b"\n" + raw
        open(os.path.abspath(path), "wb").write(data)

    def _replay(self, log, disk=None):
        self.c.close()
        self._power_on(disk)
        for kind, v in log:
            {"i": self.input, "f": self.frames, "m": lambda m: self.mouse(*m)}[kind](v)

    def load_state(self, path):
        import base64, json
        data = open(os.path.abspath(path), "rb").read()
        if data.startswith(self.BOOTLOG):
            self._replay(json.loads(data[len(self.BOOTLOG):].split(b"\n", 1)[0]))
            return
        if not data.startswith(self.STATE):
            raise RuntimeError("not a DOS savestate of this tool version (delete work/cache): %s" % path)
        head, raw = data[len(self.STATE):].split(b"\n", 1)
        head = json.loads(head)
        launch, disk = head["launch"], base64.b64decode(head["disk"]) if head["disk"] else b""
        # A state loaded into a machine that has run fewer than 2 frames continues with different timing than
        # the run that made it (measured 2026-11-18: 0 and 1 frames differ, 2 and more are exact).
        if self._ran < self.WARMUP:
            self.frames(self.WARMUP - self._ran)
        for k in sorted(self._down):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], False)
        self._down = set()
        same_disk = self._files(disk) == self._files(self._disk())
        try:
            if not same_disk:
                raise RuntimeError("other files on disk")
            if (self._log == [["f", self.WARMUP]] and launch and launch[0][0] == "f"
                    and launch[0][1] >= self.WARMUP):
                # a machine that was only just opened (nothing but the warm-up, no program yet): play the
                # launch on it instead of powering on a second time; same timing as a power-on replay
                for n, (kind, v) in enumerate(launch):
                    v = v - self.WARMUP if n == 0 else v
                    {"i": self.input, "f": self.frames, "m": lambda m: self.mouse(*m)}[kind](v)
                if self._log is not None:
                    raise RuntimeError("the state's launch inputs did not start a program")
            self.c.unserialize(raw)
        except RuntimeError:                # no program running here, or other files: start again the way the
            self._replay(launch, disk or b"")       # saving run did, on the state's disk (b"" = no written files)
            if self._log is not None:
                raise RuntimeError("the state's launch inputs did not start a program")
            self.c.unserialize(raw)
            if self._files(self._disk()) != self._files(disk):
                raise RuntimeError("the launch inputs changed the files on disk; state not usable")
        self._launch, self._log = launch, None

    FILE_SAVES = True
    SAVE_HELP = ("`.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their "
                 "DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: "
                 "`ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder.")

    def text(self):
        """The text-mode screen as a list of lines (characters only), or None in a graphics mode. Read from
        video memory through the core (retro_gamedb_readb); peek does not reach it."""
        mode = self.peek(0x449, 1)[0]
        if mode not in (0, 1, 2, 3, 7):
            return None
        cols, rows = self.peek(0x44A, 1)[0] or 80, (self.peek(0x484, 1)[0] or 24) + 1
        base = 0xB0000 if mode == 7 else 0xB8000
        rd = self.c.L.retro_gamedb_readb
        out = []
        for r in range(rows):
            raw = bytes(rd(base + (r * cols + c) * 2) for c in range(cols))
            out.append("".join(chr(b) if 32 <= b < 127 else " " if b in (0, 255) else "?" for b in raw).rstrip())
        return out

    def battery(self, size):
        """The files written by the game (save ZIP), b"" when it has written none."""
        return self._disk() or b""

    def _mem(self):
        """(pointer to physical address 0, size): the core announces program memory first while DOS runs."""
        maps = self.c.maps
        if not maps:
            raise SystemExit("the DOS machine has no memory yet (run a frame first)")
        base = min(ptr for _, _, ptr in maps)
        return base, sum(size for _, size, _ in maps)

    def peek(self, addr, n, bank=None):
        import ctypes
        if bank is not None:
            raise NotImplementedError("DOS memory has no banks: use the physical address (segment * 16 + offset)")
        base, size = self._mem()
        if addr < 0 or addr + n > size:
            raise ValueError("address %x..%x outside the %d KiB of the machine" % (addr, addr + n, size // 1024))
        return ctypes.string_at(base + addr, n)

    def poke(self, addr, data):
        import ctypes
        base, size = self._mem()
        data = bytes(data)
        if addr < 0 or addr + len(data) > size:
            raise ValueError("address %x outside the %d KiB of the machine" % (addr, size // 1024))
        ctypes.memmove(base + addr, data, len(data))

    def regs(self):
        v = self.c.L.retro_gamedb_pc()
        return {"pc": "%04x:%04x" % (v >> 16, v & 0xFFFF)}


# ------------------------------------------------------------------ Apple II (AppleWin libretro core)
class Apple2(Libretro):
    """AppleWin (Linux port by audetto, libretro core, in-process through tools/lrcore.py, patched with
    tools/applewin-debug.patch: fixed power-on RAM and clock, deterministic random numbers, one-key keyboard
    latch, disk insert/eject, peek/poke, program counter). A game is one disk image or a ZIP of its disk images
    (the sides in name order); disk 1 is in drive 1 at power-on, emu.disk(n, drive) changes disks.
    Model: MACHINE[-VIDEO][-joy][-wpN ...] (wpN = disk N write-protected). Machines: iie (enhanced //e, 128K, default), iieorig, iiplus, ii, iijplus.
    Video: tv (default), monitor, idealized, rgb, bwtv, mono, green, amber. joy = a joystick is plugged in.
    Keys are keyboard keys (KEYS; letters arrive as capitals, shift+letter as lowercase), openapple/solidapple
    (= joystick buttons 0/1, also button0/button1) and joyleft/joyright/joyup/joydown.
    Memory: 0000-FFFF is what the program reads right now (banking followed, ROM included, soft switches read
    0); 10000-1FFFF is the auxiliary 64K of a //e; 20000-2FFFF is the main 64K as stored, whatever is mapped
    (2C000-2CFFF = language card bank 1 of D000-DFFF, 2D000-2FFFF = bank 2 and E000-FFFF RAM): games keep data
    there while ROM is mapped. peek has no side effects; poke writes RAM only."""
    KEYS = {k: v for k, v in _retrok().items() if not k.startswith(("kp", "f")) and k not in (
        "insert", "home", "end", "pageup", "pagedown", "rshift", "rctrl", "alt", "ralt", "backquote")}
    KEYS.update({"f": 102, "openapple": 308, "solidapple": 307, "button0": 308, "button1": 307})
    JOY = {"joyup": "up", "joydown": "down", "joyleft": "left", "joyright": "right"}
    keys = set(KEYS) | set(JOY)
    extensions = (".dsk", ".do", ".po", ".nib", ".woz", ".2mg", ".hdv")
    native_size = (560, 384)
    emulator = "AppleWin libretro core"
    SO = os.path.join(HERE, "applewin", "build", "source", "frontends", "libretro", "applewin_libretro.so")
    MACHINES = {"iie": "Apple //e (enhanced)", "iieorig": "Apple //e (original)", "iiplus": "Apple II Plus",
                "ii": "Apple II (original)", "iijplus": "Apple II J-Plus"}
    VIDEO = {"tv": "Color TV", "monitor": "Color (Composite Monitor)", "idealized": "Color (Composite Idealized)",
             "rgb": "Color (RGB Card/Monitor)", "bwtv": "B&W TV", "mono": "Monochrome (White)",
             "green": "Monochrome (Green)", "amber": "Monochrome (Amber)"}
    EPOCH = 504921600           # 1986-01-01 00:00:00 UTC (clock cards)
    FRAME_USEC = 16667
    SEARCH = [(0x0000, 0xC000)]
    SHIFTED = Dos.SHIFTED
    NAMES = Dos.NAMES
    BLOCK = 4096                # changed parts of a disk image are kept in blocks of this size
    STATE = b"GAMEDB-APPLE2-STATE-1\n"
    FILE_SAVES = True
    SAVES_ARE_DUMPS = True      # play.py export keeps them in rom/saves/<platform>/<slug>/ (game data)
    SAVE_HELP = ("`.sav` = a ZIP of the disk images the game has written to (whole images, same names as in the "
                 "game's ZIP): unzip it and use those images in place of the originals in any Apple II emulator.")

    def text(self):
        """The 40x24 text page 1 (0400-07FF) as a list of lines; inverse and flashing characters read as plain
        ones. The soft switches cannot be read without side effects, so this does not know whether the text
        page is on screen: on a hi-res or 80-column screen the lines are leftovers, look at the picture then.
        A game with a font table (games/<platform>/<slug>/font.json, tools/hirestext.py) reads its hi-res screen."""
        if getattr(self, "hires_font", None):
            import hirestext
            if getattr(self, "_font", (None,))[0] != self.hires_font:
                self._font = (self.hires_font, hirestext.load_font(self.hires_font))
            return hirestext.read(self, self._font[1])
        mem = bytes(self.peek(0x0400, 0x400))
        out = []
        for r in range(24):
            base = 0x80 * (r % 8) + 0x28 * (r // 8)
            out.append("".join(chr(c & 0x7F) if 32 <= (c & 0x7F) < 127 else chr((c & 0x3F) + 64) if (c & 0x7F) < 32
                               else " " for c in mem[base:base + 40]).rstrip())
        return out

    @staticmethod
    def zip_disks(data):
        """Names of the disk images in a ZIP, in play order (sorted by name, case ignored); [] if it is not a
        ZIP of disk images (any other kind of file inside = not ours, e.g. a DOS game)."""
        import io, zipfile
        try:
            names = [n for n in zipfile.ZipFile(io.BytesIO(data)).namelist() if not n.endswith("/")]
        except zipfile.BadZipFile:
            return []
        if not names or not all(os.path.splitext(n)[1].lower() in Apple2.extensions for n in names):
            return []
        if len({os.path.basename(n).lower() for n in names}) != len(names):
            raise SystemExit("two disk images in the ZIP have the same file name")
        return sorted(names, key=lambda n: os.path.basename(n).lower())

    @staticmethod
    def image_kind(data):
        if data[:4] in (b"WOZ1", b"WOZ2"):
            return "%s flux-level floppy image" % data[:4].decode()
        if data[:4] == b"2IMG":
            return "2IMG container, %d KiB" % (len(data) // 1024)
        return {143360: "5.25 inch floppy, 140 KiB sector image", 232960: "5.25 inch floppy, nibble image",
                819200: "3.5 inch disk / hard disk volume, 800 KiB"}.get(
                    len(data), "hard disk volume, %d KiB" % (len(data) // 1024))

    @classmethod
    def identify(cls, data):
        import io, zipfile
        names = cls.zip_disks(data)
        if names:
            z = zipfile.ZipFile(io.BytesIO(data))
            disks = [{"name": os.path.basename(n), "kind": cls.image_kind(z.read(n)),
                      "sha1": __import__("hashlib").sha1(z.read(n)).hexdigest()} for n in names]
        elif data[:2] == b"PK":
            raise SystemExit("this ZIP is not a set of Apple II disk images (%s)" % " ".join(cls.extensions))
        else:
            disks = [{"kind": cls.image_kind(data)}]
        return {"platform": "apple2", "model": "iie", "disks": disks}

    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, io, tempfile, zipfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh apple2" % self.emulator)
        parts = (model or "iie").split("-")
        machine, video, joy, self.protect = parts[0], "tv", False, set()
        for p in parts[1:]:
            if p == "joy":
                joy = True
            elif p[:2] == "wp" and p[2:].isdigit():         # wpN: disk N is write-protected
                self.protect.add(int(p[2:]))
            elif p in self.VIDEO:
                video = p
            else:
                machine = None
        if machine not in self.MACHINES:
            raise SystemExit("unknown Apple II model %r (MACHINE[-VIDEO][-joy][-wpN]; machines: %s; video: %s)" % (
                model, " ".join(self.MACHINES), " ".join(self.VIDEO)))
        # find/dump/diff: the 48K below the I/O as mapped, the auxiliary 64K of a //e, and the language card RAM
        # as stored (2C000-2CFFF bank 1, 2D000-2FFFF bank 2 and the RAM under the ROM): games keep state there.
        self.SEARCH = [(0x0000, 0xC000)] + ([(0x10000, 0x10000)] if machine.startswith("iie") else []) \
            + [(0x2C000, 0x4000)]
        # Private copies of the disk images: the game writes to them, the registered dump is never touched.
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.dir = os.path.join(self.tmp, "disks")
        os.makedirs(self.dir)
        data = open(rom, "rb").read()
        names = self.zip_disks(data)
        if names:
            z = zipfile.ZipFile(io.BytesIO(data))
            self._orig = {os.path.basename(n): z.read(n) for n in names}
            self.disks = [os.path.basename(n) for n in names]
        else:
            self.disks = ["disk" + os.path.splitext(rom)[1].lower()]
            self._orig = {self.disks[0]: data}
        start = dict(self._orig)
        if sav:                                             # a save = ZIP of whole images: a game disk under
            z = zipfile.ZipFile(sav)                        # its own name replaces it; any other name is an
            for n in sorted(z.namelist(), key=str.lower):   # extra disk after the game's own (a character
                if n.endswith("/"):                         # disk of another game, a blank disk to format)
                    continue
                if os.path.splitext(n)[1].lower() not in self.extensions or "/" in n:
                    raise SystemExit("%s holds %s, which is not a disk image" % (sav, n))
                if n not in start:
                    self.disks.append(n)
                    self._orig[n] = z.read(n)
                start[n] = z.read(n)
        for n, d in start.items():
            open(os.path.join(self.dir, n), "wb").write(d)
        self.c = lrcore.Core(self.SO, None, system_dir=self.tmp, save_dir=self.tmp, options={
            "applewin_machine": self.MACHINES[machine], "applewin_video_mode": self.VIDEO[video],
            "applewin_video_style": "560 x 192"}, frame_usec=self.FRAME_USEC, epoch=self.EPOCH, private=True)
        L = self.c.L
        L.retro_gamedb_pc.restype = ctypes.c_uint
        L.retro_gamedb_peek.restype, L.retro_gamedb_peek.argtypes = ctypes.c_uint, [ctypes.c_uint]
        L.retro_gamedb_poke.restype, L.retro_gamedb_poke.argtypes = ctypes.c_int, [ctypes.c_uint, ctypes.c_uint]
        L.retro_gamedb_insert.restype = ctypes.c_int
        L.retro_gamedb_insert.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
        if joy:
            L.retro_set_controller_port_device(0, lrcore.DEVICE_JOYPAD)
        self.c.size = self.native_size
        self.drives = [None, None, None]                    # floppy drive 1, floppy drive 2, hard disk 1
        self._down, self._search = set(), None
        self.disk(1)
        return self

    # ---- disks
    def _put(self, slot, name):
        path = os.path.join(self.dir, name).encode() if name else None
        if not self.c.L.retro_gamedb_insert(slot, path, 0):
            return False
        self.drives[slot] = name
        self._protect()
        return True

    def _protect(self):
        """Tell the core which drives hold a write-protected disk (model wpN); after every insert and state load."""
        for slot in (0, 1):
            n = self.drives[slot]
            if n:
                self.c.L.retro_gamedb_protect(slot, 1 if self.disks.index(n) + 1 in self.protect else 0)

    def disk(self, n, drive=1):
        """Put disk n (1 = first image of the game; 0 = none) into floppy drive 1 or 2. An image that is not a
        floppy (hard disk volume) goes to the hard disk in slot 7 instead; only as drive 1."""
        if drive not in (1, 2) or not 0 <= n <= len(self.disks):
            raise ValueError("disk:%d in drive %d: this game has disks 1-%d (%s), drives 1-2" % (
                n, drive, len(self.disks), ", ".join(self.disks)))
        name = self.disks[n - 1] if n else None
        for slot in range(3):                               # a disk is in one drive at a time
            if name and self.drives[slot] == name and slot != drive - 1:
                self._put(slot, None)
        if self._put(drive - 1, name):
            return
        if drive == 1 and self._put(2, name):
            return
        raise ValueError("the emulator refused the disk image %s" % name)

    def _changed(self):
        """{name: {"size": n, "blocks": [offsets]}}, payload: the parts of the images that differ from the dump."""
        head, blob = {}, []
        for n in self.disks:
            cur, orig = open(os.path.join(self.dir, n), "rb").read(), self._orig[n]
            if cur == orig:
                continue
            offs = [o for o in range(0, len(cur), self.BLOCK) if cur[o:o + self.BLOCK] != orig[o:o + self.BLOCK]]
            head[n] = {"size": len(cur), "blocks": offs}
            blob += [cur[o:o + self.BLOCK] for o in offs]
        return head, b"".join(blob)

    def save_state(self, path):
        """The core's state names the disk images in the drives and keeps the track under the head; what the
        game wrote to the images so far is stored next to it (the changed blocks), so a state made after an
        in-game save still has that save on disk wherever it is loaded."""
        import json
        raw = zlib.compress(self.c.serialize(), 1)
        head, blob = self._changed()
        head = json.dumps({"drives": self.drives, "disks": head, "blob": len(blob)}).encode()
        open(os.path.abspath(path), "wb").write(self.STATE + head + b"\n" + blob + raw)

    def load_state(self, path):
        import json
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not an Apple II savestate of this tool version (delete work/cache): %s" % path)
        head, rest = data[len(self.STATE):].split(b"\n", 1)
        head = json.loads(head)
        blob, raw = rest[:head["blob"]], rest[head["blob"]:]
        for slot in range(3):                   # empty the drives first: taking a disk out writes its last
            if self.drives[slot]:               # track to the image, which must not hit the restored files
                self._put(slot, None)
        pos = 0
        for n in self.disks:
            img = bytearray(self._orig[n])
            if n in head["disks"]:
                d = head["disks"][n]
                img = img[:d["size"]] + bytes(max(0, d["size"] - len(img)))
                for o in d["blocks"]:
                    k = min(self.BLOCK, d["size"] - o)
                    img[o:o + k] = blob[pos:pos + k]
                    pos += k
            p = os.path.join(self.dir, n)
            if open(p, "rb").read() != img:
                open(p, "wb").write(img)
        self.c.L.retro_gamedb_insert(0, os.path.join(self.dir, self.disks[0]).encode(), 0)   # names the folder
        self.c.L.retro_gamedb_insert(0, None, 0)
        self.c.unserialize(zlib.decompress(raw))
        self.drives = head["drives"]
        self._protect()

    def battery(self, size):
        """The disk images the game has written to, whole, as a ZIP (b"" when it has written nothing)."""
        import io, zipfile
        self.c.L.retro_gamedb_flush()
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for n in self.disks:
                cur = open(os.path.join(self.dir, n), "rb").read()
                if cur != self._orig[n]:
                    info = zipfile.ZipInfo(n, (1986, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(info, cur)
            count = len(z.namelist())
        return out.getvalue() if count else b""

    # ---- keyboard
    def _event(self, key, down, mods):
        code = self.KEYS[key]
        char = 0
        if len(key) == 1 and not key.isalpha() or key in self.NAMES.values():
            base = key if len(key) == 1 else {v: k for k, v in self.NAMES.items()}[key]
            if base != "\n" and not mods & 2:                # ctrl: the core's own table by key code
                shifted = {v: k for k, v in self.SHIFTED.items()}
                char = ord(shifted.get(base, base) if mods & 1 else base)
        self.c.key(code, down, char, mods)

    def input(self, keys):
        keys = set(keys)
        mods = (1 if "shift" in keys else 0) | (2 if "ctrl" in keys else 0)
        for k in sorted(self._down - keys):
            if k in self.KEYS and k not in ("shift", "ctrl"):
                self._event(k, False, mods)
        for k in sorted(keys - self._down):
            if k in self.KEYS and k not in ("shift", "ctrl"):
                self._event(k, True, mods)
        self._down = keys
        self.c.keys = {self.JOY[k] for k in keys if k in self.JOY}

    def type_text(self, text, hold=4, gap=4):
        """Type text as written: capitals are the plain letter keys, small letters need a //e."""
        for ch in text:
            if ch == "\n":
                code, char, mods = 13, 0, 0
            elif ch.isalpha() and ch.isascii():
                code, char, mods = ord(ch.lower()), 0, 0 if ch.isupper() else 1
            elif 0x20 <= ord(ch) < 0x7F:
                code, char, mods = 0, ord(ch), 0
            else:
                raise ValueError("cannot type %r" % ch)
            self.c.key(code, True, char, mods)
            self.frames(hold)
            self.c.key(code, False, char, mods)
            self.frames(gap)

    # ---- memory
    def peek(self, addr, n, bank=None):
        if bank is not None:                                # the 64K behind the banking: 0 main, 1 auxiliary
            if bank not in (0, 1) or addr + n > 0x10000:
                raise ValueError("bank 0 = main 64K, 1 = auxiliary 64K")
            return self.c.peek_map(bank * 0x10000 + addr, n)
        if addr >= 0x20000:
            return self.c.peek_map(addr - 0x20000, n)
        if addr >= 0x10000:
            return self.c.peek_map(addr, n)
        f = self.c.L.retro_gamedb_peek
        return bytes(f((addr + i) & 0xFFFF) for i in range(n))

    def poke(self, addr, data):
        data = bytes(data)
        if addr >= 0x20000:
            for i, b in enumerate(data):
                self.c.L.retro_gamedb_poke_main((addr + i) & 0xFFFF, b)
            return
        if addr >= 0x10000:
            return self.c.poke_map(addr, data)
        for i, b in enumerate(data):
            if not self.c.L.retro_gamedb_poke((addr + i) & 0xFFFF, b):
                raise ValueError("%04X is not RAM right now (ROM or I/O)" % ((addr + i) & 0xFFFF))

    def regs(self):
        return {"pc": "%04x" % self.c.L.retro_gamedb_pc()}


# ------------------------------------------------------------------ Amiga (PUAE libretro core)
class Amiga(Libretro):
    """PUAE (libretro-uae, libretro core, in-process through tools/lrcore.py, patched with tools/puae-debug.patch:
    exact savestate loads, disk insert/eject/flush, emulated clock, peek/poke, program counter). A game is one
    floppy image (.adf, .adz, .dms) or a ZIP of them (the disks in name order); disk 1 is in DF0: at power-on,
    emu.disk(n, drive) changes disks (drive 1 = DF0:, 2 = DF1:, ...).
    Model: MACHINE[-ntsc][-aros][-dfN]. Machines are PUAE's presets: A500 (Kickstart 1.3, 512K chip + 512K slow,
    the default), A500OG, A500ECS, A500PLUS, A600, A600OG, A1200, A1200OG, A2000, A2000OG, A4030, A4040.
    ntsc = 60 Hz NTSC machine (default PAL, 50 Hz); aros = the free AROS Kickstart built into the core instead
    of a real one (boots many disks only on A1200-class machines); dfN = drives DF0: to DFN: (default only DF0:).
    A real Kickstart is looked up in rom/kickstart/ (never committed) by PUAE's file names or by SHA-1 (KICKSTARTS).
    Keys: keyboard keys (KEYS: the Amiga's, with lamiga/ramiga/help), the joystick in port 2 (joyup joydown
    joyleft joyright fire fire2) and the mouse in port 1 (mouse1/mouse2 = left/right button, emu.mouse(dx, dy)).
    Memory: the 68000 address space (24 bit): 000000 chip RAM, C00000 slow RAM, 200000 fast RAM, F80000 Kickstart
    ROM. peek reads RAM and ROM (custom chips, CIAs and unmapped space read 0, no side effects); poke writes RAM."""
    KEYS = {k: v for k, v in _retrok().items() if k not in (
        "f11", "f12", "insert", "home", "end", "pageup", "pagedown", "rctrl")}
    KEYS.update({"lamiga": 311, "ramiga": 312, "help": 315, "capslock": 301, "kplparen": 278, "kprparen": 279})
    JOY = {"joyup": "up", "joydown": "down", "joyleft": "left", "joyright": "right", "fire": "b", "fire2": "a"}
    keys = set(KEYS) | set(JOY) | {"mouse1", "mouse2"}
    extensions = (".adf", ".adz", ".dms")
    native_size = (360, 287)
    emulator = "PUAE libretro core"
    ENDIAN = "be"              # 68000: RAM watches and set: read multi-byte values big-endian
    EXACT_RESTORE = False      # a loaded state drifts from a run that never saved (amiga.md, Backend)
    SO = os.path.join(HERE, "puae", "puae_libretro.so")
    KICKDIR = os.path.join(HERE, "..", "rom", "kickstart")
    MACHINES = ("A500", "A500OG", "A500ECS", "A500PLUS", "A600", "A600OG", "A1200", "A1200OG", "A2000", "A2000OG",
                "A4030", "A4040")
    # The Kickstart each preset boots (PUAE's emu_config_string): its file name in PUAE's naming, the Amiga
    # Forever name, and the SHA-1 of the common dump.
    KICKSTARTS = {
        "kick34005.A500": ("amiga-os-130.rom", "891e9a547772fe0c6c19b610baf8bc4ea7fcb785", "1.3 (34.5)"),
        "kick37175.A500": ("amiga-os-204.rom", "c5839f5cb98a7a8947065c3ed2f14f5f42e334a1", "2.04 (37.175)"),
        "kick40063.A600": ("amiga-os-310-a600.rom", "3b7f1493b27e212830f989f26ca76c02049f09ca", "3.1 (40.63)"),
        "kick40068.A1200": ("amiga-os-310-a1200.rom", "e21545723fe8374e91342617604f1b3d703094f1", "3.1 (40.68)"),
        "kick40068.A4000": ("amiga-os-310-a4000.rom", "5fe04842d04a489720f0f4bb0e46948199406f49", "3.1 (40.68)"),
    }
    MACHINE_KICK = {"A500": "kick34005.A500", "A500OG": "kick34005.A500", "A500ECS": "kick34005.A500",
                    "A2000OG": "kick34005.A500", "A500PLUS": "kick37175.A500", "A600": "kick40063.A600",
                    "A600OG": "kick40063.A600", "A2000": "kick40063.A600", "A1200": "kick40068.A1200",
                    "A1200OG": "kick40068.A1200", "A4030": "kick40068.A4000", "A4040": "kick40068.A4000"}
    EPOCH = 631152000           # 1990-01-01 00:00:00 UTC (battery-backed clock)
    PC_FORMAT = "%06x"
    SHIFTED = Dos.SHIFTED
    NAMES = Dos.NAMES
    BLOCK = 4096                # changed parts of a disk image are kept in blocks of this size
    STATE = b"GAMEDB-AMIGA-STATE-1\n"
    FILE_SAVES = True
    SAVES_ARE_DUMPS = True      # play.py export keeps them in rom/saves/<platform>/<slug>/ (game data)
    SAVE_HELP = ("`.sav` = a ZIP of the disk images the game has written to (whole images, same names as in the "
                 "game's ZIP): unzip it and use those images in place of the originals in any Amiga emulator.")
    HOTKEYS = ("vkbd", "statusbar", "mouse_toggle", "turbo_fire_toggle", "save_disk_toggle", "aspect_ratio_toggle",
               "crop_toggle", "reset", "select", "start", "x", "y", "l", "r", "l2", "r2", "l3", "r3",
               "lu", "ld", "ll", "lr", "ru", "rd", "rl", "rr")

    @staticmethod
    def zip_disks(data):
        """Names of the floppy images in a ZIP, in play order (sorted by name, case ignored); [] if it is not a
        ZIP of Amiga floppy images."""
        import io, zipfile
        try:
            names = [n for n in zipfile.ZipFile(io.BytesIO(data)).namelist() if not n.endswith("/")]
        except zipfile.BadZipFile:
            return []
        if not names or not all(os.path.splitext(n)[1].lower() in Amiga.extensions for n in names):
            return []
        if len({os.path.basename(n).lower() for n in names}) != len(names):
            raise SystemExit("two disk images in the ZIP have the same file name")
        return sorted(names, key=lambda n: os.path.basename(n).lower())

    @staticmethod
    def unpack(name, data):
        """(file name, bytes) the core gets: .adz is unpacked to .adf here, so the game's writes land in a plain
        image; .dms stays packed (the core unpacks it in memory: writes to it are not kept)."""
        import gzip
        if name.lower().endswith(".adz"):
            return os.path.splitext(name)[0] + ".adf", gzip.decompress(data)
        return name, data

    @staticmethod
    def image_kind(name, data):
        name, data = Amiga.unpack(name, data)
        if name.lower().endswith(".dms"):
            return {"kind": "DMS archive (packed floppy), %d KiB" % (len(data) // 1024)}
        size = {901120: "3.5 inch DD floppy, 880 KiB", 1802240: "3.5 inch HD floppy, 1760 KiB"}.get(len(data))
        out = {"kind": size or "floppy image of unusual size, %d bytes" % len(data)}
        if data[:3] == b"DOS" and len(data) >= 901120:
            out["boot"] = "AmigaDOS %s" % ("OFS", "FFS", "OFS intl", "FFS intl", "OFS dircache",
                                            "FFS dircache")[data[3]] if data[3] < 6 else "AmigaDOS"
            root = data[880 * 512:881 * 512]
            n = root[432]
            if 0 < n <= 30:
                out["volume"] = root[433:433 + n].decode("latin-1")
        else:
            out["boot"] = "not an AmigaDOS disk (own bootblock or track format)"
        return out

    @classmethod
    def identify(cls, data):
        import hashlib, io, zipfile
        names = cls.zip_disks(data)
        if names:
            z = zipfile.ZipFile(io.BytesIO(data))
            disks = [dict(name=os.path.basename(n), sha1=hashlib.sha1(z.read(n)).hexdigest(),
                          **cls.image_kind(n, z.read(n))) for n in names]
        elif data[:2] == b"PK":
            raise SystemExit("this ZIP is not a set of Amiga floppy images (%s)" % " ".join(cls.extensions))
        else:
            kind = "disk.adz" if data[:2] == b"\x1f\x8b" else "disk.dms" if data[:4] == b"DMS!" else "disk.adf"
            disks = [cls.image_kind(kind, data)]
        info = {"platform": "amiga", "model": "A500", "disks": disks}
        if disks[0].get("volume"):
            info["header_title"] = disks[0]["volume"]
        return info

    @classmethod
    def kickstart(cls, machine):
        """Path of the Kickstart for a machine preset in rom/kickstart/: PUAE's name, the Amiga Forever name, or
        any file with the known SHA-1."""
        import hashlib
        want = cls.MACHINE_KICK[machine]
        alt, sha, ver = cls.KICKSTARTS[want]
        d = os.path.normpath(cls.KICKDIR)
        for n in (want, alt):
            if os.path.isfile(os.path.join(d, n)):
                return os.path.join(d, n)
        if os.path.isdir(d):
            for n in sorted(os.listdir(d)):
                p = os.path.join(d, n)
                if os.path.isfile(p) and os.path.getsize(p) in (262144, 524288) and \
                        hashlib.sha1(open(p, "rb").read()).hexdigest() == sha:
                    return p
        raise SystemExit("Kickstart %s for the %s missing: put your dump into rom/kickstart/ as %s (or %s; "
                         "SHA-1 %s), or use the model %s-aros (free AROS Kickstart, fewer games boot)"
                         % (ver, machine, want, alt, sha, machine))

    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, io, shutil, tempfile, zipfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh amiga" % self.emulator)
        parts = (model or "A500").split("-")
        machine, ntsc, aros, ndrives = parts[0].upper(), False, False, 1
        for p in parts[1:]:
            if p == "ntsc":
                ntsc = True
            elif p == "aros":
                aros = True
            elif p[:2] == "df" and p[2:] in ("1", "2", "3"):
                ndrives = int(p[2:]) + 1
            else:
                machine = None
        if machine not in self.MACHINES:
            raise SystemExit("unknown Amiga model %r (MACHINE[-ntsc][-aros][-dfN]; machines: %s)" % (
                model, " ".join(self.MACHINES)))
        kick = "aros" if aros else self.kickstart(machine)
        # Private copies of the disk images: the game writes to them, the registered dump is never touched.
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.dir = os.path.join(self.tmp, "disks")
        os.makedirs(self.dir)
        data = open(rom, "rb").read()
        names = self.zip_disks(data)
        if names:
            z = zipfile.ZipFile(io.BytesIO(data))
            pairs = [self.unpack(os.path.basename(n), z.read(n)) for n in names]
        else:
            pairs = [self.unpack("disk" + os.path.splitext(rom)[1].lower(), data)]
        self.disks = [n for n, _ in pairs]
        self._orig = dict(pairs)
        start = dict(self._orig)
        if sav:                                             # a save = ZIP of whole images: a game disk under its
            z = zipfile.ZipFile(sav)                        # own name replaces it; any other name is an extra
            for n in sorted(z.namelist(), key=str.lower):   # disk after the game's own (a save disk)
                if n.endswith("/"):
                    continue
                if os.path.splitext(n)[1].lower() not in (".adf", ".dms") or "/" in n:
                    raise SystemExit("%s holds %s, which is not a disk image" % (sav, n))
                if n not in start:
                    self.disks.append(n)
                    self._orig[n] = z.read(n)
                start[n] = z.read(n)
        for n, d in start.items():
            open(os.path.join(self.dir, n), "wb").write(d)
        save = os.path.join(self.tmp, "save")
        os.makedirs(save)
        # Settings the core options do not cover, appended to the machine's configuration by the core.
        open(os.path.join(save, "puae_libretro_global.uae"), "w").write(
            "".join("floppy%dtype=0\n" % i for i in range(1, ndrives)))
        options = {"puae_model": machine, "puae_kickstart": kick, "puae_video_standard": "NTSC" if ntsc else "PAL",
                   "puae_gfx_colors": "24bit", "puae_video_resolution": "auto-lores", "puae_video_vresolution": "auto",
                   "puae_crop": "disabled", "puae_statusbar": "disabled", "puae_floppy_sound": "0",
                   "puae_floppy_write_redirect": "disabled", "puae_autoloadfastforward": "disabled",
                   "puae_physical_keyboard_pass_through": "enabled", "puae_physicalmouse": "enabled"}
        options.update({"puae_mapper_" + h: "---" for h in self.HOTKEYS})
        self.ndrives = ndrives
        self.c = lrcore.Core(self.SO, os.path.join(self.dir, self.disks[0]), system_dir=self.tmp, save_dir=save,
                             options=options, frame_usec=16667 if ntsc else 20000, epoch=self.EPOCH, private=True)
        L = self.c.L
        L.retro_gamedb_pc.restype = ctypes.c_uint
        L.retro_gamedb_peek.restype, L.retro_gamedb_peek.argtypes = ctypes.c_uint, [ctypes.c_uint]
        L.retro_gamedb_poke.restype, L.retro_gamedb_poke.argtypes = ctypes.c_int, [ctypes.c_uint, ctypes.c_uint]
        L.retro_gamedb_insert.restype, L.retro_gamedb_insert.argtypes = ctypes.c_int, [ctypes.c_int, ctypes.c_char_p]
        L.retro_gamedb_disk_dir.argtypes = [ctypes.c_char_p]
        L.retro_gamedb_disk_dir(self.dir.encode())
        L.retro_set_controller_port_device(0, lrcore.DEVICE_JOYPAD)     # RetroPad 1 = joystick in port 2
        self.c.size = self.native_size
        self.drives = [self.disks[0]] + [None] * (ndrives - 1)
        self._down, self._search, self._loaded, self._mouse = set(), None, None, [0, 0]
        chip = self.c.memory(lrcore.MEM_SYSTEM_RAM)
        self._chip = (ctypes.addressof(chip), len(chip))
        self.SEARCH = [(0, len(chip))] + self._ranges(0xC00000, 0xDC0000) + self._ranges(0x200000, 0xA00000)
        return self

    def _ranges(self, lo, hi, step=0x10000):
        """RAM ranges in [lo, hi): 64K pieces that read as memory, merged."""
        out = []
        for a in range(lo, hi, step):
            if self.c.L.retro_gamedb_peek(a) and self.c.L.retro_gamedb_poke(a, self.c.L.retro_gamedb_peek(a) & 0xFF):
                if out and out[-1][0] + out[-1][1] == a:
                    out[-1] = (out[-1][0], out[-1][1] + step)
                else:
                    out.append((a, step))
        return out

    def image(self):
        """The frame at the screen's real resolution. The core's automatic resolution switches the whole frame to
        hires (720 wide) or doubles its lines when it detects hires or interlace anywhere in it, also where
        nothing visible uses them (Dragonflight: a lores game delivered 720 wide, every column twice). A frame
        whose columns (lines) all come in identical pairs carries no hires (interlace) detail: it is halved,
        losslessly, to its native size; real hires or interlaced content keeps the full size."""
        im = self.c.image().convert("RGB")
        w, h = im.size
        b = im.tobytes()
        if w > self.native_size[0] and w % 2 == 0 and all(b[k::6] == b[k + 3::6] for k in range(3)):
            im = im.resize((w // 2, h), 0)          # 0 = Image.NEAREST: one of each identical pair
            w, b = w // 2, im.tobytes()
        r = 3 * w
        if h > self.native_size[1] and h % 2 == 0 and all(
                b[2 * i * r:(2 * i + 1) * r] == b[(2 * i + 1) * r:(2 * i + 2) * r] for i in range(h // 2)):
            im = im.resize((w, h // 2), 0)
        return im

    MOUSE_STEP = 120            # counts the machine takes from the mouse in one frame (more is lost)

    def frames(self, n):
        if n > 0:
            self._loaded = None
        while n > 0 and self._mouse != [0, 0]:         # a long move goes out over several frames
            part = [max(-self.MOUSE_STEP, min(self.MOUSE_STEP, v)) for v in self._mouse]
            self._mouse = [v - p for v, p in zip(self._mouse, part)]
            self.c.mouse = part
            self.c.run(1)
            n -= 1
        if n > 0:
            self.c.run(n)

    # ---- disks
    def disk(self, n, drive=1):
        """Put disk n (1 = first image of the game; 0 = none) into drive 1-4 (DF0:-DF3:). The game sees the
        change after the drive's usual delay, as with a person swapping disks."""
        if not 1 <= drive <= self.ndrives or not 0 <= n <= len(self.disks):
            raise ValueError("disk:%d in drive %d: this game has disks 1-%d (%s), the machine drives 1-%d "
                             "(model -dfN adds drives)" % (n, drive, len(self.disks), ", ".join(self.disks),
                                                           self.ndrives))
        name = self.disks[n - 1] if n else None
        for slot in range(self.ndrives):                    # a disk is in one drive at a time
            if name and self.drives[slot] == name and slot != drive - 1:
                self.c.L.retro_gamedb_insert(slot, None)
                self.drives[slot] = None
        path = os.path.join(self.dir, name).encode() if name else None
        if not self.c.L.retro_gamedb_insert(drive - 1, path):
            raise ValueError("the emulator refused the disk image %s" % name)
        self.drives[drive - 1] = name

    def _changed(self):
        """{name: {"size": n, "blocks": [offsets]}}, payload: the parts of the images that differ from the dump."""
        self.c.L.retro_gamedb_flush()
        head, blob = {}, []
        for n in self.disks:
            cur, orig = open(os.path.join(self.dir, n), "rb").read(), self._orig[n]
            if cur == orig:
                continue
            offs = [o for o in range(0, len(cur), self.BLOCK) if cur[o:o + self.BLOCK] != orig[o:o + self.BLOCK]]
            head[n] = {"size": len(cur), "blocks": offs}
            blob += [cur[o:o + self.BLOCK] for o in offs]
        return head, b"".join(blob)

    def save_state(self, path):
        """The core's state names the disks in the drives (and keeps the track under the head); what the game
        wrote to the images so far is stored next to it (the changed blocks), so a state made after an in-game
        save still has that save on disk wherever it is loaded."""
        import json
        if self._loaded is not None:            # loaded and not run since: write the loaded file again, so
            open(os.path.abspath(path), "wb").write(self._loaded)       # the two are the same bytes
            return
        raw = zlib.compress(self.c.serialize(), 1)
        head, blob = self._changed()
        head = json.dumps({"drives": self.drives, "disks": head, "blob": len(blob)}).encode()
        open(os.path.abspath(path), "wb").write(self.STATE + head + b"\n" + blob + raw)

    def load_state(self, path):
        import json
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not an Amiga savestate of this tool version (delete work/cache): %s" % path)
        head, rest = data[len(self.STATE):].split(b"\n", 1)
        head = json.loads(head)
        if len(head["drives"]) != self.ndrives:
            raise RuntimeError("savestate made with %d drives, this machine has %d" % (
                len(head["drives"]), self.ndrives))
        blob, raw = rest[:head["blob"]], rest[head["blob"]:]
        self.c.L.retro_gamedb_flush()           # nothing of this machine's writes may land after the restore
        pos = 0
        for n in self.disks:
            img = bytearray(self._orig[n])
            if n in head["disks"]:
                d = head["disks"][n]
                img = img[:d["size"]] + bytes(max(0, d["size"] - len(img)))
                for o in d["blocks"]:
                    k = min(self.BLOCK, d["size"] - o)
                    img[o:o + k] = blob[pos:pos + k]
                    pos += k
            p = os.path.join(self.dir, n)
            if open(p, "rb").read() != img:
                open(p, "wb").write(img)
        for k in sorted(self._down):            # keys held here are not held in the state
            if k in self.KEYS:
                self.c.key(self.KEYS[k], False)
        self._down, self._mouse = set(), [0, 0]
        self.c.keys = set()
        self.c.unserialize(zlib.decompress(raw))    # memory and registers are the loaded ones at once; the
        self.drives = head["drives"]                # disks come from self.dir (retro_gamedb_disk_dir)
        self._loaded = data

    def battery(self, size):
        """The disk images the game has written to, whole, as a ZIP (b"" when it has written nothing)."""
        import io, zipfile
        self.c.L.retro_gamedb_flush()
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for n in self.disks:
                cur = open(os.path.join(self.dir, n), "rb").read()
                if cur != self._orig[n]:
                    info = zipfile.ZipInfo(n, (1990, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(info, cur)
            count = len(z.namelist())
        return out.getvalue() if count else b""

    # ---- input
    def input(self, keys):
        keys = set(keys)
        for k in sorted(self._down - keys):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], False)
        for k in sorted(keys - self._down):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], True)
        self._down = keys
        self.c.keys = {self.JOY[k] for k in keys if k in self.JOY} | {k for k in keys if k.startswith("mouse")}

    def mouse(self, dx, dy):
        """Relative mouse motion in Amiga mouse counts, from the next frame on: at most MOUSE_STEP counts per
        frame and axis (the machine drops the rest of a larger step), so a long move takes several frames."""
        self._mouse = [self._mouse[0] + dx, self._mouse[1] + dy]

    type_text = Dos.type_text

    # ---- memory
    def peek(self, addr, n, bank=None):
        import ctypes
        if bank is not None:
            raise NotImplementedError("Amiga memory has no banks: use the 24-bit address")
        base, size = self._chip
        if 0 <= addr and addr + n <= size:                  # chip RAM: read directly
            return ctypes.string_at(base + addr, n)
        f = self.c.L.retro_gamedb_peek
        return bytes(f(addr + i) & 0xFF for i in range(n))

    def poke(self, addr, data):
        for i, b in enumerate(bytes(data)):
            if not self.c.L.retro_gamedb_poke(addr + i, b):
                raise ValueError("%06X is not RAM" % (addr + i))

    def regs(self):
        return {"pc": self.PC_FORMAT % self.c.L.retro_gamedb_pc()}


# ------------------------------------------------------------------ Commodore 64 (VICE x64sc libretro core)
def _d64_offset(track, sector):
    per = lambda t: 21 if t <= 17 else 19 if t <= 24 else 18 if t <= 30 else 17
    return (sum(per(t) for t in range(1, track)) + sector) * 256


class C64(Libretro):
    """VICE x64sc (cycle-exact C64, libretro core, in-process through tools/lrcore.py, patched with
    tools/vice-debug.patch: fixed random seed, savestates that run no instruction, peek/poke/pc, disk
    insert/flush). True drive emulation (1541-II) is on: loads take their real time.
    A game is a disk image (.d64 .g64 .d71 .d81), a ZIP of disk images (the disks in name order), a program
    file (.prg .t64), a tape (.tap) or a cartridge (.crt). At power-on the core autostarts it (types
    LOAD"*",8,1 and RUN for a disk); emu.disk(n) swaps disks in drive 8.
    Model: MACHINE[-ntsc][-port1]: machines c64 (breadbin, 6581 SID, default) and c64c (8580 SID); ntsc = 60 Hz
    NTSC machine (default PAL); port1 = the joystick in port 1 (default port 2).
    Keys are the C64's (KEYS: return runstop restore commodore ctrl shift rshift shiftlock clrhome instdel pound
    leftarrow uparrow plus minus asterisk at colon semicolon equals comma period slash space, the cursor keys
    up down left right, f1-f8, letters, digits), the joystick joyup joydown joyleft joyright fire.
    Memory: 0000-FFFF is what the CPU sees now (ROM and I/O as banked; I/O read without side effects), a poke
    there is a CPU write (RAM, the RAM under a ROM, I/O registers); 10000-1FFFF is the 64K RAM as stored,
    whatever is mapped over it. find/dump search the RAM as stored."""
    KEYS = {"return": 13, "enter": 13, "runstop": 27, "restore": 280, "commodore": 306, "ctrl": 9, "shift": 304,
            "rshift": 303, "shiftlock": 301, "clrhome": 278, "home": 278, "instdel": 8, "del": 8, "pound": 277,
            "leftarrow": 96, "uparrow": 127, "plus": 45, "minus": 61, "asterisk": 93, "at": 91, "colon": 59,
            "semicolon": 39, "equals": 92, "comma": 44, "period": 46, "slash": 47, "space": 32,
            "up": 273, "down": 274, "right": 275, "left": 276}
    KEYS.update({chr(c): c for c in range(ord("a"), ord("z") + 1)})
    KEYS.update({str(d): 48 + d for d in range(10)})
    KEYS.update({"f%d" % d: 281 + d for d in range(1, 9)})
    JOY = {"joyup": "up", "joydown": "down", "joyleft": "left", "joyright": "right", "fire": "b"}
    keys = set(KEYS) | set(JOY)
    DISKS = (".d64", ".g64", ".d71", ".d81")
    extensions = DISKS + (".prg", ".t64", ".tap", ".crt")
    native_size = (384, 272)
    emulator = "VICE x64sc libretro core"
    SO = os.path.join(HERE, "vice", "vice_x64sc_libretro.so")
    MACHINES = {"c64": "C64", "c64c": "C64C"}
    SEARCH = [(0x0000, 0x10000)]
    PC_FORMAT = "%04x"
    BLOCK = 4096                # changed parts of a disk image are kept in blocks of this size
    STATE = b"GAMEDB-C64-STATE-1\n"
    FILE_SAVES = True
    SAVES_ARE_DUMPS = True      # play.py export keeps them in rom/saves/<platform>/<slug>/ (game data)
    SAVE_HELP = ("`.sav` = a ZIP of the disk images the game has written to (whole images, same names as in the "
                 "game's ZIP): unzip it and use those images in place of the originals in any C64 emulator.")
    # Typing: character -> (key, shift) on the C64 keyboard (letters type as capitals in the power-on mode).
    TYPE = {" ": ("space", 0), "\n": ("return", 0), "+": ("plus", 0), "-": ("minus", 0), "*": ("asterisk", 0),
            "@": ("at", 0), ":": ("colon", 0), ";": ("semicolon", 0), "=": ("equals", 0), ",": ("comma", 0),
            ".": ("period", 0), "/": ("slash", 0), "!": ("1", 1), '"': ("2", 1), "#": ("3", 1), "$": ("4", 1),
            "%": ("5", 1), "&": ("6", 1), "'": ("7", 1), "(": ("8", 1), ")": ("9", 1), "<": ("comma", 1),
            ">": ("period", 1), "?": ("slash", 1), "[": ("colon", 1), "]": ("semicolon", 1), "^": ("uparrow", 0)}
    HOTKEYS = ("vkbd", "statusbar", "joyport_switch", "turbo_fire_toggle", "save_disk_toggle",
               "aspect_ratio_toggle", "crop_toggle", "datasette_toggle_hotkeys", "datasette_start",
               "datasette_stop", "datasette_rewind", "datasette_forward", "datasette_reset", "reset", "warp_mode",
               "up", "down", "left", "right", "b", "a", "y", "x", "select", "start", "l", "r", "l2", "r2", "l3",
               "r3", "lu", "ld", "ll", "lr", "ru", "rd", "rl", "rr")

    @staticmethod
    def zip_disks(data):
        """Names of the disk images in a ZIP, in play order (sorted by name, case ignored); [] if it is not a
        ZIP of C64 disk images."""
        import io, zipfile
        try:
            names = [n for n in zipfile.ZipFile(io.BytesIO(data)).namelist() if not n.endswith("/")]
        except zipfile.BadZipFile:
            return []
        if not names or not all(os.path.splitext(n)[1].lower() in C64.DISKS for n in names):
            return []
        if len({os.path.basename(n).lower() for n in names}) != len(names):
            raise SystemExit("two disk images in the ZIP have the same file name")
        return sorted(names, key=lambda n: os.path.basename(n).lower())

    @staticmethod
    def image_kind(name, data):
        """What a file is, with the disk name and directory of a D64."""
        ext = os.path.splitext(name)[1].lower()
        out = {}
        if ext == ".d64" or (not ext and len(data) in (174848, 175531, 196608, 197376)):
            out["kind"] = {174848: "D64, 35 tracks", 175531: "D64, 35 tracks with error bytes",
                           196608: "D64, 40 tracks", 197376: "D64, 40 tracks with error bytes"}.get(
                               len(data), "D64 of unusual size, %d bytes" % len(data))
            bam = data[_d64_offset(18, 0):_d64_offset(18, 0) + 256]
            if len(bam) == 256:
                out["volume"] = bam[0x90:0xA0].rstrip(b"\xA0").decode("latin-1").strip()
                files, t, s, seen = [], bam[0], bam[1], set()
                while t and (t, s) not in seen and t <= 40 and len(files) < 144:
                    seen.add((t, s))
                    sec = data[_d64_offset(t, s):_d64_offset(t, s) + 256]
                    if len(sec) < 256:
                        break
                    for e in range(8):
                        ent = sec[e * 32:e * 32 + 32]
                        if ent[2] & 7:
                            files.append(ent[5:21].rstrip(b"\xA0").decode("latin-1"))
                    t, s = sec[0], sec[1]
                out["files"] = files
        elif ext == ".g64" or data[:8] == b"GCR-1541":
            out["kind"] = "G64 (GCR-level 1541 disk)"
        elif ext == ".d71":
            out["kind"] = "D71 (1571 double-sided disk)"
        elif ext == ".d81":
            out["kind"] = "D81 (1581 3.5 inch disk)"
        elif ext == ".crt" or data[:16] == b"C64 CARTRIDGE   ":
            out["kind"] = "cartridge"
            out["volume"] = data[0x20:0x40].split(b"\0")[0].decode("latin-1").strip()
        elif ext == ".tap" or data[:12] == b"C64-TAPE-RAW":
            out["kind"] = "tape (raw pulses), %d KiB" % (len(data) // 1024)
        elif ext == ".t64" or data[:3] == b"C64":
            out["kind"] = "T64 tape archive"
            out["volume"] = data[0x28:0x40].decode("latin-1").strip()
        else:
            out["kind"] = "program file, load address $%04X, %d bytes" % (
                int.from_bytes(data[:2], "little"), len(data) - 2)
        return out

    @classmethod
    def identify(cls, data):
        import hashlib, io, zipfile
        names = cls.zip_disks(data)
        if names:
            z = zipfile.ZipFile(io.BytesIO(data))
            disks = [dict(name=os.path.basename(n), sha1=hashlib.sha1(z.read(n)).hexdigest(),
                          **cls.image_kind(n, z.read(n))) for n in names]
        elif data[:2] == b"PK":
            raise SystemExit("this ZIP is not a set of C64 disk images (%s)" % " ".join(cls.DISKS))
        else:
            disks = [cls.image_kind("", data)]
        info = {"platform": "c64", "model": "c64", "disks": disks}
        if disks[0].get("volume"):
            info["header_title"] = disks[0]["volume"]
        return info

    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, io, tempfile, zipfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh c64" % self.emulator)
        parts = (model or "c64").split("-")
        machine, ntsc, port = parts[0], False, "2"
        for p in parts[1:]:
            if p == "ntsc":
                ntsc = True
            elif p == "port1":
                port = "1"
            else:
                machine = None
        if machine not in self.MACHINES:
            raise SystemExit("unknown C64 model %r (MACHINE[-ntsc][-port1]; machines: %s)" % (
                model, " ".join(self.MACHINES)))
        # Private copies of the game's files: the game writes to them, the registered dump is never touched.
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.dir = os.path.join(self.tmp, "disks")
        os.makedirs(self.dir)
        data = open(rom, "rb").read()
        names = self.zip_disks(data)
        if names:
            z = zipfile.ZipFile(io.BytesIO(data))
            self._orig = {os.path.basename(n): z.read(n) for n in names}
            self.disks = [os.path.basename(n) for n in names]
        else:
            self.disks = ["disk" + os.path.splitext(rom)[1].lower()]
            self._orig = {self.disks[0]: data}
        start = dict(self._orig)
        if sav:                                             # a save = ZIP of whole images: a game disk under its
            z = zipfile.ZipFile(sav)                        # own name replaces it; any other name is an extra
            for n in sorted(z.namelist(), key=str.lower):   # disk after the game's own (a save disk)
                if n.endswith("/"):
                    continue
                if os.path.splitext(n)[1].lower() not in self.DISKS or "/" in n:
                    raise SystemExit("%s holds %s, which is not a disk image" % (sav, n))
                if n not in start:
                    self.disks.append(n)
                    self._orig[n] = z.read(n)
                start[n] = z.read(n)
        for n, d in start.items():
            open(os.path.join(self.dir, n), "wb").write(d)
        self.is_disk = os.path.splitext(self.disks[0])[1].lower() in self.DISKS
        options = {"vice_c64_model": "%s %s" % (self.MACHINES[machine], "NTSC" if ntsc else "PAL"),
                   "vice_autostart": "enabled", "vice_autoloadwarp": "disabled", "vice_warp_boost": "disabled",
                   "vice_drive_true_emulation": "enabled", "vice_virtual_device_traps": "disabled",
                   "vice_floppy_write_protection": "disabled", "vice_floppy_multidrive": "disabled",
                   "vice_jiffydos": "disabled", "vice_read_vicerc": "disabled", "vice_work_disk": "disabled",
                   "vice_crop": "disabled", "vice_gfx_colors": "24bit", "vice_external_palette": "colodore",
                   "vice_vicii_filter": "disabled", "vice_statusbar": "disabled", "vice_drive_sound_emulation": "0",
                   "vice_datasette_sound": "disabled", "vice_sound_sample_rate": "22050",
                   "vice_keyboard_keymap": "positional", "vice_physical_keyboard_pass_through": "enabled",
                   "vice_joyport": port, "vice_joyport_type": "1", "vice_retropad_options": "disabled",
                   "vice_turbo_fire": "disabled", "vice_reset": "autostart"}
        options.update({"vice_mapper_" + h: "---" for h in self.HOTKEYS})
        self._start, self._options, self._usec = start, options, 16715 if ntsc else 19950
        self._down, self._search = set(), None
        self._power_on()
        return self

    def _power_on(self):
        """A new machine with the game's disks as they were at open() (the core cannot be reset to exactly its
        power-on state, so a power-on is a new core)."""
        import ctypes
        import lrcore
        if getattr(self, "c", None) is not None:
            self.c.close()
        for n, d in self._start.items():
            open(os.path.join(self.dir, n), "wb").write(d)
        self.c = lrcore.Core(self.SO, os.path.join(self.dir, self.disks[0]), system_dir=self.tmp, save_dir=self.tmp,
                             options=self._options, frame_usec=self._usec, private=True, defaults=True,
                             av_info=True)
        L = self.c.L
        L.retro_gamedb_pc.restype = ctypes.c_uint
        L.retro_gamedb_peek.restype, L.retro_gamedb_peek.argtypes = ctypes.c_uint, [ctypes.c_uint]
        L.retro_gamedb_poke.restype, L.retro_gamedb_poke.argtypes = ctypes.c_int, [ctypes.c_uint, ctypes.c_uint]
        L.retro_gamedb_insert.restype, L.retro_gamedb_insert.argtypes = ctypes.c_int, [ctypes.c_int, ctypes.c_char_p]
        L.retro_gamedb_hidden_size.restype = ctypes.c_int
        L.retro_gamedb_busy.restype = ctypes.c_int
        L.retro_set_controller_port_device(0, lrcore.DEVICE_JOYPAD)
        self.c.size = self.native_size
        self.drives = [self.disks[0] if self.is_disk else None]
        self.booted, self._fresh = False, True
        ram = self.c.memory(lrcore.MEM_SYSTEM_RAM)
        self._ram = (ctypes.addressof(ram), len(ram))

    BOOT_LIMIT = 90000          # frames autostart may take (a tape: minutes)

    def _boot(self):
        """Power-on is the game started: the first frames() runs the core's autostart (LOAD"*",8,1 and RUN for
        a disk, the tape loaded, the cartridge started) until RUN is typed, keys released meanwhile. Those
        frames are not counted in the route: VICE keeps parts of the machine's start-up outside its snapshots,
        so states are only taken from there on."""
        held, self._down = set(self._down), set()
        n = 0
        while True:
            self.c.run(10)
            n += 10
            if not self.c.L.retro_gamedb_busy():
                break
            if n >= self.BOOT_LIMIT:
                raise RuntimeError("autostart did not finish in %d frames" % n)
        self.booted = True
        self.input(held)

    def frames(self, n):
        if n > 0:
            if not self.booted:
                self._boot()
            self._fresh = False
            self.c.run(n)

    # ---- disks
    def disk(self, n, drive=1):
        """Put disk n (1 = first image of the game; 0 = none) into drive 8 (the only drive: drive 1)."""
        if drive != 1 or not 0 <= n <= len(self.disks):
            raise ValueError("disk:%d in drive %d: this game has disks 1-%d (%s), the machine one drive (8)" % (
                n, drive, len(self.disks), ", ".join(self.disks)))
        name = self.disks[n - 1] if n else None
        if name and os.path.splitext(name)[1].lower() not in self.DISKS:
            raise ValueError("%s is not a disk image" % name)
        self.c.L.retro_gamedb_flush()
        path = os.path.join(self.dir, name).encode() if name else None
        if not self.c.L.retro_gamedb_insert(8, path):
            raise ValueError("the emulator refused the disk image %s" % name)
        self.drives = [name]

    def _changed(self):
        """{name: {"size": n, "blocks": [offsets]}}, payload: the parts of the images that differ from the dump."""
        self.c.L.retro_gamedb_flush()
        head, blob = {}, []
        for n in self.disks:
            cur, orig = open(os.path.join(self.dir, n), "rb").read(), self._orig[n]
            if cur == orig:
                continue
            offs = [o for o in range(0, len(cur), self.BLOCK) if cur[o:o + self.BLOCK] != orig[o:o + self.BLOCK]]
            head[n] = {"size": len(cur), "blocks": offs}
            blob += [cur[o:o + self.BLOCK] for o in offs]
        return head, b"".join(blob)

    def save_state(self, path):
        """The core's state holds the machine and the disk in the drive (its GCR data); what the game wrote to
        the image files so far and the emulator state VICE's snapshots leave out (random generator, drive
        wobble and rotation model, keyboard queue, joystick values, autostart's progress: retro_gamedb_hidden_*)
        are stored next to it, so a state can be saved at any time, power-on and autostart included."""
        import ctypes, json
        if not self.booted:                     # before the game was started: a power-on (a new core)
            open(os.path.abspath(path), "wb").write(self.STATE + b'{"power_on": true}\n')
            return
        raw = zlib.compress(self.c.serialize(), 1)
        head, blob = self._changed()
        hidden = ctypes.create_string_buffer(self.c.L.retro_gamedb_hidden_size())
        self.c.L.retro_gamedb_hidden_get(hidden)
        head = json.dumps({"drives": self.drives, "disks": head, "blob": len(blob),
                           "hidden": hidden.raw.hex()}).encode()
        open(os.path.abspath(path), "wb").write(self.STATE + head + b"\n" + blob + raw)

    def load_state(self, path):
        import json
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not a C64 savestate of this tool version (delete work/cache): %s" % path)
        head, rest = data[len(self.STATE):].split(b"\n", 1)
        head = json.loads(head)
        if head.get("power_on"):
            if not self._fresh:
                self._power_on()
            self._down = set()
            return
        blob, raw = rest[:head["blob"]], rest[head["blob"]:]
        self.c.L.retro_gamedb_flush()           # nothing of this machine's writes may land after the restore
        if self.drives[0]:
            self.c.L.retro_gamedb_insert(8, None)
        pos = 0
        for n in self.disks:
            img = bytearray(self._orig[n])
            if n in head["disks"]:
                d = head["disks"][n]
                img = img[:d["size"]] + bytes(max(0, d["size"] - len(img)))
                for o in d["blocks"]:
                    k = min(self.BLOCK, d["size"] - o)
                    img[o:o + k] = blob[pos:pos + k]
                    pos += k
            p = os.path.join(self.dir, n)
            if open(p, "rb").read() != img:
                open(p, "wb").write(img)
        if head["drives"][0]:                   # the drive writes back to this file; its contents come from
            self.c.L.retro_gamedb_insert(8, os.path.join(self.dir, head["drives"][0]).encode())   # the state
        for k in sorted(self._down):            # keys held here are not held in the state
            if k in self.KEYS:
                self.c.key(self.KEYS[k], False)
        self._down = set()
        self.c.keys = set()
        self.c.unserialize(zlib.decompress(raw))
        self.c.L.retro_gamedb_hidden_set(bytes.fromhex(head["hidden"]))
        self.drives = head["drives"]
        self.booted, self._fresh = True, False

    def battery(self, size):
        """The disk images the game has written to, whole, as a ZIP (b"" when it has written nothing)."""
        import io, zipfile
        self.c.L.retro_gamedb_flush()
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for n in self.disks:
                cur = open(os.path.join(self.dir, n), "rb").read()
                if cur != self._orig[n]:
                    info = zipfile.ZipInfo(n, (1985, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(info, cur)
            count = len(z.namelist())
        return out.getvalue() if count else b""

    # ---- input
    def input(self, keys):
        keys = set(keys)
        if not self.booted:                     # held from the first frame after the boot on
            self._down = keys
            return
        for k in sorted(self._down - keys):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], False)
        for k in sorted(keys - self._down):
            if k in self.KEYS:
                self.c.key(self.KEYS[k], True)
        self._down = keys
        self.c.keys = {self.JOY[k] for k in keys if k in self.JOY}

    def type_text(self, text, hold=4, gap=4):
        """Type text on the C64 keyboard: letters as the plain keys (capitals in the power-on mode), symbols with
        shift where the C64 has them (" = shift+2, ( = shift+8, ...)."""
        for ch in text:
            if ch.isascii() and (ch.isalnum()):
                key, shift = ch.lower(), 0
            elif ch in self.TYPE:
                key, shift = self.TYPE[ch]
            else:
                raise ValueError("cannot type %r on a C64" % ch)
            if shift:
                self.input(["shift"])
                self.frames(2)
            self.input(["shift", key] if shift else [key])
            self.frames(hold)
            self.input([])
            self.frames(gap)

    # ---- memory
    def peek(self, addr, n, bank=None):
        import ctypes
        if bank is not None:
            raise NotImplementedError("use 10000+ADDR for the RAM under ROM and I/O")
        base, size = self._ram
        if 0x10000 <= addr and addr + n <= 0x10000 + size:
            return ctypes.string_at(base + addr - 0x10000, n)
        f = self.c.L.retro_gamedb_peek
        return bytes(f((addr + i) & 0xFFFF if addr + i < 0x10000 else addr + i) & 0xFF for i in range(n))

    def poke(self, addr, data):
        for i, b in enumerate(bytes(data)):
            if not self.c.L.retro_gamedb_poke(addr + i, b):
                raise ValueError("%X is not C64 memory (0000-FFFF, RAM 10000-1FFFF)" % (addr + i))

    def _snapshot(self, wide):
        """RAM search over the 64K RAM as stored (the RAM under ROM and I/O included), at CPU addresses."""
        import ctypes
        base, size = self._ram
        data = ctypes.string_at(base, size)
        return {i: data[i] | (data[i + 1] << 8 if wide else 0) for i in range(size - (1 if wide else 0))}

    def text(self):
        """The 40x25 text screen as a list of lines (screen memory where the VIC-II reads it, upper case /
        graphics or lower case set by $D018; inverse characters read as plain ones). Only meaningful while the
        screen is in text mode: in bitmap mode the lines are leftovers, look at the picture then."""
        vic = self.peek(0xD000, 0x19)
        bank = (3 - (self.peek(0xDD00, 1)[0] & 3)) * 0x4000
        mem = self.peek(0x10000 + bank + (vic[0x18] >> 4) * 0x400, 1000)
        lower = vic[0x18] & 2
        out = []
        for r in range(25):
            line = ""
            for c in mem[r * 40:r * 40 + 40]:
                c &= 0x7F
                if c == 0:
                    ch = "@"
                elif c < 27:
                    ch = chr(c + (96 if lower else 64))
                elif c < 32:
                    ch = "[#]^<"[c - 27]
                elif c < 64:
                    ch = chr(c)
                elif lower and 64 < c < 91:
                    ch = chr(c)
                else:
                    ch = " "
                line += ch
            out.append(line.rstrip())
        return out

    def regs(self):
        return {"pc": self.PC_FORMAT % self.c.L.retro_gamedb_pc()}


# ------------------------------------------------------------------ PlayStation (Beetle PSX libretro core)
def _ps1_sector(f, lba, size=2048):
    """User data of one sector of a raw (2352-byte) data track: Mode 2 Form 1 at offset 24, Mode 1 at 16."""
    f.seek(lba * 2352)
    raw = f.read(2352)
    if len(raw) < 2352:
        return b""
    return raw[24:24 + size] if raw[15] == 2 else raw[16:16 + size]


def _ps1_dir(f, lba, size):
    """{NAME: (lba, size, is_dir)} of an ISO 9660 directory (names without ;1)."""
    out, data = {}, b"".join(_ps1_sector(f, lba + i) for i in range((size + 2047) // 2048))
    pos = 0
    while pos < len(data):
        n = data[pos]
        if n == 0:                                  # records do not cross sectors: skip to the next one
            pos = (pos // 2048 + 1) * 2048
            continue
        rec = data[pos:pos + n]
        name = rec[33:33 + rec[32]]
        if name not in (b"\0", b"\1"):
            out[name.split(b";")[0].decode("latin-1").upper()] = (
                int.from_bytes(rec[2:6], "little"), int.from_bytes(rec[10:14], "little"), bool(rec[25] & 2))
        pos += n
    return out


def _chdman(args):
    import subprocess
    r = subprocess.run(["chdman"] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode:
        raise SystemExit("chdman %s failed:\n%s" % (args[0], r.stderr.decode(errors="replace")[-2000:]))


class Ps1(Libretro):
    """Beetle PSX (Mednafen's PlayStation, libretro core, software renderer, CPU interpreter; in-process through
    tools/lrcore.py, patched with tools/beetle-psx-debug.patch: retro_gamedb_pc, quiet log). Deterministic, exact
    savestates (stored zlib-compressed: about 17 MB raw, mostly empty buffers).
    A game is a CHD disc image (one file; tools/intake.py converts a .cue with its .bin tracks with chdman).
    Model: REGION[-openbios]: ntsc-u (North America), ntsc-j (Japan), pal (Europe); the real BIOS of that region
    is looked up in rom/bios/ (never committed) by the core's file names (BIOSES) or SHA-1; -openbios boots the
    free OpenBIOS (PCSX-Redux, built by setup_emu.sh) instead: no Sony logo, fewer games run, tests only.
    Buttons: cross circle square triangle l1 r1 l2 r2 start select up down left right (a digital pad in port 1).
    Memory: CPU addresses; main RAM 80000000-801FFFFF (also 00000000- and A0000000-, 2 MB mirrored to 8 MB),
    scratchpad 1F800000-1F8003FF. The battery save is memory card 1 (128 KiB raw image, .mcr)."""
    PAD = {"cross": "b", "circle": "a", "square": "y", "triangle": "x", "l1": "l", "r1": "r", "l2": "l2",
           "r2": "r2", "start": "start", "select": "select", "up": "up", "down": "down", "left": "left",
           "right": "right"}
    keys = set(PAD)
    extensions = (".chd", ".cue")
    native_size = (320, 240)
    emulator = "Beetle PSX libretro core"
    SO = os.path.join(HERE, "beetle-psx", "mednafen_psx_libretro.so")
    OPENBIOS = os.path.join(HERE, "nugget", "openbios", "openbios.bin")
    BIOSDIR = os.path.join(HERE, "..", "rom", "bios")
    MODELS = {"ntsc-u": "ntsc-u", "ntsc-j": "ntsc-j", "pal": "pal"}
    # region -> (file names the core looks for, SHA-1 of the BIOS it expects: SCPH-5500 / 5501 / 5502, v3.0)
    BIOSES = {"ntsc-j": (("scph5500.bin",), "b05def971d8ec59f346f2d9ac21fb742e3eb6917"),
              "ntsc-u": (("scph5501.bin", "scph5503.bin", "scph7003.bin"), "0555c6fae8906f3f09baf5988f00e55f88e9f30b"),
              "pal": (("scph5502.bin", "scph5552.bin"), "f6bc2d1f5eb6593de7d089c425ac681d6fffd3f0")}
    PC_FORMAT = "%08x"
    SEARCH = [(0x80000000, 0x200000), (0x1F800000, 0x400)]
    STATE = b"GAMEDB-PS1-STATE-1\n"
    SAVE_HELP = ("`.sav` = memory card 1 as a raw 128 KiB image (the `.mcr` format): rename it to `.mcr` for "
                 "other emulators, or to the game's `.srm` for RetroArch's Beetle PSX.")

    # ---- the disc
    @staticmethod
    def cue_files(cue):
        """The track files a .cue sheet names, in order (paths next to the sheet)."""
        import re as _re
        out = []
        for line in open(cue, encoding="latin-1"):
            m = _re.match(r'\s*FILE\s+"?(.*?)"?\s+\w+\s*$', line)
            if m:
                out.append(os.path.join(os.path.dirname(os.path.abspath(cue)), m.group(1)))
        return out

    @classmethod
    def convert(cls, path, workdir):
        """intake: a .cue (with its .bin tracks) -> one CHD in workdir, and the files it was made from (name,
        size, SHA-1: these are what Redump lists). A .chd is used as it is."""
        import hashlib, shutil
        if os.path.splitext(path)[1].lower() != ".cue":
            return path, None
        if not shutil.which("chdman"):
            raise SystemExit("chdman missing: run sh tools/setup_emu.sh ps1 (installs mame-tools)")
        dump = []
        for p in [path] + cls.cue_files(path):
            if not os.path.exists(p):
                raise SystemExit("%s names %s, which is not there" % (path, p))
            h = hashlib.sha1()
            with open(p, "rb") as f:
                for block in iter(lambda: f.read(1 << 22), b""):
                    h.update(block)
            dump.append({"name": os.path.basename(p), "size": os.path.getsize(p), "sha1": h.hexdigest()})
        os.makedirs(workdir, exist_ok=True)
        out = os.path.join(workdir, os.path.splitext(os.path.basename(path))[0] + ".chd")
        if os.path.exists(out):
            os.remove(out)
        _chdman(["createcd", "-i", path, "-o", out])
        return out, dump

    @staticmethod
    def disc_info(cue):
        """SYSTEM.CNF facts of the disc's first track: boot file, serial, volume id."""
        files = Ps1.cue_files(cue)
        info = {"tracks": sum(1 for l in open(cue, encoding="latin-1") if l.strip().upper().startswith("TRACK"))}
        with open(files[0], "rb") as f:
            pvd = _ps1_sector(f, 16)
            if pvd[1:6] != b"CD001":
                info["header_title"] = None
                return info
            info["volume"] = pvd[40:72].decode("latin-1").strip()
            root = _ps1_dir(f, int.from_bytes(pvd[158:162], "little"), int.from_bytes(pvd[166:170], "little"))
            boot = None
            if "SYSTEM.CNF" in root:
                lba, size, _ = root["SYSTEM.CNF"]
                cnf = _ps1_sector(f, lba)[:size].decode("latin-1")
                m = re.search(r"BOOT\s*=\s*cdrom:\\?\\?([^\s;]+)", cnf, re.I)
                boot = m and m.group(1).replace("\\", "/").upper()
            elif "PSX.EXE" in root:
                boot = "PSX.EXE"
            info["boot"] = boot
            m = boot and re.match(r"([A-Z]{4})[_-](\d{3})\.?(\d{2})$", os.path.basename(boot))
            if m:
                info["serial"] = "%s-%s%s" % m.groups()
        return info

    @classmethod
    def identify(cls, data):
        """data: the CHD file (extracted with chdman to read SYSTEM.CNF from its first track)."""
        import shutil, tempfile
        d = tempfile.mkdtemp(prefix="gamedb-ps1")
        try:
            chd = os.path.join(d, "disc.chd")
            open(chd, "wb").write(data)
            if not shutil.which("chdman"):
                raise SystemExit("chdman missing: run sh tools/setup_emu.sh ps1 (installs mame-tools)")
            _chdman(["extractcd", "-i", chd, "-o", os.path.join(d, "disc.cue"), "-ob", os.path.join(d, "disc.bin")])
            os.remove(chd)
            info = cls.disc_info(os.path.join(d, "disc.cue"))
        finally:
            shutil.rmtree(d, ignore_errors=True)
        region = {"U": "ntsc-u", "E": "pal", "P": "ntsc-j"}.get((info.get("serial") or "xxx")[2])
        info.update({"platform": "ps1", "model": region or "ntsc-u", "ram_kib": 128,
                     "header_title": info.get("serial") or info.get("volume") or None})
        if region:
            info["region"] = {"ntsc-u": "North America", "pal": "Europe", "ntsc-j": "Japan"}[region]
        return info

    @classmethod
    def bios(cls, region):
        """Path of the real BIOS for a region in rom/bios/: one of the core's file names, or any file there
        with the expected SHA-1."""
        import hashlib
        names, sha = cls.BIOSES[region]
        have = os.listdir(cls.BIOSDIR) if os.path.isdir(cls.BIOSDIR) else []
        for n in names:
            for h in have:
                if h.lower() in (n, n.replace("scph", "scph-")):
                    return os.path.join(cls.BIOSDIR, h)
        for h in have:
            p = os.path.join(cls.BIOSDIR, h)
            if os.path.getsize(p) == 512 * 1024 and hashlib.sha1(open(p, "rb").read()).hexdigest() == sha:
                return p
        raise SystemExit("PlayStation BIOS for %s missing: put your dump into rom/bios/ as %s (SHA-1 %s; another "
                         "BIOS of that region also boots under that name), or use the model %s-openbios (free "
                         "OpenBIOS, tests only)" % (region, names[0], sha, region))

    @staticmethod
    def gameshark(code):
        """'80AAAAAA VVVV' (16-bit write) or '30AAAAAA 00VV' (8-bit) -> (None, 80AAAAAA, bytes), for the gs: token
        (written every frame, like the device). Conditional and other code types are refused."""
        c = re.sub(r"[\s:-]", "", code).upper()
        if not re.fullmatch(r"[0-9A-F]{12}", c):
            raise ValueError("PlayStation GameShark code must be TTAAAAAA VVVV (12 hex digits): %r" % code)
        kind, addr, v = c[:2], 0x80000000 | int(c[2:8], 16), int(c[8:], 16)
        if kind == "80":
            return None, addr, v.to_bytes(2, "little")
        if kind == "30" and v <= 0xFF:
            return None, addr, bytes([v])
        raise ValueError("GameShark %s: only constant writes (80 = 16 bit, 30 = 8 bit) can be held; use "
                         "freeze:ADDR=HEX for others" % code)

    # ---- running
    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, shutil, tempfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh ps1" % self.emulator)
        model = model or "ntsc-u"
        free = model.endswith("-openbios")
        region = model[:-len("-openbios")] if free else model
        if region not in self.MODELS:
            raise SystemExit("PlayStation model %r unknown (REGION[-openbios]; regions: %s)" % (
                model, " ".join(self.MODELS)))
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        if free:
            if not os.path.exists(self.OPENBIOS):
                raise SystemExit("OpenBIOS missing: run sh tools/setup_emu.sh ps1")
            shutil.copyfile(self.OPENBIOS, os.path.join(self.tmp, "openbios.bin"))
        else:
            names, _ = self.BIOSES[region]
            shutil.copyfile(self.bios(region), os.path.join(self.tmp, names[0]))
        options = {"beetle_psx_renderer": "software", "beetle_psx_gpu_thread": "disabled",
                   "beetle_psx_cpu_dynarec": "disabled", "beetle_psx_cpu_freq_scale": "100%(native)",
                   "beetle_psx_cd_access_method": "sync", "beetle_psx_cd_fastload": "2x(native)",
                   "beetle_psx_skip_bios": "disabled", "beetle_psx_region": self.MODELS[region],
                   "beetle_psx_override_bios": "openbios" if free else "disabled",
                   "beetle_psx_use_mednafen_memcard0_method": "libretro", "beetle_psx_enable_memcard1": "disabled",
                   "beetle_psx_shared_memory_cards": "disabled", "beetle_psx_crop_overscan": "static",
                   "beetle_psx_image_crop": "disabled", "beetle_psx_display_osd": "disabled",
                   "beetle_psx_aspect_ratio": "uncorrected", "beetle_psx_internal_resolution": "1x(native)",
                   "beetle_psx_dither_mode": "1x(native)", "beetle_psx_deinterlacer": "off",
                   "beetle_psx_frame_duping": "disabled", "beetle_psx_analog_toggle": "disabled",
                   "beetle_psx_widescreen_hack": "disabled", "beetle_psx_pgxp_mode": "disabled",
                   "beetle_psx_gte_overclock": "disabled", "beetle_psx_display_internal_fps": "disabled",
                   "beetle_psx_display_vram": "disabled", "beetle_psx_initial_scanline": "0",
                   "beetle_psx_last_scanline": "239", "beetle_psx_initial_scanline_pal": "0",
                   "beetle_psx_last_scanline_pal": "287"}
        self.c = lrcore.Core(self.SO, os.path.abspath(rom), system_dir=self.tmp, save_dir=self.tmp,
                             options=options, defaults=True, av_info=True)
        L = self.c.L
        L.retro_set_controller_port_device(0, 1)            # RETRO_DEVICE_JOYPAD: digital pad
        L.retro_gamedb_pc.restype = ctypes.c_uint32
        L.retro_gamedb_plugin_state.restype = ctypes.c_size_t
        L.retro_gamedb_plugin_state.argtypes = [ctypes.c_void_p, ctypes.c_int]
        # The disc's own region picks the console region and the BIOS file (the region option is only the
        # core's fallback); a disc of another region would boot without the BIOS given here: refused.
        L.retro_gamedb_region.restype, L.retro_gamedb_bios_found.restype = ctypes.c_uint, ctypes.c_int
        disc = {0: "ntsc-j", 1: "ntsc-u", 2: "pal"}.get(L.retro_gamedb_region())
        if disc != region or L.retro_gamedb_bios_found() != 1:
            self.close()
            raise SystemExit("this disc is a %s disc; the model is %s (game.json \"model\": %s%s)" % (
                disc, model, disc, "-openbios" if free else ""))
        if sav:
            data, card = open(sav, "rb").read(), self.c.memory(lrcore.MEM_SAVE_RAM)
            if len(data) != len(card):
                raise SystemExit("%s is %d bytes; a memory card image is %d" % (sav, len(data), len(card)))
            ctypes.memmove(card, data, len(data))
        self.c.size = self.native_size
        self._search = None
        return self

    def input(self, keys):
        self.c.keys = {self.PAD[k] for k in keys}

    def save_state(self, path):
        open(os.path.abspath(path), "wb").write(self.STATE + zlib.compress(self.c.serialize(), 1))

    def load_state(self, path):
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not a PlayStation savestate of this tool version (delete work/cache): %s" % path)
        self.c.unserialize(zlib.decompress(data[len(self.STATE):]))

    @staticmethod
    def _phys(addr):
        a = addr & 0x1FFFFFFF
        return a & 0x1FFFFF if a < 0x800000 else a

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the CPU address space only (no bank argument)")
        return self.c.peek_map(self._phys(addr), n)

    def poke(self, addr, data):
        self.c.poke_map(self._phys(addr), bytes(data))

    def _snapshot(self, wide):
        out = {}
        for base, size in self.SEARCH:
            d = self.peek(base, size + (1 if wide else 0))
            if wide:
                out.update({base + i: d[i] | d[i + 1] << 8 for i in range(size)})
            else:
                out.update(zip(range(base, base + size), d))
        return out

    def regs(self):
        return {"pc": self.PC_FORMAT % self.c.L.retro_gamedb_pc()}


# ------------------------------------------------------------------ Atari Jaguar (Virtual Jaguar libretro core)
class Jaguar(Libretro):
    """Virtual Jaguar (the libretro continuation, in-process through tools/lrcore.py, patched with
    tools/virtualjaguar-debug.patch: retro_gamedb_pad/peek/poke/pc). Cartridges only (.j64, .jag); Jaguar CD is
    not set up. No BIOS file needed: the boot ROMs are built into the core.
    Models: ntsc (60 Hz, default), pal (50 Hz): the core's high-level boot (no logo, straight into the game, the
    core's recommended setting); ntsc-bios, pal-bios: the real Series K boot ROM first (the Jaguar logo; only
    signed cartridges pass it).
    Buttons: up down left right a b c option pause, keypad 0-9 star hash (all 21 of the controller, port 1).
    Memory is the 68000's 24-bit address space: 000000-1FFFFF DRAM (2 MiB), 800000- the cartridge, F00000-
    the chips' registers and RAM (F03000 GPU RAM, F1B000 DSP RAM). peek has no side effects; poke writes RAM
    only (DRAM, CLUT, line buffer, GPU and DSP RAM). Multi-byte values are big-endian. The battery save is the
    cartridge EEPROM (128 bytes, 64 big-endian words)."""
    # button -> bit: the core's joystick.h BUTTON_* slots
    PAD = {"up": 0, "down": 1, "left": 2, "right": 3, "star": 4, "7": 5, "4": 6, "1": 7, "0": 8, "8": 9, "5": 10,
           "2": 11, "hash": 12, "9": 13, "6": 14, "3": 15, "a": 16, "b": 17, "c": 18, "option": 19, "pause": 20}
    keys = set(PAD)
    extensions = (".j64", ".jag")
    native_size = (352, 240)
    emulator = "Virtual Jaguar libretro core"
    SO = os.path.join(HERE, "virtualjaguar", "virtualjaguar_libretro.so")
    MODELS = {"ntsc": ("disabled", "disabled"), "pal": ("enabled", "disabled"),
              "ntsc-bios": ("disabled", "enabled"), "pal-bios": ("enabled", "enabled")}   # (pal, bios)
    PC_FORMAT = "%06x"
    ENDIAN = "be"
    DRAM = 0x200000
    SEARCH = [(0x000000, 0x200000)]
    STATE = b"GAMEDB-JAGUAR-STATE-1\n"
    SAVE_HELP = ("`.sav` = the cartridge EEPROM (128 bytes, 64 big-endian words): rename it to the game's `.srm` "
                 "for RetroArch's Virtual Jaguar core.")

    @staticmethod
    def identify(data):
        """A Jaguar cartridge has no title in its header: size, the universal header's entry vector (800404)."""
        head = data[0x400:0x408] if len(data) >= 0x408 else b""
        entry = int.from_bytes(head[4:8], "big") if head else None
        info = {"platform": "jaguar", "model": "ntsc", "rom_kib": len(data) // 1024, "header_title": None,
                "ram_kib": 0.125, "crc32": crc32(data)}     # the 128-byte EEPROM (the core gives every cart one)
        if entry is not None:
            info["entry"] = "%06X" % (entry & 0xFFFFFF)
            info["rom_config"] = head[:4].hex().upper()
        return info

    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes
        model = model or "ntsc"
        if model not in self.MODELS:
            raise SystemExit("Jaguar model %r unknown (have: %s)" % (model, ", ".join(self.MODELS)))
        pal, bios = self.MODELS[model]
        # fixed setup: the console as it was (no enhancements, no per-title tweaks, no frame skipping, no link
        # cable, the accurate blitter); the core's defaults for the rest (defaults=True), as a real frontend
        self._open(rom, {
            "virtualjaguar_pal": pal, "virtualjaguar_bios": bios, "virtualjaguar_bios_type": "k",
            "virtualjaguar_usefastblitter": "disabled", "virtualjaguar_true_color": "disabled",
            "virtualjaguar_internal_resolution": "1x", "virtualjaguar_widescreen": "disabled",
            "virtualjaguar_pertitle_defaults": "disabled", "virtualjaguar_enhancement_hooks": "disabled",
            "virtualjaguar_frameskip": "disabled", "virtualjaguar_risc_clock_scale": "1x",
            "virtualjaguar_netlink": "disabled", "virtualjaguar_voice_chat": "disabled",
            "virtualjaguar_texture_dump": "disabled", "virtualjaguar_texture_replace": "disabled",
            "virtualjaguar_gdb_stub": "disabled", "virtualjaguar_alt_inputs": "disabled",
            "virtualjaguar_crash_detect": "disabled"}, sav)
        return self

    def _open(self, rom, options, sav):
        import ctypes, tempfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh jaguar" % self.emulator)
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.c = lrcore.Core(self.SO, os.path.abspath(rom), system_dir=self.tmp, save_dir=self.tmp,
                             options=options, defaults=True, av_info=True)
        self._bind(self.c.L)
        # The EEPROM goes in before the first frame (the core unpacks its save buffer then). Without a save, an
        # erased chip (all FF): the core means to start blank, but would unpack its zero-filled buffer over it.
        ram = self.c.memory(lrcore.MEM_SAVE_RAM)
        data = open(sav, "rb").read() if sav else b"\xff" * len(ram or b"")
        if sav and (ram is None or len(data) != len(ram)):
            raise SystemExit("%s is %d bytes; this cartridge's save is %d" % (sav, len(data), len(ram or b"")))
        if ram is not None:
            ctypes.memmove(ram, data, len(data))
        self.c.size = self.native_size
        self._search = None
        self.input([])
        return self

    def _bind(self, L):
        import ctypes
        L.retro_gamedb_pad.restype, L.retro_gamedb_pad.argtypes = None, [ctypes.c_uint, ctypes.c_uint32]
        L.retro_gamedb_peek.restype, L.retro_gamedb_peek.argtypes = ctypes.c_int, [ctypes.c_uint32]
        L.retro_gamedb_poke.restype, L.retro_gamedb_poke.argtypes = ctypes.c_int, [ctypes.c_uint32, ctypes.c_uint8]
        L.retro_gamedb_pc.restype = ctypes.c_uint32
        L.retro_gamedb_plugin_state.restype = ctypes.c_size_t
        L.retro_gamedb_plugin_state.argtypes = [ctypes.c_void_p, ctypes.c_int]
        # The disc's own region picks the console region and the BIOS file (the region option is only the
        # core's fallback); a disc of another region would boot without the BIOS given here: refused.
        L.retro_gamedb_region.restype, L.retro_gamedb_bios_found.restype = ctypes.c_uint, ctypes.c_int
        disc = {0: "ntsc-j", 1: "ntsc-u", 2: "pal"}.get(L.retro_gamedb_region())
        if disc != region or L.retro_gamedb_bios_found() != 1:
            self.close()
            raise SystemExit("this disc is a %s disc; the model is %s (game.json \"model\": %s%s)" % (
                disc, model, disc, "-openbios" if free else ""))

    def input(self, keys):
        mask = 0
        for k in keys:
            mask |= 1 << self.PAD[k]
        self.c.L.retro_gamedb_pad(0, mask)

    def save_state(self, path):
        open(os.path.abspath(path), "wb").write(self.STATE + zlib.compress(self.c.serialize(), 1))

    def load_state(self, path):
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not a Jaguar savestate of this tool version (delete work/cache): %s" % path)
        self.c.unserialize(zlib.decompress(data[len(self.STATE):]))

    def _dram(self):
        import lrcore
        return self.c.memory(lrcore.MEM_SYSTEM_RAM)

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the 68000 address space only (no bank argument)")
        addr &= 0xFFFFFF
        if addr + n <= self.DRAM:
            return bytes(self._dram()[addr:addr + n])
        out, f = bytearray(), self.c.L.retro_gamedb_peek
        for i in range(n):
            v = f((addr + i) & 0xFFFFFF)
            if v < 0:
                raise ValueError("%06X cannot be read" % ((addr + i) & 0xFFFFFF))
            out.append(v)
        return bytes(out)

    def poke(self, addr, data):
        addr, data = addr & 0xFFFFFF, bytes(data)
        if addr + len(data) <= self.DRAM:
            self._dram()[addr:addr + len(data)] = data
            return
        for i, b in enumerate(data):
            if not self.c.L.retro_gamedb_poke((addr + i) & 0xFFFFFF, b):
                raise ValueError("%06X is not RAM (DRAM, CLUT, line buffer, GPU or DSP RAM)" % ((addr + i) & 0xFFFFFF))

    def _snapshot(self, wide):
        out = {}
        for base, size in self.SEARCH:
            d = self.peek(base, size + (1 if wide else 0))
            if wide:
                out.update({base + i: d[i] << 8 | d[i + 1] for i in range(size)})     # 68000: big-endian
            else:
                out.update(zip(range(base, base + size), d))
        return out

    def regs(self):
        return {"pc": self.PC_FORMAT % self.c.L.retro_gamedb_pc()}


class BigRam(Libretro):
    """RAM search for machines with megabytes of RAM: snapshots stay bytes, the candidates an array of offsets (a
    dict per address, as Libretro keeps, would take up to a gigabyte). Subclasses give RAM_BASE and _ram()."""
    RAM_BASE = 0

    def _ram(self):
        raise NotImplementedError

    def ram_search(self, expr, wide=False, max_results=64):
        import array
        if not re.fullmatch(r"[\s\w+\-*/%<>=!&|^()~]+", expr) or "__" in expr:
            raise ValueError("search expression may only use new, old, numbers and operators: %r" % expr)
        code = compile(expr, "<search>", "eval")
        now = self._ram()
        if self._search is None or self._search[0] != wide:
            self._search = (wide, self._base or now, None)
        _, old, cand = self._search
        size = len(now) - (1 if wide else 0)
        seen, keep = {}, array.array("I")
        if not wide:
            value = lambda d, i: d[i]
        elif self.ENDIAN == "be":
            value = lambda d, i: d[i] << 8 | d[i + 1]
        else:
            value = lambda d, i: d[i] | d[i + 1] << 8
        for i in (range(size) if cand is None else cand):
            if i >= size:
                continue
            pair = (value(now, i), value(old, i))
            hit = seen.get(pair)
            if hit is None:
                hit = seen[pair] = bool(eval(code, {"__builtins__": {}}, {"new": pair[0], "old": pair[1]}))
            if hit:
                keep.append(i)
        self._search = (wide, now, keep)
        rows = [{"addr": self.PC_FORMAT % (self.RAM_BASE + i), "value": value(now, i)} for i in keep[:max_results]]
        return {"count": len(keep), "results": rows}

    def ram_search_reset(self):
        """Start a new search from the RAM as it is now (the next find compares against this)."""
        self._search, self._base = None, self._ram()


# ------------------------------------------------------------------ Nintendo 64 (Mupen64Plus-Next libretro core)
class N64(BigRam):
    """Mupen64Plus-Next (libretro core, in-process through tools/lrcore.py) with the software renderer Angrylion
    Plus and the low-level RSP cxd4: the picture is computed pixel for pixel as the console did, without a GPU.
    Patched with tools/mupen64plus-debug.patch: a frame ends where a savestate can be taken (saving and loading
    no longer run a hidden frame), retro_gamedb_pad/mem/phys/pc/invalidate/set_time, no audio output, no host
    clock. Deterministic, exact savestates (stored zlib-compressed). Cartridges only (.z64, .v64, .n64); 64DD
    and the Transfer Pak are not set up.
    Model: REGION[-4mb][-rumble|-nopak][-interp][-raw]. REGION is ntsc (60 Hz) or pal (50 Hz) and must be the
    cartridge's own (the core takes it from the header). -4mb: no Expansion Pak (default: 8 MiB). Port 1 holds
    a Controller Pak; -rumble: a Rumble Pak instead; -nopak: nothing. -interp: the cached interpreter instead
    of the recompiler (slower; for a game the recompiler breaks). -raw: the picture is the game's frame buffer
    as rendered (usually 320x240), without the video interface's filters; default is the video output.
    Buttons: a b z start l r, the stick up down left right (full tilt, 80; upNN ... for a partial tilt, NN = 10
    to 70 in steps of 10), the D-pad dup ddown dleft dright, the C buttons cup cdown cleft cright (port 1).
    Memory: CPU addresses, big-endian. RAM 80000000-807FFFFF (also A0000000- and a bare offset 000000-7FFFFF),
    the cartridge B0000000- (read only), SP memory A4000000-A4001FFF, PIF RAM BFC007C0-BFC007FF; an address a
    TLB entry maps (below 80000000 or from C0000000) is translated. The battery save is the core's whole save
    memory: EEPROM, four Controller Paks, SRAM, FlashRAM (290 KiB)."""
    # button -> bit of the BUTTONS word the controller answers with (tools/mupen64plus-debug.patch)
    PAD = {"dright": 0, "dleft": 1, "ddown": 2, "dup": 3, "start": 4, "z": 5, "b": 6, "a": 7,
           "cright": 8, "cleft": 9, "cdown": 10, "cup": 11, "r": 12, "l": 13}
    STICK = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
    FULL = 80                               # the stick's range on a real controller is about -80..80
    TILT = {d + (str(n) if n != 80 else ""): (x * n, y * n)
            for d, (x, y) in STICK.items() for n in (10, 20, 30, 40, 50, 60, 70, 80)}
    keys = set(PAD) | set(TILT)
    extensions = (".z64", ".v64", ".n64")
    native_size = (640, 480)
    emulator = "Mupen64Plus-Next libretro core"
    SO = os.path.join(HERE, "mupen64plus", "mupen64plus_next_libretro.so")
    FLAGS = ("4mb", "rumble", "nopak", "interp", "raw")
    PC_FORMAT = "%08x"
    ENDIAN = "be"
    RDRAM = 0x800000
    RAM_BASE = 0x80000000
    SEARCH = [(0x80000000, 0x800000)]
    EPOCH = 946684800                       # 2000-01-01 00:00:00 UTC (cartridge clocks)
    STATE = b"GAMEDB-N64-STATE-2\n"
    SAVE_HELP = ("`.sav` = the core's save memory, 296,960 bytes: EEPROM (2 KiB), four Controller Paks (32 KiB "
                 "each), SRAM (32 KiB), FlashRAM (128 KiB), in that order. Rename it to the game's `.srm` for "
                 "RetroArch's Mupen64Plus-Next core; other emulators want the part the game uses as its own "
                 "file (.eep, .mpk, .sra, .fla).")
    # country code of the header (3E) -> (region as intake names it, video standard)
    COUNTRIES = {"J": ("Japan", "ntsc"), "E": ("North America", "ntsc"), "N": ("Canada", "ntsc"),
                 "P": ("Europe", "pal"), "D": ("Germany", "pal"), "F": ("France", "pal"), "I": ("Italy", "pal"),
                 "S": ("Spain", "pal"), "U": ("Australia", "pal"), "X": ("Europe", "pal"), "Y": ("Europe", "pal"),
                 "H": ("Netherlands", "pal"), "W": ("Sweden/Scandinavia", "pal"), "L": ("Gateway 64 (PAL)", "pal"),
                 "G": ("Gateway 64 (NTSC)", "ntsc"), "B": ("Brazil", "ntsc"), "K": ("Korea", "ntsc"),
                 "C": ("China", "ntsc"), "A": ("Asia", "ntsc")}
    ORDERS = {b"\x80\x37\x12\x40": "z64", b"\x37\x80\x40\x12": "v64", b"\x40\x12\x37\x80": "n64"}

    # ---- the cartridge
    @classmethod
    def byte_order(cls, data):
        """z64 (the cartridge's own order, big-endian), v64 (bytes swapped in pairs), n64 (little-endian words),
        None when the first four bytes are none of them."""
        return cls.ORDERS.get(bytes(data[:4]))

    @classmethod
    def normalize(cls, data):
        """intake: the dump in the cartridge's own byte order (.z64, what No-Intro lists and patches expect),
        and the order it came in."""
        order = cls.byte_order(data)
        if order is None:
            raise SystemExit("not a Nintendo 64 cartridge dump (the first bytes are %s, not 80371240 in any "
                             "byte order)" % bytes(data[:4]).hex())
        if order != "z64":
            import array
            if len(data) % 4:
                data = bytes(data) + b"\x00" * (4 - len(data) % 4)
            a = array.array("H" if order == "v64" else "I", bytes(data))
            a.byteswap()
            data = a.tobytes()
        return bytes(data), ".z64", order

    @classmethod
    def identify(cls, data):
        data, _, order = cls.normalize(data[:0x40])
        code = data[0x3B:0x3F].decode("ascii", "replace")
        region, standard = cls.COUNTRIES.get(code[3:], (None, "ntsc"))
        info = {"platform": "n64", "model": standard, "byte_order": order,
                "header_title": data[0x20:0x34].decode("shift_jis", "replace").replace("\x00", " ").strip() or None,
                "game_code": code if code.strip("\x00 ") else None, "version": data[0x3F],
                "crc1": data[0x10:0x14].hex().upper(), "crc2": data[0x14:0x18].hex().upper(),
                "entry": data[0x08:0x0C].hex().upper(), "ram_kib": 290}
        if region:
            info["region"] = region
        return info

    @staticmethod
    def gameshark(code):
        """'80AAAAAA 00VV' (8-bit write) or '81AAAAAA VVVV' (16-bit) -> (None, 80AAAAAA, bytes), for the gs:
        token (written every frame, like the device); A0/A1 are the same writes. Conditional (D0-D3), boot
        (F0/F1), button (88/89) and repeat (50) codes are refused."""
        c = re.sub(r"[\s:-]", "", code).upper()
        if not re.fullmatch(r"[0-9A-F]{12}", c):
            raise ValueError("Nintendo 64 GameShark code must be TTAAAAAA VVVV (12 hex digits): %r" % code)
        kind, addr, v = c[:2], 0x80000000 | int(c[2:8], 16), int(c[8:], 16)
        if kind in ("80", "A0") and v <= 0xFF:
            return None, addr, bytes([v])
        if kind in ("81", "A1"):
            return None, addr, v.to_bytes(2, "big")
        raise ValueError("GameShark %s: only constant writes (80 = 8 bit, 81 = 16 bit) can be held; use "
                         "freeze:ADDR=HEX for others" % code)

    # ---- running
    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, tempfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh n64" % self.emulator)
        head = open(rom, "rb").read(0x40)
        own = self.identify(head)["model"]
        parts = (model or own).split("-")
        flags = set(parts[1:])
        if parts[0] not in ("ntsc", "pal") or not flags <= set(self.FLAGS) or len(flags) != len(parts) - 1 \
                or {"rumble", "nopak"} <= flags:
            raise SystemExit("Nintendo 64 model %r unknown (REGION[-4mb][-rumble|-nopak][-interp][-raw]; REGION: "
                             "ntsc, pal)" % model)
        if parts[0] != own:
            raise SystemExit("this cartridge is %s; the model is %s (game.json \"model\": %s)" % (
                own, model, "-".join([own] + parts[1:])))
        self.raw = "raw" in flags
        # fixed setup: the console as it was. One renderer thread: the tools run several games side by side.
        options = {"mupen64plus-rdp-plugin": "angrylion", "mupen64plus-rsp-plugin": "cxd4",
                   "mupen64plus-cpucore": "cached_interpreter" if "interp" in flags else "dynamic_recompiler",
                   "mupen64plus-angrylion-vioverlay": "Unfiltered" if self.raw else "Filtered",
                   "mupen64plus-angrylion-sync": "High", "mupen64plus-angrylion-multithread": "1",
                   "mupen64plus-angrylion-overscan": "disabled", "mupen64plus-FrameDuping": "False",
                   "mupen64plus-Framerate": "Original", "mupen64plus-virefresh": "Auto",
                   "mupen64plus-ForceDisableExtraMem": "True" if "4mb" in flags else "False",
                   "mupen64plus-IgnoreTLBExceptions": "False", "mupen64plus-CountPerOp": "0",
                   "mupen64plus-CountPerOpDenomPot": "0",
                   "mupen64plus-pak1": "rumble" if "rumble" in flags else "none" if "nopak" in flags else "memory",
                   "mupen64plus-pak2": "none", "mupen64plus-pak3": "none", "mupen64plus-pak4": "none"}
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.c = lrcore.Core(self.SO, os.path.abspath(rom), system_dir=self.tmp, save_dir=self.tmp,
                             options=options, defaults=True, av_info=True, epoch=self.EPOCH,
                             frame_usec=20000 if own == "pal" else 16667, private=True)
        L = self.c.L
        L.retro_gamedb_pad.restype, L.retro_gamedb_pad.argtypes = None, [ctypes.c_uint, ctypes.c_uint32]
        L.retro_gamedb_mem.restype = ctypes.c_void_p
        L.retro_gamedb_mem.argtypes = [ctypes.c_uint, ctypes.POINTER(ctypes.c_size_t)]
        L.retro_gamedb_phys.restype, L.retro_gamedb_phys.argtypes = ctypes.c_uint32, [ctypes.c_uint32]
        L.retro_gamedb_invalidate.restype = None
        L.retro_gamedb_invalidate.argtypes = [ctypes.c_uint32, ctypes.c_uint32]
        L.retro_gamedb_pc.restype = ctypes.c_uint32
        L.retro_gamedb_plugin_state.restype = ctypes.c_size_t
        L.retro_gamedb_plugin_state.argtypes = [ctypes.c_void_p, ctypes.c_int]
        for port in (1, 2, 3):
            L.retro_set_controller_port_device(port, 0)         # RETRO_DEVICE_NONE: one controller, in port 1
        ram = self.c.memory(lrcore.MEM_SAVE_RAM)
        self._blank = bytes(ram)                                # as the core formats it: nothing saved yet
        if sav:
            data = open(sav, "rb").read()
            if len(data) != len(ram):
                raise SystemExit("%s is %d bytes; the save memory is %d (EEPROM, four Controller Paks, SRAM, "
                                 "FlashRAM: the .srm of RetroArch's Mupen64Plus-Next)" % (sav, len(data), len(ram)))
            ctypes.memmove(ram, data, len(data))
        self.c.size = (320, 240) if self.raw else (640, 576 if own == "pal" else 480)
        self._search = self._base = None
        self.input([])
        # Power-on is the first frame's end: the core starts its emulation inside the first frame, and only
        # there can a savestate be taken. (No picture yet: the boot code is still running.)
        self.c.run(1)
        self._mem = {}                                          # the machine exists once its emulation runs
        for kind, name in ((0, "rom"), (1, "sp"), (2, "pif")):
            n = ctypes.c_size_t()
            ptr = L.retro_gamedb_mem(kind, ctypes.byref(n))
            self._mem[name] = (ctypes.c_ubyte * n.value).from_address(ptr) if ptr and n.value else None
        return self

    def input(self, keys):
        value, x, y = 0, 0, 0
        for k in keys:
            if k in self.PAD:
                value |= 1 << self.PAD[k]
            else:
                x, y = x + self.TILT[k][0], y + self.TILT[k][1]
        x, y = max(-self.FULL, min(self.FULL, x)), max(-self.FULL, min(self.FULL, y))
        self.c.L.retro_gamedb_pad(0, value | (x & 0xFF) << 16 | (y & 0xFF) << 24)

    def image(self):
        """The core's frame; a progressive frame (240 or 288 lines for 640 columns) with every line twice: the
        video output has pixels twice as wide as high, and a television shows it 4:3."""
        im = self.c.image()
        if im.height * 2 <= im.width:
            im = im.resize((im.width, im.height * 2), 0)        # 0 = Image.NEAREST
        return im

    def save_state(self, path):
        """The clock, the core's state, the plugins' own state (renderer: texture memory, modes, noise
        generators; RSP registers) and the save memory (Controller Paks, EEPROM, SRAM, FlashRAM): the core's
        savestate holds neither of the last two, and a game can write a Controller Pak on its title screen."""
        import ctypes, lrcore, struct
        L = self.c.L
        plug = (ctypes.c_ubyte * L.retro_gamedb_plugin_state(None, 0))()
        L.retro_gamedb_plugin_state(plug, 0)
        parts = [self.c.serialize(), bytes(plug), bytes(self.c.memory(lrcore.MEM_SAVE_RAM))]
        open(os.path.abspath(path), "wb").write(
            self.STATE + struct.pack("<q3I", self.c.clock, *map(len, parts)) + zlib.compress(b"".join(parts), 1))

    def load_state(self, path):
        import ctypes, lrcore, struct
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not a Nintendo 64 savestate of this tool version (delete work/cache): %s" % path)
        n = len(self.STATE)
        clock, a, b, c = struct.unpack("<q3I", data[n:n + 20])
        body = zlib.decompress(data[n + 20:])
        save = self.c.memory(lrcore.MEM_SAVE_RAM)
        L = self.c.L
        if len(body) != a + b + c or c != len(save) or b != L.retro_gamedb_plugin_state(None, 0):
            raise RuntimeError("Nintendo 64 savestate of another core build (delete work/cache): %s" % path)
        self.c.clock = clock                                    # the cartridge clock goes on from the state's time
        self.c.unserialize(body[:a])
        plug = (ctypes.c_ubyte * b).from_buffer_copy(body[a:a + b])
        if not L.retro_gamedb_plugin_state(plug, 1):
            raise RuntimeError("Nintendo 64 savestate of another core build (delete work/cache): %s" % path)
        ctypes.memmove(save, body[a + b:], c)

    def battery(self, size):
        """The core's whole save memory; empty while it is as the core formatted it at power-on (nothing was
        saved in the game)."""
        import lrcore
        data = bytes(self.c.memory(lrcore.MEM_SAVE_RAM))
        return b"" if data == self._blank else data

    # ---- memory
    def _where(self, addr):
        """(memory, offset, words, physical address) of a CPU address. words: True = RAM the core keeps as
        host-order 32-bit words, None = the cartridge (kept the same way, read only), False = plain bytes."""
        import lrcore
        addr &= 0xFFFFFFFF
        if 0x00800000 <= addr < 0x80000000 or addr >= 0xC0000000:
            mapped = self.c.L.retro_gamedb_phys(addr)           # TLB
            if not mapped:
                raise ValueError("%08X is not mapped (no TLB entry)" % addr)
            addr = mapped
        phys = addr & 0x1FFFFFFF
        if phys < self.RDRAM:
            return self.c.memory(lrcore.MEM_SYSTEM_RAM), phys, True, phys
        if 0x04000000 <= phys < 0x04002000:
            return self._mem["sp"], phys - 0x04000000, True, phys
        rom = self._mem["rom"]
        if rom is not None and 0x10000000 <= phys < 0x10000000 + len(rom):
            return rom, phys - 0x10000000, None, phys
        if 0x1FC007C0 <= phys < 0x1FC00800:
            return self._mem["pif"], phys - 0x1FC007C0, False, phys
        raise ValueError("%08X cannot be read (RAM 80000000-807FFFFF, cartridge B0000000-, SP memory A4000000-, "
                         "PIF RAM BFC007C0-; hardware registers are not peeked)" % addr)

    @staticmethod
    def _words(mem, off, n):
        """n bytes at off of a memory the core keeps as host-order 32-bit words, in the console's byte order."""
        import array
        lo, hi = off & ~3, (off + n + 3) & ~3
        a = array.array("I", bytes(mem[lo:hi]))
        if sys.byteorder == "little":
            a.byteswap()
        return a.tobytes()[off - lo:off - lo + n]

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the CPU address space only (no bank argument)")
        out = bytearray()
        while n > 0:
            mem, off, words, _ = self._where(addr)
            m = min(n, len(mem) - off, 0x1000 - (addr & 0xFFF))     # a page at a time: TLB pages map apart
            out += bytes(mem[off:off + m]) if words is False else self._words(mem, off, m)
            addr, n = addr + m, n - m
        return bytes(out)

    def poke(self, addr, data):
        swap = 3 if sys.byteorder == "little" else 0
        for i, b in enumerate(bytes(data)):
            mem, off, words, phys = self._where(addr + i)
            if not words:
                raise ValueError("%08X is not RAM (the cartridge and the PIF are read only)" % (addr + i))
            mem[off ^ swap] = b
            if phys < self.RDRAM and (i == 0 or not phys & 3):
                # decoded or compiled code of the word written to is thrown away: a poke may patch instructions
                for base in {0x80000000 | phys, 0xA0000000 | phys, (addr + i) & 0xFFFFFFFF}:
                    self.c.L.retro_gamedb_invalidate(base & ~3, 4)

    def _ram(self):
        import lrcore
        return self._words(self.c.memory(lrcore.MEM_SYSTEM_RAM), 0, self.RDRAM)

    def regs(self):
        return {"pc": self.PC_FORMAT % self.c.L.retro_gamedb_pc()}


# ------------------------------------------------------------------ Nintendo DS (melonDS libretro core)
class Nds(BigRam):
    """melonDS (libretro core, in-process through tools/lrcore.py) with its software renderer and its interpreter.
    Patched with tools/melonds-debug.patch: savestates that hold the whole machine, defined power-on memory, the
    clock from the driver, no network, no save files, no output on stdout, retro_gamedb_input/peek/poke/pc.
    Deterministic, exact savestates (stored zlib-compressed). Cartridges only (.nds) in DS mode, booted straight
    into the game with the core's built-in free BIOS and a generated firmware; no DSi mode, no GBA slot, no wifi.
    Model: ds[-LANG], LANG = the language set in the console's firmware (games with several languages follow
    it): jp fr de it es; plain `ds` = English.
    Picture: 256x384, the upper screen above the lower (touch) screen, without the gap of the real hinge.
    Buttons: a b x y l r start select up down left right; `lid` held = lid closed, `mic` held = blowing into the
    microphone. The touch screen: route tokens touch:X:Y[:N] and drag:X1:Y1:X2:Y2[:N] (tools/emu.py) in pixels of
    the lower screen (0-255, 0-191), or touch(x, y) / touch() here.
    Memory: ARM9 addresses, little-endian: 02000000-023FFFFF RAM (mirrored up to 02FFFFFF), 03000000- shared work
    RAM as mapped to the ARM9, 05000000 palettes, 07000000 OAM, the ARM9's TCMs where the game put them; 03800000-
    0380FFFF is the ARM7's own RAM (its address). Read only: 06000000- video memory as mapped, 06800000-068A3FFF
    the banks A-I one after the other, FFFF0000 the BIOS. The battery save is the cartridge's save chip."""
    # the core's button bits (tools/melonds-debug.patch, retro_gamedb_input)
    PAD = {k: i for i, k in enumerate(("a", "b", "select", "start", "right", "left", "up", "down", "r", "l", "x", "y",
                                       "lid", "mic"))}
    keys = set(PAD)
    extensions = (".nds",)
    native_size = (256, 384)
    emulator = "melonDS libretro core"
    SO = os.path.join(HERE, "melonds", "melonds_libretro.so")
    LANGS = {"jp": "Japanese", "en": "English", "fr": "French", "de": "German", "it": "Italian", "es": "Spanish"}
    PC_FORMAT = "%08x"
    ENDIAN = "le"
    RAM_BASE = 0x02000000
    SEARCH = [(0x02000000, 0x400000)]
    SAVE_CHIP = True                        # the header does not say what the game saves to; the core knows
    EPOCH = 946684800                       # 2000-01-01 00:00:00 UTC (the console's clock)
    STATE = b"GAMEDB-NDS-STATE-1\n"
    SAVE_HELP = ("`.sav` = the cartridge's save chip as it is (EEPROM, FRAM or flash): melonDS and most emulators and "
                 "flash cards take it as `<rom name>.sav`; DeSmuME imports it (its own .dsv has a footer).")
    # last letter of the game code -> region as intake names it
    COUNTRIES = {"J": "Japan", "E": "North America", "P": "Europe", "D": "Germany", "F": "France", "I": "Italy",
                 "S": "Spain", "H": "Netherlands", "X": "Europe", "Y": "Europe", "Z": "Europe", "V": "Europe",
                 "W": "Europe", "U": "Australia", "K": "Korea", "C": "China"}

    # ---- the cartridge
    @staticmethod
    def crc16(data):
        crc = 0xFFFF
        for b in data:
            crc ^= b
            for _ in range(8):
                crc = crc >> 1 ^ (0xA001 if crc & 1 else 0)
        return crc

    @classmethod
    def identify(cls, data):
        if len(data) < 0x200 or cls.crc16(data[:0x15E]) != int.from_bytes(data[0x15E:0x160], "little"):
            raise SystemExit("not a Nintendo DS cartridge dump (the header's checksum is wrong)")
        text = lambda a, b: data[a:b].split(b"\x00")[0].decode("ascii", "replace").strip() or None
        code = text(0x0C, 0x10)
        info = {"platform": "nds", "model": "ds", "header_title": text(0, 0x0C), "game_code": code,
                "maker_code": text(0x10, 0x12), "version": data[0x1E],
                "unit": {0: "DS", 2: "DS and DSi", 3: "DSi"}.get(data[0x12], "0x%02X" % data[0x12]),
                "rom_kib": 128 << data[0x14] if data[0x14] < 16 else None, "ram_kib": None}
        at = int.from_bytes(data[0x68:0x6C], "little")          # the banner: the title the console's menu shows
        if at and at + 0x440 <= len(data):
            title = data[at + 0x340:at + 0x440].decode("utf-16-le", "replace").split("\x00")[0]    # English
            if title.strip():
                info["banner_title"] = " / ".join(x.strip() for x in title.split("\n") if x.strip())
        region = cls.COUNTRIES.get((code or "")[3:])
        if region:
            info["region"] = region
        return info

    @staticmethod
    def gameshark(code):
        """Action Replay DS constant writes, 'TAAAAAAA VVVVVVVV': T 0 = 32 bit, 1 = 16 bit, 2 = 8 bit ->
        (None, address, bytes), for the gs: token (written every frame, like the device). Conditional codes
        (3-A), pointers (B), loops (C) and the D codes are refused."""
        c = re.sub(r"[\s:-]", "", code).upper()
        if not re.fullmatch(r"[0-9A-F]{16}", c):
            raise ValueError("Action Replay DS code must be TAAAAAAA VVVVVVVV (16 hex digits): %r" % code)
        size = {"0": 4, "1": 2, "2": 1}.get(c[0])
        value = int(c[8:], 16)
        if size is None or value >> 8 * size:
            raise ValueError("Action Replay %s: only constant writes (0 = 32 bit, 1 = 16 bit, 2 = 8 bit) can be "
                             "held; use freeze:ADDR=HEX for others" % code)
        return None, int(c[1:8], 16), value.to_bytes(size, "little")

    # ---- running
    def open(self, rom, model=None, seed=1, turbo=True, sav=None):
        import ctypes, tempfile
        import lrcore
        if not os.path.exists(self.SO):
            raise SystemExit("%s missing: run sh tools/setup_emu.sh nds" % self.emulator)
        base, _, lang = (model or "ds").partition("-")
        if base != "ds" or (lang or "en") not in self.LANGS or (model or "ds").endswith("-"):
            raise SystemExit("Nintendo DS model %r unknown (ds[-LANG]; LANG: %s)" % (model, " ".join(self.LANGS)))
        options = {"melonds_console_mode": "DS", "melonds_boot_directly": "enabled",
                   "melonds_use_fw_settings": "disabled", "melonds_language": self.LANGS[lang or "en"],
                   "melonds_randomize_mac_address": "disabled", "melonds_dsi_sdcard": "disabled",
                   "melonds_threaded_renderer": "disabled", "melonds_touch_mode": "disabled",
                   "melonds_mic_input": "Blow Noise", "melonds_screen_layout": "Top/Bottom",
                   "melonds_screen_gap": "0", "melonds_audio_interpolation": "None"}
        self.tmp = tempfile.mkdtemp(prefix="gamedb-core")
        self.c = lrcore.Core(self.SO, os.path.abspath(rom), system_dir=self.tmp, save_dir=self.tmp,
                             options=options, defaults=True, av_info=True, epoch=self.EPOCH,
                             frame_usec=16715, private=True)        # 560190 cycles of 33.513982 MHz
        L = self.c.L
        L.retro_gamedb_input.restype = None
        L.retro_gamedb_input.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32]
        L.retro_gamedb_read.restype = ctypes.c_uint32
        L.retro_gamedb_read.argtypes = [ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p]
        L.retro_gamedb_poke.restype, L.retro_gamedb_poke.argtypes = ctypes.c_int, [ctypes.c_uint32, ctypes.c_uint8]
        L.retro_gamedb_pc.restype, L.retro_gamedb_pc.argtypes = ctypes.c_uint32, [ctypes.c_int]
        ram = self.c.memory(lrcore.MEM_SAVE_RAM)
        self._blank = bytes(ram or b"")                         # an erased chip: nothing saved yet
        if sav:
            data = open(sav, "rb").read()
            if len(data) != len(self._blank):
                self.close()
                raise SystemExit("%s is %d bytes; this cartridge's save chip is %d" % (sav, len(data),
                                                                                     len(self._blank)))
            ctypes.memmove(ram, data, len(data))
        self.c.size = self.native_size
        self._search = self._base = None
        self._pad, self._touch = 0, None
        self._send()
        return self

    def _send(self):
        x, y = self._touch or (0, 0)
        self.c.L.retro_gamedb_input(self._pad, self._touch is not None, x, y)

    def input(self, keys):
        self._pad = sum(1 << self.PAD[k] for k in set(keys))
        self._send()

    def touch(self, x=None, y=None):
        """Put the stylus down at (x, y) of the lower screen, or lift it (no arguments)."""
        if x is not None and not (0 <= x <= 255 and 0 <= y <= 191):
            raise ValueError("touch %d,%d is outside the lower screen (0-255, 0-191)" % (x, y))
        self._touch = None if x is None else (x, y)
        self._send()

    def save_state(self, path):
        import struct
        open(os.path.abspath(path), "wb").write(
            self.STATE + struct.pack("<q", self.c.clock) + zlib.compress(self.c.serialize(), 1))

    def load_state(self, path):
        import struct
        data = open(os.path.abspath(path), "rb").read()
        if not data.startswith(self.STATE):
            raise RuntimeError("not a Nintendo DS savestate of this tool version (delete work/cache): %s" % path)
        n = len(self.STATE)
        body = zlib.decompress(data[n + 8:])
        self.c.clock = struct.unpack("<q", data[n:n + 8])[0]    # the console's clock goes on from the state's time
        self.c.unserialize(body)

    def battery(self, size):
        """The save chip; empty while it is as it was at power-on without a save (nothing was saved)."""
        import lrcore
        data = bytes(self.c.memory(lrcore.MEM_SAVE_RAM) or b"")
        return b"" if data == self._blank else data

    # ---- memory
    def _ram(self):
        import lrcore
        return bytes(self.c.memory(lrcore.MEM_SYSTEM_RAM))

    def peek(self, addr, n, bank=None):
        if bank is not None:
            raise NotImplementedError("peek reads the ARM9 address space only (no bank argument)")
        import ctypes
        buf = ctypes.create_string_buffer(max(n, 1))
        done = self.c.L.retro_gamedb_read(addr & 0xFFFFFFFF, n, buf)
        if done < n:
            raise ValueError("%08X cannot be read (RAM 02000000-, work RAM 03000000-, palettes 05000000-, video "
                             "memory 06000000-, OAM 07000000-; hardware registers are not peeked)" % (addr + done))
        return buf.raw[:n]

    def poke(self, addr, data):
        for i, b in enumerate(bytes(data)):
            if not self.c.L.retro_gamedb_poke((addr + i) & 0xFFFFFFFF, b):
                raise ValueError("%08X is not RAM a poke may change (video memory, BIOS and registers are not)" %
                                 (addr + i))

    def regs(self):
        """The next instruction of the ARM9 (the main processor)."""
        return {"pc": self.PC_FORMAT % self.c.L.retro_gamedb_pc(0)}


PLATFORMS = {"gb": GameBoy, "gbc": GameBoy, "nes": Nes, "snes": Snes, "sms": Sms, "md": MegaDrive, "dos": Dos, "apple2": Apple2,
             "amiga": Amiga, "c64": C64, "ps1": Ps1, "jaguar": Jaguar, "n64": N64, "nds": Nds}


def backend(platform):
    if platform not in PLATFORMS:
        raise SystemExit("platform %r not supported yet (have: %s)" % (platform, ", ".join(sorted(PLATFORMS))))
    return PLATFORMS[platform]()


def by_extension(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".zip" and os.path.exists(path) and Apple2.zip_disks(open(path, "rb").read()):
        return "apple2", Apple2                 # a ZIP of disk images; any other ZIP is a DOS game
    if ext == ".zip" and os.path.exists(path) and Amiga.zip_disks(open(path, "rb").read()):
        return "amiga", Amiga
    if ext == ".zip" and os.path.exists(path) and C64.zip_disks(open(path, "rb").read()):
        return "c64", C64
    for name, cls in PLATFORMS.items():
        if ext in cls.extensions:
            return name, cls
    raise SystemExit("unknown ROM type %r (supported: %s)" % (
        ext, " ".join(sorted({e for c in PLATFORMS.values() for e in c.extensions}))))


def crc32(data):
    return "%08x" % (zlib.crc32(data) & 0xFFFFFFFF)
