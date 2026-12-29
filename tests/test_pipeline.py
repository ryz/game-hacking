"""Shared tooling tests: tokens, routes, header identification (no emulator), and the whole pipeline on gbemu's generated
test ROM (skipped when tools/gbemu-cli is not built) and on a generated NES test ROM (skipped when the Mesen
core is not built), a generated SNES test ROM (skipped when the Mesen-S core is not built), a generated DOS
test program (skipped when the DOSBox Pure core is not built) and a generated Apple II test disk (skipped when
the AppleWin core is not built)."""
import json, os, re, shutil, subprocess, sys

import pytest

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import emu  # noqa: E402
import platforms  # noqa: E402

SLUG = "zz-selftest"
GBEMU = os.path.join(ROOT, "tools", "gbemu-cli")


class FakeEmu:
    def __init__(self):
        self.log = []

    def input(self, keys):
        self.log.append(("in", tuple(keys)))

    def frames(self, n):
        self.log.append(("f", n))

    def poke(self, addr, data):
        self.log.append(("poke", addr, bytes(data)))


class FakeGame:
    keys = platforms.GameBoy.keys
    hold, wait = 8, 40
    macros = {"TITLE": "w100,start", "NEWGAME": "TITLE,a"}
    slug, id = "fake", "gb/fake"

    def checkpoints(self):
        return [{"name": "title", "description": "", "route": "TITLE,settle"},
                {"name": "w2", "description": "", "route": "@title,right:30"}]


def test_press_hold_chord_mash_poke():
    e, g = FakeEmu(), FakeGame()
    assert emu.step(e, g, "a")
    assert e.log == [("in", ("a",)), ("f", 8), ("in", ()), ("f", 40)]
    e.log = []
    emu.step(e, g, "right:30")
    assert e.log == [("in", ("right",)), ("f", 30), ("in", ())]
    e.log = []
    emu.step(e, g, "select>a")
    assert e.log[:3] == [("in", ("select",)), ("f", 4), ("in", ("select", "a"))]
    e.log = []
    emu.step(e, g, "b+a*2")
    assert e.log.count(("in", ("b", "a"))) == 2
    e.log = []
    emu.step(e, g, "mash:a:80")
    assert e.log.count(("in", ("a",))) == 10
    e.log = []
    emu.step(e, g, "poke:C0A2=0901")
    assert e.log == [("poke", 0xC0A2, b"\x09\x01")]
    assert not emu.step(e, g, "jump")
    assert not emu.step(e, g, "x:10")


def test_prefix_skips_pow():
    assert emu.prefix(["pow", "sav:x", "rom:y", "a"]) == ({"sav": "x", "rom": "y"}, ["a"])
    assert emu.prefix(["sav:x", "a"]) == ({"sav": "x"}, ["a"])
    assert emu.prefix(["pow", "a"]) == ({}, ["pow", "a"])


def test_macro_repeat():
    assert emu.expand(FakeGame(), ["TITLE*2", "a*2"]) == ["w100", "start", "w100", "start", "a*2"]


def test_macros_and_checkpoints_resolve():
    g = FakeGame()
    assert emu.resolve(g, "NEWGAME,b") == ["w100", "start", "a", "b"]
    assert emu.resolve(g, "@w2,a") == ["w100", "start", "settle", "right:30", "a"]
    with pytest.raises(ValueError):
        emu.resolve(g, "@nope")


def test_find_game_by_slug_or_platform_slug():
    assert emu.find_game("pokemon-blue") == ("gb", "pokemon-blue")
    assert emu.find_game("nes/might-and-magic") == ("nes", "might-and-magic")
    g = emu.Game("dungeon-magic")
    assert g.id == "nes/dungeon-magic" and g.platform == "nes" and g.dir.endswith("games/nes/dungeon-magic")
    with pytest.raises(SystemExit, match="dos, nes"):                       # same slug on two platforms
        emu.find_game("might-and-magic")
    with pytest.raises(SystemExit):
        emu.find_game("no-such-game")
    with pytest.raises(SystemExit):
        emu.find_game("snes/might-and-magic")
    for folder in sorted(os.listdir(os.path.join(ROOT, "games"))):         # the folder is the platform
        for slug in sorted(os.listdir(os.path.join(ROOT, "games", folder))):
            gj = os.path.join(ROOT, "games", folder, slug, "game.json")
            if folder != "_template" and os.path.exists(gj):
                assert json.load(open(gj))["platform"] == folder, gj


def test_gb_header():
    rom = bytearray(0x8000)
    rom[0x134:0x134 + 5] = b"HELLO"
    rom[0x143] = 0x80
    rom[0x146] = 0x03
    rom[0x147] = 0x1B
    rom[0x148] = 0x05
    rom[0x149] = 0x03
    chk = 0
    for b in rom[0x134:0x14D]:
        chk = (chk - b - 1) & 0xFF
    rom[0x14D] = chk
    h = platforms.GameBoy.identify(bytes(rom))
    assert h["header_title"] == "HELLO" and h["platform"] == "gbc" and h["model"] == "cgb"
    assert h["sgb"] and h["cart_type"] == "MBC5+RAM+BATTERY" and h["rom_kib"] == 1024 and h["ram_kib"] == 32
    assert h["header_checksum_ok"]


@pytest.fixture
def selftest(tmp_path):
    maker = os.path.join(GBEMU, "cli", "tests", "make_test_rom.py")
    if not (os.path.exists(platforms.GameBoy.BIN) and os.path.exists(maker)):
        pytest.skip("gbemu-cli not built (sh tools/setup_emu.sh)")
    rom = tmp_path / "t.gb"
    subprocess.run([sys.executable, maker, str(rom), str(tmp_path / "t.json")], check=True, capture_output=True)
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", SLUG, "stop"],
                   capture_output=True)
    for p in (os.path.join(ROOT, "games", "gb", SLUG), os.path.join(ROOT, "work", "shots", "gb", SLUG),
              os.path.join(ROOT, "work", "cache", "gb", SLUG), os.path.join(ROOT, "work", "intake", "gb", SLUG),
              os.path.join(ROOT, "work", "play", SLUG)):
        shutil.rmtree(p, ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", SLUG + ".gb")):
        os.remove(os.path.join(ROOT, "rom", SLUG + ".gb"))


NES_SLUG = "zz-selftest-nes"


@pytest.fixture
def nes_selftest(tmp_path):
    if not os.path.exists(platforms.Nes.SO):
        pytest.skip("Mesen core not built (sh tools/setup_emu.sh nes)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_nes_rom
    rom = tmp_path / "t.nes"
    rom.write_bytes(make_nes_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", NES_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/nes", "work/shots/nes", "work/cache/nes", "work/intake/nes", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, NES_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", NES_SLUG + ".nes")):
        os.remove(os.path.join(ROOT, "rom", NES_SLUG + ".nes"))


def run(*args):
    r = subprocess.run([sys.executable] + list(args), cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout


def test_pipeline(selftest):
    from PIL import Image
    run("tools/intake.py", str(selftest), "--slug", SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "gb", SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "gb" and meta["model"] == "dmg"
    meta["macros"] = {"TITLE": "w120"}
    meta["ram"] = {"joy": {"addr": "C010", "size": 1}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", SLUG]
    run(*P, "start", SLUG)
    run(*P, "do", "TITLE")
    assert "saved" in run(*P, "checkpoint", "title", "after boot")
    run(*P, "do", "right:20,a")
    assert run(*P, "route").strip() == "@title,right:20,a,settle"
    run(*P, "snap", "a_shot", "gameplay", "after A")
    assert "UNCHANGED" in run(*P, "snap", "a_shot", "gameplay", "after A")
    assert "candidates" in run(*P, "find", "new == old")
    run(*P, "snap", "oops", "gameplay", "wrong caption")
    assert "recaptioned" in run(*P, "recaption", "oops", "right caption")
    d = os.path.join(ROOT, "work", "shots", "gb", SLUG, "main")
    assert "| right caption |" in open(os.path.join(d, "shots.txt")).read()
    assert "right caption" in open(os.path.join(d, "index.md")).read()
    assert "removed" in run(*P, "unsnap", "oops")
    name = "zz-selftest_gb_na_gameplay_%s.png"          # <game>_<platform>_<region>_<category>_<id>
    assert "oops" not in open(os.path.join(d, "shots.txt")).read() and not os.path.exists(os.path.join(d, name % "oops"))
    run(*P, "snap", "moved", "menu", "category changes")
    run(*P, "snap", "moved", "gameplay", "category changed: the file follows it")
    assert os.path.exists(os.path.join(d, name % "moved")) and not os.path.exists(os.path.join(d, "3x"))
    assert not [f for f in os.listdir(d) if "_menu_" in f]
    # the same picture under a second id: said at once, not at the final verify
    assert "IDENTICAL picture to: a_shot, moved" in run(*P, "snap", "twin", "gameplay", "the same frame again")
    run(*P, "unsnap", "twin")
    # pictures are native size unless asked for (an enlarged one costs several times more to look at)
    assert Image.open(os.path.join(ROOT, run(*P, "shot").strip())).size == (160, 144)
    assert Image.open(os.path.join(ROOT, run(*P, "shot", "--scale", "2").strip())).size == (320, 288)
    assert re.search(r"call=\d+ pc=", run(*P, "status"))                     # budgets are counted in calls
    run(*P, "unsnap", "moved")
    run(*P, "stop")
    out = run("tools/shoot.py", SLUG, "main", "--verify")
    assert "1/1 reproduce" in out
    run("tools/shoot.py", SLUG, "main", "--publish-only")
    idx = json.load(open(os.path.join(ROOT, "games", "gb", SLUG, "shots", "main", "index.json")))
    s = idx["shots"][0]
    assert s["id"] == "a_shot" and s["route"] == "@title,right:20,a,settle" and s["rom_sha1"] == meta["sha1"]
    pub = os.path.join(ROOT, "games", "gb", SLUG, "shots", "main")
    assert Image.open(os.path.join(pub, name % "a_shot")).size == (160, 144)
    assert s["file"] == name % "a_shot" and "file_3x" not in s and idx["game"]["region"] == "na"
    assert len(s["pixel_sha1"]) == 40 and not os.path.exists(os.path.join(pub, "3x"))
    assert "3x/" not in open(os.path.join(pub, "index.md")).read()
    # a new container has no working set: the committed set verifies on its own, and is not written to
    before = {f: os.path.getmtime(os.path.join(pub, f)) for f in os.listdir(pub)}
    shutil.rmtree(os.path.join(ROOT, "work", "shots", "gb", SLUG))
    shutil.rmtree(os.path.join(ROOT, "work", "cache", "gb", SLUG))
    assert "1/1 reproduce" in run("tools/shoot.py", SLUG, "main", "--verify", "--published")
    assert before == {f: os.path.getmtime(os.path.join(pub, f)) for f in os.listdir(pub)}
    run("tools/shoot.py", SLUG, "main")                 # the working set again, from the published list
    # enlarged copies on demand: tools/x3.py, into 3x/ next to the originals (ignored by git)
    run("tools/x3.py", pub)
    assert Image.open(os.path.join(pub, "3x", name % "a_shot")).size == (480, 432)
    shutil.rmtree(os.path.join(pub, "3x"))
    assert os.path.exists(os.path.join(pub, "zz-selftest_gb_na_set_sheet.png"))    # set files: area field `set`
    # a category changed by hand in index.json, or a set made before the scheme: the next run renames the files
    work = os.path.join(ROOT, "work", "shots", "gb", SLUG, "main")
    wi = json.load(open(os.path.join(work, "index.json")))
    wi["shots"][0]["category"] = "menu"
    json.dump(wi, open(os.path.join(work, "index.json"), "w"))
    lines = open(os.path.join(work, "shots.txt")).read().replace("a_shot | gameplay", "a_shot | menu")
    open(os.path.join(work, "shots.txt"), "w").write(lines)
    out = run("tools/shoot.py", SLUG, "main", "--verify")
    assert "renamed" in out and "1/1 reproduce" in out
    assert os.path.exists(os.path.join(work, "zz-selftest_gb_na_menu_a_shot.png"))
    run("tools/shoot.py", SLUG, "main", "--publish-only")
    assert sorted(f for f in os.listdir(pub) if f.endswith(".png")) == [
        "zz-selftest_gb_na_menu_a_shot.png", "zz-selftest_gb_na_set_sheet.png"]      # the old name is removed


def test_cheat_formats():
    GB = platforms.GameBoy
    assert GB.gameshark("0109A2C0") == (None, 0xC0A2, 0x09)
    assert GB.gameshark("9163D0DA") == (1, 0xDAD0, 0x63)
    assert GB.gameshark("8205B3A0") == (2, 0xA0B3, 0x05)

    def encode(addr, value, cmp_=None):          # inverse of the SameBoy decoder
        d = "%02X%03X%X" % (value, addr & 0xFFF, (addr >> 12) ^ 0xF)
        if cmp_ is None:
            return d[:3] + "-" + d[3:]
        x = cmp_ ^ 0xBA
        g = ((x << 2) | (x >> 6)) & 0xFF
        return "%s-%s-%X0%X" % (d[:3], d[3:], g >> 4, g & 0xF)
    for addr, val, cmp_ in [(0x4ABC, 0x00, 0x3D), (0x0150, 0xC9, None), (0x7FFF, 0x12, 0xBA)]:
        assert GB.game_genie(encode(addr, val, cmp_)) == (addr, val, cmp_)
    rom = bytearray(0x10000)
    rom[0x0ABC] = 0x3D           # bank 0 copy: not touched (address is in the switchable bank)
    rom[0x4000 + 0x0ABC] = 0x3D  # bank 1
    rom[0x8000 + 0x0ABC] = 0x11  # bank 2: compare differs
    rom[0xC000 + 0x0ABC] = 0x3D  # bank 3
    assert GB.apply_game_genie(rom, encode(0x4ABC, 0x00, 0x3D)) == [0x4ABC, 0xCABC]
    assert rom[0x8ABC] == 0x11 and rom[0x0ABC] == 0x3D


def test_values_ips_prefix_freezes():
    assert emu.encode_value(8973, 2) == bytes([0x0D, 0x23])
    assert emu.encode_value(8973, 2, "be") == bytes([0x23, 0x0D])
    assert emu.encode_value(8973, 3, "bcd") == bytes([0x73, 0x89, 0x00])
    data = bytearray(b"\0" * 8)
    emu.apply_ips(data, b"PATCH" + b"\0\0\2\0\2AB" + b"\0\0\6\0\0\0\4Z" + b"EOF")
    assert bytes(data) == b"\0\0AB\0\0ZZZZ"
    assert emu.prefix(["rom:gg", "sav:end", "a"]) == ({"rom": "gg", "sav": "end"}, ["a"])
    e, g = FakeEmu(), FakeGame()
    g.platform = "gb"
    emu.step(e, g, "gs:0109A2C0")
    e.log = []
    emu.step(e, g, "w10")
    assert e.log == [("f", 10), ("poke", 0xC0A2, b"\x09")]      # held value re-written after the token
    emu.step(e, g, "unfreeze")
    e.log = []
    emu.step(e, g, "w10")
    assert e.log == [("f", 10)]
    emu.step(e, g, "set:C0B0=8973:2")
    assert e.log[-1] == ("poke", 0xC0B0, bytes([0x0D, 0x23]))


def test_rom_variant_and_set(selftest):
    run("tools/intake.py", str(selftest), "--slug", SLUG, "--region", "na", "--probe", "0")
    gj = os.path.join(ROOT, "games", "gb", SLUG, "game.json")
    meta = json.load(open(gj))
    meta["rom_variants"] = {"patched": {"bytes": {"7FF0": "AB"}}}
    json.dump(meta, open(gj, "w"))
    g = emu.Game(SLUG)
    p = g.rom_file("patched")
    assert open(p, "rb").read()[0x7FF0] == 0xAB and "work/roms" in p
    e, rest, _ = emu.start(g, "rom:patched,w60,set:C200=8973:2,gs:015555C2")
    emu.play(e, g, rest)
    assert e.peek(0xC200, 2) == bytes([0x0D, 0x23]) and e.peek(0xC255, 1) == b"\x55"
    e.close()


def test_export_save(selftest):
    data = bytearray(open(selftest, "rb").read())
    data[0x147], data[0x149] = 0x1B, 0x02          # MBC5+RAM+BATTERY, 8 KiB
    chk = 0
    for b in data[0x134:0x14D]:
        chk = (chk - b - 1) & 0xFF
    data[0x14D] = chk
    open(selftest, "wb").write(data)
    run("tools/intake.py", str(selftest), "--slug", SLUG, "--region", "na", "--probe", "0")
    P = ["tools/play.py", "--name", SLUG]
    run(*P, "start", SLUG)
    run(*P, "do", "w60")
    r = subprocess.run([sys.executable, *P, "export", "early", "nothing saved"], cwd=ROOT, capture_output=True,
                       text=True)
    assert r.returncode != 0 and "battery RAM is empty" in r.stdout        # refused: nothing was saved
    assert not os.path.exists(os.path.join(ROOT, "games", "gb", SLUG, "saves", "early.sav"))
    run(*P, "do", "gs:802A00A0,w2")                                 # writes cartridge RAM bank 0
    out = run(*P, "export", "early", "After power-on, one byte written", "--state")
    assert "early.sav" in out
    run(*P, "stop")
    d = os.path.join(ROOT, "games", "gb", SLUG, "saves")
    assert os.path.getsize(os.path.join(d, "early.sav")) == 8192
    assert os.path.exists(os.path.join(d, "early.state"))
    assert "| early | `early.sav`, `early.state` |" in open(os.path.join(d, "README.md")).read()
    g = emu.Game(SLUG)
    e, rest, _ = emu.start(g, "sav:early,w10")
    emu.play(e, g, rest)
    e.close()


def test_clip_and_sequence(selftest):
    run("tools/intake.py", str(selftest), "--slug", SLUG, "--region", "na", "--probe", "0")
    P = ["tools/play.py", "--name", SLUG]
    run(*P, "start", SLUG)
    run(*P, "do", "w30")
    run(*P, "snap", "s01_start", "gameplay", "Start", "--set", "seq-test")
    bad = subprocess.run([sys.executable] + P + ["record", "s02_clip", "clip", "60", "Clip", "--set", "seq-test"],
                         cwd=ROOT, capture_output=True, text=True)
    assert bad.returncode == 1 and "error: category 'clip' unknown" in bad.stdout
    out = run(*P, "record", "s02_clip", "gameplay", "60", "Clip", "--every", "3", "--poster", "-1", "--set", "seq-test")
    assert "frames kept" in out and "poster = kept frame -1" in out
    run(*P, "do", "a")
    run(*P, "snap", "s03_after", "gameplay", "After A", "--set", "seq-test")
    run(*P, "stop")
    d = os.path.join(ROOT, "work", "shots", "gb", SLUG, "seq-test")
    assert open(os.path.join(d, "shots.txt")).read().count("rec:60:3:-1") == 2  # the clip, and the step after it
    assert "3/3 reproduce" in run("tools/shoot.py", SLUG, "seq-test", "--verify")
    run("tools/shoot.py", SLUG, "seq-test", "--publish-only")
    pub = os.path.join(ROOT, "games", "gb", SLUG, "shots", "seq-test")
    for name in ("gameplay_seq-test_s01_start.png", "gameplay_seq-test_s02_clip.gif",
                 "gameplay_seq-test_s02_clip.png", "gameplay_seq-test_s03_after.png", "set_seq-test_strip.png",
                 "set_seq-test_steps.gif", "set_seq-test_full.gif", "set_seq-test_sheet.png"):
        assert os.path.exists(os.path.join(pub, "zz-selftest_gb_na_" + name)), name    # sequence ids carry the set name
    assert not os.path.exists(os.path.join(pub, "3x"))                      # enlarged copies only on demand
    assert not [f for f in os.listdir(pub) if f.endswith((".png", ".gif")) and "_seq-test_" not in f]
    idx = json.load(open(os.path.join(pub, "index.json")))
    clip = [s for s in idx["shots"] if s["id"] == "s02_clip"][0]["clip"]
    assert clip["frames"] == 60 and clip["every"] == 3 and clip["kept"] == 21 and clip["poster"] == -1
    from PIL import Image
    full = Image.open(os.path.join(pub, "zz-selftest_gb_na_set_seq-test_full.gif"))
    total = 0
    for i in range(full.n_frames):
        full.seek(i)
        total += full.info["duration"]
    clip_ms = 60 * 1000 / 59.7275
    assert abs(total - (2000 + clip_ms + 3000)) < 60, total     # first still + clip at game speed + last still


# ------------------------------------------------------------------ NES (Mesen libretro core)
def test_nes_header_and_game_genie():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_nes_rom
    h = platforms.Nes.identify(make_nes_rom.build())
    assert h["platform"] == "nes" and h["model"] == "ntsc" and h["mapper"] == 0 and h["prg_kib"] == 16
    assert h["battery"] and h["ram_kib"] == 8 and h["chr_kib"] == 0
    nes2 = bytearray(b"NES\x1a" + bytes([2, 1, 0x12, 0x48, 0x10, 0, 0x70, 0, 1, 0, 0, 0]))
    h = platforms.Nes.identify(bytes(nes2))
    assert h["format"] == "NES 2.0" and h["mapper"] == 0x41 and h["submapper"] == 1 and h["region"] == "PAL"
    assert h["model"] == "pal" and h["ram_kib"] == 8
    N = platforms.Nes
    assert N.game_genie("SXIOPO") == (0x91D9, 0xAD, None)           # nesdev wiki examples
    assert N.game_genie("ZEXPYGLA") == (0x94A7, 0x02, 0x03)
    rom = bytearray(b"NES\x1a" + bytes([4, 0, 0, 0]) + bytes(8) + bytes(0x10000))
    rom[16 + 0x14A7], rom[16 + 0x34A7], rom[16 + 0x54A7] = 3, 3, 9
    assert N.apply_game_genie(rom, "ZEXPYGLA") == [16 + 0x14A7, 16 + 0x34A7] and rom[16 + 0x14A7] == 2
    with pytest.raises(ValueError):
        N.apply_game_genie(rom, "SXIOPO")                           # 6 letters, bank-switched: ambiguous
    small = bytearray(b"NES\x1a" + bytes([1, 0, 0, 0]) + bytes(8) + bytes(0x4000))
    assert N.apply_game_genie(small, "SXIOPO") == [16 + 0x11D9] and small[16 + 0x11D9] == 0xAD


def test_nes_backend(nes_selftest, tmp_path):
    from PIL import Image
    import io
    e = platforms.Nes().open(str(nes_selftest))
    e.frames(30)
    px = lambda: Image.open(io.BytesIO(e.screen())).convert("RGB").getpixel((100, 100))
    blue = px()
    assert blue[2] > 200 and e.peek(0x11, 1) == b"\x00" and e.regs()["pc"].startswith("c0")
    assert e.peek(0xFFFC, 2) == b"\x00\xc0"                        # PRG through the mapper
    e.input(["a"])
    e.frames(5)
    red = px()
    assert red[0] > 150 and red[2] < 100 and e.peek(0x11, 1) == b"\x01"
    st = str(tmp_path / "x.state")
    e.save_state(st)
    count = e.peek(0x10, 1)[0]
    e.input([])
    e.frames(5)
    assert px() == blue
    e.ram_search("new == old")
    e.frames(3)
    r = e.ram_search("new == old + 3")
    assert [x["addr"] for x in r["results"]] == ["0010", "6000"]
    e.poke(0x10, b"\x80")
    e.frames(1)
    assert e.peek(0x10, 1) == b"\x81" and e.battery(0)[0] == 0x81 and len(e.battery(0)) == 8192
    e2 = platforms.Nes().open(str(nes_selftest))                    # two games at once in one process
    e2.load_state(st)
    assert e2.peek(0x10, 1)[0] == count and e.peek(0x10, 1) == b"\x81"
    e2.close()
    e.close()


def test_nes_state_keeps_frame_and_timing(nes_selftest, tmp_path):
    """A screenshot never advances emulation: played straight and loaded from a state give the same picture and
    the same frame count (a cached checkpoint must equal a freshly built one)."""
    st = str(tmp_path / "x.state")
    a = platforms.Nes().open(str(nes_selftest))
    assert a.peek(0x10, 1) == b"\x00" and a.screen() and a.peek(0x10, 1) == b"\x00"     # power-on picture: no frame run
    a.input(["a"])
    a.frames(40)
    a.save_state(st)
    shot, count = a.screen(), a.peek(0x10, 1)
    b = platforms.Nes().open(str(nes_selftest))
    b.load_state(st)
    assert b.screen() == shot and b.peek(0x10, 1) == count          # red frame kept, nothing emulated
    a.input([]); b.input([])
    a.frames(10); b.frames(10)
    assert a.screen() == b.screen() and a.peek(0x10, 1) == b.peek(0x10, 1)
    a.close()
    b.close()


def test_nes_pipeline(nes_selftest):
    run("tools/intake.py", str(nes_selftest), "--slug", NES_SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "nes", NES_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "nes" and meta["model"] == "ntsc"
    meta["macros"] = {"TITLE": "w60"}
    meta["ram"] = {"joy": {"addr": "0012", "size": 1}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", NES_SLUG]
    run(*P, "start", NES_SLUG)
    run(*P, "do", "TITLE")
    assert "saved" in run(*P, "checkpoint", "title", "after boot")
    run(*P, "do", "a+right:20")
    assert "joy=1" in run(*P, "status")
    run(*P, "snap", "held_a", "gameplay", "after A was held")
    assert "candidates" in run(*P, "find", "new == old")
    assert "early.sav" in run(*P, "export", "early", "frame counter in battery RAM", "--state")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", NES_SLUG, "main", "--verify")
    run("tools/shoot.py", NES_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "nes", NES_SLUG, "shots", "main",
                                 "zz-selftest-nes_nes_na_gameplay_held_a.png")).convert("RGB")
    assert im.size == (256, 240) and im.getpixel((10, 10))[2] > 200
    d = os.path.join(ROOT, "games", "nes", NES_SLUG, "saves")
    assert os.path.getsize(os.path.join(d, "early.sav")) == 8192
    assert "Mesen" in open(os.path.join(d, "README.md")).read()
    g = emu.Game(NES_SLUG)
    e, rest, _ = emu.start(g, "sav:early")
    assert e.peek(0x6000, 1)[0] == open(os.path.join(d, "early.sav"), "rb").read()[0] != 0
    e.close()


# ------------------------------------------------------------------ SNES (Mesen-S libretro core)
SNES_SLUG = "zz-selftest-snes"


@pytest.fixture
def snes_selftest(tmp_path):
    if not os.path.exists(platforms.Snes.SO):
        pytest.skip("Mesen-S core not built (sh tools/setup_emu.sh snes)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_snes_rom
    rom = tmp_path / "t.sfc"
    rom.write_bytes(make_snes_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", SNES_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/snes", "work/shots/snes", "work/cache/snes", "work/intake/snes", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, SNES_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", SNES_SLUG + ".sfc")):
        os.remove(os.path.join(ROOT, "rom", SNES_SLUG + ".sfc"))


def test_snes_header_and_cheats():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_snes_rom
    S = platforms.Snes
    rom = make_snes_rom.build()
    h = S.identify(rom)
    assert h["platform"] == "snes" and h["model"] == "ntsc" and h["header_title"] == "GAMEDB SELFTEST"
    assert h["mapping"] == "LoROM" and h["cart_type"] == "ROM+RAM+BATTERY" and h["ram_kib"] == 8
    assert h["header_checksum_ok"] and not h["copier_header"]
    smc = bytes(512) + rom                                          # copier header
    h2 = S.identify(smc)
    assert h2["copier_header"] and h2["header_title"] == "GAMEDB SELFTEST" and h2["header_checksum_ok"]
    hi = bytearray(0x10000)                                         # HiROM, PAL region
    hi[0xFFC0:0xFFD5] = b"HIROM TEST".ljust(21)
    hi[0xFFD5:0xFFDA] = bytes([0x21, 0x00, 0x06, 0x00, 0x02])
    hi[0xFFDC:0xFFE0] = b"\xff\xff\x00\x00"
    hi[0xFFFC:0xFFFE] = b"\x00\x80"
    c = sum(hi) & 0xFFFF
    hi[0xFFDC:0xFFE0] = bytes([(c ^ 0xFFFF) & 0xFF, (c ^ 0xFFFF) >> 8, c & 0xFF, c >> 8])
    h3 = S.identify(bytes(hi))
    assert h3["mapping"] == "HiROM" and h3["model"] == "pal" and h3["region"] == "Europe" and h3["ram_kib"] == 0
    # Game Genie: decoded against the documented bit layout (encoded ijklqrst opabcduv wxefghmn -> a..x)
    lay = "ijklqrstopabcduvwxefghmn"
    for code in ("DD62-6DAD", "C2A7-0F6D", "1DF6-A4E3"):
        n = [platforms.SNES_GG.index(ch) for ch in code.replace("-", "")]
        enc = 0
        for d in n[2:]:
            enc = enc << 4 | d
        bits = {lay[i]: (enc >> (23 - i)) & 1 for i in range(24)}
        addr = 0
        for ch in "abcdefghijklmnopqrstuvwx":
            addr = addr << 1 | bits[ch]
        assert S.game_genie(code) == (addr, n[0] << 4 | n[1], None)
    assert S.gameshark("7E0DBE05") == (None, 0x7E0DBE, 0x05)        # Pro Action Replay
    lo = bytearray(rom)
    assert S.rom_offset(lo, 0x008123) == 0x0123 and S.rom_offset(smc, 0x808123) == 512 + 0x0123
    assert S.rom_offset(hi, 0xC01234) == 0x1234 and S.rom_offset(hi, 0x00FFC0) == 0xFFC0
    with pytest.raises(ValueError):
        S.rom_offset(lo, 0x7E0010)


def test_snes_backend(snes_selftest, tmp_path):
    from PIL import Image
    import io
    e = platforms.Snes().open(str(snes_selftest))
    assert e.peek(0x7E0010, 1) == b"\x00" and e.screen() and e.peek(0x7E0010, 1) == b"\x00"   # no frame run
    e.frames(30)
    img = lambda x: Image.open(io.BytesIO(x.screen())).convert("RGB")
    assert img(e).size == (256, 224) and img(e).getpixel((100, 100)) == (0, 0, 255)
    # core options are applied: power-on RAM is zero (the core's default is random), so the counter is exact
    assert e.peek(0x7E0012, 1) == b"\x00" and 25 <= e.peek(0x7E0010, 1)[0] <= 30
    assert e.peek(0x7E0011, 1) == b"\x00" and e.peek(0x000011, 1) == b"\x00" and e.regs()["pc"].startswith("0080")
    assert e.peek(0x008000, 2) == b"\x78\xd8"                      # ROM through the mapping
    e.input(["a"])
    e.frames(5)
    assert img(e).getpixel((100, 100)) == (255, 0, 0) and e.peek(0x7E0011, 1) == b"\x80"
    st = str(tmp_path / "x.state")
    e.save_state(st)
    shot, count = e.screen(), e.peek(0x7E0010, 1)
    b = platforms.Snes().open(str(snes_selftest))                   # two games at once; state keeps the frame
    b.load_state(st)
    assert b.screen() == shot and b.peek(0x7E0010, 1) == count
    e.input([]); b.input([])
    e.frames(10); b.frames(10)
    assert e.screen() == b.screen() and e.peek(0x7E0010, 1) == b.peek(0x7E0010, 1)
    b.close()
    e.ram_search("new == old")
    e.frames(3)
    assert [x["addr"] for x in e.ram_search("new == old + 3")["results"]] == ["7e0010"]
    e.poke(0x7E0010, b"\x80")
    e.frames(1)
    assert e.peek(0x7E0010, 1) == b"\x81" and e.battery(0)[0] == 0x81 and len(e.battery(0)) == 8192
    assert e.peek(0x700000, 1) == b"\x81"                           # battery RAM where LoROM maps it
    e.close()


def test_snes_pipeline(snes_selftest):
    run("tools/intake.py", str(snes_selftest), "--slug", SNES_SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "snes", SNES_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "snes" and meta["model"] == "ntsc" and meta["title"] == "GAMEDB SELFTEST"
    meta["macros"] = {"TITLE": "w60"}
    meta["ram"] = {"joy": {"addr": "7E0012", "size": 1}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", SNES_SLUG]
    run(*P, "start", SNES_SLUG)
    run(*P, "do", "TITLE")
    assert "saved" in run(*P, "checkpoint", "title", "after boot")
    run(*P, "do", "a+l:20,poke:7E0020=2A")
    assert "joy=128" in run(*P, "status")                           # exactly the A bit: RAM started at zero
    assert "2a" in run(*P, "peek", "7E0020", "1")
    run(*P, "snap", "held_a", "gameplay", "after A was held")
    assert "candidates" in run(*P, "find", "new == old")
    assert "early.sav" in run(*P, "export", "early", "frame counter in battery RAM", "--state")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", SNES_SLUG, "main", "--verify")
    run("tools/shoot.py", SNES_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "snes", SNES_SLUG, "shots", "main",
                                 "zz-selftest-snes_snes_na_gameplay_held_a.png")).convert("RGB")
    assert im.size == (256, 224) and im.getpixel((10, 10)) == (0, 0, 255)
    d = os.path.join(ROOT, "games", "snes", SNES_SLUG, "saves")
    assert os.path.getsize(os.path.join(d, "early.sav")) == 8192
    assert "Mesen-S" in open(os.path.join(d, "README.md")).read()
    g = emu.Game(SNES_SLUG)
    e, rest, _ = emu.start(g, "sav:early")
    assert e.peek(0x700000, 1)[0] == open(os.path.join(d, "early.sav"), "rb").read()[0] != 0
    e.close()


# ------------------------------------------------------------------ Master System (Genesis Plus GX libretro core)
SMS_SLUG = "zz-selftest-sms"


@pytest.fixture
def sms_selftest(tmp_path):
    if not os.path.exists(platforms.Sms.SO):
        pytest.skip("Genesis Plus GX core not built (sh tools/setup_emu.sh sms)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_sms_rom
    rom = tmp_path / "t.sms"
    rom.write_bytes(make_sms_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", SMS_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/sms", "work/shots/sms", "work/cache/sms", "work/intake/sms", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, SMS_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", SMS_SLUG + ".sms")):
        os.remove(os.path.join(ROOT, "rom", SMS_SLUG + ".sms"))


def test_sms_header_and_cheats():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_sms_rom
    S = platforms.Sms
    rom = make_sms_rom.build()
    h = S.identify(rom)
    assert h["platform"] == "sms" and h["model"] == "ntsc" and h["region"] == "Export"
    assert h["header_checksum_ok"] and h["product_code"] == "12345" and h["version"] == 1 and h["rom_kib"] == 64
    jp = bytearray(rom)
    jp[0x7FFF] = 0x3E
    h2 = S.identify(bytes(jp))
    assert h2["region"] == "Japan" and h2["model"] == "ntsc-j" and h2["header_checksum_ok"]
    bad = bytearray(rom)
    bad[0x100] ^= 1
    assert not S.identify(bytes(bad))["header_checksum_ok"]
    assert S.identify(bytes(0x8000)) == {"header": False, "rom_kib": 32, "ram_kib": 32, "battery": h["battery"],
                                         "platform": "sms", "model": "ntsc"}     # most Japanese cartridges
    gg = bytearray(rom)
    gg[0x7FFF] = 0x6E
    with pytest.raises(SystemExit):
        S.identify(bytes(gg))                                       # Game Gear: not set up
    assert platforms.by_extension("x/GAME.SMS")[0] == "sms"
    assert S.gameshark("00C0-2509") == (None, 0xC025, 0x09)         # Pro Action Replay
    assert S.game_genie("3A7-6DF-E66") == platforms.GameBoy.game_genie("3A7-6DF-E66")
    small = bytearray(0x8000)                                       # no paging: the address is the offset
    assert S.game_genie("3A7-6D8") == (0x776D, 0x3A, None)
    assert S.apply_game_genie(small, "3A7-6D8") == [0x776D] and small[0x776D] == 0x3A
    paged = bytearray(0x10000)
    addr, value, cmp_ = S.game_genie("3A7-6DF-E66")
    for o in range(addr & 0x3FFF, len(paged), 0x4000):
        paged[o] = cmp_
    paged[(addr & 0x3FFF) + 0x4000] = 0                             # page 1 holds something else
    offs = S.apply_game_genie(paged, "3A7-6DF-E66")
    assert offs == [o for o in range(addr & 0x3FFF, 0x10000, 0x4000) if o != (addr & 0x3FFF) + 0x4000]
    assert all(paged[o] == value for o in offs)
    with pytest.raises(ValueError):
        S.apply_game_genie(bytearray(0x10000), "3A7-6DF")            # paged game, no compare byte


def test_sms_backend(sms_selftest, tmp_path):
    from PIL import Image
    import io
    e = platforms.Sms().open(str(sms_selftest))
    e.frames(30)
    img = lambda x: Image.open(io.BytesIO(x.screen())).convert("RGB")
    assert img(e).size == (256, 192) and img(e).getpixel((100, 100)) == (0, 0, 255)
    assert 25 <= e.peek(0xC010, 1)[0] <= 30 and e.peek(0xC012, 1) == b"\x00" and e.peek(0xC100, 1) == b"\x00"
    assert e.peek(0x0000, 3) == b"\xc3\x80\x00" and 0x80 <= int(e.regs()["pc"], 16) < 0x100
    e.input(["b1"])
    e.frames(5)
    assert img(e).getpixel((100, 100)) == (255, 0, 0) and e.peek(0xC011, 1) == b"\x10"
    e.input(["pause"]); e.frames(3); e.input([]); e.frames(3)
    assert e.peek(0xC013, 1) == b"\x01"                             # Pause is the NMI
    st = str(tmp_path / "x.state")
    e.save_state(st)
    shot, count = e.screen(), e.peek(0xC010, 1)
    b = platforms.Sms().open(str(sms_selftest))                     # two games at once; state keeps the frame
    b.load_state(st)
    assert b.screen() == shot and b.peek(0xC010, 1) == count
    assert b.battery(0) == e.battery(0) and b.battery(0)[0] == count[0]    # the state carries cartridge RAM
    e.frames(10); b.frames(10)
    assert e.screen() == b.screen() and e.peek(0xC010, 1) == b.peek(0xC010, 1)
    b.close()
    e.ram_search("new == old")
    e.frames(3)
    assert [x["addr"] for x in e.ram_search("new == old + 3")["results"]] == ["c010"]
    e.poke(0xC010, b"\x80")
    e.frames(1)
    assert e.peek(0xC010, 1) == b"\x81" and e.peek(0x8000, 1) == b"\x81"   # cartridge RAM mapped at 8000
    assert e.battery(0)[0] == 0x81 and len(e.battery(0)) == 0x8000
    with pytest.raises(ValueError):
        e.poke(0x0100, b"\x00")                                     # ROM
    sav = tmp_path / "x.sav"
    sav.write_bytes(e.battery(0))
    e.close()
    j = platforms.Sms().open(str(sms_selftest), model="ntsc-j", sav=str(sav))
    assert j.peek(0xC100, 1) == b"\xf0" and j.battery(0)[0] == 0x81    # Japanese console: RAM starts at F0
    j.close()


def test_sms_pipeline(sms_selftest):
    run("tools/intake.py", str(sms_selftest), "--slug", SMS_SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "sms", SMS_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "sms" and meta["model"] == "ntsc"
    meta["macros"] = {"TITLE": "w60"}
    meta["ram"] = {"b1": {"addr": "C012", "size": 1}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", SMS_SLUG]
    run(*P, "start", SMS_SLUG)
    run(*P, "do", "TITLE")
    assert "saved" in run(*P, "checkpoint", "title", "after boot")
    run(*P, "do", "b1+right:20,poke:C020=2A")
    assert "b1=16" in run(*P, "status")                             # the sticky button-1 byte
    assert "2a" in run(*P, "peek", "C020", "1")
    run(*P, "snap", "held_b1", "gameplay", "after button 1 was held")
    assert "candidates" in run(*P, "find", "new == old")
    assert "early.sav" in run(*P, "export", "early", "frame counter in cartridge RAM", "--state")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", SMS_SLUG, "main", "--verify")
    run("tools/shoot.py", SMS_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "sms", SMS_SLUG, "shots", "main",
                                 "zz-selftest-sms_sms_na_gameplay_held_b1.png")).convert("RGB")
    assert im.size == (256, 192) and im.getpixel((10, 10)) == (0, 0, 255)
    d = os.path.join(ROOT, "games", "sms", SMS_SLUG, "saves")
    assert os.path.getsize(os.path.join(d, "early.sav")) == 0x8000
    assert "Genesis Plus GX" in open(os.path.join(d, "README.md")).read()
    g = emu.Game(SMS_SLUG)
    e, rest, _ = emu.start(g, "sav:early")
    assert e._sram()[0] == open(os.path.join(d, "early.sav"), "rb").read()[0] != 0
    e.close()


# ------------------------------------------------------------------ Mega Drive / Genesis (Genesis Plus GX core)
MD_SLUG = "zz-selftest-md"


@pytest.fixture
def md_selftest(tmp_path):
    if not os.path.exists(platforms.MegaDrive.SO):
        pytest.skip("Genesis Plus GX core not built (sh tools/setup_emu.sh md)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_md_rom
    rom = tmp_path / "t.md"
    rom.write_bytes(make_md_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", MD_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/md", "work/shots/md", "work/cache/md", "work/intake/md", "work/play", "work/roms"):
        shutil.rmtree(os.path.join(ROOT, sub, MD_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", MD_SLUG + ".md")):
        os.remove(os.path.join(ROOT, "rom", MD_SLUG + ".md"))


def test_md_header_and_cheats():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_md_rom
    M = platforms.MegaDrive
    rom = make_md_rom.build()
    h = M.identify(rom)
    assert h["platform"] == "md" and h["model"] == "ntsc" and h["region"] == "Japan, North America, Europe"
    assert h["header_checksum_ok"] and h["product_code"] == "GM 12345678-01" and h["rom_kib"] == 128
    assert h["header_title"] == "GAMEDB SELFTEST" and not h["six_button"] and "200001-203FFF" in h["battery"]
    for reg, region, model in ((b"J  ", "Japan", "ntsc-j"), (b"E  ", "Europe", "pal"), (b"4  ", "North America", "ntsc"),
                               (b"9  ", "Japan, Europe", "ntsc-j")):
        r = bytearray(rom)
        r[0x1F0:0x1F3] = reg
        assert (M.identify(bytes(r))["region"], M.identify(bytes(r))["model"]) == (region, model)
    bad = bytearray(rom)
    bad[0x300] ^= 1
    assert not M.identify(bytes(bad))["header_checksum_ok"]
    assert M.identify(bytes(0x8000))["header"] is False
    with pytest.raises(SystemExit):
        M.identify(bytes(8) + b"\xaa\xbb" + bytes(0x4200 - 10))          # interleaved .smd dump
    assert platforms.by_extension("x/GAME.MD")[0] == "md" and platforms.by_extension("x/g.gen")[0] == "md"
    assert platforms.by_extension("x/g.bin")[0] == "md"
    assert M.gameshark("FF0200:1234") == (None, 0xFF0200, b"\x12\x34")     # even address: the word
    assert M.gameshark("FF0301:0056") == (None, 0xFF0301, b"\x56")         # odd address: the byte
    with pytest.raises(ValueError):
        M.gameshark("FF0301:1234")
    # Game Genie: same decoding as the core (checked against retro_cheat_set on the test ROM)
    assert M.game_genie("RFAA-A6VR") == (0x402E, 0x4E71, None)
    assert M.game_genie("BBCA-ABCD") == (0x4442, 0x8008, None)
    r = bytearray(rom)
    assert M.apply_game_genie(r, "RFAA-A6VR") == [0x402E] and r[0x402E:0x4030] == b"\x4e\x71"
    with pytest.raises(ValueError):
        M.game_genie("RFAA-A6VI")                                   # I is not a Game Genie letter


def test_md_backend(md_selftest, tmp_path):
    from PIL import Image
    import io
    M = platforms.MegaDrive
    e = M().open(str(md_selftest))
    e.frames(30)
    img = lambda x: Image.open(io.BytesIO(x.screen())).convert("RGB")
    assert img(e).size == (320, 224) and img(e).getpixel((100, 100)) == (0, 0, 238)
    assert 25 <= e.peek(0xFF0010, 1)[0] <= 30 and e.peek(0xFF0012, 1) == b"\x00"
    assert e.peek(0, 8) == bytes.fromhex("00fffe0000000200") and e.peek(0x10000, 4) == b"PG2!"
    assert 0x200 <= int(e.regs()["pc"], 16) < 0x300 and len(e.regs()["pc"]) == 6
    e.input(["a"])
    e.frames(5)
    assert img(e).getpixel((100, 100)) == (238, 0, 0) and e.peek(0xFF0011, 1) == b"\x01"
    for key, bit in (("start", 2), ("b", 4), ("c", 8), ("up", 0x10), ("down", 0x20), ("left", 0x40), ("right", 0x80)):
        e.input([key])
        e.frames(2)
        assert e.peek(0xFF0011, 1)[0] == bit, key
    e.input([])
    e.frames(2)
    assert e.peek(0xFF0011, 2) == b"\x00\xff"
    with pytest.raises(ValueError):
        e.peek(0xC00004, 1)                                         # VDP: never read by peek (side effects)
    st = str(tmp_path / "x.state")
    e.save_state(st)
    shot, count = e.screen(), e.peek(0xFF0010, 1)
    b = M().open(str(md_selftest))                                  # two games at once; state keeps the frame
    b.load_state(st)
    assert b.screen() == shot and b.peek(0xFF0010, 1) == count
    assert b.battery(0) == e.battery(0) and b.battery(0)[1] == count[0]    # the state carries cartridge RAM
    e.frames(10); b.frames(10)
    assert e.screen() == b.screen() and e.peek(0xFF0010, 1) == b.peek(0xFF0010, 1)
    b.close()
    with pytest.raises(SystemExit):
        platforms.Sms().open(str(md_selftest)).load_state(st)      # another platform's state: refused
    e.ram_search("new == old")
    e.frames(3)
    assert [x["addr"] for x in e.ram_search("new == old + 3")["results"]] == ["ff0010"]
    e.poke(0xFF0010, b"\x80")
    e.frames(1)
    assert e.peek(0xFF0010, 1) == b"\x81" and e.peek(0x200001, 1) == b"\x81"   # cartridge RAM mapped at 200000
    assert e.battery(0)[1] == 0x81 and len(e.battery(0)) == 0x10000 and e.battery(0)[2] == 0xFF
    e.poke(0xFF0100, b"\x12\x34")
    e.ram_search_reset()
    e.poke(0xFF0100, b"\x12\x35")
    assert "ff0100" in [x["addr"] for x in e.ram_search("new == old + 1", wide=True)["results"]]   # big-endian
    e.poke(0xA00010, b"\x56")
    assert e.peek(0xA02010, 1) == b"\x56"                           # Z80 RAM, mirrored
    with pytest.raises(ValueError):
        e.poke(0x000200, b"\x00")                                   # ROM
    sav = tmp_path / "x.sav"
    sav.write_bytes(e.battery(0))
    e.close()
    j = M().open(str(md_selftest), model="pal", sav=str(sav))
    assert j.battery(0)[1] == 0x81
    j.frames(50)
    assert 45 <= j.peek(0xFF0010, 1)[0] <= 50                      # the counter starts again; the save is there
    j.close()


def test_md_pipeline(md_selftest):
    run("tools/intake.py", str(md_selftest), "--slug", MD_SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "md", MD_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "md" and meta["model"] == "ntsc" and meta["header"]["product_code"] == "GM 12345678-01"
    meta["macros"] = {"TITLE": "w60"}
    meta["ram"] = {"pad": {"addr": "FF0012", "size": 1}, "w": {"addr": "FF0040", "size": 2, "fmt": "hex"},
                   "n": {"addr": "FF0040", "size": 2}}
    meta["rom_variants"] = {"gg": {"gg": ["RFAA-A6VR"]}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", MD_SLUG]
    run(*P, "start", MD_SLUG)
    run(*P, "do", "TITLE")
    assert "saved" in run(*P, "checkpoint", "title", "after boot")
    run(*P, "do", "a+right:20,poke:FF0020=2A,gs:FF0030:1234,set:FF0040=4660:2")
    st = run(*P, "status")
    assert "pad=129" in st                                          # the sticky pad byte: A and right
    assert "w=$1234" in st and "n=4660" in st                       # 68000: big-endian by default
    assert "2a" in run(*P, "peek", "FF0020", "1")
    assert "12 34" in run(*P, "peek", "FF0030", "2")
    run(*P, "snap", "held_a", "gameplay", "after button A was held")
    assert "candidates" in run(*P, "find", "new == old")
    assert "early.sav" in run(*P, "export", "early", "frame counter in cartridge RAM", "--state")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", MD_SLUG, "main", "--verify")
    run("tools/shoot.py", MD_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "md", MD_SLUG, "shots", "main",
                                 "zz-selftest-md_md_na_gameplay_held_a.png")).convert("RGB")
    assert im.size == (320, 224) and im.getpixel((10, 10)) == (0, 0, 238)
    d = os.path.join(ROOT, "games", "md", MD_SLUG, "saves")
    assert os.path.getsize(os.path.join(d, "early.sav")) == 0x10000
    assert "Genesis Plus GX" in open(os.path.join(d, "README.md")).read()
    g = emu.Game(MD_SLUG)
    e, rest, _ = emu.start(g, "sav:early")
    assert e._sram()[1] == open(os.path.join(d, "early.sav"), "rb").read()[1] != 0xFF
    e.close()
    e, rest, _ = emu.start(g, "rom:gg")
    assert e.peek(0x402E, 2) == b"\x4e\x71"
    e.close()


# ------------------------------------------------------------------ DOS (DOSBox Pure libretro core)
DOS_SLUG = "zz-selftest-dos"
DOS_BOOT = "w120,enter,w60"         # start menu (one program: KEYS.COM), Enter runs it


@pytest.fixture
def dos_selftest(tmp_path):
    if not os.path.exists(platforms.Dos.SO):
        pytest.skip("DOSBox Pure core not built (sh tools/setup_emu.sh dos)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_dos_zip
    rom = tmp_path / "t.zip"
    rom.write_bytes(make_dos_zip.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", DOS_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/dos", "work/shots/dos", "work/cache/dos", "work/intake/dos", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, DOS_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", DOS_SLUG + ".zip")):
        os.remove(os.path.join(ROOT, "rom", DOS_SLUG + ".zip"))


def _dos_boot(rom):
    e = platforms.Dos().open(str(rom))
    e.frames(120)
    e.input(["enter"]); e.frames(4); e.input([]); e.frames(60)
    return e


def test_dos_identify():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_dos_zip
    h = platforms.Dos.identify(make_dos_zip.build())
    assert h["platform"] == "dos" and h["programs"] == ["KEYS.COM"] and h["model"] == "svga-7800"
    assert platforms.by_extension("x/GAME.ZIP")[0] == "dos"
    assert {"a", "1", "f10", "enter", "esc", "kp8", "shift", "mouse1"} <= platforms.Dos.keys


def test_dos_backend(dos_selftest, tmp_path):
    e = _dos_boot(dos_selftest)
    assert e.peek(0x449, 1) == b"\x03"                              # BIOS data area: 80x25 text mode
    assert e.peek(0x417, 1) == b"\x00" and ":" in e.regs()["pc"]
    blank = e.screen()
    e.input(["shift"]); e.frames(6)
    assert e.peek(0x417, 1) == b"\x02"                              # left shift held, seen by the BIOS
    e.input([]); e.frames(6)
    assert e.peek(0x417, 1) == b"\x00"
    e.type_text("Hi!")
    typed = e.screen()
    assert typed != blank
    st = str(tmp_path / "x.state")
    e.save_state(st)
    ticks = e.peek(0x46C, 4)
    e.input(["x"]); e.frames(4); e.input([]); e.frames(20)
    assert e.screen() != typed and e.peek(0x46C, 4) != ticks
    e.poke(0x4F0, b"\x5a")                                          # inter-application area: free RAM
    assert e.peek(0x4F0, 1) == b"\x5a"
    e.load_state(st)
    assert e.screen() == typed and e.peek(0x46C, 4) == ticks and e.peek(0x4F0, 1) == b"\x00"
    e.close()


def test_dos_same_route_same_frames(dos_selftest, tmp_path):
    """The emulated clock and timing do not depend on the host: two power-ons give the same pictures and the
    same BIOS ticks, and a run continued after save_state equals one loaded from that state."""
    st = str(tmp_path / "x.state")

    def play(e):
        e.type_text("abc")
        e.frames(33)
        return e.screen(), e.peek(0x46C, 4), e.peek(0x400, 0x100)

    a, b = _dos_boot(dos_selftest), _dos_boot(dos_selftest)
    assert a.screen() == b.screen() and a.peek(0x46C, 4) == b.peek(0x46C, 4)
    assert play(a) == play(b)
    a.save_state(st)
    b.close()
    c = platforms.Dos().open(str(dos_selftest))
    c.frames(5)
    c.load_state(st)
    assert c.screen() == a.screen()
    assert play(a) == play(c)
    a.close()
    c.close()


def test_dos_state_carries_written_files(dos_selftest, tmp_path):
    """A savestate holds the machine, not the disk: the backend stores the files the game wrote with the state
    and puts them back on load (in the same machine and in a fresh one), and they export as the save."""
    before, after = str(tmp_path / "before.state"), str(tmp_path / "after.state")
    e = _dos_boot(dos_selftest)
    e.save_state(before)
    assert e.battery(0) == b""
    e.input(["w"]); e.frames(6); e.input([]); e.frames(30)             # KEYS.COM creates S.DAT
    assert list(platforms.Dos._files(e.battery(0))) == ["S.DAT"]
    e.save_state(after)
    shot = e.screen()
    # the launch stored with a state ends where the program started: it must not repeat the route's writes
    assert e._log is None and not any(k == "i" and "w" in v for k, v in e._launch)
    e.load_state(before)                                                # back to before the save: file gone
    assert e.battery(0) == b""
    e.load_state(after)
    assert list(platforms.Dos._files(e.battery(0))) == ["S.DAT"] and e.screen() == shot
    sav = tmp_path / "x.sav"
    sav.write_bytes(e.battery(0))
    e.close()
    f = platforms.Dos().open(str(dos_selftest))                         # fresh machine, nothing written
    f.load_state(after)
    assert list(platforms.Dos._files(f.battery(0))) == ["S.DAT"] and f.screen() == shot
    f.close()
    g = platforms.Dos().open(str(dos_selftest), sav=str(sav))           # power on with the exported save
    g.frames(30)
    assert list(platforms.Dos._files(g.battery(0))) == ["S.DAT"]
    g.close()


def test_dos_state_carries_writes_to_open_file(tmp_path):
    """A game that keeps its save file open (Wizardry I-III loaders): writes through the open handle reach the
    state's files at once, not only when the file is closed (core patch: GamedbMarkWritten)."""
    if not os.path.exists(platforms.Dos.SO):
        pytest.skip("DOSBox Pure core not built (sh tools/setup_emu.sh dos)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_dos_zip
    rom = tmp_path / "h.zip"
    rom.write_bytes(make_dos_zip.build_hold())
    st1, st2 = str(tmp_path / "1.state"), str(tmp_path / "2.state")
    e = platforms.Dos().open(str(rom))
    e.frames(120)
    e.input(["x"]); e.frames(4); e.input([]); e.frames(30)
    e.save_state(st1)
    assert platforms.Dos._files(e.battery(0)).get("D.DAT") == b"x......."
    e.input(["y"]); e.frames(4); e.input([]); e.frames(30)          # same handle, already marked once
    e.save_state(st2)
    assert platforms.Dos._files(e.battery(0)).get("D.DAT") == b"xy......"
    e.close()
    f = platforms.Dos().open(str(rom))                                  # fresh machine
    f.frames(5)
    f.load_state(st1)
    assert platforms.Dos._files(f.battery(0)).get("D.DAT") == b"x......."
    f.load_state(st2)
    assert platforms.Dos._files(f.battery(0)).get("D.DAT") == b"xy......"
    f.close()


def test_dos_start_menu_states(tmp_path):
    """Two programs in the ZIP: the core shows its start menu and makes no states there. A state taken in the
    menu is an input log; one taken in the program loads into a machine that is still in the menu (a new
    process loading a cached checkpoint) and continues exactly like the run that made it."""
    if not os.path.exists(platforms.Dos.SO):
        pytest.skip("DOSBox Pure core not built (sh tools/setup_emu.sh dos)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_dos_zip
    rom = tmp_path / "menu.zip"
    rom.write_bytes(make_dos_zip.build(menu=True))
    menu, prog = str(tmp_path / "menu.state"), str(tmp_path / "prog.state")

    def play(e):
        e.type_text("abc")
        e.frames(33)
        return e.screen(), e.peek(0x46C, 4)

    a = platforms.Dos().open(str(rom))
    a.frames(120)
    assert not a.c.L.retro_gamedb_running()                             # start menu: EXIT.COM, KEYS.COM
    a.save_state(menu)
    assert open(menu, "rb").read().startswith(platforms.Dos.BOOTLOG)
    a.input(["down"]); a.frames(8); a.input([]); a.frames(40)
    a.input(["enter"]); a.frames(8); a.input([]); a.frames(100)
    assert a.c.L.retro_gamedb_running() and a._log is None
    a.save_state(prog)
    assert open(prog, "rb").read().startswith(platforms.Dos.STATE)
    shot, want = a.screen(), play(a)
    for pre in (0, 3, 50):                                              # fresh, warming up, sitting in the menu
        b = platforms.Dos().open(str(rom))
        b.frames(pre)
        b.load_state(prog)
        assert b.screen() == shot and play(b) == want, pre
        b.close()
    a.load_state(menu)                                                  # back to the menu by replay
    assert not a.c.L.retro_gamedb_running() and a._ran == 120
    a.input(["down"]); a.frames(8); a.input([]); a.frames(40)
    a.input(["enter"]); a.frames(8); a.input([]); a.frames(100)
    assert a.screen() == shot and play(a) == want
    a.close()


def test_dos_text_screen_and_change_token(dos_selftest):
    e = _dos_boot(dos_selftest)
    e.type_text("Hi")
    lines = e.text()
    assert len(lines) == 25 and "H" in lines[0] and "i" in lines[0] and lines[0] == lines[0].rstrip()
    g = type("G", (), {"settle_limit": 300})()
    e.freezes = []
    e.input(["x"])
    ran = emu.changed(e, g, after=5)                                    # the key shows up: the picture changes
    e.input([])
    assert 5 < ran < 60 and "x" in e.text()[0]
    e.close()


def test_dos_pipeline(dos_selftest):
    run("tools/intake.py", str(dos_selftest), "--slug", DOS_SLUG, "--region", "na", "--probe", "150")
    gj = os.path.join(ROOT, "games", "dos", DOS_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "dos" and meta["model"] == "svga-7800" and meta["rom"].endswith(".zip")
    meta["macros"] = {"BOOT": DOS_BOOT}
    meta["ram"] = {"shift": {"addr": "0417", "size": 1}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", DOS_SLUG]
    run(*P, "start", DOS_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "prompt", "KEYS.COM waiting for a key")
    run(*P, "do", "type:Go 1,f,1,w20")
    assert "shift=0" in run(*P, "status")
    route = run(*P, "route")
    # a bad token after a good one: `do` fails and rolls back, so the press of x is neither in the machine nor
    # in the route (it was both missing from the route and in the machine before: Wizardry III, 2026-11-19);
    # the verify below would see the extra key in the snaps
    r = subprocess.run([sys.executable] + P + ["do", "x,w30!"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode != 0 and "unknown token" in (r.stdout + r.stderr)
    assert run(*P, "route") == route
    run(*P, "do", "w,w30")                                              # KEYS.COM writes S.DAT: a save
    assert run(*P, "route").startswith("@prompt,")
    run(*P, "export", "s1", "after w")
    row = [l for l in open(os.path.join(ROOT, "games", "dos", DOS_SLUG, "saves", "README.md")) if l.startswith("| s1 |")]
    assert "@prompt" not in row[0] and "BOOT" in row[0]                 # the route from power-on, macros kept
    run(*P, "snap", "typed", "gameplay", "keys typed, tick letters between them")
    assert "G" in run(*P, "text").splitlines()[0]                       # the screen as text
    run(*P, "snap", "typed_again", "gameplay", "the same frame a second time")
    run(*P, "snap", "typed_third", "gameplay", "x" * 90)
    run(*P, "stop")
    out = run("tools/shoot.py", DOS_SLUG, "main", "--verify")
    assert "3/3 reproduce" in out and "check: identical pictures: typed, typed_again, typed_third" in out
    assert "check: caption has 90 characters (limit 80): typed_third" in out
    r = subprocess.run([sys.executable, "tools/shoot.py", DOS_SLUG, "main", "--publish-only"], cwd=ROOT,
                       capture_output=True, text=True)
    assert r.returncode == 4 and "not published" in r.stdout            # identical pictures are refused
    assert "removed typed_third" in run("tools/play.py", "unsnap", "typed_third", "--game", "dos/" + DOS_SLUG)
    work = os.path.join(ROOT, "work", "shots", "dos", DOS_SLUG, "main")
    lines = [l for l in open(os.path.join(work, "shots.txt")).read().splitlines() if not l.startswith("typed_again")]
    open(os.path.join(work, "shots.txt"), "w").write("\n".join(lines) + "\n")
    assert "pruned 1: typed_again" in run("tools/shoot.py", DOS_SLUG, "main", "--prune")
    assert not [f for f in os.listdir(work) if "typed_again" in f or "typed_third" in f]
    out = run("tools/shoot.py", DOS_SLUG, "main", "--publish-only")
    assert "published" in out and "lenses: 1 shots: systems.md uses 0" in out    # the template documents
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "dos", DOS_SLUG, "shots", "main",
                                 "zz-selftest-dos_dos_na_gameplay_typed.png")).convert("RGB")
    assert im.size == (640, 400) and im.crop((0, 0, 200, 16)).getextrema()[0][1] > 100


# ------------------------------------------------------------------ Apple II (AppleWin libretro core)
A2_SLUG = "zz-selftest-apple2"
A2_DOS33 = os.path.join(ROOT, "tools", "applewin", "bin", "DOS 3.3 System Master - 680-0210-A.dsk")


def _a2_zip(path):
    """Two sides: an empty disk first (does not boot), the test program second."""
    import zipfile
    sys.path.insert(0, os.path.dirname(__file__))
    import make_apple2_disk
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("Side A.dsk", bytes(143360))
        z.writestr("Side B.dsk", make_apple2_disk.build())
    return path


@pytest.fixture
def a2_selftest(tmp_path):
    if not os.path.exists(platforms.Apple2.SO):
        pytest.skip("AppleWin core not built (sh tools/setup_emu.sh apple2)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_apple2_disk
    rom = tmp_path / "t.dsk"
    rom.write_bytes(make_apple2_disk.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", A2_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/apple2", "work/shots/apple2", "work/cache/apple2", "work/intake/apple2", "work/play",
                "work/preview/apple2", "work/cachecheck/apple2"):
        shutil.rmtree(os.path.join(ROOT, sub, A2_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", A2_SLUG + ".zip")):
        os.remove(os.path.join(ROOT, "rom", A2_SLUG + ".zip"))


def _a2_row(e, row=0):
    """A text row as ASCII (screen codes: high bit set = normal video)."""
    return bytes(c & 0x7F for c in e.peek(0x400 + (row % 8) * 0x80 + (row // 8) * 0x28, 40)).decode().rstrip()


def test_apple2_identify(tmp_path):
    sys.path.insert(0, os.path.dirname(__file__))
    import make_apple2_disk, make_dos_zip
    h = platforms.Apple2.identify(make_apple2_disk.build())
    assert h["platform"] == "apple2" and h["model"] == "iie" and "140 KiB" in h["disks"][0]["kind"]
    z = _a2_zip(str(tmp_path / "two.zip"))
    h = platforms.Apple2.identify(open(z, "rb").read())
    assert [d["name"] for d in h["disks"]] == ["Side A.dsk", "Side B.dsk"] and len(h["disks"][1]["sha1"]) == 40
    assert platforms.by_extension(z)[0] == "apple2"                      # a ZIP of disk images
    d = tmp_path / "dos.zip"
    d.write_bytes(make_dos_zip.build())
    assert platforms.by_extension(str(d))[0] == "dos"                    # any other ZIP
    assert platforms.by_extension("x/GAME.WOZ")[0] == "apple2" and platforms.by_extension("x/g.po")[0] == "apple2"
    assert {"a", "1", "enter", "esc", "left", "ctrl", "shift", "openapple", "joyup", "f"} <= platforms.Apple2.keys
    assert "f1" not in platforms.Apple2.keys


def test_apple2_backend(a2_selftest, tmp_path):
    e = platforms.Apple2().open(str(a2_selftest))
    e.frames(120)
    assert e.image().size == (560, 384) and _a2_row(e) == "" and e.regs()["pc"].startswith("08")
    assert e.peek(0xFBB3, 1) == b"\x06" and e.peek(0xFBC0, 1) == b"\xe0"    # machine ID bytes in ROM: enhanced //e
    for keys in (["h"], ["shift", "i"], ["1"], ["shift", "1"]):
        e.input(keys); e.frames(8); e.input([]); e.frames(20)
    assert _a2_row(e)[1::2] == "Hi1!"                                    # every second character is a timing letter
    e.type_text("Ab, 2+2=4")
    assert _a2_row(e)[1::2] == "Hi1!Ab, 2+2=4"
    assert e.text()[0][1::2] == "Hi1!Ab, 2+2=4" and len(e.text()) == 24    # the text page as text (play.py text)
    typed = e.screen()
    st = str(tmp_path / "x.state")
    e.save_state(st)
    e.input(["x"]); e.frames(8); e.input([]); e.frames(20)
    assert e.screen() != typed
    e.poke(0x300, b"\x5a\xa5")
    assert e.peek(0x300, 2) == b"\x5a\xa5" and e.peek(0x300, 2, bank=0) == b"\x5a\xa5"
    with pytest.raises(ValueError):
        e.poke(0xF800, b"\x00")                                          # ROM
    e.poke(0x10300, b"\x77")                                             # auxiliary memory
    assert e.peek(0x10300, 1) == b"\x77" and e.peek(0x300, 1, bank=1) == b"\x77" and e.peek(0x300, 1) == b"\x5a"
    e.poke(0x2C010, b"\x42")                                             # language card RAM behind the ROM
    assert e.peek(0x2C010, 1) == b"\x42" and e.peek(0xD010, 1) != b"\x42" and e.peek(0x20300, 2) == b"\x5a\xa5"
    e.poke(0x20301, b"\x11")                                             # main store, page mapped right now
    assert e.peek(0x300, 2) == b"\x5a\x11"
    e.frames(2)
    assert e.peek(0x300, 2) == b"\x5a\x11" and e.peek(0x2C010, 1) == b"\x42"
    e.load_state(st)
    assert e.screen() == typed and e.peek(0x300, 2) != b"\x5a\xa5"
    assert e.ram_search("new == old")["count"] == 0xC000 + 0x10000 + 0x4000   # mapped 48K, aux 64K, language card
    e.close()
    with pytest.raises(SystemExit, match="unknown Apple II model"):
        platforms.Apple2().open(str(a2_selftest), model="iigs")
    m = platforms.Apple2().open(str(a2_selftest), model="iiplus-green-joy")
    m.frames(120)
    assert m.peek(0xFBB3, 1) == b"\xea"                                  # machine ID byte: II Plus
    m.close()


def test_apple2_same_route_same_frames(a2_selftest, tmp_path):
    """Nothing depends on the host: two power-ons give the same pictures and memory, and a run continued after
    save_state equals one loaded from that state into a machine that has not run yet (the test program prints a
    letter that depends on the exact cycle a key arrives)."""
    st = str(tmp_path / "x.state")

    def boot():
        e = platforms.Apple2().open(str(a2_selftest))
        e.frames(120)
        return e

    def play(e):
        for k, w in zip("gamedb", (3, 17, 5, 29, 11, 7)):
            e.input([k]); e.frames(3); e.input([]); e.frames(w)
        return e.screen(), e.peek(0, 0xC000)

    a, b = boot(), boot()
    assert a.screen() == b.screen() and a.peek(0, 0xC000) == b.peek(0, 0xC000)
    assert play(a) == play(b)
    a.save_state(st)
    b.close()
    c = platforms.Apple2().open(str(a2_selftest))
    c.load_state(st)
    assert c.screen() == a.screen()
    assert play(a) == play(c)
    a.close()
    c.close()


def test_apple2_disk_swap(a2_selftest, tmp_path):
    z = _a2_zip(str(tmp_path / "two.zip"))
    e = platforms.Apple2().open(z)
    assert e.disks == ["Side A.dsk", "Side B.dsk"] and e.drives[:2] == ["Side A.dsk", None]
    e.frames(200)
    assert not e.regs()["pc"].startswith("08") and _a2_row(e, 2)[:1] == "*"     # no boot code: the monitor
    st = str(tmp_path / "a.state")
    e.save_state(st)
    e.disk(2)
    e.type_text("6")                                                     # monitor prompt: 6 Ctrl-P = boot slot 6
    e.input(["ctrl", "p"]); e.frames(8); e.input([]); e.frames(8)
    e.type_text("\n")
    e.frames(200)
    assert e.drives[:2] == ["Side B.dsk", None] and e.regs()["pc"].startswith("08")
    e.disk(1, drive=2)
    assert e.drives[:2] == ["Side B.dsk", "Side A.dsk"]
    e.disk(1)                                                            # a disk is in one drive at a time
    assert e.drives[:2] == ["Side A.dsk", None]
    with pytest.raises(ValueError):
        e.disk(3)
    e.load_state(st)                                                     # the state knows which disk was in
    assert e.drives[:2] == ["Side A.dsk", None]
    import zipfile
    extra = str(tmp_path / "extra.sav")                                  # a save with a disk of another name
    with zipfile.ZipFile(extra, "w") as zz:
        zz.writestr("T Transfer.dsk", bytes(143360))
    x = platforms.Apple2().open(z, sav=extra)
    assert x.disks == ["Side A.dsk", "Side B.dsk", "T Transfer.dsk"]     # an extra disk after the game's own
    x.disk(3, drive=2)
    assert x.drives[:2] == ["Side A.dsk", "T Transfer.dsk"] and x.battery(0) == b""
    x.close()
    e.frames(200)
    assert not e.regs()["pc"].startswith("08")
    e.close()


def test_apple2_state_carries_disk_writes(tmp_path):
    """Apple II games save by writing to the floppy. A savestate keeps the machine; the backend stores the
    changed parts of the disk images with it and puts them back on load. Uses the DOS 3.3 master that comes
    with the AppleWin source (never committed)."""
    if not os.path.exists(platforms.Apple2.SO) or not os.path.exists(A2_DOS33):
        pytest.skip("AppleWin core not built (sh tools/setup_emu.sh apple2)")
    import io, zipfile
    before, after = str(tmp_path / "before.state"), str(tmp_path / "after.state")

    def catalog(e):
        e.type_text("CATALOG\n")
        out = ""
        for _ in range(3):
            e.frames(200)
            out += "\n".join(_a2_row(e, r) for r in range(24))
            e.type_text(" ")                                             # next page
        e.frames(200)
        return out

    e = platforms.Apple2().open(A2_DOS33)
    e.frames(600)
    e.save_state(before)
    assert e.battery(0) == b""
    e.type_text('10 PRINT "HI"\nSAVE GAMEDB\n')
    e.frames(400)
    sav = e.battery(0)
    assert zipfile.ZipFile(io.BytesIO(sav)).namelist() == ["disk.dsk"]
    e.save_state(after)
    assert os.path.getsize(after) < 200000                              # changed blocks only, not the image
    assert "GAMEDB" in catalog(e)
    e.load_state(before)                                                # back to before the save
    assert e.battery(0) == b"" and "GAMEDB" not in catalog(e)
    e.close()
    f = platforms.Apple2().open(A2_DOS33)                               # fresh machine, pristine disk
    f.load_state(after)
    assert f.battery(0) == sav and "GAMEDB" in catalog(f)
    f.close()
    (tmp_path / "x.sav").write_bytes(sav)
    g = platforms.Apple2().open(A2_DOS33, sav=str(tmp_path / "x.sav"))  # power on with the exported save
    g.frames(600)
    assert "GAMEDB" in catalog(g)
    g.close()


def test_apple2_write_protect(tmp_path):
    """Model wpN: disk N is write-protected, also after a savestate load (boot disks that check it: Wizardry)."""
    if not os.path.exists(platforms.Apple2.SO) or not os.path.exists(A2_DOS33):
        pytest.skip("AppleWin core not built (sh tools/setup_emu.sh apple2)")
    st = str(tmp_path / "x.state")
    e = platforms.Apple2().open(A2_DOS33, model="iie-wp1")
    e.frames(600)
    e.save_state(st)
    for again in (False, True):
        if again:
            e.load_state(st)
        e.type_text('10 PRINT "HI"\nSAVE GAMEDB\n')
        e.frames(400)
        assert "WRITE PROTECTED" in "\n".join(_a2_row(e, r) for r in range(24)) and e.battery(0) == b""
    e.close()


def test_apple2_colour_after_state_load(tmp_path):
    """Colour pictures drawn after a state load equal those of the run that made the state (the core rebuilt
    its colour tables on a load with leftover filter memory: some colours were off by 1; found with Might and
    Magic, 2026-11-18)."""
    if not os.path.exists(platforms.Apple2.SO) or not os.path.exists(A2_DOS33):
        pytest.skip("AppleWin core not built (sh tools/setup_emu.sh apple2)")
    st = str(tmp_path / "x.state")
    a = platforms.Apple2().open(A2_DOS33)
    a.frames(600)
    a.save_state(st)
    b = platforms.Apple2().open(A2_DOS33)
    b.load_state(st)
    for e in (a, b):
        e.type_text("HGR:FOR C=1 TO 7:HCOLOR=C:HPLOT C*30,0 TO C*30+60,150:NEXT\n")
        e.frames(200)
    im = a.image().convert("RGB")
    assert len(im.getcolors(100000)) > 4                                # a colour picture
    assert a.screen() == b.screen()
    a.close()
    b.close()


def test_apple2_pipeline(a2_selftest, tmp_path):
    z = _a2_zip(str(tmp_path / (A2_SLUG + ".zip")))
    run("tools/intake.py", z, "--slug", A2_SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "apple2", A2_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "apple2" and meta["model"] == "iie" and meta["rom"].endswith(".zip")
    assert [d["name"] for d in meta["header"]["disks"]] == ["Side A.dsk", "Side B.dsk"]
    meta["macros"] = {"BOOT": "w200,disk:2,6,ctrl+p,enter,w200"}
    meta["ram"] = {"cursor": {"addr": "0024", "size": 1}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", A2_SLUG]
    run(*P, "start", A2_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program waiting for a key")
    run(*P, "do", "type:GO 1,f,shift+1,w20")
    assert "cursor=12" in run(*P, "status")                             # six keys, two characters each
    run(*P, "snap", "typed", "gameplay", "keys typed, timing letters between them")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", A2_SLUG, "main", "--verify")
    run("tools/shoot.py", A2_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "apple2", A2_SLUG, "shots", "main",
                                 "zz-selftest-apple2_apple2_na_gameplay_typed.png")).convert("RGB")
    assert im.size == (560, 384) and im.crop((0, 0, 200, 16)).getextrema()[0][1] > 100


# ------------------------------------------------------------------ checkpoint chains, parallel runs, previews
# On the Apple II test disk: every key prints a letter made from a counter that runs while the program waits,
# so the picture and the memory record the exact timing of a route (the GB test ROM shows a still picture).
def _chain_game(a2_selftest, tmp_path):
    """The test disk registered with a chain of three checkpoints and six shots (s6 repeats the picture of s2)."""
    run("tools/intake.py", _a2_zip(str(tmp_path / (A2_SLUG + ".zip"))), "--slug", A2_SLUG, "--region", "na",
        "--probe", "0")
    d = os.path.join(ROOT, "games", "apple2", A2_SLUG)
    open(os.path.join(d, "checkpoints.txt"), "w").write(
        "one | first | BOOT,h\ntwo | second | @one,i,w33\nthree | third | @two,x,y,w21\n")
    meta = json.load(open(os.path.join(d, "game.json")))
    meta["macros"] = {"BOOT": "w200,disk:2,6,ctrl+p,enter,w200"}        # side B holds the test program
    json.dump(meta, open(os.path.join(d, "game.json"), "w"))
    work = os.path.join(ROOT, "work", "shots", "apple2", A2_SLUG, "main")
    os.makedirs(work, exist_ok=True)
    open(os.path.join(work, "shots.txt"), "w").write("".join(
        "s%d | gameplay | shot %d | %s\n" % (i, i, r) for i, r in enumerate(
            ["@three", "@one,a", "@two,b,w10", "@three,c", "@three,d,w7,e", "@one,a,w1"], 1)))
    return emu.Game(A2_SLUG), work


def test_checkpoint_chain_builds_once(a2_selftest, tmp_path, monkeypatch):
    g, _ = _chain_game(a2_selftest, tmp_path)
    cache = os.path.join(ROOT, "work", "cache", "apple2", A2_SLUG)
    boots = []
    real = emu.open_game
    monkeypatch.setattr(emu, "open_game", lambda *a, **k: (boots.append(k.get("state") or (a[2:3] or [None])[0]), real(*a, **k))[1])
    e, rest, full = emu.start(g, "@three,w5")           # empty cache: one power-on, every link cached on the way
    emu.play(e, g, rest)
    cold = e.screen()
    assert _a2_row(e)[1::2] == "HIXY"                   # four keys, a timing letter before each
    e.close()
    assert boots == [None] and full[-8:] == ["w200", "h", "i", "w33", "x", "y", "w21", "w5"]
    assert len([f for f in os.listdir(cache) if f.endswith(".state")]) == 3
    e, rest, _ = emu.start(g, "@three,w5")              # cache hit: the state of `three` itself
    emu.play(e, g, rest)
    assert e.screen() == cold and len(boots) == 2 and boots[1].endswith(".state")
    e.close()
    e, rest, _ = emu.start(g, "@three,w5", cache=False) # the reference: the flat route from power-on, no file read
    emu.play(e, g, rest)
    assert e.screen() == cold and boots[2] is None
    e.close()
    os.remove(emu.cache_path(g, emu.resolve(g, "@three"), g.model))
    e, rest, _ = emu.start(g, "@three,w5")              # only the last link is missing: built from the state of `two`
    emu.play(e, g, rest)
    assert e.screen() == cold and boots[3] == emu.cache_path(g, emu.resolve(g, "@two"), g.model)
    e.close()


def test_parallel_shoot_verify_and_duplicates(a2_selftest, tmp_path):
    SLUG = A2_SLUG
    g, work = _chain_game(a2_selftest, tmp_path)
    out = run("tools/shoot.py", SLUG, "main", "--jobs", "3")           # empty cache, three processes
    assert len(re.findall(r"^s\d +settled$", out, re.M)) == 6
    idx = json.load(open(os.path.join(work, "index.json")))
    assert [s["id"] for s in idx["shots"]] == ["s1", "s2", "s3", "s4", "s5", "s6"]      # list order, not finish order
    assert os.path.exists(os.path.join(work, "zz-selftest-apple2_apple2_na_set_sheet.png"))
    assert len({s["pixel_sha1"] for s in idx["shots"]}) == 5                           # s6 repeats s2
    first = {s["id"]: s["pixel_sha1"] for s in idx["shots"]}
    shutil.rmtree(os.path.join(ROOT, "work", "cache", "apple2", SLUG))
    assert "6/6 reproduce" in run("tools/shoot.py", SLUG, "main", "--verify", "--jobs", "4")     # cold, parallel
    assert "6/6 reproduce" in run("tools/shoot.py", SLUG, "main", "--verify", "--jobs", "1")     # warm, serial
    # the order of the set is the order of its own list
    lines = open(os.path.join(work, "shots.txt")).read().splitlines()
    open(os.path.join(work, "shots.txt"), "w").write("\n".join(lines[::-1]) + "\n")
    assert "6/6 reproduce" in run("tools/shoot.py", SLUG, "main", "--verify")
    idx = json.load(open(os.path.join(work, "index.json")))
    assert [s["id"] for s in idx["shots"]] == ["s6", "s5", "s4", "s3", "s2", "s1"]
    assert {s["id"]: s["pixel_sha1"] for s in idx["shots"]} == first
    # a new shot that repeats a picture is reported by the run that makes it
    open(os.path.join(work, "shots.txt"), "a").write("s7 | gameplay | s1 again | @three,w1\n")
    out = run("tools/shoot.py", SLUG, "main", "--only", "s7")
    dup = [l for l in out.splitlines() if l.startswith("check: identical pictures")]
    assert len(dup) == 1 and "s7" in dup[0] and "s1" in dup[0]         # s2 = s6 is not this run's news
    r = subprocess.run([sys.executable, "tools/shoot.py", SLUG, "main", "--publish-only"], cwd=ROOT,
                       capture_output=True, text=True)
    assert r.returncode == 4 and "not published" in r.stdout
    # a set without a working list falls back to its published list, not to the plan of main
    r = subprocess.run([sys.executable, "tools/shoot.py", SLUG, "other"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode != 0 and "no shot list for set 'other'" in r.stderr


def test_preview_and_cachecheck(a2_selftest, tmp_path):
    from PIL import Image
    SLUG = A2_SLUG
    g, work = _chain_game(a2_selftest, tmp_path)
    run("tools/shoot.py", SLUG, "main", "--only", "s1,s2")
    plan = os.path.join(ROOT, "work", "preview", "apple2", SLUG, "plan.txt")
    os.makedirs(os.path.dirname(plan), exist_ok=True)
    open(plan, "w").write("# candidates\n"
                          "like_s1 | gameplay | the frame of s1 | @three\n"
                          "marks | @one,?,right:20,?,a\n"
                          "broken | @one,nosuchkey\n")
    r = subprocess.run([sys.executable, "tools/preview.py", SLUG, plan, "--set", "main", "--peek", "0024:1"],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 1 and "broken" in r.stdout and "ERROR" in r.stdout          # one bad line, the rest shown
    line = [l for l in r.stdout.splitlines() if l.startswith("like_s1")][0]
    assert "= shot s1" in line and "0024=08" in line and " settled" in line                                     # shoot.py would give this frame
    out = os.path.join(ROOT, "work", "preview", "apple2", SLUG, "plan")
    assert Image.open(out + ".png").size[0] == 4 * 562                                 # native tiles, four per row
    assert sorted(os.listdir(out)) == ["like_s1.png", "marks.png", "marks__1.png", "marks__2.png"]
    idx = {s["id"]: s for s in json.load(open(os.path.join(work, "index.json")))["shots"]}
    import shoot
    assert shoot.pixel_sha1(os.path.join(out, "like_s1.png")) == idx["s1"]["pixel_sha1"]
    # text screens are read as text, without a picture to look at
    o = run("tools/preview.py", SLUG, "-r", "typed | @three,z", "--text")
    row = [l for l in o.splitlines() if l.startswith("|")][0]
    assert row[2::2] == "HIXYZ" and ".png" not in o
    # a timeline: frame +k is the route followed by k waits, as printed
    o = run("tools/preview.py", SLUG, "-r", "t | @two,a,!", "--timeline", "3:10", "--out", "tl")
    assert "frame +K = @two,a,w10*(K/10),!" in o
    e, rest, _ = emu.start(g, "@two,a,w10*2,!")
    emu.play(e, g, rest)
    tl = os.path.join(ROOT, "work", "preview", "apple2", SLUG, "tl", "t_+20.png")
    assert Image.open(tl).convert("RGB").tobytes() == Image.open(__import__("io").BytesIO(e.screen())).convert("RGB").tobytes()
    e.close()
    # cachecheck: every checkpoint from power-on, built in a chain, and loaded gives the same machine
    o = run("tools/cachecheck.py", SLUG)
    assert "3/3 checkpoints reproduce" in o and o.count(" same ") == 3
    assert os.path.exists(os.path.join(ROOT, "work", "cachecheck", "apple2", SLUG, "sheet.png"))
    # a state in the cache that its route does not produce (a session that drifted) is found and removed
    cp2, cp3 = (emu.cache_path(g, emu.resolve(g, "@" + n), g.model) for n in ("two", "three"))
    shutil.copyfile(cp2, cp3)
    r = subprocess.run([sys.executable, "tools/cachecheck.py", SLUG, "three", "--flat", "leaves", "--fix"],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 1 and "yours DIFFERS" in r.stdout and "removed 1 stale" in r.stdout
    assert not os.path.exists(cp3) and os.path.exists(cp2)
    assert "3/3 checkpoints reproduce" in run("tools/cachecheck.py", SLUG, "three", "--flat", "leaves")



# ------------------------------------------------------------------ Amiga (PUAE libretro core)
AM_SLUG = "zz-selftest-amiga"
AM_MODEL = "A1200-aros"         # the free Kickstart built into the core; it boots bootblocks on A1200-class machines


@pytest.fixture
def am_selftest(tmp_path):
    if not os.path.exists(platforms.Amiga.SO):
        pytest.skip("PUAE core not built (sh tools/setup_emu.sh amiga)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_amiga_adf
    rom = tmp_path / "t.adf"
    rom.write_bytes(make_amiga_adf.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", AM_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/amiga", "work/shots/amiga", "work/cache/amiga", "work/intake/amiga", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, AM_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", AM_SLUG + ".zip")):
        os.remove(os.path.join(ROOT, "rom", AM_SLUG + ".zip"))


def _am_zip(path, write=False):
    """Two disks: a blank one first (does not boot), the test program second."""
    import zipfile
    sys.path.insert(0, os.path.dirname(__file__))
    import make_amiga_adf
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("Disk 1.adf", bytes(make_amiga_adf.SIZE))
        z.writestr("Disk 2.adf", make_amiga_adf.build(write))
    return path


def _am_colour(e):
    """COLOR00 of the test program as 12-bit RGB (24-bit picture: 4-bit channel * 17)."""
    r, g, b = e.image().convert("RGB").getpixel((100, 100))
    assert r % 17 == g % 17 == b % 17 == 0
    return (r // 17) << 8 | (g // 17) << 4 | b // 17


def _am_counter(e):
    return int.from_bytes(e.peek(0x7F000, 2), "big")


def test_amiga_identify(tmp_path):
    import gzip
    sys.path.insert(0, os.path.dirname(__file__))
    import make_amiga_adf, make_apple2_disk, make_dos_zip
    adf = make_amiga_adf.build()
    h = platforms.Amiga.identify(adf)
    assert h["platform"] == "amiga" and h["model"] == "A500"
    assert h["disks"][0]["kind"] == "3.5 inch DD floppy, 880 KiB" and h["disks"][0]["boot"] == "AmigaDOS OFS"
    vol = bytearray(adf)
    vol[880 * 512 + 432:880 * 512 + 437] = b"\x04Test"                  # root block: volume name
    h = platforms.Amiga.identify(bytes(vol))
    assert h["header_title"] == "Test" and h["disks"][0]["volume"] == "Test"
    assert platforms.Amiga.identify(gzip.compress(adf))["disks"][0]["boot"] == "AmigaDOS OFS"   # .adz
    assert "not an AmigaDOS disk" in platforms.Amiga.identify(bytes(901120))["disks"][0]["boot"]
    z = _am_zip(str(tmp_path / "two.zip"))
    h = platforms.Amiga.identify(open(z, "rb").read())
    assert [d["name"] for d in h["disks"]] == ["Disk 1.adf", "Disk 2.adf"] and len(h["disks"][1]["sha1"]) == 40
    assert platforms.by_extension(z)[0] == "amiga"                       # a ZIP of Amiga floppy images
    d = tmp_path / "dos.zip"
    d.write_bytes(make_dos_zip.build())
    assert platforms.by_extension(str(d))[0] == "dos"
    import zipfile
    with zipfile.ZipFile(str(tmp_path / "a2.zip"), "w") as zz:
        zz.writestr("A.dsk", make_apple2_disk.build())
    assert platforms.by_extension(str(tmp_path / "a2.zip"))[0] == "apple2"
    assert platforms.by_extension("x/GAME.ADF")[0] == "amiga" and platforms.by_extension("x/g.adz")[0] == "amiga"
    assert {"a", "1", "enter", "esc", "up", "f10", "help", "lamiga", "ramiga", "joyup", "fire", "fire2",
            "mouse1", "mouse2"} <= platforms.Amiga.keys
    assert not {"f11", "f12", "pageup"} & platforms.Amiga.keys


def test_amiga_kickstart_lookup(tmp_path, monkeypatch):
    """A real Kickstart is found in rom/kickstart/ by PUAE's file name or the Amiga Forever name; a missing one
    is reported with what to supply."""
    monkeypatch.setattr(platforms.Amiga, "KICKDIR", str(tmp_path))
    with pytest.raises(SystemExit, match="kick34005.A500.*A500-aros"):
        platforms.Amiga.kickstart("A500")
    (tmp_path / "amiga-os-310-a1200.rom").write_bytes(bytes(524288))
    assert platforms.Amiga.kickstart("A1200").endswith("amiga-os-310-a1200.rom")
    (tmp_path / "kick34005.A500").write_bytes(bytes(262144))
    assert platforms.Amiga.kickstart("A500OG").endswith("kick34005.A500")


def test_amiga_backend(am_selftest, tmp_path):
    e = platforms.Amiga().open(str(am_selftest), model=AM_MODEL)
    e.frames(300)
    assert e.image().size[1] == 287 and _am_counter(e) > 100 and _am_colour(e) >> 4 == 0     # running, no key yet
    assert e.regs()["pc"] < "001000"                                     # the bootblock runs in chip RAM
    e.input(["fire"]); e.frames(4)
    assert _am_colour(e) == 0xFFF                                        # joystick fire, port 2
    e.input(["mouse1"]); e.frames(4)
    assert _am_colour(e) == 0xF0F                                        # left mouse button, port 1
    x, y = e.peek(0x7F003, 1)[0], e.peek(0x7F002, 1)[0]                  # JOY0DAT counters
    e.mouse(10, -3); e.frames(2)
    assert (e.peek(0x7F003, 1)[0], e.peek(0x7F002, 1)[0]) == ((x + 10) & 0xFF, (y - 3) & 0xFF)   # 1 unit = 1 count
    x = e.peek(0x7F003, 1)[0]
    e.mouse(400, 0); e.frames(2)
    assert (e.peek(0x7F003, 1)[0] - x) & 0xFF < 250                       # 120 counts a frame, not all at once
    e.frames(10)
    assert e.peek(0x7F003, 1)[0] == (x + 400) & 0xFF                      # ... but all of it arrives
    e.input(["a"]); e.frames(8); e.input([]); e.frames(8)
    assert _am_colour(e) >> 4 == 0xA0                                    # raw key code: A up ($20 | $80)
    e.type_text("1")
    assert _am_colour(e) >> 4 == 0x81                                    # 1 up ($01 | $80)
    st = str(tmp_path / "x.state")
    e.save_state(st)
    shot = e.screen()
    e.poke(0x7F010, b"\x5a\xa5")
    assert e.peek(0x7F010, 2) == b"\x5a\xa5"
    assert e.peek(0xF80000, 2) == b"\x11\x14"                            # Kickstart ROM (AROS) is readable
    with pytest.raises(ValueError):
        e.poke(0xF80000, b"\x00")                                        # ROM
    with pytest.raises(ValueError):
        e.poke(0xDFF180, b"\x00\x00")                                    # custom chips: not memory
    assert e.peek(0xDFF006, 2) == b"\0\0"                                # read without side effects: 0
    e.load_state(st)
    assert e.screen() == shot
    e.frames(1)
    assert e.peek(0x7F010, 2) != b"\x5a\xa5"
    assert e.ram_search("new == old")["count"] > 0
    e.close()
    with pytest.raises(SystemExit, match="unknown Amiga model"):
        platforms.Amiga().open(str(am_selftest), model="A3000")
    n = platforms.Amiga().open(str(am_selftest), model=AM_MODEL + "-ntsc")
    n.frames(300)
    assert n.image().size[1] < 287                                       # 60 Hz machine: fewer lines
    n.close()


def test_amiga_same_route_same_frames(am_selftest, tmp_path):
    """Nothing depends on the host: two power-ons give the same pictures and chip RAM, and a run continued after
    save_state equals one loaded from that state, into a machine that has not run yet or one that is busy
    (the core used to emulate frames inside its state load: the loaded run was a frame ahead)."""
    st = str(tmp_path / "x.state")

    def boot():
        e = platforms.Amiga().open(str(am_selftest), model=AM_MODEL)
        e.frames(300)
        return e

    def play(e):
        out = []
        for k, w in zip(("g", "fire", "m", "mouse1", "e"), (3, 17, 5, 29, 11)):
            e.input([k]); e.frames(3); e.input([]); e.frames(w)
            out.append((e.screen(), _am_counter(e)))
        return out, e.peek(0, 0x80000)

    a, b = boot(), boot()
    assert a.screen() == b.screen() and a.peek(0, 0x80000) == b.peek(0, 0x80000)
    assert play(a) == play(b)
    a.save_state(st)
    c = platforms.Amiga().open(str(am_selftest), model=AM_MODEL)
    c.load_state(st)
    assert c.screen() == a.screen()
    assert c.peek(0, 0x80000) == a.peek(0, 0x80000) and c.regs() == a.regs()     # loaded at once, before a frame
    c.save_state(str(tmp_path / "y.state"))                             # not run since the load: same state
    assert open(st, "rb").read() == open(str(tmp_path / "y.state"), "rb").read()
    b.input(["fire"]); b.frames(7)
    b.load_state(st)
    want = play(a)
    assert play(c) == want and play(b)[0][0] == want[0][0]
    for e in (a, b, c):
        e.close()


def test_amiga_disks(am_selftest, tmp_path):
    """Disk swaps, and games that save by writing to a floppy: a savestate keeps the machine, the backend
    stores the blocks written so far next to it, and the export is the written images."""
    z = _am_zip(str(tmp_path / "two.zip"), write=True)
    e = platforms.Amiga().open(z, model=AM_MODEL + "-df1")
    assert e.disks == ["Disk 1.adf", "Disk 2.adf"] and e.drives == ["Disk 1.adf", None]
    e.frames(150)
    assert _am_counter(e) == 0xFFFF                                      # blank disk: nothing runs
    e.disk(2)                                                            # the boot screen notices the swap
    e.frames(400)
    assert e.drives == ["Disk 2.adf", None] and _am_counter(e) > 100
    e.disk(1, drive=2)
    assert e.drives == ["Disk 2.adf", "Disk 1.adf"]
    e.disk(1)                                                            # a disk is in one drive at a time
    assert e.drives == ["Disk 1.adf", None]
    e.disk(2)
    with pytest.raises(ValueError):
        e.disk(3)
    with pytest.raises(ValueError):
        e.disk(1, drive=3)                                               # -df1: drives 1 and 2 only
    sav = e.battery(0)
    import io, zipfile
    written = zipfile.ZipFile(io.BytesIO(sav)).read("Disk 2.adf")
    assert written[1024:1536] == written[:512]                           # the program wrote its own bootblock
    st = str(tmp_path / "w.state")
    e.save_state(st)
    f = platforms.Amiga().open(z, model=AM_MODEL + "-df1")               # fresh machine, pristine disks
    assert f.battery(0) == b""
    f.load_state(st)
    assert f.drives == ["Disk 2.adf", None] and f.battery(0) == sav
    f.frames(10)
    assert f.screen() == (e.frames(10) or e.screen())
    open(str(tmp_path / "x.sav"), "wb").write(sav)
    g = platforms.Amiga().open(z, model=AM_MODEL, sav=str(tmp_path / "x.sav"))   # power on with the export
    assert g.battery(0) == sav
    with pytest.raises(RuntimeError, match="2 drives"):
        g.load_state(st)
    for x in (e, f, g):
        x.close()


def test_amiga_pipeline(am_selftest, tmp_path):
    z = _am_zip(str(tmp_path / (AM_SLUG + ".zip")))
    run("tools/intake.py", z, "--slug", AM_SLUG, "--region", "eu", "--model", AM_MODEL, "--probe", "120")
    gj = os.path.join(ROOT, "games", "amiga", AM_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "amiga" and meta["model"] == AM_MODEL and meta["rom"].endswith(".zip")
    assert [d["name"] for d in meta["header"]["disks"]] == ["Disk 1.adf", "Disk 2.adf"]
    meta["macros"] = {"BOOT": "w100,disk:2,w400"}
    meta["ram"] = {"counter": {"addr": "7F000", "size": 2, "fmt": "be"}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", AM_SLUG]
    run(*P, "start", AM_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program running")
    run(*P, "do!", "fire:4,type:a,w10")
    assert "counter=" in run(*P, "status")
    run(*P, "snap", "key", "gameplay", "key A released: background colour from its key code")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", AM_SLUG, "main", "--verify")
    run("tools/shoot.py", AM_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "amiga", AM_SLUG, "shots", "main",
                                 "zz-selftest-amiga_amiga_eu_gameplay_key.png")).convert("RGB")
    r, g, b = im.getpixel((100, 100))
    assert (r, g) == (0xA * 17, 0)                                       # A up: $A0 -> red A, green 0


# ------------------------------------------------------------------ Commodore 64 (VICE x64sc libretro core)
C64_SLUG = "zz-selftest-c64"


@pytest.fixture
def c64_selftest(tmp_path):
    if not os.path.exists(platforms.C64.SO):
        pytest.skip("VICE core not built (sh tools/setup_emu.sh c64)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_c64_d64
    rom = tmp_path / "t.d64"
    rom.write_bytes(make_c64_d64.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", C64_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/c64", "work/shots/c64", "work/cache/c64", "work/intake/c64", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, C64_SLUG), ignore_errors=True)
    for ext in (".d64", ".zip"):
        if os.path.exists(os.path.join(ROOT, "rom", C64_SLUG + ext)):
            os.remove(os.path.join(ROOT, "rom", C64_SLUG + ext))
    if os.path.isdir(os.path.join(ROOT, "games", "c64")) and not os.listdir(os.path.join(ROOT, "games", "c64")):
        os.rmdir(os.path.join(ROOT, "games", "c64"))


def _c64_zip(path):
    """Two disks: the test program first, an empty formatted disk second."""
    import zipfile
    sys.path.insert(0, os.path.dirname(__file__))
    import make_c64_d64
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("Disk 1.d64", make_c64_d64.build())
        z.writestr("Disk 2.d64", make_c64_d64.build("SAVE DISK", b"SD", files=()))
    return path


def _c64_counter(e):
    return int.from_bytes(e.peek(0xC000, 2), "little")


def test_c64_identify(tmp_path):
    sys.path.insert(0, os.path.dirname(__file__))
    import make_c64_d64
    h = platforms.C64.identify(make_c64_d64.build())
    assert h["platform"] == "c64" and h["model"] == "c64" and h["header_title"] == "GAMEDB TEST"
    assert h["disks"][0]["kind"] == "D64, 35 tracks" and h["disks"][0]["files"] == ["TEST"]
    z = _c64_zip(str(tmp_path / "two.zip"))
    h = platforms.C64.identify(open(z, "rb").read())
    assert [d["name"] for d in h["disks"]] == ["Disk 1.d64", "Disk 2.d64"] and h["disks"][1]["files"] == []
    assert platforms.by_extension(z)[0] == "c64"                         # a ZIP of C64 disk images
    assert platforms.by_extension("x/GAME.D64")[0] == "c64" and platforms.by_extension("x/g.crt")[0] == "c64"
    assert platforms.C64.identify(b"C64 CARTRIDGE   " + bytes(16) + b"TEST CART" + bytes(64))["header_title"] \
        == "TEST CART"
    assert "load address $0801" in platforms.C64.identify(make_c64_d64.program())["disks"][0]["kind"]
    assert {"a", "1", "return", "runstop", "restore", "commodore", "ctrl", "shift", "f1", "f8", "up", "pound",
            "joyup", "fire"} <= platforms.C64.keys


def test_c64_backend(c64_selftest, tmp_path):
    e = platforms.C64().open(str(c64_selftest))
    e.frames(400)                                                        # autostart: LOAD"*",8,1 and RUN
    assert e.image().size == (384, 272) and _c64_counter(e) > 100 and e.regs()["pc"] < "0840"
    assert "RUN" in e.text() and e.peek(0xC003, 1) == b"\x40"            # no key: matrix code 64
    e.input(["fire"]); e.frames(3)
    assert e.peek(0xC002, 1)[0] & 0x1F == 0x0F                           # port 2 fire (active low)
    e.input(["joyleft"]); e.frames(3)
    assert e.peek(0xC002, 1)[0] & 0x1F == 0x1B
    e.input(["a"]); e.frames(5)
    assert e.peek(0xC003, 1) == b"\x0a"                                  # A: matrix code 10
    e.input(["f1"]); e.frames(5)
    assert e.peek(0xC003, 1) == b"\x04"
    e.input([]); e.frames(5)
    assert e.peek(0xA000, 2) == b"\x94\xe3" and e.peek(0x1A000, 2) != b"\x94\xe3"   # BASIC ROM over RAM
    e.poke(0x1A000, b"\x12\x34")
    assert e.peek(0x1A000, 2) == b"\x12\x34" and e.peek(0xA000, 2) == b"\x94\xe3"
    e.poke(0xD020, b"\x02")                                              # a CPU write: the border register
    assert e.peek(0xD020, 1)[0] & 0x0F == 0x02
    with pytest.raises(ValueError):
        e.poke(0x20000, b"\x00")
    st = str(tmp_path / "x.state")
    e.save_state(st)
    shot = e.screen()
    e.frames(30)
    e.load_state(st)
    assert e.screen() == shot
    assert e.ram_search("new == old")["count"] > 0
    e.close()
    with pytest.raises(SystemExit, match="unknown C64 model"):
        platforms.C64().open(str(c64_selftest), model="vic20")
    n = platforms.C64().open(str(c64_selftest), model="c64-ntsc")
    n.frames(400)
    assert n.image().size[1] < 272 and _c64_counter(n) > 50             # 60 Hz machine: fewer lines
    n.close()
    for at in (0, 20, 150):                                              # power-on, autostart typing, loading
        b = platforms.C64().open(str(c64_selftest))
        b.frames(at)
        b.save_state(st)
        b.frames(400)
        f = platforms.C64().open(str(c64_selftest))
        f.load_state(st)
        f.frames(400)
        assert f.screen() == b.screen() and f.peek(0x10000, 0x10000) == b.peek(0x10000, 0x10000)
        assert _c64_counter(f) > 100                                     # the game was started all the same
        b.close(); f.close()


def test_c64_same_route_same_frames(c64_selftest, tmp_path):
    """Nothing depends on the host, and a run continued after save_state equals one loaded from that state, into
    a machine that has not run yet or one that is busy, also after keys and the drive were used (VICE's own
    snapshots left out or re-timed drive, CIA, SID, keyboard and joystick state: tools/vice-debug.patch)."""
    st = str(tmp_path / "x.state")

    def boot():
        e = platforms.C64().open(str(c64_selftest))
        e.frames(400)
        return e

    def play(e):
        out = []
        for k, w in (("g", 3), ("fire", 17), ("m", 5), ("joyup", 29), ("e", 11), ("g", 7)):
            e.input([k]); e.frames(3); e.input([]); e.frames(w)
            out.append((e.screen(), _c64_counter(e)))
        return out, e.peek(0x10000, 0x10000)

    a, b = boot(), boot()
    assert a.screen() == b.screen() and a.peek(0x10000, 0x10000) == b.peek(0x10000, 0x10000)
    assert play(a) == play(b)
    a.save_state(st)
    c = platforms.C64().open(str(c64_selftest))
    c.load_state(st)
    assert c.screen() == a.screen() and c.regs() == a.regs()
    c.save_state(str(tmp_path / "y.state"))                             # not run since the load: same state
    assert open(st, "rb").read() == open(str(tmp_path / "y.state"), "rb").read()
    b.input(["fire"]); b.frames(7)
    b.load_state(st)
    for _ in range(4):
        want = play(a)
        assert play(c) == want and play(b) == want
    assert a.c.serialize() == b.c.serialize() == c.c.serialize()        # the whole machine, drive included
    for e in (a, b, c):
        e.close()


def test_c64_disks(c64_selftest, tmp_path):
    """Disk swaps, and games that save by writing to a disk: the export is the written images, a savestate
    carries them into a fresh machine."""
    import io, zipfile
    sys.path.insert(0, os.path.dirname(__file__))
    import make_c64_d64
    z = _c64_zip(str(tmp_path / "two.zip"))
    e = platforms.C64().open(z)
    assert e.disks == ["Disk 1.d64", "Disk 2.d64"] and e.drives == ["Disk 1.d64"]
    e.frames(400)
    e.input(["runstop", "restore"]); e.frames(10); e.input([]); e.frames(60)   # stop the test program
    e.disk(2); e.frames(50)
    with pytest.raises(ValueError):
        e.disk(3)
    with pytest.raises(ValueError):
        e.disk(1, drive=2)                                               # one drive (8)
    e.type_text('SAVE"HELLO",8\n')
    e.frames(1200)
    assert "SAVING HELLO" in e.text()
    sav = e.battery(0)
    written = zipfile.ZipFile(io.BytesIO(sav))
    assert written.namelist() == ["Disk 2.d64"] and make_c64_d64.files(written.read("Disk 2.d64")) == [(0x82, "HELLO")]
    st = str(tmp_path / "w.state")
    e.save_state(st)
    f = platforms.C64().open(z)                                          # fresh machine, pristine disks
    assert f.battery(0) == b""
    f.load_state(st)
    assert f.drives == ["Disk 2.d64"] and f.battery(0) == sav
    f.frames(10)
    assert f.screen() == (e.frames(10) or e.screen())
    open(str(tmp_path / "x.sav"), "wb").write(sav)
    g = platforms.C64().open(z, sav=str(tmp_path / "x.sav"))             # power on with the export
    assert g.battery(0) == sav
    for x in (e, f, g):
        x.close()


def test_c64_pipeline(c64_selftest):
    rom = os.path.join(os.path.dirname(str(c64_selftest)), C64_SLUG + ".d64")
    shutil.copy(str(c64_selftest), rom)
    run("tools/intake.py", rom, "--slug", C64_SLUG, "--region", "eu", "--probe", "120")
    gj = os.path.join(ROOT, "games", "c64", C64_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "c64" and meta["model"] == "c64" and meta["rom"].endswith(".d64")
    meta["macros"] = {"BOOT": "w400"}
    meta["ram"] = {"counter": {"addr": "C000", "size": 2}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", C64_SLUG]
    run(*P, "start", C64_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program running")
    run(*P, "do!", "fire:4,type:a,w10")
    assert "counter=" in run(*P, "status")
    assert "RUN" in run(*P, "text")
    run(*P, "snap", "key", "gameplay", "test program after a key")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", C64_SLUG, "main", "--verify")
    run("tools/shoot.py", C64_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "c64", C64_SLUG, "shots", "main",
                                 "zz-selftest-c64_c64_eu_gameplay_key.png"))
    assert im.size == (384, 272)


def test_macro_with_arguments_repeats():
    """MACRO:args*N repeats the filled-in macro (it used to pass "256*6" as the last argument: Phantasie scout)."""
    class G:
        macros = {"WD": "w{0},a", "TWO": "b,b"}
    assert emu.expand(G(), ["WD:5*3"]) == ["w5", "a"] * 3
    assert emu.expand(G(), ["WD:5", "TWO*2"]) == ["w5", "a", "b", "b", "b", "b"]


# ------------------------------------------------------------------ PlayStation (Beetle PSX, OpenBIOS)
PS1_SLUG = "zz-selftest-ps1"
PS1_MODEL = "ntsc-u-openbios"           # the free BIOS: the tests never need a Sony BIOS


@pytest.fixture
def ps1_selftest(tmp_path):
    import shutil as _sh
    if not os.path.exists(platforms.Ps1.SO) or not os.path.exists(platforms.Ps1.OPENBIOS) \
            or not _sh.which("chdman"):
        pytest.skip("Beetle PSX, OpenBIOS or chdman missing (sh tools/setup_emu.sh ps1)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_ps1_disc
    cue = tmp_path / (PS1_SLUG + ".cue")
    make_ps1_disc.write(str(cue))
    yield cue
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", PS1_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/ps1", "work/shots/ps1", "work/cache/ps1", "work/intake/ps1", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, PS1_SLUG), ignore_errors=True)
    for p in ("rom/%s.chd" % PS1_SLUG, "work/intake/ps1/convert/%s.chd" % PS1_SLUG):
        if os.path.exists(os.path.join(ROOT, p)):
            os.remove(os.path.join(ROOT, p))
    if os.path.isdir(os.path.join(ROOT, "games", "ps1")) and not os.listdir(os.path.join(ROOT, "games", "ps1")):
        os.rmdir(os.path.join(ROOT, "games", "ps1"))


def _ps1_chd(cue, tmp_path):
    chd, dump = platforms.Ps1.convert(str(cue), str(tmp_path / "chd"))
    return chd, dump


def test_ps1_identify(ps1_selftest, tmp_path):
    chd, dump = _ps1_chd(ps1_selftest, tmp_path)
    assert [d["name"] for d in dump] == [PS1_SLUG + ".cue", PS1_SLUG + ".bin"]
    h = platforms.Ps1.identify(open(chd, "rb").read())
    assert h["serial"] == "SLUS-12345" and h["boot"] == "SLUS_123.45" and h["region"] == "North America"
    assert h["platform"] == "ps1" and h["model"] == "ntsc-u" and h["ram_kib"] == 128 and h["tracks"] == 1
    assert platforms.by_extension("x/GAME.CHD")[0] == "ps1" and platforms.by_extension("x/g.cue")[0] == "ps1"
    assert platforms.by_extension("x/g.bin")[0] == "md"                  # .bin stays the Mega Drive's
    assert {"cross", "circle", "square", "triangle", "l1", "r1", "l2", "r2", "start", "select", "up"} \
        <= platforms.Ps1.keys
    assert platforms.Ps1.gameshark("800A1B2C 03E7") == (None, 0x800A1B2C, b"\xe7\x03")
    assert platforms.Ps1.gameshark("300A1B2C 0063") == (None, 0x800A1B2C, b"\x63")
    with pytest.raises(ValueError):
        platforms.Ps1.gameshark("D00A1B2C 0001")                           # conditional: not a held value


def test_ps1_disc_regions(ps1_selftest, tmp_path):
    """The serial gives the region; the core takes the console region from the disc, so a model of another
    region is refused."""
    import make_ps1_disc
    for serial, model in (("SLPS_123.45", "ntsc-j"), ("SLES_123.45", "pal")):
        cue = tmp_path / ("%s.cue" % model)
        make_ps1_disc.write(str(cue), serial=serial)
        chd, _ = platforms.Ps1.convert(str(cue), str(tmp_path / "chd"))
        assert platforms.Ps1.identify(open(chd, "rb").read())["model"] == model
        platforms.backend("ps1").open(chd, model=model + "-openbios").close()
        with pytest.raises(SystemExit, match="is a %s disc" % model):
            platforms.backend("ps1").open(chd, model="ntsc-u-openbios")


def test_ps1_backend(ps1_selftest, tmp_path):
    chd, _ = _ps1_chd(ps1_selftest, tmp_path)
    e = platforms.backend("ps1").open(chd, model=PS1_MODEL)
    try:
        e.frames(900)                                                   # OpenBIOS boots the disc in ~10 s
        n = int.from_bytes(e.peek(0x80100000, 4), "little")
        assert n > 0 and e.peek(0x00100000, 4) == e.peek(0x80100000, 4) == e.peek(0xA0100000, 4)
        assert e.regs()["pc"].startswith("800")
        e.input(["cross", "up"])
        e.frames(10)
        assert int.from_bytes(e.peek(0x80100004, 4), "little") == 0x4010    # cross = bit 14, up = bit 4
        e.input([])
        e.frames(10)
        assert int.from_bytes(e.peek(0x80100004, 4), "little") == 0
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(e.screen()))
        cols = [c for _, c in im.getcolors(4096) or []]       # red = counter (the fill tears: no vsync wait)
        assert im.size == (320, 240) and cols and all(r and not g and not b for r, g, b in cols)
        e.save_state(str(tmp_path / "a.state"))
        assert os.path.getsize(tmp_path / "a.state") < 2 << 20                 # compressed
        e.input(["circle"])
        e.frames(60)
        e.input([])
        e.frames(60)
        pic, ram = e.screen(), e.peek(0x80000000, 0x200000)
        e.load_state(str(tmp_path / "a.state"))
        e.input(["circle"])
        e.frames(60)
        e.input([])
        e.frames(60)
        assert e.screen() == pic and e.peek(0x80000000, 0x200000) == ram
        e.poke(0x80100010, b"\x12\x34")
        assert e.peek(0x00100010, 2) == b"\x12\x34"
        e.poke(0x1F800000, b"\x56")
        assert e.peek(0x1F800000, 1) == b"\x56"
        assert len(e.battery(0)) == 128 * 1024
    finally:
        e.close()
    with pytest.raises(SystemExit, match="ntsc-u disc"):                 # the disc's region decides the BIOS
        platforms.backend("ps1").open(chd, model="pal-openbios")
    with pytest.raises(SystemExit, match="rom/bios"):                    # a real BIOS is never guessed
        old, platforms.Ps1.BIOSDIR = platforms.Ps1.BIOSDIR, str(tmp_path / "nobios")
        try:
            platforms.backend("ps1").open(chd, model="ntsc-u")
        finally:
            platforms.Ps1.BIOSDIR = old


def test_ps1_pipeline(ps1_selftest):
    run("tools/intake.py", str(ps1_selftest), "--slug", PS1_SLUG, "--model", PS1_MODEL, "--probe", "120")
    gj = os.path.join(ROOT, "games", "ps1", PS1_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "ps1" and meta["model"] == PS1_MODEL and meta["region"] == "na"
    assert meta["rom"] == "rom/%s.chd" % PS1_SLUG and meta["source"]["dump"][1]["name"] == PS1_SLUG + ".bin"
    meta["macros"] = {"BOOT": "w900"}
    meta["ram"] = {"buttons": {"addr": "80100004", "size": 2}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", PS1_SLUG]
    run(*P, "start", PS1_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program running")
    run(*P, "do!", "triangle:4,w2")
    run(*P, "snap", "pad", "gameplay", "test program after a button")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", PS1_SLUG, "main", "--verify")
    run("tools/shoot.py", PS1_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "ps1", PS1_SLUG, "shots", "main",
                                 "zz-selftest-ps1_ps1_na_gameplay_pad.png"))
    assert im.size == (320, 240)


# ------------------------------------------------------------------ Atari Jaguar (Virtual Jaguar libretro core)
JAG_SLUG = "zz-selftest-jaguar"


@pytest.fixture
def jag_selftest(tmp_path):
    if not os.path.exists(platforms.Jaguar.SO):
        pytest.skip("Virtual Jaguar core not built (sh tools/setup_emu.sh jaguar)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_jaguar_rom
    rom = tmp_path / "t.j64"
    rom.write_bytes(make_jaguar_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", JAG_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/jaguar", "work/shots/jaguar", "work/cache/jaguar", "work/intake/jaguar", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, JAG_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", JAG_SLUG + ".j64")):
        os.remove(os.path.join(ROOT, "rom", JAG_SLUG + ".j64"))
    if os.path.isdir(os.path.join(ROOT, "games", "jaguar")) and not os.listdir(os.path.join(ROOT, "games", "jaguar")):
        os.rmdir(os.path.join(ROOT, "games", "jaguar"))


def test_jaguar_identify():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_jaguar_rom
    h = platforms.Jaguar.identify(make_jaguar_rom.build())
    assert h["platform"] == "jaguar" and h["model"] == "ntsc" and h["entry"] == "802000" and h["rom_kib"] == 1024
    assert platforms.by_extension("x/GAME.J64")[0] == "jaguar" and platforms.by_extension("x/g.jag")[0] == "jaguar"
    assert {"a", "b", "c", "option", "pause", "0", "9", "star", "hash", "up"} <= platforms.Jaguar.keys


def test_jaguar_backend(jag_selftest, tmp_path):
    from PIL import Image
    import io
    img = lambda x: Image.open(io.BytesIO(x.screen())).convert("RGB")
    e = platforms.backend("jaguar").open(str(jag_selftest))
    try:
        e.frames(30)
        assert 28 <= int.from_bytes(e.peek(0x100000, 4), "big") <= 30            # one count per frame
        assert img(e).size == (352, 240) and img(e).getpixel((176, 120)) == (0, 0, 248)
        assert e.peek(0x810000, 4) == b"JAG!" and e.peek(0x800404, 4) == b"\x00\x80\x20\x00"
        assert 0x802000 <= int(e.regs()["pc"], 16) < 0x802100
        for key, bit in sorted(platforms.Jaguar.PAD.items(), key=lambda kv: kv[1]):     # every button, keypad too
            e.input([key])
            e.frames(2)
            assert e.peek(0x100004, 4) == (1 << bit).to_bytes(4, "big"), key
        e.input(["a", "7"])
        e.frames(2)
        assert img(e).getpixel((176, 120)) == (248, 0, 0) and e.peek(0x100004, 4) == b"\x00\x01\x00\x20"
        e.input([])
        e.frames(2)
        assert e.peek(0x100004, 8) == b"\x00\x00\x00\x00\x00\x1f\xff\xff"
        st = str(tmp_path / "a.state")
        e.save_state(st)
        assert os.path.getsize(st) < 1 << 20                                      # compressed
        e.input(["b"]); e.frames(20); e.input([]); e.frames(20)
        pic, ram = e.screen(), e.peek(0, 0x200000)
        e.load_state(st)
        e.input(["b"]); e.frames(20); e.input([]); e.frames(20)
        assert e.screen() == pic and e.peek(0, 0x200000) == ram                   # the same route: the same frames
        e.ram_search("new == old")
        e.frames(3)
        assert "100003" in [x["addr"] for x in e.ram_search("new == old + 3")["results"]]
        e.poke(0x100100, b"\x12\x34")
        e.ram_search_reset()
        e.poke(0x100100, b"\x12\x35")
        assert "100100" in [x["addr"] for x in e.ram_search("new == old + 1", wide=True)["results"]]   # big-endian
        e.poke(0xF03000, b"\x56")
        assert e.peek(0xF03000, 1) == b"\x56"                                     # GPU RAM
        with pytest.raises(ValueError):
            e.poke(0x810000, b"\x00")                                             # cartridge ROM
        assert e.battery(0) == b"\xff" * 128                                     # an erased EEPROM
    finally:
        e.close()
    sav = tmp_path / "x.sav"
    sav.write_bytes(bytes(range(128)))
    p = platforms.backend("jaguar").open(str(jag_selftest), model="pal", sav=str(sav))
    try:
        p.frames(10)
        assert p.battery(0) == bytes(range(128)) and img(p).getpixel((176, 120)) == (0, 0, 248)
    finally:
        p.close()
    b = platforms.backend("jaguar").open(str(jag_selftest), model="ntsc-bios")
    try:
        b.frames(300)                                     # the real boot ROM: logo, then an unsigned cart is refused
        assert b.peek(0x100000, 4) == b"\x00" * 4 and not b.regs()["pc"].startswith("80")
        assert img(b).getpixel((10, 10))[0] > 100                                 # the red boot screen
    finally:
        b.close()


def test_jaguar_pipeline(jag_selftest):
    run("tools/intake.py", str(jag_selftest), "--slug", JAG_SLUG, "--region", "na", "--probe", "120")
    gj = os.path.join(ROOT, "games", "jaguar", JAG_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "jaguar" and meta["model"] == "ntsc" and meta["rom"] == "rom/%s.j64" % JAG_SLUG
    meta["macros"] = {"BOOT": "w30"}
    meta["ram"] = {"pad": {"addr": "100008", "size": 4, "fmt": "hex"}, "frames": {"addr": "100000", "size": 4}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", JAG_SLUG]
    run(*P, "start", JAG_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program running")
    run(*P, "do", "a+star:4,hash:2,w2,poke:100100=2A,set:100104=4660:2")
    st = run(*P, "status")
    assert "pad=$00011010" in st                                    # the sticky mask: A, star, hash
    assert "2a" in run(*P, "peek", "100100", "1") and "12 34" in run(*P, "peek", "100104", "2")
    run(*P, "do", "a:30")
    run(*P, "snap", "held_a", "gameplay", "after button A was held")
    r = subprocess.run([sys.executable, *P, "export", "early", "erased EEPROM"], cwd=ROOT, capture_output=True,
                       text=True)
    assert r.returncode and "empty" in r.stdout                     # nothing saved in the game: refused
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", JAG_SLUG, "main", "--verify")
    run("tools/shoot.py", JAG_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "jaguar", JAG_SLUG, "shots", "main",
                                 "zz-selftest-jaguar_jaguar_na_gameplay_held_a.png")).convert("RGB")
    assert im.size == (352, 240) and im.getpixel((176, 120)) == (0, 0, 248)        # A released: blue again
    out = run("tools/dis68k.py", JAG_SLUG, "--route", "@ready,poke:100200=4E71", "100200", "1")   # live DRAM
    assert out.startswith("100200") and "nop" in out
    assert "move.w   d0, $f14000.l" in run("tools/dis68k.py", JAG_SLUG, "802026", "1")        # the cartridge


# ------------------------------------------------------------------ Nintendo 64 (Mupen64Plus-Next libretro core)
N64_SLUG = "zz-selftest-n64"


@pytest.fixture
def n64_selftest(tmp_path):
    if not os.path.exists(platforms.N64.SO):
        pytest.skip("Mupen64Plus-Next core not built (sh tools/setup_emu.sh n64)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_n64_rom
    rom = tmp_path / "t.z64"
    rom.write_bytes(make_n64_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", N64_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/n64", "work/shots/n64", "work/cache/n64", "work/intake/n64", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, N64_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", N64_SLUG + ".z64")):
        os.remove(os.path.join(ROOT, "rom", N64_SLUG + ".z64"))
    if os.path.isdir(os.path.join(ROOT, "games", "n64")) and not os.listdir(os.path.join(ROOT, "games", "n64")):
        os.rmdir(os.path.join(ROOT, "games", "n64"))


def _n64_orders(rom):
    """The same dump as .v64 (bytes swapped in pairs) and as .n64 (little-endian words)."""
    import array
    v, n = array.array("H", rom), array.array("I", rom)
    v.byteswap()
    n.byteswap()
    return v.tobytes(), n.tobytes()


def test_n64_identify():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_n64_rom
    rom = make_n64_rom.build()
    h = platforms.N64.identify(rom)
    assert h["platform"] == "n64" and h["model"] == "ntsc" and h["region"] == "North America"
    assert h["header_title"] == "GAMEDB TEST" and h["game_code"] == "NGTE" and h["byte_order"] == "z64"
    assert h["entry"] == "80000400" and h["ram_kib"] == 290
    v64, n64 = _n64_orders(rom)
    for data, order in ((v64, "v64"), (n64, "n64")):
        assert data[:4] != rom[:4]
        h = platforms.N64.identify(data)
        assert h["byte_order"] == order and h["header_title"] == "GAMEDB TEST" and h["game_code"] == "NGTE"
        assert platforms.N64.normalize(data) == (rom, ".z64", order)
    assert platforms.N64.normalize(rom) == (rom, ".z64", "z64")
    with pytest.raises(SystemExit):
        platforms.N64.normalize(b"\x00" * 64)
    pal, jp = platforms.N64.identify(make_n64_rom.build(b"P")), platforms.N64.identify(make_n64_rom.build(b"J"))
    assert pal["model"] == "pal" and pal["region"] == "Europe" and jp["model"] == "ntsc" and jp["region"] == "Japan"
    for ext in ("z64", "V64", "n64"):
        assert platforms.by_extension("x/GAME." + ext)[0] == "n64"
    assert {"a", "b", "z", "start", "l", "r", "up", "left40", "dup", "cdown"} <= platforms.N64.keys
    assert "up80" not in platforms.N64.keys and "up5" not in platforms.N64.keys
    assert platforms.N64.gameshark("8033B21E 0008") == (None, 0x8033B21E, b"\x08")
    assert platforms.N64.gameshark("8133B176 FFFF") == (None, 0x8033B176, b"\xff\xff")
    with pytest.raises(ValueError):
        platforms.N64.gameshark("D033AFA1 0020")


def test_n64_backend(n64_selftest, tmp_path):
    from PIL import Image
    import io
    sys.path.insert(0, os.path.dirname(__file__))
    import make_n64_rom
    img = lambda x: Image.open(io.BytesIO(x.screen())).convert("RGB")
    frames = lambda x: int.from_bytes(x.peek(0x80100000, 4), "big")
    e = platforms.backend("n64").open(str(n64_selftest))
    try:
        assert frames(e) == 0 and img(e).size == (640, 480) and img(e).getbbox() is None     # power-on: black
        e.frames(30)
        assert frames(e) == 30                                                     # one count per frame
        assert img(e).size == (640, 480) and img(e).getpixel((320, 240)) == (0, 0, 248)
        assert img(e).getpixel((320, 100)) == img(e).getpixel((320, 101))          # 240 lines, each twice
        assert e.peek(0xB0010000, 4) == b"N64!" and e.peek(0xB0000000, 4) == b"\x80\x37\x12\x40"
        assert e.peek(0xB0000020, 11) == b"GAMEDB TEST" and e.peek(0x80100001, 3) == b"\x00\x00\x1e"
        assert e.peek(0x100000, 4) == e.peek(0xA0100000, 4) == b"\x00\x00\x00\x1e"   # the same RAM three ways
        assert e.peek(0xA4000040, 4) == e.peek(0xB0000040, 4)                      # the boot stub in SP memory
        assert 0x80000400 <= int(e.regs()["pc"], 16) < 0x80000600
        for key, bit in sorted(platforms.N64.PAD.items(), key=lambda kv: kv[1]):   # every button
            e.input([key])
            e.frames(2)
            word = 1 << (bit + 8 if bit < 8 else bit - 8)                          # as the controller sends them
            assert e.peek(0x80100004, 4) == (word << 16).to_bytes(4, "big"), key
        for keys, x, y in ((["up"], 0, 80), (["down"], 0, -80), (["left"], -80, 0), (["right"], 80, 0),
                           (["up40"], 0, 40), (["left10", "down70"], -10, -70), (["up", "up40"], 0, 80),
                           (["left", "right"], 0, 0)):
            e.input(keys)
            e.frames(2)
            assert e.peek(0x80100004, 4) == bytes([0, 0, x & 0xFF, y & 0xFF]), keys
        e.input(["a", "right30"])
        e.frames(2)
        assert img(e).getpixel((320, 240)) == (248, 0, 0) and e.peek(0x80100004, 4) == b"\x80\x00\x1e\x00"
        e.input([])
        e.frames(2)
        assert e.peek(0x80100004, 8) == b"\x00\x00\x00\x00\x00\x00\xff\x3f"
        before, st = frames(e), str(tmp_path / "a.state")
        e.save_state(st)
        assert frames(e) == before and os.path.getsize(st) < 1 << 20              # no hidden frame; compressed
        e.input(["b"]); e.frames(20); e.input([]); e.frames(20)
        pic, ram = e.screen(), e.peek(0x80000000, 0x800000)
        e.load_state(st)
        assert frames(e) == before                                                # loading runs nothing either
        e.input(["b"]); e.frames(20); e.input([]); e.frames(20)
        assert e.screen() == pic and e.peek(0x80000000, 0x800000) == ram          # the same route: the same frames
        e.ram_search("new == old")
        e.frames(3)
        assert "80100003" in [x["addr"] for x in e.ram_search("new == old + 3")["results"]]
        e.poke(0x80100100, b"\x12\x34")
        e.ram_search_reset()
        e.poke(0x80100100, b"\x12\x35")
        assert "80100100" in [x["addr"] for x in e.ram_search("new == old + 1", wide=True)["results"]]   # big-endian
        code = e.peek(0x80000400, 0x200)
        at = 0x80000400 + code.index(bytes.fromhex("25080001"))                   # addiu t0,t0,1: frames += 1
        e.poke(at, bytes.fromhex("25080002"))                                     # patched code is run at once
        before = frames(e)
        e.frames(5)
        assert frames(e) == before + 10
        e.poke(0xA4001000, b"\x56")
        assert e.peek(0xA4001000, 1) == b"\x56"                                   # SP memory
        with pytest.raises(ValueError):
            e.poke(0xB0010000, b"\x00")                                           # cartridge ROM
        with pytest.raises(ValueError):
            e.peek(0xA4400000, 4)                                                 # a hardware register
        with pytest.raises(ValueError):
            e.peek(0x7F000000, 4)                                                 # nothing mapped there
        assert e.peek(0x8010000C, 4) == b"\x12\x34\x56\x78" and e.battery(0) == b""   # 8 MiB; nothing saved
    finally:
        e.close()
    # the cached interpreter gives the same machine as the recompiler; -raw is the frame buffer itself; -4mb
    i = platforms.backend("n64").open(str(n64_selftest), model="ntsc-4mb-interp-raw")
    try:
        i.frames(30)
        i.input(["a"]); i.frames(2)
        assert frames(i) == 32 and img(i).size[0] == 320 and img(i).getpixel((160, 120)) == (248, 0, 0)
        assert i.peek(0x8010000C, 4) != b"\x12\x34\x56\x78"                    # no RAM above 4 MiB
        i.poke(at, bytes.fromhex("25080003"))
        i.frames(5)
        assert frames(i) == 32 + 15
    finally:
        i.close()
    sav = tmp_path / "x.sav"
    sav.write_bytes(bytes(n % 251 for n in range(296960)))
    s = platforms.backend("n64").open(str(n64_selftest), sav=str(sav))
    try:
        s.frames(10)
        assert s.battery(0) == sav.read_bytes()
        s.save_state(str(tmp_path / "withsave.state"))             # the save memory travels in the savestate
    finally:
        s.close()
    s = platforms.backend("n64").open(str(n64_selftest))
    try:
        assert s.battery(0) == b""
        s.load_state(str(tmp_path / "withsave.state"))
        assert s.battery(0) == sav.read_bytes()                     # (the core's own state holds no Controller Pak)
        s.frames(3)
        s.save_state(str(tmp_path / "again.state"))                 # and the plugins' state survives a round trip
        s.load_state(str(tmp_path / "again.state"))
        assert s.battery(0) == sav.read_bytes()
    finally:
        s.close()
    # an RSP task that never ends (WinBack with a forced story flag, 2026-12-08: retro_run did not return):
    # frames go on, and a state taken in that condition continues like the run that made it
    s = platforms.backend("n64").open(str(n64_selftest))
    try:
        s.frames(5)
        s.input(["z"]); s.frames(3); s.input([])
        s.frames(4)
        assert frames(s) == 12 and s.c.L.retro_gamedb_rsp_stuck() == 1
        s.save_state(str(tmp_path / "stuck.state"))
        s.frames(6)
        want = (frames(s), bytes(s.peek(0x80100000, 0x200)), bytes(s.peek(0xA4000000, 0x2000)))
    finally:
        s.close()
    s = platforms.backend("n64").open(str(n64_selftest))
    try:
        assert s.c.L.retro_gamedb_rsp_stuck() == 0
        s.load_state(str(tmp_path / "stuck.state"))
        assert s.c.L.retro_gamedb_rsp_stuck() == 1
        s.frames(6)
        assert (frames(s), bytes(s.peek(0x80100000, 0x200)), bytes(s.peek(0xA4000000, 0x2000))) == want
        assert want[0] == 18
    finally:
        s.close()
    sav.write_bytes(b"\x00" * 2048)
    with pytest.raises(SystemExit):
        platforms.backend("n64").open(str(n64_selftest), sav=str(sav))            # a bare .eep is not taken
    palrom = tmp_path / "p.z64"
    palrom.write_bytes(make_n64_rom.build(b"P"))
    p = platforms.backend("n64").open(str(palrom))
    try:
        p.frames(30)
        assert frames(p) == 30 and img(p).size == (640, 576) and img(p).getpixel((320, 288)) == (0, 0, 248)
    finally:
        p.close()
    for model in ("ntsc", "pal-turbo", "pal-rumble-nopak"):
        with pytest.raises(SystemExit):
            platforms.backend("n64").open(str(palrom), model=model)               # a PAL cartridge; unknown flags


def test_n64_pipeline(n64_selftest, tmp_path):
    v64 = tmp_path / "Test (U).v64"
    v64.write_bytes(_n64_orders(n64_selftest.read_bytes())[0])
    out = run("tools/intake.py", str(v64), "--slug", N64_SLUG, "--probe", "120")   # the header gives the region
    assert "byte order: v64 -> z64" in out
    gj = os.path.join(ROOT, "games", "n64", N64_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "n64" and meta["model"] == "ntsc" and meta["region"] == "na"
    assert meta["rom"] == "rom/%s.z64" % N64_SLUG and meta["title"] == "GAMEDB TEST"
    import hashlib
    assert meta["sha1"] == hashlib.sha1(n64_selftest.read_bytes()).hexdigest()     # the dump in cartridge order
    assert meta["source"]["converted_from"]["byte_order"] == "v64"
    assert open(os.path.join(ROOT, meta["rom"]), "rb").read() == n64_selftest.read_bytes()
    meta["macros"] = {"BOOT": "w30"}
    meta["ram"] = {"pad": {"addr": "80100008", "size": 4, "fmt": "hex"}, "frames": {"addr": "80100000", "size": 4}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", N64_SLUG]
    run(*P, "start", N64_SLUG)
    run(*P, "do", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program running")
    run(*P, "do", "a+dup:4,start:2,up40+cleft:2,w2,poke:80100100=2A,set:80100104=4660:2")
    st = run(*P, "status")
    assert "pad=$00009802" in st                                    # the sticky mask: A, D-pad up, Start, C left
    assert "2a" in run(*P, "peek", "80100100", "1") and "12 34" in run(*P, "peek", "80100104", "2")
    run(*P, "do", "a:30")
    run(*P, "snap", "held_a", "gameplay", "after button A was held")
    r = subprocess.run([sys.executable, *P, "export", "early", "nothing saved"], cwd=ROOT, capture_output=True,
                       text=True)
    assert r.returncode and "empty" in r.stdout                     # nothing saved in the game: refused
    run(*P, "stop")
    out = run("tools/dismips.py", N64_SLUG, "80000400", "3")        # the boot segment, from the cartridge
    assert "lui      s0, 0x8010" in out and "; = 80100000 frames" in out
    out = run("tools/dismips.py", N64_SLUG, "--route", "@ready,poke:80000400=24020007", "80000400", "1")   # live RAM
    assert "li       v0, 0x7" in out
    out = run("tools/dismips.py", N64_SLUG, "--route", "@ready", "--xref", "80100008")
    assert "sw       t3, 0x8(s0)" in out and "; = 80100008 pad" in out and "lw       t3, 0x8(s0)" in out
    out = run("tools/dismips.py", N64_SLUG, "--xref", "100008:4")   # the cartridge sweep: ROM offsets
    assert "rom 0011C8" in out and "3 references" in out
    assert "1/1 reproduce" in run("tools/shoot.py", N64_SLUG, "main", "--verify")
    run("tools/shoot.py", N64_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "n64", N64_SLUG, "shots", "main",
                                 "zz-selftest-n64_n64_na_gameplay_held_a.png")).convert("RGB")
    assert im.size == (640, 480) and im.getpixel((320, 240)) == (0, 0, 248)        # A released: blue again


# ------------------------------------------------------------------ Nintendo DS (melonDS libretro core)
NDS_SLUG = "zz-selftest-nds"


@pytest.fixture
def nds_selftest(tmp_path):
    if not os.path.exists(platforms.Nds.SO):
        pytest.skip("melonDS core not built (sh tools/setup_emu.sh nds)")
    sys.path.insert(0, os.path.dirname(__file__))
    import make_nds_rom
    rom = tmp_path / "t.nds"
    rom.write_bytes(make_nds_rom.build())
    yield rom
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "play.py"), "--name", NDS_SLUG, "stop"],
                   capture_output=True)
    for sub in ("games/nds", "work/shots/nds", "work/cache/nds", "work/intake/nds", "work/play"):
        shutil.rmtree(os.path.join(ROOT, sub, NDS_SLUG), ignore_errors=True)
    if os.path.exists(os.path.join(ROOT, "rom", NDS_SLUG + ".nds")):
        os.remove(os.path.join(ROOT, "rom", NDS_SLUG + ".nds"))


def test_nds_identify():
    sys.path.insert(0, os.path.dirname(__file__))
    import make_nds_rom
    rom = make_nds_rom.build()
    h = platforms.Nds.identify(rom)
    assert h["platform"] == "nds" and h["model"] == "ds" and h["region"] == "North America"
    assert h["header_title"] == "GAMEDB TEST" and h["game_code"] == "NGTE" and h["maker_code"] == "00"
    assert h["banner_title"] == "Game DB Test / Homebrew" and h["rom_kib"] == 128 and h["unit"] == "DS"
    assert platforms.Nds.identify(make_nds_rom.build(b"P"))["region"] == "Europe"
    assert platforms.Nds.identify(make_nds_rom.build(b"J"))["region"] == "Japan"
    for bad in (b"\x00" * 64, rom[:0x20] + b"\xff" + rom[0x21:]):                # too short; header damaged
        with pytest.raises(SystemExit):
            platforms.Nds.identify(bad)
    assert platforms.by_extension("x/GAME.NDS")[0] == "nds"
    ar = platforms.Nds.gameshark
    assert ar("02100020 12345678") == (None, 0x02100020, b"\x78\x56\x34\x12")
    assert ar("12100020 00001234") == (None, 0x02100020, b"\x34\x12") and ar("22100020 000000FF")[2] == b"\xff"
    for bad in ("52100020 00000001", "D2000000 00000000", "22100020 00000100", "02100020"):
        with pytest.raises(ValueError):
            ar(bad)


def test_nds_backend(nds_selftest, tmp_path):
    from PIL import Image
    import io
    V = 0x02100000
    opened = lambda **kw: platforms.backend("nds").open(str(nds_selftest), **kw)
    word = lambda x, off: int.from_bytes(x.peek(V + off, 4), "little")

    def colours(x):                                                    # the middle of the upper and lower screen
        im = Image.open(io.BytesIO(x.screen())).convert("RGB")
        assert im.size == (256, 384)
        return im.getpixel((128, 96)), im.getpixel((128, 288))
    red, green, blue, white = (251, 0, 0), (0, 251, 0), (0, 0, 251), (251, 251, 251)
    e = opened()
    try:
        assert word(e, 0) == 0 and e.regs()["pc"] == "02000000"                   # power-on: nothing has run
        e.frames(30)
        assert word(e, 0) == word(e, 0xC) == 30 and colours(e) == (blue, white)   # both processors, one per frame
        assert e.battery(0) == b""                                                # nothing saved so far
        for bit, key in enumerate(("a", "b", "select", "start", "right", "left", "up", "down", "r", "l")):
            e.input([key])
            e.frames(2)
            assert word(e, 4) == 1 << bit and word(e, 0x10) == 0x7F, key
        for key, ext in (("x", 0x7E), ("y", 0x7D), ("lid", 0xFF)):
            e.input([key])
            e.frames(2)
            assert word(e, 4) == 0 and word(e, 0x10) == ext, key
        assert word(e, 8) == 0x3FF and word(e, 0x1C) == 0x800                     # silence is the middle value
        heard = set()
        e.input(["mic"])
        for _ in range(10):
            e.frames(1)
            heard.add(word(e, 0x1C))
        assert len(heard) > 5                                                     # noise while blowing
        e.input(["a"])
        for x, y in ((100, 50), (0, 0), (255, 191)):
            e.touch(x, y)
            e.frames(2)
            assert (word(e, 0x14), word(e, 0x18)) == (x * 16, y * 16) and word(e, 0x10) == 0x3F
        assert colours(e) == (red, green)
        for x, y in ((256, 0), (0, 192), (-1, 5)):
            with pytest.raises(ValueError):
                e.touch(x, y)
        e.touch()
        e.input([])
        e.frames(2)
        assert colours(e) == (blue, white) and word(e, 0x10) == 0x7F
        # memory
        assert e.peek(0x027FFE00, 11) == b"GAMEDB TEST" and e.peek(V + 0x400000, 4) == e.peek(V, 4)   # mirror
        assert e.peek(0x05000000, 2) == b"\x00\x7c" and e.peek(0x05000400, 2) == b"\xff\x7f"          # palettes
        e.poke(0x03800000, b"\x11\x22")
        e.poke(0x05000002, b"\x1f\x00")
        assert e.peek(0x03800000, 2) == b"\x11\x22" and e.peek(0x05000002, 2) == b"\x1f\x00"
        for addr in (0x04000000, 0x08000000):                                     # registers, the empty GBA slot
            with pytest.raises(ValueError):
                e.peek(addr, 4)
        with pytest.raises(ValueError):
            e.poke(0xFFFF0000, b"\x00")                                           # BIOS
        e.ram_search("new == old")
        e.frames(3)
        assert "02100000" in [x["addr"] for x in e.ram_search("new == old + 3")["results"]]
        e.poke(V + 0x100, b"\x34\x12")
        e.ram_search_reset()
        e.poke(V + 0x100, b"\x35\x12")
        assert [x for x in e.ram_search("new == old + 1", wide=True)["results"]
                if x["addr"] == "02100100"][0]["value"] == 0x1235                 # little-endian
        code = e.peek(0x02000000, 0x200)
        at = 0x02000000 + code.index(bytes.fromhex("010080e2"))                   # add r0,r0,#1: frames += 1
        e.poke(at, b"\x02")                                                       # patched code is run at once
        before = word(e, 0)
        e.frames(5)
        assert word(e, 0) == before + 10
        # savestates: no hidden frame, exact continuation, also with keys and stylus held and in another machine
        e.input(["b"])
        e.touch(7, 9)
        e.frames(1)
        before, st = word(e, 0), str(tmp_path / "a.state")
        e.save_state(st)
        assert word(e, 0) == before and os.path.getsize(st) < 1 << 20
        def on(x):
            x.input(["a"]); x.touch(200, 100); x.frames(7); x.input([]); x.touch(); x.frames(5)
            x.save_state(str(tmp_path / "end.state"))
            return x.screen(), open(tmp_path / "end.state", "rb").read()
        want = on(e)
        e.load_state(st)
        assert word(e, 0) == before and on(e) == want
        saved = e.battery(0)                                                      # Select was held above
        assert len(saved) == 8192 and saved[0x1234] == 0x5A and saved.count(0xFF) == 8191
    finally:
        e.close()
    s = opened(model="ds-de")
    try:
        assert s.peek(0x027FFCE4, 1)[0] & 7 == 3                                  # the firmware's language: German
        s.load_state(st)                                                          # a fresh machine takes the state
        assert on(s) == want
    finally:
        s.close()
    sav = tmp_path / "x.sav"
    sav.write_bytes(saved)
    s = opened(sav=str(sav))
    try:
        s.frames(5)
        assert s.battery(0) == saved and s.peek(0x027FFCE4, 1)[0] & 7 == 1        # English
    finally:
        s.close()
    sav.write_bytes(b"\xff" * 512)
    with pytest.raises(SystemExit):
        opened(sav=str(sav))                                                      # not this chip's size
    for model in ("dsi", "ds-", "ds-kl"):
        with pytest.raises(SystemExit):
            opened(model=model)


def test_nds_pipeline(nds_selftest):
    out = run("tools/intake.py", str(nds_selftest), "--slug", NDS_SLUG, "--probe", "120")
    gj = os.path.join(ROOT, "games", "nds", NDS_SLUG, "game.json")
    meta = json.load(open(gj))
    assert meta["platform"] == "nds" and meta["model"] == "ds" and meta["region"] == "na", out
    assert meta["rom"] == "rom/%s.nds" % NDS_SLUG and meta["title"].startswith("Game DB Test")
    meta["macros"] = {"BOOT": "w30"}
    meta["ram"] = {"pad": {"addr": "02100008", "size": 4, "fmt": "hex"}, "frames": {"addr": "02100000", "size": 4}}
    json.dump(meta, open(gj, "w"))
    P = ["tools/play.py", "--name", NDS_SLUG]
    run(*P, "start", NDS_SLUG)
    run(*P, "do!", "BOOT")
    assert "saved" in run(*P, "checkpoint", "ready", "test program running")
    assert "frames=30" in run(*P, "status")
    run(*P, "do!", "touch:16:32:5")                                  # held 5 frames, no wait: the last one still read
    assert "frames=35" in run(*P, "status") and "00 01 00 00 00 02 00 00" in run(*P, "peek", "02100014", "8")
    run(*P, "do!", "w2,drag:0:0:100:50:11")                          # ends on the last point
    assert "frames=48" in run(*P, "status") and "40 06 00 00 20 03 00 00" in run(*P, "peek", "02100014", "8")
    run(*P, "do!", "touch:128:96,a+x:4,w2")                           # as a key press: held, then the wait
    st = run(*P, "status")
    assert "frames=102" in st and "pad=$00000001" in st
    assert "7f 00 00 00 00 00 00 00 ff 0f" in run(*P, "peek", "02100010", "10")      # the stylus is lifted
    run(*P, "do!", "gs:22100101 0000002A,w2")
    assert "2a" in run(*P, "peek", "02100101", "1")
    r = subprocess.run([sys.executable, *P, "export", "early", "nothing saved"], cwd=ROOT, capture_output=True,
                       text=True)
    assert r.returncode and "empty" in r.stdout                     # nothing saved in the game: refused
    run(*P, "do", "a:30")
    run(*P, "snap", "both", "gameplay", "both screens")
    run(*P, "stop")
    assert "1/1 reproduce" in run("tools/shoot.py", NDS_SLUG, "main", "--verify")
    run("tools/shoot.py", NDS_SLUG, "main", "--publish-only")
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "games", "nds", NDS_SLUG, "shots", "main",
                                 "zz-selftest-nds_nds_na_gameplay_both.png")).convert("RGB")
    assert im.size == (256, 384) and im.getpixel((128, 96)) == (0, 0, 251)
