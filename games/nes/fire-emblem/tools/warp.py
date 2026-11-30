#!/usr/bin/env python3
"""python3 warp.py CHK OLDY.OLDX CURY.CURX DY.DX PATH [extra tokens] -> route: Mars warped to D, moved by PATH, menu open."""
import os, sys, subprocess
chk, old, cur, dst, path = sys.argv[1:6]
extra = sys.argv[6] if len(sys.argv) > 6 else ''
oy, ox = map(int, old.split('.')); dy, dx = map(int, dst.split('.'))
cell = lambda y, x: 0x72AF + y * 32 + x
pk = f"poke:6AA0={dy:02X},poke:6AA1={dx:02X},poke:{cell(oy,ox):04X}=30,poke:{cell(dy,dx):04X}=2A"
mv = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'turn.py'), cur, f"{dst}:{path}:none"],
                    capture_output=True, text=True).stdout.strip()
r = f"@{chk},{pk},w60,{mv}"
print(r + (',' + extra if extra else ''))
