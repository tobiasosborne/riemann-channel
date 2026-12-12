"""Independent residue transforms, arithmetic quadrature and record-scale comparisons."""

from math import gcd, log, prod, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import fft
from scipy.linalg import block_diag, eigvalsh, norm

from comparison import CHI, PRIMES, Window, herm, mixed, record, relative, star, valuation

bed10 = run_path(str(Path(__file__).resolve().parents[2]/"10-lift-tests/checks/targets.py"))


def maximum(a):
    return np.max(abs(a))


def independent(w):
    g = bed10["reference"](w.start, w.stop, 5)
    assert maximum(g-w.G) < 1e-10
    d = bed10["incidence"](w.start, w.stop, CHI)
    r = (g + d + star(d)).real
    assert maximum(r-w.R) < 1e-10
    return r


def residues(w, real, b):
    """S2 by a cyclic FFT on all B^2 residues, without prime decomposition."""
    ds = [a for a in range(1, b+1) if b % a == 0]
    phi = sum(gcd(c, b) == 1 for c in range(b))
    shells = np.zeros((len(ds), b*b), complex)
    for row, a in zip(shells, ds):
        u = np.arange(a*b)
        u = u[np.gcd(u, b) == 1]
        row[(b//a)*u] = np.array(CHI)[u % 5]/sqrt(a*phi)
    assert maximum(shells.conj() @ shells.T - np.eye(len(ds))) < 1e-12
    beta = np.log(b/np.gcd(np.arange(b*b), b*b))
    kernel = (shells.conj()*beta) @ shells.T
    freq = fft(shells, axis=1, norm="ortho")
    kernel += (freq.conj()*beta) @ freq.T
    j = np.arange(w.start, w.stop)[:, None]
    k = j.T
    scales = np.sqrt(j*(j+1)*k*(k+1))
    layers = np.zeros((len(ds), len(ds), len(j), len(j)), complex)
    for r, a in enumerate(ds):
        layers[r, r] += real-log(5)*w.eye
        for s, d in enumerate(ds):
            lo = np.maximum(j/a, k/d)
            hi = np.minimum((j+1)/a, (k+1)/d)
            overlap = scales*np.maximum(1/lo - 1/hi, 0)/sqrt(a*d)
            layers[r, s] += kernel[r, s]*overlap
    indices = [n for n in range(1, 7) if b % n == 0]
    mask = np.array([[a % n == 0 for a in ds] for n in indices], float)
    integrals = np.einsum("ni,ijrs,mj->nmrs", mask, layers, mask, optimize=True)/len(ds)
    ell = {p: valuation(b, p)+1 for p in PRIMES if b % p == 0}
    err = max(maximum(integrals[i, j] - w.integral(ell, n, m))
              for i, n in enumerate(indices) for j, m in enumerate(indices))
    assert err < 1e-10
    print(f" B={b:3} masks={len(indices)**2:2} ordered pairs   max discrepancy {err:.2e}")


def packet_scores(w):
    print(f"\nN={w.start}  [1,7)  dim={len(w.G)}  reference min={eigvalsh(w.G)[0]:.10f}")
    print("   k    min K       op error       eta         eta rate per doubling of k-6")
    old = None
    for k in (28, 50, 94, 182, 358, 710, 1414):
        kgram = w.integral(record(k))
        minimum = eigvalsh(herm(kgram))[0]
        assert minimum > 0
        eta = relative(kgram-w.G, w.G)
        assert abs(bed10["relative_error"](kgram, w.G)-eta) < 1e-10
        rate = "-" if old is None else f"{np.log2(old/eta):.6f}"
        print(f"{k:4}  {minimum:.9f}   {norm(kgram-w.G, 2):.7f}   {eta:10.7f}    {rate:>9}")
        old = eta


def action_scores(w, common=False):
    family = "j=12,13 at all indices" if common else "all fitting input cells"
    print(f"\nN={w.start} [1,{w.stop//w.start})  {family}")
    print("   k  n dim   actionG      isoG      resG      mixG   sqrt(rho)     isoQ    mixAllG   min image")
    for k in (28, 94, 358, 1414):
        ell = record(k)
        full = w.integral(ell)
        for n in (2, 3, 6):
            scaled = w.scaled(n)
            if common:
                scaled = scaled[:, :2]
            dim = scaled.shape[1]
            retained = prod(1-valuation(n, p)/side for p, side in ell.items())
            reduced = {p: side-valuation(n, p) for p, side in ell.items()}
            keep = w.integral(ell, n, n)
            assert maximum(keep - retained*w.integral(reduced)) < 1e-12
            image = scaled.T @ keep @ scaled
            assert maximum(image - keep[:dim, :dim]) < 1e-11
            base, ref = full[:dim, :dim], w.G[:dim, :dim]
            assert maximum(scaled.T @ w.G @ scaled - ref) < 1e-11
            image_min = eigvalsh(herm(image))[0]
            assert image_min > 0
            cross = w.integral(ell, n, 1)
            residual = scaled.T @ (keep-cross-star(cross)+full) @ scaled
            iso = relative(image-base, base)
            error = relative(residual, ref)
            action_g = sqrt((1-retained)/eigvalsh(ref)[0])
            iso_g = relative(image-base, ref)
            mixed_g = mixed(scaled.T @ (cross-full) @ scaled, ref, ref)
            if common:
                assert maximum(image-base+residual) < 1e-11
                assert abs(iso_g-error) + abs(iso_g-mixed_g) < 1e-11
            with_packets = mixed(scaled.T @ (cross-full), ref, w.G)
            print(f"{k:4} {n:2} {dim:3}", *(f"{v:9.6f}" for v in
                  (action_g, iso_g, error, mixed_g, sqrt(1-retained), iso, with_packets, image_min)))


def multi(w):
    # Three nested scales for doubling, two for tripling and a common target f6.
    families = {2: [1, 2, 3], 3: [1, 2], 6: [1]}
    f = {n: np.column_stack([w.packet(r) for r in rs]) for n, rs in families.items()}
    y = {n: np.column_stack([w.packet(n*r) for r in rs]) for n, rs in families.items()}
    for n in f:
        columns = w.scaled(n)
        assert maximum(columns @ f[n][:columns.shape[1]]-y[n]) < 1e-12
    g = block_diag(*(f[n].T @ w.G @ f[n] for n in families))
    target = np.hstack(list(y.values()))
    exact = target.T @ w.G @ target
    assert eigvalsh(g)[0] > 0 and np.linalg.matrix_rank(exact, tol=1e-10) == 4
    print("\n[1,12)  S2 on f1,f2,f3, S3 on f1,f2, S6 on f1")
    print("Direct sum of input reference forms. The intended output has rank 4 of 6.")
    print("   k  isoG S2     S3        S6      joint gap   mixed     residual  min Qres")
    for k in (28, 94, 358, 1414):
        ell = record(k)
        full = w.integral(ell)
        q = np.block([[y[n].T @ w.integral(ell, n, m) @ y[m] for m in families]
                      for n in families])
        cross = np.vstack([y[n].T @ w.integral(ell, n, 1) for n in families])
        delta = cross - target.T @ full
        residual = q - cross @ target - star(cross @ target) + target.T @ full @ target
        iso = []
        for n in families:
            image = y[n].T @ w.integral(ell, n, n) @ y[n]
            base = f[n].T @ full @ f[n]
            iso.append(relative(image-base, f[n].T @ w.G @ f[n]))
        values = [*iso, relative(q-exact, g), mixed(delta, g, w.G),
                  relative(residual, g), eigvalsh(herm(residual))[0]]
        print(f"{k:4}", *(f"{v:9.6f}" for v in values))

    j = np.arange(w.start, w.stop)
    z = np.sqrt(w.start/(j*(j+1)))*(j < 6*w.start)*(1+1j*(j >= 3*w.start))
    s = w.scaled(2)
    u = s @ z[:s.shape[1]]
    assert abs(norm(z)-1) < 1e-14
    print("\nNegative doubling witness, input reference", f"{(z.conj() @ w.G @ z).real:.9f}")
    print("   k   scaled Qres      min joint     Q intended    Q image")
    for k in (28, 94, 358, 1414, 10**6):
        ell = record(k)
        def pair(n, m):
            return u.conj() @ w.integral(ell, n, m) @ u
        pair_gram = np.array([[pair(n, m) for m in (1, 2)] for n in (1, 2)])
        residual = ell[2]*np.array([1, -1]) @ pair_gram @ np.array([1, -1])
        direct = ell[2]*(u.conj() @ w.integral(ell, {2: 0}, {2: 0}) @ u)
        assert abs(residual-direct) < 1e-8 and direct.real < -.043
        minimum = eigvalsh(herm(pair_gram))[0]
        assert minimum < 0 < min(pair_gram.diagonal().real)
        print(f"{k:7} {direct.real:12.9f}  {minimum:13.9f}"
              f"  {pair_gram[0, 0].real:12.9f}  {pair_gram[1, 1].real:12.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    windows = [Window(6, 42), Window(8, 56), Window(12, 84), Window(2, 24)]
    real_parts = [independent(w) for w in windows]
    print("PASS  limiting Grams and real backgrounds vs Bed 10 quadrature within 1e-10")
    for b in (30, 60, 90, 120, 150, 210):
        residues(windows[0], real_parts[0], b)
    for w in windows[:2]:
        packet_scores(w)
    for w in (windows[0], windows[2], windows[3]):
        action_scores(w)
    action_scores(windows[2], common=True)
    multi(windows[3])
