import os, sys
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import dis6502  # noqa: E402


def test_modes_branch_and_truncation():
    code = bytes([0xA9, 0x01, 0x8D, 0x00, 0x20, 0xD0, 0xFE, 0x02, 0x4C])
    out = dis6502.dis(code, 0xC000, 6, 0xC000)
    assert out[0].endswith("LDA #$01")
    assert out[1].endswith("STA $2000")
    assert out[2].endswith("BNE $C005")       # branch to itself
    assert out[3].endswith(".db $02")         # illegal opcode
    assert out[4].endswith(".db $4C")         # JMP cut off at the bank end


def test_macro_arguments():
    import emu, pytest

    class G:
        macros = {"WARP": "poke:003D={0},poke:003B={1},left,w30", "GO": "WARP:02:05,up"}
    assert emu.expand(G, emu.split("GO")) == ["poke:003D=02", "poke:003B=05", "left", "w30", "up"]
    assert emu.expand(G, emu.split("set:0040=100:2")) == ["set:0040=100:2"]
    with pytest.raises(ValueError):
        emu.expand(G, emu.split("WARP:02"))


def test_shot_file_names():
    import intake, pytest, shoot
    g = {"slug": "might-and-magic-2", "platform": "nes", "region": "na"}
    assert shoot.stem(g, "main", "battle", "battle_slime") == "might-and-magic-2_nes_na_battle_battle_slime"
    assert shoot.stem(g, "compare-maze", "gameplay", "maze_f1") == "might-and-magic-2_nes_na_gameplay_maze_f1.compare-maze"
    assert shoot.stem(g, "seq-fly", "map", "05_town_map") == "might-and-magic-2_nes_na_map_seq-fly_05_town_map"
    # set `start`: the step number before the area, so a folder listing is the play order
    assert shoot.stem(g, "start", "boot", "01_crack_note") == "might-and-magic-2_nes_na_01_boot_crack_note.start"
    with pytest.raises(SystemExit):
        shoot.stem(g, "start", "boot", "crack_note")        # start ids are numbered
    assert shoot.set_file(g, "main", "sheet.png") == "might-and-magic-2_nes_na_set_sheet.png"
    assert shoot.set_file(g, "seq-fly", "full.gif") == "might-and-magic-2_nes_na_set_seq-fly_full.gif"
    # the first four fields hold no `_`: a name splits back into its parts
    assert shoot.stem(g, "main", "battle", "battle_slime").split("_", 4) == [
        "might-and-magic-2", "nes", "na", "battle", "battle_slime"]
    for bad in (dict(g, region=None), dict(g, slug="wizardry_nes")):
        with pytest.raises(SystemExit):
            shoot.stem(bad, "main", "battle", "x")
    with pytest.raises(SystemExit):
        shoot.stem(g, "jp_tour", "battle", "x")             # set names: words joined by `-`
    with pytest.raises(SystemExit):
        shoot.stem(g, "main", "set", "x")                   # reserved for set files
    assert intake.region_of({"region": "Japan"}) == "jp" and intake.region_of({"region": "PAL"}) == "eu"
    assert intake.region_of({"region": "NTSC"}) is None and intake.region_of({"region": "Overseas"}) is None


def test_lenses_check(tmp_path):
    """tools/lenses.py: shots named in none of the three design lenses and rows without a shot are listed."""
    import json, types
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
    import lenses
    d = tmp_path / "g"
    (d / "shots" / "main").mkdir(parents=True)
    (d / "design").mkdir()
    shots = [{"id": i, "category": "system", "caption": i, "file": "g_dos_na_system_%s.png" % i}
             for i in ("bash", "bash_wall", "trade", "title")]
    (d / "shots" / "main" / "index.json").write_text(json.dumps({"shots": shots}))
    game = types.SimpleNamespace(dir=str(d))
    assert lenses.check(game)[0] == 2                                   # documents missing
    (d / "design" / "systems.md").write_text(
        "| Group | System | Shots | Status |\n|---|---|---|---|\n| Verbs | Bash | `bash` | shown |\n"
        "| Verbs | Trade | | open |\n| Chance | Hidden roll | none: no screen of its own | described |\n")
    (d / "design" / "interface.md").write_text(
        "| Screen | Shots |\n|---|---|\n| Bash prompt | `bash`, g_dos_na_system_title.png |\n")
    assert lenses.check(game)[0] == 2                                   # content.md still missing
    (d / "design" / "content.md").write_text("| Item | Shots |\n|---|---|\n| Club | `trade` |\n")
    code, out = lenses.check(game)
    text = "\n".join(out)
    assert code == 1 and "systems.md uses 1, interface.md uses 2, content.md uses 1; in two or more: 1" in text
    assert "in no document: bash_wall" in text and "in no document: trade" not in text
    assert "in no document: bash (" not in text                         # `bash` does not count for bash_wall
    assert "systems.md:4 row without a shot or a reason: Verbs" in text and "Hidden roll" not in text


def test_game_tables_match_game_json():
    """README.md and docs/status.md carry the tables tools/gamestable.py writes from the game.json files."""
    import gamestable
    assert gamestable.main(["--check"]) == 0, "run python3 tools/gamestable.py"
    rows = gamestable.games()
    assert all(g["work"] for g in rows) and len({g["id"] for g in rows}) == len(rows)


def test_x3_png_and_gif(tmp_path):
    from PIL import Image
    import x3
    a, b = Image.new("RGB", (8, 6), (255, 0, 0)), Image.new("RGB", (8, 6), (0, 0, 255))
    a.save(tmp_path / "a.png")
    a.save(tmp_path / "c.gif", save_all=True, append_images=[b], duration=[40, 120], loop=0)
    assert x3.main([str(tmp_path)]) == 0
    assert Image.open(tmp_path / "3x" / "a.png").size == (24, 18)
    g = Image.open(tmp_path / "3x" / "c.gif")
    assert g.size == (24, 18) and g.n_frames == 2
    g.seek(1)
    assert g.info["duration"] == 120
    x3.main([str(tmp_path / "a.png"), "--scale", "2", "--out", str(tmp_path / "big")])
    assert Image.open(tmp_path / "big" / "a.png").size == (16, 12)


def test_dis68k_decodes_and_finds_references():
    import importlib.util
    if importlib.util.find_spec("capstone") is None:
        pytest.skip("capstone not installed")
    import dis68k
    code = bytes.fromhex("4A38C818" "4E75")          # tst.b $c818.w ; rts
    ins = list(dis68k.engine().disasm(code, 0x1000))
    assert [i.mnemonic for i in ins] == ["tst.b", "rts"]
    assert dis68k.targets(ins[0].op_str) == [0xFFC818]
    assert "; flag" in dis68k.line(ins[0], {0xFFC818: "flag"})


def test_dismips_decodes_and_follows_lui_pairs():
    import dismips
    d = lambda w, pc=0x80001000: "%s %s" % dismips.decode(w, pc)        # noqa: E731
    assert d(0) == "nop " and d(0x3C088012) == "lui t0, 0x8012" and d(0x2508D3B0) == "addiu t0, t0, -0x2C50"
    assert d(0x8FBF0014) == "lw ra, 0x14(sp)" and d(0x03E00008) == "jr ra" and d(0x0C000400) == "jal 80001000"
    assert d(0x1520FFFB, 0x80025C20) == "bne t1, zero, 80025C10" and d(0x00801025) == "move v0, a0"
    assert d(0x46020100) == "add.s f4, f0, f2" and d(0x4602003C) == "c.lt.s f0, f2" and d(0x45010003) == "bc1t 80001010"
    assert d(0xE7A40010) == "swc1 f4, 0x10(sp)" and d(0x0002103F) == "dsra32 v0, v0, 0" and d(0x42000018) == "eret "
    assert dismips.decode(0xFC000000, 0)[0] == "sd" and dismips.decode(0x70000000, 0)[0] == ".word"
    t = dismips.Tracker()
    code = [0x3C028010, 0x8C431234, 0x3C048010, 0x0C000400, 0x24845678, 0x8C450000, 0x8C860004]
    hits = [t.step(w, 0x80002000 + 4 * i) for i, w in enumerate(code)]
    # lui v0 / lw v1,0x1234(v0); lui a0 / jal / addiu a0 (delay slot); after the call v0 is gone and a0 is too
    assert hits == [None, 0x80101234, None, 0x80001000, 0x80105678, None, None]
    assert dismips.spans(["100008:4", "8033B21E"]) == [(0x80100008, 0x8010000C), (0x8033B21E, 0x8033B21F)]


def test_aspect_rule_rowdoubles_flattened_frames(tmp_path, capsys):
    """game.json "aspect" (owner's rule 2026-11-21, per game): 640x200 is row-doubled with "rowdouble", kept with
    "native", and warned about with no decision; square-pixel frames are never touched; shoot.py spots them."""
    import platforms, shoot
    from PIL import Image

    class Fake(platforms.Libretro):
        def __init__(self, size):
            self.size = size

        def image(self):
            im = Image.new("RGB", self.size)
            im.putpixel((0, 1), (255, 0, 0))
            return im

    e = Fake((640, 200))
    e.aspect = "rowdouble"
    im = e.shaped()
    assert im.size == (640, 400)
    assert im.getpixel((0, 2)) == im.getpixel((0, 3)) == (255, 0, 0) and im.getpixel((0, 1)) == (0, 0, 0)
    e.aspect = "native"
    assert e.shaped().size == (640, 200)
    e.aspect = None
    assert e.shaped().size == (640, 200)
    assert "ask the owner" in capsys.readouterr().err
    sq = Fake((320, 200))
    sq.aspect = "rowdouble"
    assert sq.shaped().size == (320, 200)
    p = tmp_path / "a.png"
    Image.new("RGB", (640, 200)).save(p)
    assert shoot.flattened(str(p))
    Image.new("RGB", (640, 400)).save(p)
    assert not shoot.flattened(str(p))
    Image.new("RGB", (320, 480)).save(p)
    assert shoot.flattened(str(p))


def test_aspect_rule_coldoubles_tall_frames(capsys):
    """PlayStation 320x480 (interlaced, pixels twice as wide as high): "coldouble" doubles each column to 640x480;
    320x240 and 640x480 frames of the same game are left alone; no decision warns."""
    import platforms
    from PIL import Image

    class Fake(platforms.Libretro):
        def __init__(self, size):
            self.size = size

        def image(self):
            im = Image.new("RGB", self.size)
            im.putpixel((1, 0), (255, 0, 0))
            return im

    e = Fake((320, 480))
    e.aspect = "coldouble"
    im = e.shaped()
    assert im.size == (640, 480)
    assert im.getpixel((2, 0)) == im.getpixel((3, 0)) == (255, 0, 0) and im.getpixel((1, 0)) == (0, 0, 0)
    for size in ((320, 240), (640, 480), (640, 200)):
        f = Fake(size)
        f.aspect = "coldouble"
        assert f.shaped().size == size
    e.aspect = None
    assert e.shaped().size == (320, 480)
    assert "coldouble" in capsys.readouterr().err


def test_hirestext_learn_and_read():
    """Hi-res text: a line taught at one place and pixel phase is read back at another (tools/hirestext.py)."""
    import random
    import hirestext as H
    H.H = 8
    rnd = random.Random(5)
    shapes = {ch: bytes([0x00] + [rnd.randrange(1, 0x7F) | 0x01 for _ in range(6)] + [0x00]) for ch in "abcdeHlo"}

    def draw(rows, y, x, text):
        for i, ch in enumerate(text):
            if ch != " ":
                for r, b in enumerate(shapes[ch]):
                    rows[y + r] |= b << (x + 7 * i)

    rows = [0] * 192
    draw(rows, 40, 15, "Hello abc")
    draw(rows, 100, 70, "cab ode")
    font = {}
    rep = H.learn(rows, font, ["Hello abc", "cab ode"])
    assert rep[0].startswith("row  41 x  15") and rep[1].startswith("row 101 x  70"), rep     # top row with ink
    rows2 = [0] * 192
    draw(rows2, 17, 3, "a bead")
    draw(rows2, 150, 141, "Hello")
    assert [(y, H.clean(s)) for y, s in H.read_rows(rows2, font)] == [(18, "a bead"), (151, "Hello")]
    inverse = [r ^ ((1 << 280) - 1) for r in rows2]                 # dark letters on a light window
    assert [H.clean(s) for _, s in H.read_rows(inverse, font)] == ["a bead", "Hello"]
def test_start_ids_repeating_category(tmp_path):
    import json, shoot
    (tmp_path / "index.json").write_text(json.dumps({"shots": [{"id": "02_menu_old"}]}))
    shots = [{"id": "01_boot_logo", "category": "boot"}, {"id": "02_menu_old", "category": "menu"},
             {"id": "03_logo", "category": "boot"}, {"id": "04_menus", "category": "menu"}]
    assert shoot.start_ids_repeating_category(shots, str(tmp_path)) == ["01_boot_logo"]


def test_cachecheck_mem_diff():
    import cachecheck
    a = [(0x100, bytes(64))]
    b = [(0x100, bytes(4) + b"\x01" + bytes(10) + b"\x02" + bytes(40) + b"\x03" + bytes(7))]
    assert cachecheck.mem_diff(a, b, 5) == [[0x104, 0x10F], [0x138, 0x138]]
    assert cachecheck.mem_diff(a, b, 1) == [[0x104, 0x10F]]


def test_shoot_sync_list_takes_captions_from_shots_txt(tmp_path):
    import json, shoot
    (tmp_path / "index.json").write_text(json.dumps({"shots": [
        {"id": "a", "category": "menu", "caption": "old"}, {"id": "b", "category": "menu", "caption": "same"}]}))
    (tmp_path / "shots.txt").write_text("a | battle | new caption | w10\nb | menu | same | w10\n")
    assert shoot.sync_list(str(tmp_path)) == 1
    s = json.loads((tmp_path / "index.json").read_text())["shots"]
    assert (s[0]["caption"], s[0]["category"]) == ("new caption", "battle") and s[1]["caption"] == "same"


def test_long_waits_while_values_are_held():
    import emu
    toks = ["freeze:C0=01", "w5", "w60", "w10*6", "unfreeze", "w90", "gs:010203", "w11"]
    assert emu.long_waits_held(toks) == ["w60", "w11"]


def test_scratch_checkpoints(tmp_path, monkeypatch):
    import json, emu
    g = tmp_path / "games" / "gb" / "demo"
    g.mkdir(parents=True)
    (g / "game.json").write_text(json.dumps({"platform": "gb", "rom": "rom/demo.gb"}))
    (g / "checkpoints.txt").write_text("title | title | pow,start\n")
    monkeypatch.setattr(emu, "GAMES", str(tmp_path / "games"))
    monkeypatch.setattr(emu, "WORK", str(tmp_path / "work"))
    game = emu.Game("gb/demo")
    assert game.scratch_used("@title,a") == []
    sf = game.scratch_file()
    os.makedirs(os.path.dirname(sf))
    open(sf, "w").write("probe | try | @title,b\ndeeper | more | @probe,a\n")
    assert [c["name"] for c in game.checkpoints()] == ["title", "probe", "deeper"]
    assert [c["name"] for c in game.checkpoints(scratch=False)] == ["title"]
    assert game.scratch_used("@deeper,w5") == ["deeper", "probe"]
    assert emu.resolve(game, "@deeper") == ["pow", "start", "b", "a"]
    open(sf, "a").write("title | clash | pow\n")
    with pytest.raises(SystemExit):
        game.checkpoints()


def test_basicvars_floats_and_variables():
    """Microsoft BASIC floats round-trip; a variable table reads back (tools/basicvars.py, set:...:msfloat)."""
    import basicvars as B, emu
    for x in (0, 1, -1, 44, 4321, 8973, 65535, 0.5, -123456):
        assert B.fl(B.tofloat(x)) == x
    assert B.tofloat(4321).hex().upper() == "8D07080000"
    assert emu.encode_value(4321, 5, "msfloat") == B.tofloat(4321)
    mem = bytearray(0xC000)
    var = 0x0900
    mem[0x67:0x6F] = bytes([0x01, 0x08, var & 0xFF, var >> 8, (var + 21) & 0xFF, (var + 21) >> 8,
                            (var + 21) & 0xFF, (var + 21) >> 8])
    mem[var:var + 7] = b"GO" + B.tofloat(57)                         # GO = 57
    mem[var + 7:var + 14] = bytes([0xC8, 0xD0, 0x01, 0x2C, 0, 0, 0])  # HP% = 300
    mem[var + 14:var + 21] = bytes([ord("N"), 0x80 | ord("A"), 3, 0x00, 0x0A, 0, 0])  # NA$ -> 0A00
    mem[0x0A00:0x0A03] = bytes(0x80 | c for c in b"RYZ")
    assert B.Basic(mem, "apple2").variables() == [(var + 2, "GO", 57), (var + 9, "HP%", 300), (var + 16, "NA$", "'RYZ'")]


def _forked_job(job):
    import time
    if job == "hangs":
        time.sleep(600)
    return job.upper()


def test_run_forked_kills_a_job_over_the_limit():
    """A route that never comes back is killed after the limit; the others' results still arrive, in order."""
    import time, emu as E
    t = time.time()
    res = list(E.run_forked(_forked_job, ["a", "hangs", "b"], 3, limit=2, late=lambda j: "late:" + j))
    assert res == ["A", "late:hangs", "B"]
    assert time.time() - t < 30
    assert list(E.run_forked(_forked_job, ["a", "b"], 2)) == ["A", "B"]


def test_preview_names_captions_over_the_limit(tmp_path, capsys):
    import preview
    f = tmp_path / "plan.txt"
    f.write_text("ok | menu | short | a\nlong | menu | %s | b\ncand | c,d\n" % ("x" * 81), encoding="utf-8")
    assert preview.read_lines(str(f)) == [("ok", "a"), ("long", "b"), ("cand", "c,d")]
    out = capsys.readouterr().out
    assert "long" in out and "81 characters (limit 80)" in out and "ok " not in out


def test_strip_captions_are_wrapped_not_cut():
    """A sequence strip shows whole captions (they were cut at 26 characters whatever the tile's width)."""
    from PIL import Image, ImageDraw
    import shoot
    dr = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    text = "A pressed: off the wall, in the open with the soldier ahead"
    wide, narrow = shoot.wrap_label(dr, text, 636), shoot.wrap_label(dr, text, 156)
    assert wide == [text] and len(narrow) > 1 and " ".join(narrow) == text
    assert all(dr.textlength(l) <= 156 for l in narrow)
    assert shoot.wrap_label(dr, "", 100) == [""] and len(shoot.wrap_label(dr, "x" * 200, 60)) == 1
