"""MIPS (R4300) disassembler for a registered Nintendo 64 game (or a ROM path). Own decoder, no dependencies.

  python3 tools/dismips.py SLUG --route ROUTE ADDR [N]   N instructions (default 40) of live RAM at the end of ROUTE
                                                      (`@checkpoint` plus tokens). The usual way: N64 games copy
                                                      or unpack their code into RAM, and which code is loaded
                                                      depends on where the game is.
  python3 tools/dismips.py SLUG --route ROUTE --xref ADDR[:LEN] ...
                                                      every instruction in RAM that names an address in ADDR ..
                                                      ADDR+LEN-1 (LEN in hex, default 1): loads and stores through
                                                      a `lui` pair, addresses built with `lui`/`addiu`/`ori`, and
                                                      `jal`/`j` to it (who reads a variable, who calls a routine)
  python3 tools/dismips.py SLUG|ROM ADDR [N]          without a route: from the cartridge. ADDR 80xxxxxx is taken
                                                      from the boot segment (ROM 1000 is loaded at the header's
                                                      entry point; right for the first megabyte of most games,
                                                      not for CIC 6103/6106 carts, whose entry is offset); a ROM
                                                      offset is written B0xxxxxx or as a bare number below 4000000
  python3 tools/dismips.py SLUG|ROM --xref ADDR[:LEN] ...   the same sweep over the whole cartridge (finds nothing
                                                      in compressed code; lines show ROM offsets)

Each line: address, the word, the instruction; `; = ADDR name` where a `lui` pair resolves to an address (names
from `game.json` "ram"). A sweep decodes data as code too and follows no branches (a register's `lui` value is
forgotten at `jr` and after calls): check a hit by reading the routine around it. Addresses reached through the
global pointer (`gp`) or a register loaded elsewhere are not found.
"""
import os, struct, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

R = "zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra".split()
SPECIAL = {0: "sll", 2: "srl", 3: "sra", 4: "sllv", 6: "srlv", 7: "srav", 8: "jr", 9: "jalr", 12: "syscall",
           13: "break", 15: "sync", 16: "mfhi", 17: "mthi", 18: "mflo", 19: "mtlo", 20: "dsllv", 22: "dsrlv",
           23: "dsrav", 24: "mult", 25: "multu", 26: "div", 27: "divu", 28: "dmult", 29: "dmultu", 30: "ddiv",
           31: "ddivu", 32: "add", 33: "addu", 34: "sub", 35: "subu", 36: "and", 37: "or", 38: "xor", 39: "nor",
           42: "slt", 43: "sltu", 44: "dadd", 45: "daddu", 46: "dsub", 47: "dsubu", 48: "tge", 49: "tgeu",
           50: "tlt", 51: "tltu", 52: "teq", 54: "tne", 56: "dsll", 58: "dsrl", 59: "dsra", 60: "dsll32",
           62: "dsrl32", 63: "dsra32"}
REGIMM = {0: "bltz", 1: "bgez", 2: "bltzl", 3: "bgezl", 16: "bltzal", 17: "bgezal", 18: "bltzall", 19: "bgezall"}
IMM = {8: "addi", 9: "addiu", 10: "slti", 11: "sltiu", 12: "andi", 13: "ori", 14: "xori", 24: "daddi", 25: "daddiu"}
BRANCH = {4: "beq", 5: "bne", 6: "blez", 7: "bgtz", 20: "beql", 21: "bnel", 22: "blezl", 23: "bgtzl"}
LOAD = {26: "ldl", 27: "ldr", 32: "lb", 33: "lh", 34: "lwl", 35: "lw", 36: "lbu", 37: "lhu", 38: "lwr", 39: "lwu",
        48: "ll", 52: "lld", 55: "ld"}
STORE = {40: "sb", 41: "sh", 42: "swl", 43: "sw", 44: "sdl", 45: "sdr", 46: "swr", 56: "sc", 60: "scd", 63: "sd"}
FPMEM = {49: "lwc1", 53: "ldc1", 57: "swc1", 61: "sdc1"}
FPOP = {0: "add", 1: "sub", 2: "mul", 3: "div", 4: "sqrt", 5: "abs", 6: "mov", 7: "neg", 8: "round.l",
        9: "trunc.l", 10: "ceil.l", 11: "floor.l", 12: "round.w", 13: "trunc.w", 14: "ceil.w", 15: "floor.w",
        32: "cvt.s", 33: "cvt.d", 36: "cvt.w", 37: "cvt.l"}
FPCOND = "f un eq ueq olt ult ole ule sf ngle seq ngl lt nge le ngt".split()
FPFMT = {16: "s", 17: "d", 20: "w", 21: "l"}
COP0 = {1: "tlbr", 2: "tlbwi", 6: "tlbwr", 8: "tlbp", 24: "eret"}
CALLER_SAVED = tuple(range(1, 16)) + (24, 25)


def s16(v):
    return v - 0x10000 if v & 0x8000 else v


def off(v):
    v = s16(v)
    return "-0x%X" % -v if v < 0 else "0x%X" % v


def decode(w, pc):
    """(mnemonic, operands) of the word w at pc; (".word", hex) for anything that is no R4300 instruction."""
    op, rs, rt, rd, sa, fn, imm = w >> 26, w >> 21 & 31, w >> 16 & 31, w >> 11 & 31, w >> 6 & 31, w & 63, w & 0xFFFF
    bad = (".word", "0x%08X" % w)
    if w == 0:
        return "nop", ""
    if op == 0:
        m = SPECIAL.get(fn)
        if m is None:
            return bad
        if fn in (0, 2, 3, 56, 58, 59, 60, 62, 63):
            return m, "%s, %s, %d" % (R[rd], R[rt], sa)
        if fn in (4, 6, 7, 20, 22, 23):
            return m, "%s, %s, %s" % (R[rd], R[rt], R[rs])
        if fn == 8:
            return m, R[rs]
        if fn == 9:
            return m, R[rs] if rd == 31 else "%s, %s" % (R[rd], R[rs])
        if fn in (12, 13):
            return m, "0x%X" % (w >> 6 & 0xFFFFF) if w >> 6 & 0xFFFFF else ""
        if fn == 15:
            return m, ""
        if fn in (16, 18):
            return m, R[rd]
        if fn in (17, 19):
            return m, R[rs]
        if 24 <= fn <= 31 or 48 <= fn <= 54:
            return m, "%s, %s" % (R[rs], R[rt])
        if fn in (33, 37, 45) and rt == 0:
            return "move", "%s, %s" % (R[rd], R[rs])
        return m, "%s, %s, %s" % (R[rd], R[rs], R[rt])
    if op == 1:
        m = REGIMM.get(rt)
        return (m, "%s, %08X" % (R[rs], pc + 4 + (s16(imm) << 2) & 0xFFFFFFFF)) if m else bad
    if op in (2, 3):
        return ("j", "jal")[op - 2], "%08X" % (pc & 0xF0000000 | (w & 0x3FFFFFF) << 2)
    if op in BRANCH:
        t = "%08X" % (pc + 4 + (s16(imm) << 2) & 0xFFFFFFFF)
        if op in (4, 20) and rs == 0 and rt == 0:
            return ("b", "bl")[op == 20], t
        if op in (6, 7, 22, 23):
            return BRANCH[op], "%s, %s" % (R[rs], t)
        return BRANCH[op], "%s, %s, %s" % (R[rs], R[rt], t)
    if op in IMM:
        if op in (9, 25, 13) and rs == 0:
            return "li", "%s, %s" % (R[rt], off(imm) if op != 13 else "0x%X" % imm)
        return IMM[op], "%s, %s, %s" % (R[rt], R[rs], off(imm) if op in (8, 9, 10, 11, 24, 25) else "0x%X" % imm)
    if op == 15:
        return "lui", "%s, 0x%X" % (R[rt], imm)
    if op == 16:
        if rs in (0, 4):
            return ("mfc0", "mtc0")[rs == 4], "%s, %d" % (R[rt], rd)
        if rs == 16 and fn in COP0:
            return COP0[fn], ""
        return bad
    if op == 17:
        if rs in (0, 1, 2, 4, 5, 6):
            return {0: "mfc1", 1: "dmfc1", 2: "cfc1", 4: "mtc1", 5: "dmtc1", 6: "ctc1"}[rs], "%s, f%d" % (R[rt], rd)
        if rs == 8 and rt < 4:
            return ("bc1f", "bc1t", "bc1fl", "bc1tl")[rt], "%08X" % (pc + 4 + (s16(imm) << 2) & 0xFFFFFFFF)
        if rs in FPFMT:
            f = FPFMT[rs]
            if fn >= 48:
                return "c.%s.%s" % (FPCOND[fn - 48], f), "f%d, f%d" % (rd, rt)
            if fn in FPOP:
                return "%s.%s" % (FPOP[fn], f), ("f%d, f%d, f%d" % (sa, rd, rt) if fn < 4 else "f%d, f%d" % (sa, rd))
        return bad
    if op in LOAD or op in STORE:
        return (LOAD.get(op) or STORE[op]), "%s, %s(%s)" % (R[rt], off(imm), R[rs])
    if op in FPMEM:
        return FPMEM[op], "f%d, %s(%s)" % (rt, off(imm), R[rs])
    if op == 47:
        return "cache", "0x%X, %s(%s)" % (rt, off(imm), R[rs])
    return bad


class Tracker:
    """Follows `lui` values through a straight run of instructions: step(w, pc) returns the address the
    instruction names (a load or store through a known base, a finished `lui`/`addiu` or `ori` pair, a jump
    target) or None."""

    def __init__(self):
        self.val, self.clear = {}, None

    def step(self, w, pc):
        val, pending = self.val, self.clear
        self.clear = None
        op, rs, rt, imm = w >> 26, w >> 21 & 31, w >> 16 & 31, w & 0xFFFF
        hit = None
        if op == 15:
            val[rt] = imm << 16
        elif op in (9, 25, 13):
            if rs in val:
                hit = val[rt] = (val[rs] + s16(imm) if op != 13 else val[rs] | imm) & 0xFFFFFFFF
            else:
                val.pop(rt, None)
        elif op in LOAD or op in STORE or op in FPMEM:
            if rs in val:
                hit = val[rs] + s16(imm) & 0xFFFFFFFF
            if op in LOAD:
                val.pop(rt, None)
        elif op in (2, 3):
            hit = pc & 0xF0000000 | (w & 0x3FFFFFF) << 2
            self.clear = "call" if op == 3 else "all"
        elif op == 0:
            fn = w & 63
            if fn == 8:
                self.clear = "all"
            elif fn == 9:
                self.clear = "call"
            val.pop(w >> 11 & 31, None)
        elif op in IMM:
            val.pop(rt, None)
        elif op in (16, 17) and rs in (0, 1, 2):
            val.pop(rt, None)
        if pending == "all":                     # this was the delay slot of a jump: nothing is known after it
            val.clear()
        elif pending == "call":
            for r in CALLER_SAVED:
                val.pop(r, None)
        return hit


def words(mem):
    return struct.unpack(">%dI" % (len(mem) // 4), mem[:len(mem) // 4 * 4])


def line(w, pc, hit, names, label=None):
    m, ops = decode(w, pc)
    s = "%s  %08X  %-8s %s" % (label or "%08X" % pc, w, m, ops)
    if hit is not None and w >> 26 not in (2, 3):
        s = "%-52s ; = %08X" % (s, hit) + (" " + names[hit] if hit in names else "")
    elif hit in names:
        s = "%-52s ; %s" % (s, names[hit])
    return s.rstrip()


def game_names(g):
    out = {}
    for k, v in g.meta.get("ram", {}).items():
        if isinstance(v, dict) and "addr" in v:
            a = int(v["addr"], 16)
            out[a | 0x80000000 if a < 0x800000 else a] = k
    return out


def load_rom(arg):
    """(z64 bytes, names) of a registered game or a ROM path."""
    import platforms
    if os.path.exists(arg):
        return platforms.N64.normalize(open(arg, "rb").read())[0], {}
    import emu
    g = emu.Game(arg)
    if g.platform != "n64":
        raise SystemExit("%s is a %s game; dismips.py is for n64" % (arg, g.platform))
    return open(g.rom, "rb").read(), game_names(g)


def live(slug, route):
    """(RAM bytes, names, base address) at the end of ROUTE."""
    import emu
    g = emu.Game(slug)
    if g.platform != "n64":
        raise SystemExit("%s is a %s game; dismips.py is for n64" % (slug, g.platform))
    e, rest, _ = emu.start(g, route)
    try:
        emu.play(e, g, rest)
        base, size = e.SEARCH[0]
        size = min(size, getattr(e, "RDRAM", size))        # 4 MiB without the Expansion Pak
        mem = e.peek(base, size)
    finally:
        e.close()
    return mem, game_names(g), base


def spans(args):
    out = []
    for a in args:
        addr, _, n = a.partition(":")
        v = int(addr, 16)
        if v < 0x800000:
            v |= 0x80000000
        out.append((v, v + (int(n, 16) if n else 1)))
    return out


def xref(mem, base, want, names, label=None):
    """Print every instruction in mem (loaded at base) that names an address in one of the spans; the count."""
    t, n, lo, hi = Tracker(), 0, min(a for a, _ in want), max(b for _, b in want)
    step = t.step
    for i, w in enumerate(words(mem)):
        if w == 0:
            if t.clear:
                step(0, 0)
            continue
        pc = base + 4 * i
        hit = step(w, pc)
        if hit is not None and lo <= hit < hi and any(a <= hit < b for a, b in want):
            print(line(w, pc, hit, names, label and label(4 * i)))
            n += 1
    print("%d references" % n)
    return n


def listing(mem, base, addr, count, names, back=8):
    """count instructions from addr; the tracker starts a few instructions earlier so a `lui` just above the
    window still resolves."""
    t = Tracker()
    first = max(0, (addr - base) // 4 - back)
    ws = words(mem[first * 4:(addr - base) + 4 * count])
    for i, w in enumerate(ws):
        pc = base + 4 * (first + i)
        hit = t.step(w, pc)
        if pc >= addr:
            print(line(w, pc, hit, names))


def main(argv):
    route = None
    if "--route" in argv:
        i = argv.index("--route")
        route, argv = argv[i + 1], argv[:i] + argv[i + 2:]
    if len(argv) < 2:
        print(__doc__); return 2
    if route:
        mem, names, base = live(argv[0], route)
        if argv[1] == "--xref":
            xref(mem, base, spans(argv[2:]), names)
            return 0
        addr = int(argv[1], 16)
        if addr < 0x800000:
            addr |= 0x80000000
        addr = addr & ~3 & 0x1FFFFFFF | 0x80000000 if addr >> 28 in (8, 0xA) else addr & ~3
        if not 0 <= addr - base < len(mem):
            raise SystemExit("%08X is not in RAM (%08X-%08X); mapped (TLB) code is not read by this tool"
                             % (addr, base, base + len(mem) - 1))
        listing(mem, base, addr, int(argv[2], 0) if len(argv) > 2 else 40, names)
        return 0
    rom, names = load_rom(argv[0])
    entry = struct.unpack(">I", rom[8:12])[0]
    if argv[1] == "--xref":
        xref(rom, 0x80000000, spans(argv[2:]), names, label=lambda o: "rom %06X " % o)
        return 0
    addr = int(argv[1], 16) & ~3
    count = int(argv[2], 0) if len(argv) > 2 else 40
    if addr >> 28 == 0xB or addr < 0x4000000:
        o = addr & 0x0FFFFFFF
        base = addr - o                                   # the window is shown at the address as written
    else:
        o = addr - entry + 0x1000
        base = entry - 0x1000
    if not 0 <= o < len(rom):
        raise SystemExit("%08X is not in the cartridge's boot segment (entry %08X at ROM 1000); live code: --route"
                         % (addr, entry))
    listing(rom, base, addr, count, names)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
