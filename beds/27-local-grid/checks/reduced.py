"""Two averages, spectral cutoff and digit centering, separately from any lift."""

from math import ceil, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigh, toeplitz

DATA = run_path(str(Path(__file__).with_name("short.py")))
ROW = DATA["DATA"]["arithmetic"]
PACKETS = DATA["inputs"]


def center():
    # Normalized cell averages with f(y) = exp(-y^2/2). Evaluate the true
    # first derivative and the actual centered error using Gauss quadrature.
    pts, weights = np.polynomial.legendre.leggauss(16)
    last = None
    for m in (8, 16, 32, 64):
        h = 1/m
        centers = np.arange(-8*m, 8*m+1)*h
        offset = pts*h/2
        y = centers[:, None]+offset
        local = (-y*np.exp(-y*y/2)*offset) @ weights * sqrt(h)/2
        err = np.linalg.norm(local)
        if last is not None:
            assert abs(last/err-4) < .01
        last = err
    print(f"Gaussian cell-centering, m=64: norm {last:.9f}, norm/h_d^2 {last*64**2:.7f}")


def test(n):
    h = 4.8/n
    b = 1+log(1/h)
    eps = sqrt(h*b)
    a = max(0, ceil(log(eps/(h*b), 2)))
    width = 2**a
    q0 = width*h
    assert eps/b <= q0 < 2*eps/b
    q = h * 2.**np.arange(a, ceil(log(1/h, 2))+1)
    prices = np.minimum(np.sqrt(q/q0), b)
    radius = np.sqrt(b*prices/(eps**2*q))
    assert np.min(radius[:-1]/radius[1:]) > 9/8
    # The extended arithmetic row lets us evaluate all filtered correlations
    # on the initial n-cell interval without any periodization or wrap.
    taps = np.convolve(np.ones(width)/width, np.ones(width)/width)
    maxlag = int(log(3)/h)
    more = ROW(n+len(taps)-1+maxlag, h)
    ext = more[:-maxlag]
    gram = toeplitz(ext[:n].conj())
    sym = np.r_[ext[:0:-1].conj(), ext]
    moment = np.convolve(sym, np.correlate(taps, taps, "full"), "valid")
    smooth = toeplitz(moment[n-1:].conj())
    def apply(u):
        return np.column_stack([np.convolve(z, taps) for z in u.T])
    eig, vec = eigh(smooth, gram)
    assert eig[0] > -1e-10 and eig[-1] < 1+1e-10
    keep = eig >= eps
    basis = vec[:, keep]
    def orth(u):
        return basis @ (basis.conj().T @ (gram @ u))
    def unit(u):
        return u / np.sqrt(np.diag(u.conj().T @ gram @ u).real)
    def sq(u, mat):
        return np.diag(u.conj().T @ mat @ u).real
    extended_gram = toeplitz(ext.conj())
    def inner(x, y):
        return x.conj().T @ extended_gram @ y
    u = unit(PACKETS(n, h, 0))
    assert np.max(abs(inner(apply(u), apply(u))-u.T @ smooth @ u)) < 1e-10
    maxloss = maxomit = maxmix = maxerr = 0.
    # Compare KQ U_t and U_t KQ, including the boundary tail of the latter.
    ku = apply(orth(u))
    norms = np.sqrt(np.diag(inner(ku, ku)).real)
    ku = ku/norms
    for j in np.unique(np.linspace(-maxlag, maxlag, 15).round().astype(int)):
        v = np.roll(u, j, axis=0)
        assert np.max(abs(v-unit(PACKETS(n, h, j*h)))) < 1e-12
        z = orth(v)
        loss = 1-sq(v, smooth)
        omitted = sq(v-z, smooth)
        assert np.max(omitted-eps*loss/(1-eps)) < 1e-10
        assert np.max(abs(u.T @ (gram-smooth) @ v)) <= max(1-sq(u, smooth))+.000000001
        maxloss = max(maxloss, np.max(loss))
        maxomit = max(maxomit, np.sqrt(np.max(omitted)))
        # Arithmetic shifts act on a finite zero-padded input. Extend the
        # row on both sides just for the noncommuting cutoff diagnostic.
        kv = apply(z)
        kv /= np.sqrt(np.diag(inner(kv, kv)).real)
        # The cutoff need not commute with motion. Evaluate the shifted
        # inner product on the extended line, including the boundary tail.
        d = abs(j)
        col = np.r_[more[d::-1], more[1:len(ku)-d].conj()]
        cross = toeplitz(col, more[d:d+len(ku)])
        if j < 0:
            cross = cross.conj().T
        assert np.max(abs(apply(u).T @ cross @ apply(u)-u.T @ smooth @ v)) < 1e-10
        # <kv, U_(j*h) ku> with antilinear first convention
        diff = 2-2*np.diag(kv.conj().T @ cross @ ku).real
        maxmix = max(maxmix, sqrt(max(0.,max(diff))))
        maxerr = max(maxerr, np.max(abs(ku.conj().T @ cross @ ku - u.T @ gram @ v)))
    assert maxloss < eps and maxomit < eps and maxmix < 2*eps
    print(f"{n:4} {eps:.5f} {width:5} {sum(keep):5}   {maxloss:.6f}    "
          f"{maxomit:.6f}    {maxmix:.6f}    {maxerr:.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    center()
    print("Limiting integral, three reciprocal launches, 15 grid times, before digits")
    print("   n   eps    width  kept  loss sq     cutoff     motion     entry change")
    for cells in (96, 192, 384, 768):
        test(cells)
    print("PASS  two averages, reduced space, cutoff error, disjoint strips and centering")
