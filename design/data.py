"""Recompute the finite tables used by every edition. Run with one BLAS thread."""
import json
from math import log, cosh, sqrt
from pathlib import Path
import runpy
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
BEDS = HERE.parent / "beds"
sys.path.insert(0, str(BEDS / "09-dilation/checks"))
from clock import A, CHARACTERS, entry, real_place

def packet(q, r):
    t = log(r)
    terms = [real_place("packet", t, int(q != 1)) + log(q)*A(t),
             log(2)*cosh(t/2) if q == 1 else 0.]
    for n, p in ((2,2),(3,3),(4,2),(5,5),(7,7)):
        terms.append(-log(p)*CHARACTERS[q][n % q]*A(t-log(n))/sqrt(n))
    # No reverse shift has interior overlap for r >= 1. No 8 before r > 4.
    z = sum(terms)
    assert abs(entry("packet", t, q, 10)-z) < 1e-10
    return [round(x,12) for x in [z.real, z.imag, A(t), *terms[:2]]]

tables = {q:[packet(q, 1+j/400) for j in range(1201)] for q in (1,5,7)}
d = tables[5][0][0]
vals = [complex(*tables[5][j][:2])/d for j in (400,200,800)]
loop = vals[0]*vals[1]*vals[2].conjugate()
assert abs(abs(vals[0])-.75165604747898)<1e-10
assert abs(loop-complex(.170541868297,.028281106039))<1e-10
spectrum = runpy.run_path(str(BEDS / "18-rational-clock/checks/spectrum.py"))
rows=[]
for args in ((8,2,20),(19,5,45),(84,20,96),(485,22,225)):
    e,w,t = spectrum["assemble"](*args)
    ix = np.r_[np.flatnonzero(e<0)[-3:], np.flatnonzero(e>0)[:3]]
    rows.append(dict(size=len(e),tick=round(t,10),energy=e[ix].round(9).tolist()))

# Independent references enter only after assembly.
import mpmath as mp
from verify import critical_line_scan
mp.mp.dps = 28
ref = np.array(critical_line_scan(5))
assert max(abs(ref-e[ix])) < 2e-4
for row in rows:
    row["error"] = [float(f'{x:.4g}') for x in abs(row["energy"]-ref)]
data=dict(tables=tables,rows=rows,ref=ref.round(9).tolist())
(HERE / 'readings.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
print(rows[-1],data['ref'])
