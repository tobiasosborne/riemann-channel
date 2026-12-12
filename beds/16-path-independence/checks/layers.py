"""Rational bounds and direct sparse sums over repeated divisor layers."""

from fractions import Fraction as Q
from math import gcd, isqrt, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigvalsh

BED = Path(__file__).resolve().parents[2] / "10-lift-tests/checks"


def constants():
    logs = run_path(str(BED / "grid_bound.py"))["logs"]
    beta = 0
    for p in (2, 3, 5, 7, 11, 9239):
        x = Q(10**7, isqrt(10**14*p))
        beta += logs(p)[1]*(x+(1-Q(1, p))*x/(1-x)**2)
    assert beta < 14 and 2*logs(12)[1]+100+beta < 120
    # All log and quadrature losses in (1), relative to powers of P.
    assert 10**13 > 38*10**10*5 and Q(760, 10**13) < Q("1e-6")
    assert Q(".01")+4*Q("1e-6")+3*Q(".01")-Q(".5") < -Q(".4")
    assert Q(".01")-Q(".49")/2 < -Q(".2")
    # Height terms in (8) after pulling out L and (1+c_W).
    assert 1+4+1+beta < 32 and 2+1 < 32
    factor = 32*(1+logs(12)[1])*8*25*13**2
    assert factor < 5*10**6 and 2*factor**2 < Q(".06")*(3*10**7)**2
    # m^4 <= exp(4m) and exp(1)>2.
    assert 6*3*10**7*10**12 < 2**100 and (10**10-4)*28 > 100
    assert 2*8**2 > 11**2 and 4*10**2 > 3*11**2
    # Fixed positive lower bound on the wrap gain of (15)-(16).
    assert logs(2)[0]*(Q(".707")-Q(".25")) > Q(".316")
    assert Q(".707")**2 < Q(".5")
    for q in range(2, 500):
        for a in range(12):
            if 3**a <= q:
                assert 3*(q-1) > 4*a
            else:
                assert Q(1, q) > Q(1, 3**a)
    # Finite examples of the arithmetic progressions used in the proofs.
    for t in (2, 3, 11, 99, 1234):
        x = 1 << (2*t-1)
        assert (1 << (2*t-2)) < x < (1 << (2*t)) < 4*x < (1 << (2*t+2))
        d, l = 88*t+25, 22*t+7
        assert gcd(d, 88) == 1
        for rem in (0, 1):
            u = (rem-25)*pow(88, -1, d) % d+t*t*d
            assert (88*u+25) % d == rem and (22*u+6) > (22*t+6)**2
        v = t+t*d*l
        assert (88*v+25) % d == (22*v+7) % l == 0
    print("PASS  rational constants for (1), (8), (9), (15)-(16), (23) and depth choices")


def count_copies():
    print("Increment by 500 in t, direct enumeration of the new tail of each period")
    step = 44000
    print("     d        n      normalized bottom mass     direct mass")
    for t in (501, 5001, 50001, 500001):
        d = 88*t+25
        # The new word ends by copying exactly the first 'step' entries.
        head = np.arange(step)
        assert step < d and np.count_nonzero(head % d == 0) == 1
        n = d
        total = d+n*step
        count = 1+n*np.count_nonzero(head == 0)
        direct = (total+d-1)//d
        assert d*count > total and d*direct == total
        print(f"{d:9d} {n:9d} {d*count/total:24.6f} {d*direct/total:15.6f}")
    # Brute force smaller boxes, including several incomplete copies.
    rng = np.random.default_rng(5516)
    for _ in range(100):
        lengths = sorted(rng.choice(np.arange(4, 600), 8, replace=False))
        d = int(lengths[0])
        old = np.arange(d)
        for l, new in zip(lengths, lengths[1:]):
            repeated = np.resize(old, new)
            back = np.arange(new)
            for mod in reversed([x for x in lengths if x < new]):
                back %= mod
            assert np.array_equal(repeated, back)
            a, b = old == 0, repeated == 0
            assert abs(l*b.sum()-new*a.sum()) <= l*a.sum()
            for h in (1, 2):
                count = (b[h:] & b[:-h]).sum()
                prev = (a[h:] & a[:-h]).sum()
                assert count*l <= (new+l)*prev+h*new
            old = repeated
    print("PASS  repeated masks, copy counts and both short-shift bounds")


def phase_masks():
    # Compare the exact average over nontrivial phases against direct complex
    # differences of the two parent functions. Include incomplete last blocks.
    cases = [(l, m, n) for l in range(2, 15) for m in range(l+1, 3*l+1)
             for n in (m+1, 2*m, 3*m+1, (l+1)*m-1)]
    for scale in (1, 4):
        sizes = [scale*(22*t+6)+1 for t in (1, 2, 7)]
        cases.append(tuple(sizes))
    for l, m, n in cases:
        j = np.arange(n)
        direct, via = j % l, (j % m) % l
        t = l//gcd(l, m)
        if t == 1:
            assert np.array_equal(direct, via)
            continue
        zeros = m*(n//(t*m))+min(m, n % (t*m))
        assert zeros == np.count_nonzero(direct == via)
        mean = Q(2*t*(n-zeros), (t-1)*n)
        assert mean >= Q(2*(n-m), n)
        angles = np.arange(1, t)[:, None]*np.arange(l)[None, :]
        weights = np.exp(2j*np.pi*(angles % l)/l)
        scores = np.mean(abs(weights[:, direct]-weights[:, via])**2, axis=1)
        assert abs(float(mean)-scores.mean()) < 1e-12
    print(f"PASS  {len(cases)} phase comparisons, exact mean and operator bound count (30)")


def layer_pairings():
    bed = run_path(str(BED / "targets.py"))
    basis = bed["packet_columns"](1, 6, [1, 2, 3])
    mass = basis.T @ basis
    g = basis.T @ bed["reference"](1, 6, 5) @ basis
    shifts = {n: z*log(3 if n == 3 else 2)*basis.T @ bed["transfer"](n, 1, 6) @ basis
              for n, z in ((2, 1j), (3, -1j), (4, -1))}
    without = g+sum(shifts[n]+shifts[n].conj().T for n in (2, 4))
    witness = np.array([1, (1+.5j)/sqrt(2), 1j/sqrt(3)])
    assert -.1366953963 < eigvalsh(without, mass)[0] < -.1366953962
    limit = 2*(witness.conj() @ without @ witness).real
    assert -.211412 < limit < -.21141
    print("Sparse 2-axis comparison integrals only, no assumed occurrence of the examples")
    print("    d         d_A          d'       common mass     distance    signed difference")
    for t in (1, 2, 4, 8, 16):
        d = 88*t+25
        da, db = (88*t+8)*d+1, 89*d
        final = d*da+16
        assert all(z % 88 == 25 for z in (d, da, db, final))
        assert da % d == 1 and db % d == 0
        # Independent generation by copying a finite word, including its last part.
        direct = np.arange(0, final, d)
        assert np.all((direct % db) % d == 0) and np.all(direct % d == 0)
        copies = np.arange(0, final, da)[:, None]+np.arange(0, da, d)
        via = copies[copies < final]
        assert np.all((via % da) % d == 0)
        for h in range(-2, 3):
            hits = np.count_nonzero(((via+h) % d == 0) & (via+h >= 0) & (via+h < final))
            assert hits*(da*d)*d <= (final+da*d)*(da+d)
        same = np.count_nonzero(via % d == 0)
        # Work only on the symmetric difference, with signs retained.
        ids = np.sort(np.concatenate([via[via % d != 0], direct[(direct % da) % d != 0]]))
        assert len(ids) == len(via)+len(direct)-2*same
        signs = np.where(ids % d == 0, -1., 1.)
        tail = np.exp2(ids-final)
        weight = d/final
        norm2 = weight*len(ids)
        side = (final+3)//4
        other = sum(log(p)*(1-p**(-float(side)))/(p-1)/side for p in (3, 7, 11, 9239))
        shift_loss = (1.5-.5*3.**(1.-side))/side
        block = norm2*(without+other*mass+shift_loss*(shifts[3]+shifts[3].conj().T))
        block += log(2)*weight*tail.sum()*mass
        for h in (1, 2):
            pos = np.searchsorted(ids, ids+h)
            left = np.flatnonzero(pos < len(ids))
            left = left[ids[pos[left]] == ids[left]+h]
            right = pos[left]
            value = (signs[left]*signs[right]*(1-tail[right])).sum()*weight
            block -= value*(shifts[2**h]+shifts[2**h].conj().T)
        result = (witness.conj() @ block @ witness).real
        assert abs(norm2-2)*d < 4 and abs(result-limit)*d < 5
        print(f"{d:5} {da:11} {final:12} {same*weight:15.8f} "
              f"{sqrt(norm2):12.8f} {result:19.10f}")
    print(f"limit{'':31}{0.:15.8f} {sqrt(2):12.8f} {limit:19.10f}")
    print("PASS  direct and repeated residues, both directed 2-edges and negative witness")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    constants()
    count_copies()
    phase_masks()
    layer_pairings()
