"""usage: events.py MAP [DECOMP]   (MAP = map1_s00 ...; DECOMP = a clone of the fan decompilation silent-hill-decomp,
default /home/user/shdecompilations/silent-hill-decomp; it is read, nothing is copied)
Lists the map's events (src/maps/MAP/map_events.c) with their kind, callback name (header.c), the map point they
use and its x/z (map_points.h), required and completed flags and the target map: where Harry has to stand for an
examine/take (stand ON the point and face the object) and which flags a warp save needs."""
import re, sys
D=(sys.argv[2] if len(sys.argv) > 2 else '/home/user/shdecompilations/silent-hill-decomp') + '/src/maps/'
m=sys.argv[1]
pts=open(D+m+'/map_points.h').read()
P={}
for blk in re.finditer(r'// \[(\d+)\]\s*\{(.*?)\}', pts, re.S):
    x=re.search(r'positionX *= *Q12\(([-\d.]+)f?\)',blk.group(2)); z=re.search(r'positionZ *= *Q12\(([-\d.]+)f?\)',blk.group(2))
    P[int(blk.group(1))]=(x and float(x.group(1)), z and float(z.group(1)))
hdr=open(D+m+'/header.c').read()
F={}
for mm in re.finditer(r'/\* *(\d+) *\*/ *([A-Za-z_0-9]+)',hdr.split('g_MapEventFuncs')[1].split('};')[0]): F[int(mm.group(1))]=mm.group(2)
ev=open(D+m+'/map_events.c').read()
for blk in re.finditer(r'// \[(\d+)\]\s*\{(.*?)\n    \}', ev, re.S):
    b=blk.group(2)
    g=lambda k: (re.search(k+r' *= *([^,\n]+)',b) or [None,None])[1]
    mp=g(r'\.mapPointIdx'); ss=g(r'\.sysState'); ep=g(r'\.eventParam'); rf=g(r'\.requiredFlag'); cf=g(r'\.completeFlag'); mi=g(r'\.mapIdx')
    name=F.get(int(ep)) if ss and 'EventCallback' in ss and ep and ep.isdigit() else ep
    pos=P.get(int(mp)) if mp and mp.isdigit() else None
    print(blk.group(1), ss and ss.replace('SysState_',''), name, 'pt',mp,pos, 'req',rf,'done',cf, mi or '')
