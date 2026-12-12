"""Small complex representations with non-scalar multiplicity transport."""

from math import gcd, log, sqrt

import numpy as np
from scipy.linalg import expm


def star(a):
    return a.conj().T


def same(x, y):
    assert np.max(abs(x-y)) < 2e-11


def check(p, b):
    assert (p-1) % (b*b) == 0
    j = np.arange(p)
    zeta = np.exp(2j*np.pi/p)
    x, z = np.roll(np.eye(p), 1, axis=0), np.diag(zeta**j)
    f = zeta**(np.outer(j, j) % p)/sqrt(p)
    swap = np.array([[0, 1], [1, 0]])
    w = np.kron(f, swap)
    ident = np.eye(2*p)
    x, z = np.kron(x, np.eye(2)), np.kron(z, np.eye(2))
    same(z @ x, zeta*x @ z)
    same(w @ x @ star(w), z)
    same(w @ z @ star(w), star(x))
    same(np.linalg.matrix_power(w, 4), ident)
    # W exchanges seed directions. Two invariant terminal forms are used.
    metric = np.kron(np.eye(p), np.eye(2)+.35*swap)
    for op in (w, x, z):
        same(star(op) @ metric @ op, metric)
    labels = abs((b*j+p//2) % p-p//2)
    a = np.array([log(n/gcd(int(n), b*b)/sqrt(p)) if n else 0 for n in labels])
    base_d = np.diag(a)+star(f) @ (a[:, None]*f)
    rng = np.random.default_rng(1900+p)
    vectors = rng.normal(size=(p, 2))+1j*rng.normal(size=(p, 2))
    vectors /= np.linalg.norm(vectors, axis=0)
    expected = star(vectors) @ base_d @ vectors
    ev, basis = np.linalg.eigh(base_d)
    positive = (basis*abs(ev)) @ star(basis)
    shift = .017
    half = np.diag(np.exp(shift*a/2))
    curved = half @ star(f) @ (half @ half) @ f @ half
    rows = []
    # Conjugate the three maps simultaneously. Compute the idempotents
    # by group sums, never from their expected eigenspaces.
    for q in (ident, x, z, w, x @ z @ w):
        xx, zz, ww = [q @ op @ star(q) for op in (x, z, w)]
        powers = np.stack([np.linalg.matrix_power(zz, int(i)) for i in j])
        projectors = np.einsum("ks,sij->kij", zeta**(-(np.outer(j, j) % p))/p, powers)
        seed = projectors[0]   # central projection is identity in this example
        assert np.linalg.matrix_rank(seed, tol=1e-10) == 2
        units = np.stack([np.linalg.matrix_power(xx, int(i)) @ seed for i in j])
        same(sum(e @ star(e) for e in units), ident)
        for t in (0, 1, p-1):
            for u in range(p):
                same(star(units[t]) @ units[u], (t == u)*seed)
        l = np.einsum("ti,tjk->ijk", vectors, units)
        height = np.einsum("k,kij->ij", a, projectors)
        d = height+star(ww) @ height @ ww
        halfZ = expm(shift*height/2)
        T = halfZ @ ww @ halfZ
        vals, vecs = np.linalg.eigh(d)
        absolute = (vecs*abs(vals)) @ star(vecs)
        for M in (ident, metric):
            for op, small in ((d, base_d), (absolute, positive), (star(T) @ T, curved)):
                for r in range(2):
                    for s in range(2):
                        prod = np.linalg.solve(M, star(l[r]) @ M @ op @ l[s])
                        value = np.vdot(vectors[:, r], small @ vectors[:, s])
                        same(prod, value*seed)
                        same(np.trace(prod)/2, value)
        rows.append(np.r_[1, xx.ravel(), zz.ravel(), ww.ravel()])
    # Inner products of the frame tensor powers (the center is common).
    rows = np.stack(rows)
    gram = rows.conj() @ rows.T
    gram += 2*p
    gram = (gram/gram[0, 0])**(len(rows)-1)
    lam, u = np.linalg.eigh(gram)
    assert min(lam) > 0
    inv = (u/np.sqrt(lam)) @ star(u)
    same(inv @ gram @ inv, np.eye(len(rows)))
    # Weyl twirling on the original space kills all cross entries.
    zz = np.diag(zeta**j)
    xx = np.roll(np.eye(p), 1, axis=0)
    twirl = np.zeros_like(base_d)
    for i in j:
        for k in j:
            u = np.linalg.matrix_power(xx, int(i)) @ np.linalg.matrix_power(zz, int(k))
            twirl += star(u) @ base_d @ u/(p*p)
    same(twirl, np.trace(base_d)/p*np.eye(p))
    assert abs(base_d[1, 2]) > .001
    print(f"P={p:2}, B={b}, five conjugate frames, rank 2, two forms")
    print(f"  mixed norm {abs(expected[0,1]):.8f}, least frame Gram {lam[0]:.8f}")
    print(f"  disjoint entry {abs(base_d[1,2]):.8f}, after unpaired twirl < 1e-11")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    for p, b in [(13, 2), (19, 3), (37, 6)]:
        check(p, b)
    print("PASS  matrix units, full absolute derivative, finite deformation, tensor Gram and twirl")
