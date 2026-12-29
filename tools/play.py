"""Persistent play session for any registered game: one emulator kept running, driven by short commands
(~1 s each), with capture built in. Every session knows its replayable route, so each snapshot and checkpoint
is reproducible from power-on (states are a cache, routes are the record).

  python3 tools/play.py start GAME [--route "@title"] [--model M]   power on (or start at a checkpoint/route)
  python3 tools/play.py do "right:30,a"      play tokens (tools/emu.py syntax), then settle; prints the
                                             screenshot path (native size), whether it settled, the call
                                             number of this session, PC and the game.json RAM watch
  python3 tools/play.py do! "a,w5"           same without the final settle (catch a moving frame)
  python3 tools/play.py undo [N]             back to before the last N do/do!/record (default 1; up to 10 kept)
  python3 tools/play.py shot [PATH] [--scale N]
                                             screenshot only (default work/play/NAME/last.png). Pictures are
                                             native size: an enlarged one costs several times more to look at.
                                             --scale N (nearest neighbour) only when small text cannot be read;
                                             a game that always needs it: game.json "look_scale": 2
  python3 tools/play.py snap ID CATEGORY "caption" [--set SET]
                                             capture the current frame for the database: native PNG into
                                             work/shots/PLATFORM/GAME/SET/ (default set: main), its line (with the full
                                             route) appended to that set's shots.txt and index.json. File name:
                                             <game>_<platform>_<region>_<CATEGORY>_<ID>[.<SET>].png (tools/shoot.py)
  python3 tools/play.py recaption ID "caption" [--set SET]    change a shot's caption (no replay)
  python3 tools/play.py unsnap ID [--set SET] [--game GAME]   remove a shot from the working set (with --game:
                                                              no running session needed; also for recaption)
  python3 tools/play.py text                                  the text screen as text (DOS text modes, Apple II
                                                              text page): cheaper and more exact than a picture
  python3 tools/play.py record ID CATEGORY FRAMES "caption" [--every K] [--poster P] [--set SET]
                                             clip: record FRAMES frames from now (every Kth kept, default 2) as
                                             NAME.gif (poster NAME.png; NAME as for snap) into the set, route + `rec:N:K`
                                             in its shots.txt; the session moves on by FRAMES frames; prints
                                             work/play/NAME/clip_ID.png (every kept frame, numbered) - pick a
                                             poster still with --poster P (kept frame number; -1 = last)
  python3 tools/play.py checkpoint NAME "description" [--scratch]
                                             save a state and add `NAME | description | route` to
                                             games/PLATFORM/GAME/checkpoints.txt (a line of the same name is replaced
                                             where it stands); --scratch: to work/scratch/PLATFORM/GAME/checkpoints.txt
                                             instead (exploration stops: not committed, usable as @NAME in this
                                             container; shoot.py --publish refuses shots built on them)
  python3 tools/play.py export NAME "description" [--state]
                                             after saving IN THE GAME: write the battery save to
                                             games/PLATFORM/GAME/saves/NAME.sav (committed; loads in any emulator as
                                             <rom name>.sav, and in routes as sav:NAME) and document it in
                                             games/PLATFORM/GAME/saves/README.md; --state also writes NAME.state
                                             (SameBoy savestate of this exact moment, SameBoy only)
  python3 tools/play.py goto NAME            jump to a checkpoint (built from its route if not cached; a macro
                                             edited since it was cached changes its route, so it is rebuilt)
  python3 tools/play.py route                the current route (replay it with emu.py or a shots.txt line)
  python3 tools/play.py status               call number, PC/bank + every game.json "ram" watch value
  python3 tools/play.py peek ADDR [N] | poke ADDR HEX
  python3 tools/play.py find "EXPR" | find list | find reset
                                             RAM search (cheat-search style, narrows each call): e.g. lose a
                                             life, `find "new == old - 1"`; repeat until a few addresses remain
  python3 tools/play.py dump [NAME] [--bin] save work/save RAM to work/play/<session>/dump_NAME.json (default
                                             NAME: dN, numbered); keys are hex addresses without 0x; --bin also
                                             writes the bytes raw, dump_NAME_<base>.bin per searched range
  python3 tools/play.py diff A [B] [--range LO-HI] [--max N] [--wide] [--stable C]
                                             bytes that differ between dumps A and B (B omitted: RAM now),
                                             only in LO-HI (hex) if given, N rows (default 80, 0 = all);
                                             --wide: 16-bit values; --stable C: only addresses equal in C and A
                                             (changed by the step A -> B, not before it);
                                             e.g. dump before a step, step, `diff before`;
                                             the dump file maps hex addresses without 0x ("6F00") to values
  python3 tools/play.py sample "TOKENS" [N]  run TOKENS N times (default 12) from here, tile a frame after each into
                                             work/play/<session>/sample.png, then go back (route unchanged): pick
                                             the frame of typing text, then do! the tokens that many times
  python3 tools/play.py stop

--name N on any command runs a parallel session (default 'main'). Log: work/play/NAME/log.txt.
"""
import json, os, re, shutil, socket, socketserver, subprocess, sys, time

UNDO_DEPTH = 10        # levels of `undo` kept (one savestate each in work/play/NAME/)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
PLAY = os.path.join(ROOT, "work", "play")


def sdir(name):
    return os.path.join(PLAY, name)


def sock_path(name):
    return os.path.join("/tmp", "gamedb_play_%s_%d.sock" % (name, os.getuid()))


def _pixels(png):
    import io
    from PIL import Image
    return Image.open(io.BytesIO(png)).convert("RGB").tobytes()


def rel(p):
    return os.path.relpath(p, ROOT)


# ------------------------------------------------------------------ server
class Session:
    def __init__(self, slug, route, model, name):
        import emu
        self.E, self.name = emu, name
        self.game = emu.Game(slug)
        self.model = model or self.game.model
        self.dir = sdir(name)
        os.makedirs(self.dir, exist_ok=True)
        route = route or "pow"
        self.emu, rest, _ = emu.start(self.game, route, self.model)
        emu.play(self.emu, self.game, rest)
        toks = emu.split(route)
        self.base = toks[0] if toks and toks[0].startswith("@") else "pow"
        self.toks = [t for t in toks if not t.startswith("@") and t != "pow"]
        self.undos = []         # stack of (state file, route tokens, held values), newest last
        self.n = 0
        self.calls = 0          # commands handled: the budget of a dispatch is counted in these
        # a loaded state has no rendered frame yet: snap refuses until a `do` has run frames
        self.stale = bool(rest == [] and route.split(",")[0].startswith("@"))
        self.meta_mtime = os.path.getmtime(os.path.join(self.game.dir, "game.json"))

    def reload_game(self):
        """Pick up game.json edits (new macros, RAM watches) without restarting the session."""
        p = os.path.join(self.game.dir, "game.json")
        if os.path.getmtime(p) != self.meta_mtime:
            self.game = self.E.Game(self.game.id)
            self.meta_mtime = os.path.getmtime(p)

    def route(self):
        return ",".join([self.base] + self.toks)

    def power_on_route(self, route=None, seen=()):
        """The route with its checkpoint chain written out from power-on, macro names kept (for save READMEs: a
        checkpoint can later be rebuilt from the exported save itself, so its name alone may become circular)."""
        toks = [t for t in self.E.split(route or self.route()) if t]
        if toks and toks[0].startswith("@"):
            name = toks[0][1:]
            cps = {c["name"]: c for c in self.game.checkpoints()}
            if name in seen or name not in cps:
                return ",".join(toks)
            return ",".join([self.power_on_route(cps[name]["route"], seen + (name,))] + toks[1:])
        return ",".join(toks)

    def watch(self):
        out = []
        for k, v in self.game.ram().items():
            n = int(v.get("size", 1))
            b = self.emu.peek(int(v["addr"], 16), n)
            endian = getattr(self.emu, "ENDIAN", "le")      # the CPU's byte order (68000: big-endian)
            fmt = v.get("fmt", endian)
            if fmt == "float":        # IEEE float in the CPU's byte order (positions in N64 games)
                import struct
                out.append("%s=%.2f" % (k, struct.unpack(("<" if endian == "le" else ">") + "fd"[n == 8], bytes(b))[0]))
            elif fmt == "bcd":        # packed BCD, most significant byte first (as most GB games store money)
                out.append("%s=%s" % (k, b.hex().lstrip("0") or "0"))
            elif fmt == "hex":        # as the playbook writes it (coordinates, ids, flags), in the CPU's byte order
                out.append("%s=$%0*X" % (k, 2 * n, int.from_bytes(b, "big" if endian == "be" else "little")))
            else:
                out.append("%s=%d" % (k, int.from_bytes(b, "big" if fmt == "be" else "little")))
        r = self.emu.regs()
        return "call=%d pc=%s bank=%s  %s" % (self.calls, r["pc"], r.get("bank"), " ".join(out))

    def shot(self, path=None, scale=None):
        path = path or os.path.join(self.dir, "last.png")
        self.emu.screen_png(path)
        scale = int(scale or self.game.meta.get("look_scale", 1))
        if scale > 1:
            self.E.enlarge(path, path, scale)
        return path

    def push_undo(self):
        """Save the state before a step; returns the state file (the oldest level beyond UNDO_DEPTH is dropped)."""
        self.n_undo = getattr(self, "n_undo", 0) + 1
        path = os.path.join(self.dir, "undo_%d.state" % (self.n_undo % (UNDO_DEPTH + 1)))
        self.emu.save_state(path)
        self.undos.append((path, list(self.toks), list(getattr(self.emu, "freezes", []))))
        del self.undos[:-UNDO_DEPTH]
        return path

    def do(self, seq, settle=True):
        self.reload_game()
        self.stale = False
        raw = [t for t in self.E.split(seq) if t != "pow"]
        toks = self.E.expand(self.game, raw)
        back = self.push_undo()
        try:
            self.E.play(self.emu, self.game, toks)
        except Exception:
            # a bad token (or a failing `change`) stops after the tokens before it ran: those presses are in
            # the machine but not in the route. Roll back so the session never drifts from its route.
            _, _, freezes = self.undos.pop()
            self.emu.load_state(back)
            self.emu.freezes = freezes
            raise
        settled = None
        if settle:
            settled, _ = self.E.settle(self.emu, self.game)
            raw = raw + ["settle"]
        self.toks += raw        # the route keeps macro names (readable; follows macro fixes)
        self.n += 1
        p = self.shot(os.path.join(self.dir, "%03d.png" % self.n))
        shutil.copyfile(p, os.path.join(self.dir, "last.png"))
        note = "" if settled is None else ("" if settled else "  (screen still changing: animated?)")
        with open(os.path.join(self.dir, "log.txt"), "a") as f:
            f.write("%03d %s -> %s%s\n" % (self.n, seq, rel(p), note))
        return "%s%s\n%s" % (rel(p), note, self.watch())

    def sample(self, seq, n):
        """Run SEQ n times from here, one frame after each run, tiled into sample.png; then return to the state
        before (the route is unchanged). For typewriter text and auto-advancing messages: pick a frame, then
        `do! "<SEQ repeated i times>"` reaches it exactly."""
        self.reload_game()
        toks = self.E.expand(self.game, [t for t in self.E.split(seq) if t != "pow"])
        back = os.path.join(self.dir, "sample.state")
        self.emu.save_state(back)
        freezes = list(getattr(self.emu, "freezes", []))
        paths = []
        try:
            for i in range(1, n + 1):
                self.E.play(self.emu, self.game, toks)
                p = os.path.join(self.dir, "sample_%02d.png" % i)
                self.emu.screen_png(p)
                paths.append(p)
        finally:
            self.emu.load_state(back)
            self.emu.freezes = freezes
        self.stale = True
        out = os.path.join(self.dir, "sample.png")
        self.E.sheet(paths, out, cols=6, labels=[str(i) for i in range(1, n + 1)])
        return "%s (%d frames; frame i = do! with \"%s\" repeated i times; state unchanged)" % (rel(out), n, seq)

    def edit_shot(self, cmd, sid, caption, set_="main"):
        """unsnap: remove a shot from the working set (shots.txt, index.json, its images). recaption: change its
        caption in both files. No replay; index.md and the sheet are rebuilt."""
        import shoot
        d = os.path.join(ROOT, "work", "shots", self.game.id, set_)
        lst, ip = os.path.join(d, "shots.txt"), os.path.join(d, "index.json")
        if not (os.path.exists(lst) and os.path.exists(ip)):
            return "error: no working set %s" % os.path.relpath(d, ROOT)
        idx = json.load(open(ip, encoding="utf-8"))
        shot = next((s for s in idx["shots"] if s["id"] == sid), None)
        if shot is None:
            return "error: no shot %r in set %s" % (sid, set_)
        lines = open(lst, encoding="utf-8").read().splitlines()
        if cmd == "unsnap":
            idx["shots"] = [s for s in idx["shots"] if s["id"] != sid]
            lines = [l for l in lines if l.split("|")[0].strip() != sid]
            for f in shoot.files_of(shot):
                if os.path.exists(os.path.join(d, f)):
                    os.remove(os.path.join(d, f))
        else:
            if not caption:
                return 'usage: play.py recaption ID "new caption"'
            shot["caption"] = caption
            out = []
            for l in lines:
                parts = [x.strip() for x in l.split("|")]
                if parts[0] == sid and len(parts) >= 4:
                    parts[2] = caption.replace("|", "/")
                    l = " | ".join(parts[:3]) + " | " + "|".join(l.split("|")[3:]).strip()
                out.append(l)
            lines = out
        open(lst, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        json.dump(idx, open(ip, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        shoot.reindex(self.game, d)
        return "%s %s (%d shots in %s); publish again to update games/%s/shots/%s/" % (
            "removed" if cmd == "unsnap" else "recaptioned", sid, len(idx["shots"]), set_, self.game.id, set_)

    def snap(self, sid, cat, caption, set_="main"):
        if not re.match(r"^[a-z0-9_]+$", sid):
            return "error: id must be lowercase a-z0-9_ (area_thing)"
        import shoot
        if shoot.check_category(cat):
            return shoot.check_category(cat)
        if self.stale:
            return ("error: the screen is stale after goto/undo/start at a checkpoint (the frame shown is not this "
                    "state's); run `do settle` (or `do! w1`) first, then snap")
        d = os.path.join(ROOT, "work", "shots", self.game.id, set_)
        os.makedirs(d, exist_ok=True)
        import shoot
        native = os.path.join(d, shoot.stem(self.game.meta, set_, cat, sid) + ".png")
        before = open(native, "rb").read() if os.path.exists(native) else None
        self.emu.screen_png(native)
        unchanged = before is not None and _pixels(before) == _pixels(open(native, "rb").read())
        a = self.emu.screen()
        self.emu.save_state(os.path.join(self.dir, "snap.state"))
        self.emu.frames(self.game.settle_step)
        settled = a == self.emu.screen()
        self.emu.load_state(os.path.join(self.dir, "snap.state"))
        route = self.route()
        if not route.endswith(",settle"):
            route += ",!"
        lines = [l for l in (open(os.path.join(d, "shots.txt"), encoding="utf-8").read().splitlines()
                             if os.path.exists(os.path.join(d, "shots.txt")) else [])
                 if not l.startswith(sid + " ")]
        lines.append("%s | %s | %s | %s" % (sid, cat, caption.replace("|", "/"), route))
        open(os.path.join(d, "shots.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
        import shoot
        shoot.index_update(self.game, d, {"id": sid, "category": cat, "caption": caption, "route": route,
                                          "settled": settled, "model": self.model, "source": "play.py snap"})
        same = shoot.twins(d, sid)
        try:
            waits = self.E.long_waits_held(self.E.resolve(self.game, route))
        except (ValueError, SystemExit):
            waits = []
        scratch = self.game.scratch_used(route)
        return "%s%s%s%s%s%s" % (
            rel(native), "" if settled else "  (not settled: animated frame, check it)",
            "  (UNCHANGED: identical to the PNG this id already had)" if unchanged else "",
            "  (IDENTICAL picture to: %s - retake or unsnap one)" % ", ".join(same) if same else "",
            "  (WARNING: long wait(s) %s while values are frozen: held values are applied between tokens only; "
            "write w10*N)" % ", ".join(sorted(set(waits))) if waits else "",
            "  (route starts from scratch checkpoint(s) %s: publish refuses it until they are in checkpoints.txt)"
            % ", ".join(scratch) if scratch else "")

    def record(self, sid, cat, frames, caption, every=2, set_="main", poster=0):
        if not re.match(r"^[a-z0-9_]+$", sid):
            return "error: id must be lowercase a-z0-9_ (area_thing)"
        import shoot
        if shoot.check_category(cat):
            return shoot.check_category(cat)
        if self.stale:
            return "error: the screen is stale after goto/undo; run `do settle` (or `do! w1`) first"
        import shoot
        d = os.path.join(ROOT, "work", "shots", self.game.id, set_)
        os.makedirs(d, exist_ok=True)
        self.push_undo()
        n, k, p = int(frames), int(every), int(poster)
        clip = shoot.clip_files(self.game, self.emu, shoot.stem(self.game.meta, set_, cat, sid), d, n, k, p)
        kept = clip.pop("_frames")
        tok = "rec:%d:%d" % (n, k) + (":%d" % p if p else "")
        route = self.route() + "," + tok
        self.toks.append(tok)
        sheet_p = os.path.join(self.dir, "clip_%s.png" % sid)
        tmp = []
        for i, png in enumerate(kept):
            t = os.path.join(self.dir, "_clipf_%03d.png" % i)
            open(t, "wb").write(png)
            tmp.append(t)
        self.E.sheet(tmp, sheet_p, cols=8, labels=["%d (f+%d)" % (i, i * k) for i in range(len(tmp))])
        for t in tmp:
            os.remove(t)
        lines = [l for l in (open(os.path.join(d, "shots.txt"), encoding="utf-8").read().splitlines()
                             if os.path.exists(os.path.join(d, "shots.txt")) else [])
                 if not l.startswith(sid + " ")]
        lines.append("%s | %s | %s | %s" % (sid, cat, caption.replace("|", "/"), route))
        open(os.path.join(d, "shots.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
        shoot.index_update(self.game, d, {"id": sid, "category": cat, "caption": caption, "route": route,
                                          "settled": False, "model": self.model, "source": "play.py record",
                                          "clip": clip})
        self.shot()
        return "%s (%d frames kept, %.1f s, poster = kept frame %d; session moved on %s frames)\n" \
               "kept frames, numbered for --poster: %s (re-record after `undo` to change the poster)" % (
                   rel(os.path.join(d, clip["file"])), clip["kept"], clip["seconds"], p, frames, rel(sheet_p))

    def checkpoint(self, name, desc, scratch=False):
        if not re.match(r"^[a-z0-9_]+$", name):
            return "error: checkpoint name must be lowercase a-z0-9_"
        path = self.game.scratch_file() if scratch else os.path.join(self.game.dir, "checkpoints.txt")
        other = os.path.join(self.game.dir, "checkpoints.txt") if scratch else self.game.scratch_file()
        route = self.route()
        if self.base == "@" + name:
            return "error: the session started from @%s; a checkpoint cannot start from itself" % name
        if any(c["name"] == name for c in self.E.read_table(other, ("name", "description", "route"))):
            return "error: %s is already a checkpoint in %s; pick another name or drop that line" % (name, rel(other))
        if not scratch and self.game.scratch_used(route):
            return ("error: this route starts from scratch checkpoint(s) %s; a committed checkpoint cannot depend on "
                    "them (goto a committed checkpoint and replay, or save with --scratch)" %
                    ", ".join(self.game.scratch_used(route)))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        lines = open(path, encoding="utf-8").read().splitlines() if os.path.exists(path) else []
        line = "%s | %s | %s" % (name, desc.replace("|", "/"), route)
        at = [i for i, l in enumerate(lines) if re.match(r"^%s\s*\|" % re.escape(name), l)]
        if at:                  # replaced where it stands: the file keeps its play order
            lines[at[0]] = line
            for i in reversed(at[1:]):
                del lines[i]
        else:
            lines.append(line)
        open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        full = self.E.resolve(self.game, "@" + name)
        if getattr(self.emu, "EXACT_RESTORE", True):
            cp = self.E.checkpoint_cache(self.game, name, self.model)
            os.makedirs(os.path.dirname(cp), exist_ok=True)
            self.emu.save_state(cp)
            note = ""
        else:
            # A restore is not bit-exact here: this session's machine is not the state a replay builds. Build
            # the checkpoint as every tool will, and go on from it (random outcomes may differ from what this
            # session showed: look at the picture).
            self.emu.close()
            self.emu, _ = self.E.at_checkpoint(self.game, name, self.model)
            note = "; rebuilt from its route (restores are not exact on this platform): check the picture"
        self.base, self.toks = "@" + name, []
        return "checkpoint %s saved%s (%d tokens from power-on)%s" % (
            name, " (scratch: %s)" % rel(path) if scratch else "", len(full), note)

    def export(self, name, desc, state=False):
        if not re.match(r"^[a-z0-9_]+$", name):
            return "error: save name must be lowercase a-z0-9_"
        kib = self.game.meta.get("header", {}).get("ram_kib")
        files_save = getattr(self.emu, "FILE_SAVES", False)        # computers: the save is the files written
        if not kib and not files_save and not getattr(self.emu, "SAVE_CHIP", False):
            return "error: this cartridge has no battery RAM (header ram_kib); use --state only via checkpoint"
        d = os.path.join(self.game.dir, "saves")
        os.makedirs(d, exist_ok=True)
        if getattr(self.emu, "SAVES_ARE_DUMPS", False):     # whole disk images: game data, never committed
            keep = os.path.join(self.E.ROOT, "rom", "saves", self.game.platform, self.game.slug)
            os.makedirs(keep, exist_ok=True)
        else:
            keep = d
        data = self.emu.battery((kib or 0) * 1024)
        if files_save and not data:
            return ("error: the game has not written any file on this route. Save in the game first, then "
                    "export; nothing written")
        if not files_save and (not data.strip(b"\x00") or not data.strip(b"\xff")):
            return ("error: the battery RAM is empty (nothing was saved in the game on this route). Save in the "
                    "game first, then export; nothing written")
        p = os.path.join(keep, name + ".sav")
        open(p, "wb").write(data)
        files = "`%s.sav`" % name if keep == d else "`%s` (not committed)" % rel(p)
        if state:
            self.emu.save_state(os.path.join(keep, name + ".state"))
            files += ", `%s.state`" % name
        import hashlib
        readme = os.path.join(d, "README.md")
        head = ("# %s - saves\n\nMade by the agents while playing (owner's rule 2026-11-15: committed so the owner can "
                "jump in). %s `.state` = %s savestate of the exact moment (that emulator only). In routes: "
                "`sav:NAME` prefix (power on with that save).\n\n| Save | Files | What it contains | Route at export | "
                "SHA-1 (.sav) | Date |\n|---|---|---|---|---|---|\n" % (
                    self.game.meta["title"],
                    getattr(self.emu, "SAVE_HELP", "`.sav` = the game's own battery save: copy it next to your ROM "
                            "as `<rom name>.sav` in any emulator, then Continue."), self.emu.emulator))
        lines = open(readme, encoding="utf-8").read().splitlines() if os.path.exists(readme) else head.splitlines()
        lines = [l for l in lines if not l.startswith("| %s |" % name)]
        import datetime
        lines.append("| %s | %s | %s | `%s` | `%s` | %s |" % (name, files, desc.replace("|", "/"), self.power_on_route(),
                     hashlib.sha1(data).hexdigest()[:12], datetime.date.today().isoformat()))
        open(readme, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        return "%s (%s)%s - check the in-game save was made before exporting" % (
            rel(p), "%d KiB" % kib if kib else "%d bytes" % len(data), " + state" if state else "")

    def goto(self, name):
        self.reload_game()      # macros edited since the state was cached: the route differs, so it is rebuilt
        self.emu.close()        # reopen: the checkpoint may use another ROM variant or save (start() uses the cache)
        self.emu, _, _ = self.E.start(self.game, "@" + name, self.model)
        self.base, self.toks = "@" + name, []
        self.stale = True
        return self.watch()

    def handle(self, cmd, args):
        E, e = self.E, self.emu
        if cmd != "ping":
            self.calls += 1
        if cmd in ("do", "do!"):
            return self.do(args[0], settle=cmd == "do")
        if cmd == "sample":
            return self.sample(args[0], int(args[1]) if len(args) > 1 else 12)
        if cmd == "undo":
            k = int(args[0]) if args else 1
            if not self.undos:
                return "error: nothing to undo"
            if k < 1 or k > len(self.undos):
                return "error: %d level(s) of undo available" % len(self.undos)
            path, toks, freezes = self.undos[-k]
            del self.undos[-k:]
            e.load_state(path)
            self.toks, e.freezes = toks, freezes
            self.stale = True
            return "%s (back %d step(s), %d more kept; frame not redrawn yet: `do settle` before a snap)\n%s" % (
                rel(self.shot()), k, len(self.undos), self.watch())
        if cmd == "shot":
            args = list(args)
            scale = opt(args, "--scale")
            bad = [a for a in args if a.startswith("-")]
            if bad or len(args) > 1:
                return "error: shot takes [PATH] [--scale N]; not understood: %s" % " ".join(bad or args[1:])
            return rel(self.shot(args[0] if args else None, scale))
        if cmd == "text":
            if not hasattr(e, "text"):
                return "error: this platform has no text screen to read"
            t = e.text()
            return "error: the screen is in a graphics mode (no text to read)" if t is None else "\n".join(t)
        if cmd in ("unsnap", "recaption"):
            set_ = "main"
            if "--set" in args:
                i = args.index("--set")
                set_ = args[i + 1]
                args = args[:i] + args[i + 2:]
            return self.edit_shot(cmd, args[0], args[1] if len(args) > 1 else None, set_)
        if cmd == "snap":
            set_ = "main"
            if "--set" in args:
                i = args.index("--set")
                set_ = args[i + 1]
                args = args[:i] + args[i + 2:]
            return self.snap(args[0], args[1], args[2] if len(args) > 2 else "", set_)
        if cmd == "record":
            every, set_ = "2", "main"
            if "--every" in args:
                i = args.index("--every"); every = args[i + 1]; args = args[:i] + args[i + 2:]
            if "--set" in args:
                i = args.index("--set"); set_ = args[i + 1]; args = args[:i] + args[i + 2:]
            poster = "0"
            if "--poster" in args:
                i = args.index("--poster"); poster = args[i + 1]; args = args[:i] + args[i + 2:]
            return self.record(args[0], args[1], args[2], args[3] if len(args) > 3 else "", every, set_, poster)
        if cmd == "checkpoint":
            sc = "--scratch" in args
            args = [x for x in args if x != "--scratch"]
            if not args:
                return "error: usage: checkpoint NAME \"description\" [--scratch]"
            return self.checkpoint(args[0], args[1] if len(args) > 1 else "", sc)
        if cmd == "export":
            st = "--state" in args
            args = [a for a in args if a != "--state"]
            return self.export(args[0], args[1] if len(args) > 1 else "", st)
        if cmd == "goto":
            return self.goto(args[0])
        if cmd == "route":
            return self.route()
        if cmd == "status":
            return self.watch()
        if cmd in ("dump", "diff"):
            ranges = getattr(e, "SEARCH", None) or [(0xC000, 0x2000), (0xA000, 0x2000), (0xFF80, 0x7F)]

            def snap():
                return {base + i: v for base, size in ranges for i, v in enumerate(e.peek(base, size))}

            def path(n):
                return os.path.join(sdir(self.name), "dump_%s.json" % n)
            if cmd == "dump":
                binary = "--bin" in args
                args = [x for x in args if x != "--bin"]
                name = args[0] if args else None
                if not name:            # default name: d1, d2, ... (first free)
                    k = 1
                    while os.path.exists(path("d%d" % k)):
                        k += 1
                    name = "d%d" % k
                data = snap()
                json.dump({"%X" % a: v for a, v in data.items()}, open(path(name), "w"))
                extra = ""
                if binary:              # the same bytes raw, one file per range: dump_NAME_<base hex>.bin
                    outs = []
                    for base, size in ranges:
                        bp = path(name)[:-5] + "_%X.bin" % base
                        open(bp, "wb").write(bytes(data[base + i] for i in range(size)))
                        outs.append(os.path.relpath(bp, ROOT))
                    extra = "; raw: %s (file offset = address - the base in the name)" % ", ".join(outs)
                return "dumped %d bytes as %r -> %s (keys: hex addresses without 0x; `diff %s` compares with now)%s" % (
                    sum(n for _, n in ranges), name, os.path.relpath(path(name), ROOT), name, extra)
            usage = ("usage: diff A [B] [--range LO-HI] [--max N] [--wide] [--stable C]  (A, B: dump names, B "
                     "default now; --wide: 16-bit values in the CPU's byte order; --stable C: only addresses whose "
                     "value in dump C equals A's, i.e. changed between A and B but not between C and A)")
            if not args or args[0] in ("-h", "--help"):
                return usage if args else "error: " + usage
            lo, hi, cap, wide, stable, rest = 0, 1 << 32, 80, False, None, []
            it = iter(args)
            for x in it:
                if x == "--range":      # --range LO-HI (hex, inclusive): only addresses in it
                    lo, hi = (int(v, 16) for v in next(it).split("-"))
                elif x == "--max":      # --max N: rows printed (0 = all; default 80)
                    cap = int(next(it))
                elif x == "--wide":
                    wide = True
                elif x == "--stable":
                    stable = next(it)
                else:
                    rest.append(x)
            load = lambda n: {int(k, 16): v for k, v in json.load(open(path(n))).items()}
            a = load(rest[0])
            b = load(rest[1]) if len(rest) > 1 else snap()
            c = load(stable) if stable else None
            if wide:                    # 16-bit values at every address (even and odd), byte order of the CPU
                be = getattr(e, "ENDIAN", "le") == "be"
                w = lambda d: {k: (d[k] << 8 | d[k + 1]) if be else (d[k] | d[k + 1] << 8)
                               for k in d if k + 1 in d}
                a, b, c = w(a), w(b), (w(c) if c else None)
            ch = [(k, a[k], b[k]) for k in sorted(a) if lo <= k <= hi and k in b and a[k] != b[k]
                  and (c is None or c.get(k) == a[k])]
            shown = ch if cap == 0 else ch[:cap]
            f = "%04X  %04X -> %04X  (%d -> %d)" if wide else "%04X  %02X -> %02X  (%d -> %d)"
            rows = [f % (k, x, y, x, y) for k, x, y in shown]
            more = " (first %d; --max 0 for all)" % cap if len(ch) > len(shown) else ""
            return "%d bytes differ%s\n%s" % (len(ch), more, "\n".join(rows))
        if cmd == "peek":
            a, n = int(args[0], 16), int(args[1], 0) if len(args) > 1 else 16
            data = e.peek(a, n)
            return "\n".join("%04x  %s" % (a + i, data[i:i + 16].hex(" ")) for i in range(0, n, 16))
        if cmd == "poke":
            e.poke(int(args[0], 16), bytes.fromhex(args[1]))
            self.toks.append("poke:%s=%s" % (args[0].upper(), args[1].upper()))
            return "ok (recorded in the route)"
        if cmd == "find":
            if not args or args[0] in ("-h", "--help"):
                return ("usage: find EXPR [--wide] | find list | find reset  (every find narrows; `find list` shows the last result again; EXPR uses new, old, numbers and operators, e.g. "
                        "\"new == old - 1\"; the first find compares with the RAM at the last reset or now; "
                        "--wide: 16-bit values)")
            if args[0] == "reset":
                e.ram_search_reset()
                self._find_last = None
                return "search reset"
            last = getattr(self, "_find_last", None)
            key = (args[0], "--wide" in args, len(self.toks))
            if args[0] == "list" or (last and last[0] == key):
                # every find narrows: repeating one with nothing run in between only empties the set
                if not last:
                    return "no find since the last reset"
                why = "" if args[0] == "list" else "nothing ran since the same find: not narrowed again\n"
                return why + last[1]
            r = e.ram_search(args[0], wide="--wide" in args)
            rows = ["%s bank=%s value=%s" % (x["addr"], x.get("bank"), x["value"]) for x in r["results"][:20]]
            out = "%d candidates\n%s" % (r["count"], "\n".join(rows))
            self._find_last = (key, out)
            return out
        if cmd == "ping":
            return "pong"
        return "unknown command %r" % cmd


def serve(name, slug, route, model):
    path = sock_path(name)
    if os.path.exists(path):
        os.remove(path)
    sess = Session(slug, route, model, name)

    class H(socketserver.StreamRequestHandler):
        def handle(self):
            req = json.loads(self.rfile.readline())
            if req["cmd"] == "stop":
                self.wfile.write(b'"stopped"\n')
                sess.emu.close()
                os._exit(0)
            try:
                out = sess.handle(req["cmd"], req["args"])
            except Exception as ex:     # keep the session alive on a bad command
                out = "error: %s" % ex
            self.wfile.write((json.dumps(out) + "\n").encode())

    with socketserver.UnixStreamServer(path, H) as srv:
        open(os.path.join(sdir(name), "ready"), "w").write(str(os.getpid()))
        srv.serve_forever()


# ------------------------------------------------------------------ client
def call(name, cmd, args, timeout=900):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(timeout)
    s.connect(sock_path(name))
    s.sendall((json.dumps({"cmd": cmd, "args": args}) + "\n").encode())
    data = b""
    while not data.endswith(b"\n"):
        chunk = s.recv(65536)
        if not chunk:
            break
        data += chunk
    return json.loads(data)


def opt(args, key, default=None):
    if key in args:
        i = args.index(key)
        v = args[i + 1]
        del args[i:i + 2]
        return v
    return default


def main(argv):
    argv = list(argv)
    name = opt(argv, "--name", "main")
    if not argv:
        print(__doc__)
        return 2
    cmd, args = argv[0], argv[1:]
    if cmd == "_serve":
        serve(name, *[None if a == "-" else a for a in args])
        return 0
    if cmd == "start":
        route, model = opt(args, "--route", "-"), opt(args, "--model", "-")
        if not args:
            print("usage: play.py start GAME [--route R] [--model M]")
            return 2
        try:
            call(name, "stop", [], timeout=5)
        except OSError:
            pass
        d = sdir(name)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):         # a new session starts without an earlier one's frames (dumps are kept)
            if f in ("ready", "log.txt") or f.endswith(".png"):
                os.remove(os.path.join(d, f))
        log = open(os.path.join(d, "server.log"), "w")
        srv = subprocess.Popen([sys.executable, __file__, "--name", name, "_serve", args[0], route, model],
                               stdout=log, stderr=log, start_new_session=True)
        for _ in range(2400):
            if os.path.exists(os.path.join(d, "ready")):
                print(call(name, "shot", []))
                print(call(name, "status", []))
                return 0
            if srv.poll() is not None:      # the server gave up (unknown game, missing ROM): do not wait 10 minutes
                break
            time.sleep(0.25)
        print("server did not start; see", rel(os.path.join(d, "server.log")))
        print(open(os.path.join(d, "server.log")).read()[-2000:])
        return 1
    game = opt(args, "--game") if cmd in ("unsnap", "recaption") else None
    try:
        if game:            # file edits only: no session needed
            raise OSError
        out = call(name, cmd, args)
    except OSError:
        if cmd in ("unsnap", "recaption") and game:
            import types
            import emu
            set_ = opt(args, "--set", "main")
            if not args:
                print("usage: play.py %s ID [\"caption\"] [--set SET] --game GAME" % cmd)
                return 2
            out = Session.edit_shot(types.SimpleNamespace(game=emu.Game(game)), cmd, args[0],
                                    args[1] if len(args) > 1 else None, set_)
            print(out)
            return 1 if out.startswith("error") else 0
        print("no session %r running: python3 tools/play.py start GAME%s" % (
            name, " (unsnap and recaption also work without one: add --game GAME)" if cmd in ("unsnap", "recaption") else ""))
        return 1
    print(out)
    return 1 if isinstance(out, str) and out.startswith("error") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
