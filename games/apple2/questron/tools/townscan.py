"""Survey the towns: warp RYZ south of each town square (from @s_outside), step up, answer Y, and list the
special squares of the town map ($4000, 30 x 20 bytes) by code with their positions.
Codes (TOWN DRIVER): 48 food, 50 magic, 52 weapons, 54 transport, 56 armour, 64 bribe, 65 prisoner,
72-74 gambling, 80 bank, 20 guard. Usage: python3 games/apple2/questron/tools/townscan.py [--evil] [NAME ...]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools"))
import emu as E
TOWNS = {"geraldtown": (17, 21), "hidden-port": (56, 19), "prison-mines": (55, 28), "fort-cavern": (75, 17),
         "mall-cave": (28, 43), "river-junction": (78, 35), "lost-chasm": (98, 35), "free-town": (78, 55),
         "lake-centre": (38, 55), "lagoon": (16, 60), "gamblers-grotto": (32, 74), "ghost-hollow": (62, 74),
         "wimp-cave": (16, 91), "blind-pass": (83, 83), "royal-city": (69, 93)}
NAMES = {48: "food", 50: "magic", 52: "weapons", 54: "transport", 56: "armour", 64: "bribe", 65: "prisoner",
         72: "gamble72", 73: "gamble73", 74: "gamble74", 80: "bank", 66: "c66", 67: "c67", 68: "c68", 70: "c70"}
EVIL = {"bay-ridge": (36, 16), "island-view": (71, 15), "lizard-crossing": (27, 31), "swamp-fort": (78, 34),
        "devil-lake-post": (22, 87), "snake-landing": (91, 67)}
BASE = "@s_outside,n,w60"
if "--evil" in sys.argv:          # Land of Evil: from evil_arrive, monster flag held clear during the warp step
    sys.argv.remove("--evil"); TOWNS = EVIL; BASE = "@evil_arrive,freeze:09A7=00"
def route(x, y):
    return (BASE + ",set:095A=%d:5:msfloat,set:0961=%d:5:msfloat,poke:1745=%02X,poke:1746=%02X,"
            "up,w200,unfreeze,y,w600" % (x, y + 1, x, y + 1)).replace(",unfreeze", ",unfreeze" if "freeze" in BASE else "")
game = E.Game("apple2/questron")
for name in (sys.argv[1:] or TOWNS):
    x, y = TOWNS[name]
    r = route(x, y)
    emu, rest, _ = E.start(game, r); E.play(emu, game, rest)
    m = emu.peek(0x4000, 600)
    found = {}
    for i, v in enumerate(m):
        if v in NAMES: found.setdefault(NAMES[v], []).append((i % 30, i // 30))
    print(name, r)
    for k, v in sorted(found.items()): print("   %-10s %s" % (k, v[:6]))
