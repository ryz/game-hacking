#!/usr/bin/env python3
"""Rebuild the edited Master of Orion saves (rom/saves/master-of-orion/t130_*.sav) from saves/02_turn130.sav.

  python3 games/dos/master-of-orion/tools/mksaves.py      (run from the repo root; playbook "Edited saves")
"""
import subprocess, struct, zipfile, sys
SRC = "games/dos/master-of-orion/saves/02_turn130.sav"
T = "games/dos/master-of-orion/tools/moosave.py"
d = zipfile.ZipFile(SRC).read("MASTORI/SAVE7.GAM")
u16 = lambda o: struct.unpack_from("<H", d, o)[0]
stars = u16(0xE2D6)
unowned = sorted([i for i in range(stars) if u16(i*0xB8+0x36) == 0xFFFF and u16(i*0xB8+0x20) >= 1 and i != 29], key=lambda i: -struct.unpack_from("<H", d, i*0xB8+0x20)[0])
ai = [i for i in range(stars) if u16(i*0xB8+0x36) not in (0, 0xFFFF)]
sol = 14
sl = [u16(sol*0xB8+0x50+k*2) for k in range(5)]
def run(name, *args):
    out = subprocess.run([sys.executable, T, SRC, name, *args], capture_output=True, text=True)
    print(name, out.stdout.strip(), out.stderr.strip()[-300:])
def colony(i, pop, fact):
    a = ["--owner", f"{i}=0", "--pop", f"{i}={pop}", "--poke", f"{i*0xB8+0x3E:#x}:2={fact}"]
    for k, v in enumerate(sl):
        a += ["--poke", f"{i*0xB8+0x50+k*2:#x}:2={v}"]
    return a
print("unowned habitable", unowned, "ai", ai, "sol sliders", sl)
E0 = 0x7118
# spies: 8 on Alkari (espionage), 6 on Meklar (sabotage)
run("t130_spies", "--poke", f"{E0+0x2D6+2:#x}:2=8", "--poke", f"{E0+0x2C8+2:#x}:2=1", "--poke", f"{E0+0xFC+2:#x}:2=1",
    "--poke", f"{E0+0x2D6+6:#x}:2=6", "--poke", f"{E0+0x2C8+6:#x}:2=2", "--poke", f"{E0+0xFC+6:#x}:2=2")
# council: enough colonies for two thirds of the stars, all Human
need = (stars*2)//3 - (len(ai)+1) + 1
pops = [43, 27, 61, 35, 52, 19, 38, 47, 24, 56, 31, 44, 29, 50, 22, 41]
facts = [80, 34, 117, 52, 96, 20, 61, 88, 30, 105, 45, 72, 39, 90, 26, 66]
args = []
for n, i in enumerate(unowned[:need]):
    args += colony(i, pops[n % 16], facts[n % 16])
print("council colonies", unowned[:need])
run("t130_council", *args, "--reserve", "1873")
# conquest: every AI colony becomes Human
args = []
for n, i in enumerate(ai):
    args += ["--owner", f"{i}=0"]
run("t130_conquest", *args)
# defeat: Sol taken by the Alkari
run("t130_defeat", "--owner", "14=1")
# Guardian: 14 destroyers and 22 fighters orbit Orion
run("t130_guardian", "--orbit", "0:29:2=14", "--orbit", "0:29:1=22")
# invasion: a Human transport of 60 million about to land on Rhilus (planet 6)
tb = 0x6A10 + 1*0x12
run("t130_invasion", "--poke", "0xE1B8:2=2", "--poke", f"{tb:#x}:2=0", "--poke", f"{tb+2:#x}:2=209",
    "--poke", f"{tb+4:#x}:2=52", "--poke", f"{tb+6:#x}:2=6", "--poke", f"{tb+8:#x}:2=60", "--poke", f"{tb+0x10:#x}:1=1")
# conquest 2: AI colonies emptied (no owner, no population)
args = []
for i in ai:
    args += ["--owner", f"{i}=-1", "--pop", f"{i}=0"]
run("t130_conquest2", *args)
run("t130_spies2", "--poke", f"{E0+0x2D6+2:#x}:2=25", "--poke", f"{E0+0x2C8+2:#x}:2=1", "--poke", f"{E0+0xFC+2:#x}:2=1",
    "--poke", f"{E0+0x2B0+2:#x}:2=40", "--poke", f"{E0+0x2A4+2:#x}:2=40")
# council win: the 14 colonies plus nine former AI worlds, larger populations
args = []
for n, i in enumerate(unowned[:need]):
    args += colony(i, pops[n % 16] * 3 - 7, facts[n % 16] * 2)
for n, i in enumerate([6, 15, 21, 23, 11, 12, 26, 33, 37]):
    args += colony(i, 97 + n * 7, 160 + n * 13)
run("t130_council_win", *args, "--reserve", "2417")
# council win 2: the 14 colonies with large populations, AI populations cut to about a third
args = []
for n, i in enumerate(unowned[:need]):
    args += colony(i, pops[n % 16] * 4 - 9, facts[n % 16] * 2)
for i in ai:
    args += ["--pop", f"{i}={max(2, u16(i*0xB8+0x3A) // 3)}"]
run("t130_council_win2", *args, "--reserve", "2417")
args = []
for n, i in enumerate(unowned[:need]):
    args += colony(i, pops[n % 16] * 4 - 9, facts[n % 16] * 2)
for i in ai:
    args += ["--pop", f"{i}={max(2, u16(i*0xB8+0x3A) // 7)}"]
run("t130_council_win3", *args, "--reserve", "2417")
# research: Computers and Weapons one point short of their next breakthrough
tb0 = E0 + 0x332
inv = [struct.unpack_from("<I", d, tb0 + 0x18 + f*4)[0] for f in range(6)]
cost = [struct.unpack_from("<I", d, tb0 + 0x3C + f*4)[0] for f in range(6)]
proj = [u16(tb0 + 0x30 + f*2) for f in range(6)]
print("investment", inv, "cost", cost, "project", proj)
run("t130_research", "--poke", f"{tb0+0x18:#x}:4={cost[0]-1}", "--poke", f"{tb0+0x18+20:#x}:4={cost[5]-1}")
# invasion 2: 190 million troops land on Rhilus
run("t130_invasion2", "--poke", "0xE1B8:2=2", "--poke", f"{tb:#x}:2=0", "--poke", f"{tb+2:#x}:2=209",
    "--poke", f"{tb+4:#x}:2=52", "--poke", f"{tb+6:#x}:2=6", "--poke", f"{tb+8:#x}:2=190", "--poke", f"{tb+0x10:#x}:1=1")
run("t130_research2", *sum([["--poke", f"{tb0+0x18+f*4:#x}:4={cost[f]*2+37*f}"] for f in (0, 2, 5)], []))
