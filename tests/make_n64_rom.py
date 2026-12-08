"""Build a tiny original Nintendo 64 test cartridge (1 MiB .z64, big-endian): a 320x240 16-bit picture, blue
normally and red while button A is held. Its own boot stub at ROM 40 (where a retail cartridge has Nintendo's
IPL3) copies the program from ROM 1000 to RAM 80000400 and jumps there; it does not initialise RDRAM, so it runs
in emulators that start with working memory, not on a console.
The program waits for the vertical interrupt flag once a frame, then: 80100000 counts frames (long), 80100004
holds what the controller in port 1 answered (buttons in the upper 16 bits: 8000 A, 4000 B, 2000 Z, 1000 Start,
0800 0400 0200 0100 D-pad up down left right, 0020 L, 0010 R, 0008 0004 0002 0001 C up down left right; then the
stick's X and Y as signed bytes), 80100008 keeps every button bit that was ever set, 8010000C what was read
back from A0500000 after 12345678 was written there (RAM above 4 MiB: the Expansion Pak). While Z is held it
starts an RSP program that never ends (the frames must go on all the same). ROM offset 10000 holds "N64!". The header names it "GAMEDB TEST" with the game code NGTE (E: North America; build(country=b"P") makes a
PAL cartridge, b"J" a Japanese one).
Hand-assembled MIPS (the encoders below), no game data.
  python3 tests/make_n64_rom.py OUT.z64"""
import struct
import sys

ZERO, V0, A0, A1, T0, T1, T2, T3, T4, T5, S0, S1, S2, S3 = 0, 2, 4, 5, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19


def i_type(op, rs, rt, imm):
    return op << 26 | rs << 21 | rt << 16 | (imm & 0xFFFF)


def lui(rt, imm): return i_type(0x0F, 0, rt, imm)
def ori(rt, rs, imm): return i_type(0x0D, rs, rt, imm)
def andi(rt, rs, imm): return i_type(0x0C, rs, rt, imm)
def addiu(rt, rs, imm): return i_type(0x09, rs, rt, imm)
def lw(rt, off, base): return i_type(0x23, base, rt, off)
def sw(rt, off, base): return i_type(0x2B, base, rt, off)
def beq(rs, rt, off): return i_type(0x04, rs, rt, off)
def bne(rs, rt, off): return i_type(0x05, rs, rt, off)
def bgez(rs, off): return i_type(0x01, rs, 1, off)
def jr(rs): return rs << 21 | 0x08
def j(addr): return 0x02 << 26 | (addr >> 2) & 0x3FFFFFF
def or_(rd, rs, rt): return rs << 21 | rt << 16 | rd << 11 | 0x25
def srl(rd, rt, sa): return rt << 16 | rd << 11 | sa << 6 | 0x02
NOP = 0


def li(rt, value):
    return [lui(rt, value >> 16), ori(rt, rt, value & 0xFFFF)]


def words(ws):
    return b"".join(struct.pack(">I", w) for w in ws)


VARS, FB, ENTRY = 0x80100000, 0x80200000, 0x80000400
VI_NTSC = [(0x00, 0x00003302),      # control: 16-bit colour, no gamma, no dither, no anti-aliasing or resampling
           (0x04, FB & 0xFFFFFF), (0x08, 320), (0x0C, 2), (0x14, 0x03E52239), (0x18, 0x20D), (0x1C, 0xC15),
           (0x20, 0x0C150C15), (0x24, 0x006C02EC), (0x28, 0x002501FF), (0x2C, 0x000E0204), (0x30, 0x200),
           (0x34, 0x400)]
VI_PAL = [(0x00, 0x00003302), (0x04, FB & 0xFFFFFF), (0x08, 320), (0x0C, 2), (0x14, 0x0404233A), (0x18, 0x271),
          (0x1C, 0x00150C69), (0x20, 0x0C6F0C6E), (0x24, 0x00800300), (0x28, 0x005F0239), (0x2C, 0x0009026B),
          (0x30, 0x200), (0x34, 0x400)]


def program(pal):
    c = []
    c += li(S0, VARS) + li(S1, 0xA4400000) + li(S2, 0xA4800000) + li(S3, 0xA4300000)
    c += [sw(ZERO, 0, S0), sw(ZERO, 4, S0), sw(ZERO, 8, S0)]
    c += li(T0, 0x12345678) + li(T1, 0xA0500000) + [sw(T0, 0, T1), lw(T2, 0, T1), sw(T2, 12, S0)]   # RAM above 4 MiB?
    # the controller question, 64 bytes at VARS+40: FF 01 04 01 (port 1: send 1 byte, get 4, command 01 = read
    # buttons), four bytes for the answer, FE (end); the last byte 01 tells the PIF to run it
    block = [0xFF010401, 0xFFFFFFFF, 0xFE000000] + [0] * 12 + [1]
    for n, w in enumerate(block):
        if w:
            c += li(T0, w) + [sw(T0, 0x40 + 4 * n, S0)]
        else:
            c += [sw(ZERO, 0x40 + 4 * n, S0)]
    for reg, value in (VI_PAL if pal else VI_NTSC):
        c += li(T0, value) + [sw(T0, reg, S1)]
    main = len(c)
    c += [lw(T0, 8, S3), andi(T0, T0, 8), beq(T0, ZERO, -3), NOP]      # wait: MI interrupt register, VI bit
    c += [sw(ZERO, 0x10, S1)]                                           # writing VI_V_CURRENT clears it
    c += [lw(T0, 0, S0), addiu(T0, T0, 1), sw(T0, 0, S0)]               # frames += 1
    c += li(T0, (VARS + 0x40) & 0xFFFFFF) + [sw(T0, 0, S2)]             # SI_DRAM_ADDR = the question
    c += li(T0, 0x1FC007C0) + [sw(T0, 0x10, S2)]                        # RAM -> PIF RAM
    c += [lw(T1, 8, S3), andi(T1, T1, 2), beq(T1, ZERO, -3), NOP, sw(ZERO, 0x18, S2)]   # SI done; clear it
    c += li(T1, (VARS + 0x80) & 0xFFFFFF) + [sw(T1, 0, S2)]             # SI_DRAM_ADDR = where the answer goes
    c += [sw(T0, 0x04, S2)]                                             # PIF RAM -> RAM (the PIF asks the pad)
    c += [lw(T1, 8, S3), andi(T1, T1, 2), beq(T1, ZERO, -3), NOP, sw(ZERO, 0x18, S2)]
    c += [lw(T2, 0x84, S0), sw(T2, 4, S0)]                              # buttons, X, Y
    c += [srl(T4, T2, 16), lw(T3, 8, S0), or_(T3, T3, T4), sw(T3, 8, S0)]
    # while Z is held: start an RSP program that never ends (`j 0`, `nop` at the start of IMEM), as a game
    # does that feeds its microcode broken data
    task = li(T0, 0xA4001000) + [lui(T1, 0x0800), sw(T1, 0, T0), sw(ZERO, 4, T0)]
    task += li(T0, 0xA4080000) + [sw(ZERO, 0, T0)]                      # SP_PC = 0
    task += li(T0, 0xA4040000) + [addiu(T1, ZERO, 1), sw(T1, 0x10, T0)]  # SP_STATUS: clear halt = run
    c += [andi(T0, T4, 0x2000), beq(T0, ZERO, len(task) + 1), NOP] + task
    c += li(T5, 0x003F003F)                                             # two blue pixels (RGBA 5551)
    c += [bgez(T2, 3), NOP]                                             # A is bit 31
    c += li(T5, 0xF801F801)                                             # two red pixels
    c += li(A0, FB) + li(A1, FB + 320 * 240 * 2)
    c += [addiu(A0, A0, 4), bne(A0, A1, -2), sw(T5, -4, A0)]            # fill the picture
    c += [j(ENTRY + 4 * main), NOP]
    return words(c)


def build(country=b"E"):
    pal = country in b"PDFISUXY"
    rom = bytearray(0x100000)
    rom[0x00:0x10] = words([0x80371240, 0x0000000F, ENTRY, 0x00001444])
    rom[0x20:0x34] = b"GAMEDB TEST".ljust(20)
    rom[0x3B:0x3F] = b"NGT" + country
    code = program(pal)
    stub = li(T0, 0xB0001000) + li(T1, 0xA0000000 | ENTRY & 0xFFFFFF) + [addiu(T2, ZERO, len(code) // 4)]
    stub += [lw(T3, 0, T0), addiu(T0, T0, 4), sw(T3, 0, T1), addiu(T2, T2, -1), bne(T2, ZERO, -5),
             addiu(T1, T1, 4)]
    stub += li(T0, ENTRY) + [jr(T0), NOP]
    rom[0x40:0x40 + 4 * len(stub)] = words(stub)
    rom[0x1000:0x1000 + len(code)] = code
    rom[0x10000:0x10004] = b"N64!"
    return bytes(rom)


if __name__ == "__main__":
    open(sys.argv[1], "wb").write(build())
