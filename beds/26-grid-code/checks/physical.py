"""Small physical register test, using the synthetic Bed 18 lift measurement."""

from math import exp, log, pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import polar
from scipy.special import beta, betainc, roots_legendre


def measured_inputs():
    bed = Path(__file__).resolve().parents[2] / "18-rational-clock/checks/finite.py"
    source = run_path(str(bed))
    win = source["Window"](30, 153001, 12)
    move = win.ratio(3, 2)
    launch = win.launch()[0]
    z = np.column_stack((move.T @ launch, launch, move @ launch))/log(1.5)
    alpha = sqrt(2/3)
    x, y = z - alpha*(move @ z), alpha*z - move @ z
    m = np.array([m for d, m in win.rows])
    real = m / sqrt(win.p)
    # The window is [1/12,13/12). Use a common scale of 1/6.
    packets = []
    for r in (1/6, 2/6, 3/6):
        f = sqrt(r)/real * ((r <= real) & (real < 2*r))
        packets.append(win.mass*source["CHI"][m % 5]*f)
    data = win.entries(np.column_stack((x, y, *packets)))
    l, u = np.linalg.eigh(data[:3, :3])
    assert l[0] > .019
    inv = (u / np.sqrt(l)) @ u.conj().T
    q = polar(inv @ data[:3, 3:6] @ inv)[0]
    H = .5j * np.linalg.solve(np.eye(3)-q, np.eye(3)+q)
    assert np.linalg.norm(H-H.conj().T) < 1e-8
    energy, basis = np.linalg.eigh(H)
    v = basis.conj().T @ inv @ data[:3, 6:]
    v /= np.linalg.norm(v, axis=0)
    return energy, v


def inner(a, b, weight):
    return a.reshape(-1, 3).conj().T @ (weight[:, None, None]*b).reshape(-1, 3)


def largest(a):
    return np.linalg.eigvalsh((a+a.conj().T)/2)[-1]


def probe(m, count, energy, packets):
    # Work in s=log x for real quadrature. Wave amplitudes include sqrt(x).
    # All actual digit evolution uses the full cyclic matrix in (2).
    R, L, width = .20, 2.25, .28
    T = log(3)
    n = m*m
    assert (1+width)*R*exp(L+T)+1+3/m < m/2
    j = np.arange(-n//2, n//2)
    y = j/m
    # Active sites include a shift by one. The unitary is diagonalized on
    # all sites, never on a compression to the active sites.
    active = np.where((y >= -1/m) & (y <= (1+width)*R*exp(L)+1+2/m))[0]
    pos = y[active]
    idx = np.arange(n)
    g = np.zeros((n, n))
    g[idx, (idx+1) % n] = -(j+np.roll(j, -1))/4
    g -= g.T.copy()
    assert np.linalg.norm(g+g.T) == 0
    eig, basis = np.linalg.eigh(-1j*g)
    basis = basis[active, :]
    # Z_{1/2} has an exact minus sign under a cyclic shift by m.
    phase = np.exp(-1j*pi*y)
    assert np.max(abs(np.roll(phase, m)+phase)) < 1e-12
    # g(u) = u^4 (1-u)^4 / sqrt(beta(9,9)).
    const = beta(5, 5)/sqrt(beta(9, 9))
    def cells(s, derivative=False):
        x = np.exp(s)[:, None, None]
        r = (s-log(R))/L
        w = sqrt(8/(3*L))*np.sin(pi*r)**2
        dw = sqrt(8/(3*L))*pi/L*np.sin(2*pi*r)
        loc = np.arange(3)
        def end(side):
            a = (pos[None, :, None] + side*.5/m)/x * (3/width)
            z = np.clip(a - 3/width - loc, 0, 1)
            return const*betainc(5, 5, z), -a*(z*(1-z))**4/sqrt(beta(9, 9))
        h, dh = end(1)
        l, dl = end(-1)
        amp = np.sqrt(x*m*width/3)*np.exp(-1j*s[:, None, None]*energy)
        if derivative:
            return amp*((h-l)*(dw[:, None, None]-1j*energy*w[:, None, None])
                        + (dh-dl)*w[:, None, None])
        return amp*(h-l)*w[:, None, None]
    # The third logical energy is above 2100. A single global rule at
    # a few hundred nodes undersamples the translation at x close to 1.
    knots, weights = roots_legendre(20)
    weights = np.tile(weights, count) / count
    knots = ((knots + 1 + 2*np.arange(count)[:, None])/count-1).ravel()
    def rule(lo, hi):
        return lo+(hi-lo)*(knots+1)/2, weights*((hi-lo)/2)
    lo, hi = log(R), log(R)+L
    s, wt = rule(lo, hi)
    raw = cells(s)
    gram = inner(raw, raw, wt)
    lam, u = np.linalg.eigh(gram)
    assert lam[0] > .05 and lam[-1] < 1+1e-7
    polar_inv = (u/np.sqrt(lam)) @ u.conj().T
    v = raw @ polar_inv
    eye = np.eye(3)
    assert np.max(abs(inner(v, v, wt)-eye)) < 1e-12
    dv = cells(s, True) @ polar_inv
    osc = pi*inner(v, v, wt*np.exp(2*s)) + inner(dv, dv, wt*np.exp(-2*s))/(4*pi) - eye/2
    # Sample both stabilizers before squeezing.
    phase = np.exp(2j*pi*(np.exp(s[:, None])-pos[None, :]))
    cz = inner(v, v*phase[:, :, None], wt)
    s2, weights2 = rule(log(R+1), hi)
    before = np.log(np.exp(s2)-1)
    shifted = cells(before) @ polar_inv
    shifted[:, m:, :] = shifted[:, :-m, :].copy()
    shifted[:, :m, :] = 0
    ct = inner(cells(s2) @ polar_inv, shifted, weights2*np.exp((s2-before)/2))
    t_res, z_res = [sqrt(largest(2*eye-c-c.conj().T)) for c in (ct, cz)]
    # For every t the compression norm equals a continuous overlap integral.
    motion, leak, err, reverse = 0., 0., 0., 0.
    for t in (log(1.5), log(2), log(3)):
        sq, wq = rule(lo+t, hi)
        left = cells(sq) @ polar_inv
        right = cells(sq-t) @ polar_inv
        u = (basis*np.exp(1j*t*eig)) @ basis.conj().T
        moved = np.einsum("ab,sbc->sac", u, right, optimize=True)
        cross = inner(left, moved, wq)
        logical = np.diag(np.exp(1j*t*energy))
        loss = eye-cross.conj().T @ cross
        leak = max(leak, sqrt(largest(loss)))
        delta = 2*eye-logical.conj().T @ cross-cross.conj().T @ logical
        motion = max(motion, sqrt(largest(delta)))
        err = max(err, np.max(abs(packets.conj().T @ (cross-logical) @ packets)))
        back = inner(right, np.einsum("ab,sbc->sac", u.conj().T, left, optimize=True), wq)
        reverse = max(reverse, np.max(abs(back - cross.conj().T)))
    assert reverse < 1e-11 and err <= motion and leak <= motion <= 2+1e-7
    return np.array([lam[0], t_res, z_res, motion, leak, err, largest(osc)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    energies, states = measured_inputs()
    print("B=30 P=153001 three measured energies", *(f"{e:.7f}" for e in energies))
    print("Small-register diagnostics, times log(3/2), log(2), log(3) and reverse")
    print("levels minGram shift phase motion leakage maxEntryErr maxExcitation")
    for size in (20, 28):
        first = probe(size, 512, energies, states)
        last = probe(size, 1024, energies, states)
        print(f"{size*size:6d}", *(f"{x:.6f}" for x in last))
        print(f"  change after doubling quadrature panels {max(abs(first-last)/(1+last)):.3e}")
        assert max(abs(first-last)/(1+last)) < .0005
    print("PASS  measured clock, cell integrals, full digit generator, reverse time and leakage")
