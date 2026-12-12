"""Finite measured lag check and three-scale arithmetic window diagnostic."""

from math import ceil, exp, expm1, log, pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import cholesky, toeplitz
from scipy.special import digamma

BEDS = Path(__file__).resolve().parents[2]
CLOCK = run_path(str(BEDS/"09-dilation/checks/clock.py"))


def sine(lags, length):
    j = np.abs(np.asarray(lags))
    a = pi/(length+1)
    return ((length-j)*np.cos(a*j)+np.sin((j+1)*a)/np.sin(a))/(length+1)


def remove_taper(row):
    # Input is the first row in the antilinear-first convention.
    n = len(row)
    for k in range(2, 26):
        length = n*2**k
        b = toeplitz(np.conj(row / sine(np.arange(n), length)))
        try:
            return length, cholesky(b)
        except np.linalg.LinAlgError:
            continue
    raise ValueError("No positive taper")


def synthetic():
    build = run_path(str(BEDS/"18-rational-clock/checks/finite.py"))
    win = build["Window"](30, 153001, 12)
    step = win.ratio(3, 2)
    trial = win.launch()[1]
    cols = np.column_stack((trial, step @ trial, step @ (step @ trial)))
    row = win.entries(cols)[0].copy()
    assert abs(row[0].imag) < 1e-11
    row[0] = row[0].real
    assert row[0] > 2*abs(row[1]) and row[2] == 0
    length, gram = remove_taper(row)
    # Complete the Toeplitz isometry, then realize a vector-valued sequence.
    def unit(cols):
        q, r = np.linalg.qr(cols, mode="complete")
        q[:, :-1] *= np.sign(r.diagonal().real)
        return q
    motion = unit(gram[:, 1:]) @ unit(gram[:, :-1]).conj().T
    assert np.linalg.norm(motion @ gram[:, :-1] - gram[:, 1:]) < 1e-12
    taps = []
    v = gram[:, 0]
    for k in range(length):
        taps.append(sqrt(2/(length+1))*np.sin(pi*(k+1)/(length+1))*v)
        v = motion.conj().T @ v
    taps = np.array(taps)
    moments = np.array([np.vdot(taps[j:], taps[:length-j]) for j in range(length)])
    assert np.max(abs(moments[:len(row)] - row)) < 1e-11
    # Scalar Fejer-Riesz factorization by explicit roots at this small size.
    # A shorter effective polynomial is allowed when extreme lags vanish.
    z = np.flatnonzero(abs(moments) > 1e-12)[-1]
    roots = np.roots(np.r_[moments[1:z+1][::-1].conj(), moments[:z+1]])
    assert np.min(abs(abs(roots)-1)) > 1e-5
    poly = np.poly(roots[abs(roots) < 1])[::-1]
    poly *= sqrt(row[0].real)/np.linalg.norm(poly)
    seq = np.pad(poly, (0, length-len(poly)))
    recovered = np.array([np.vdot(seq[j:], seq[:length-j]) for j in range(length)])
    assert np.max(abs(recovered-moments)) < 1e-9
    print(f"Bed 18 synthetic measured launch, first three lags {row[0].real:.8f} "
          f"{row[1].real:+.8f}{row[1].imag:+.8f}i {abs(row[2]):.1f}")
    print(f"Scalar factor length {length}, all lags agree within 1e-9")


def arithmetic(n, h):
    # Separate diagnostic using the limiting measure on log cells.
    def kernel(x):
        return exp(-1.5*x)/(-expm1(-2*x))
    row = np.zeros(n, complex)
    row[0] = (log(5/pi) + digamma(.75) +
              quad(lambda x: kernel(x)*2*x/h, 0, h)[0] +
              quad(lambda x: 2*kernel(x), h, np.inf, epsabs=1e-12)[0])
    for j in range(1, n):
        row[j] = -quad(lambda x: kernel(x)*(1-abs(x/h-j)), (j-1)*h, (j+1)*h,
                       points=[j*h], epsabs=1e-13)[0]
    lags, coeff, _ = CLOCK["prime_terms"](ceil(exp(n*h))+1, 5)
    assert h < log(2)
    for t, c in zip(lags, coeff):
        row += c*np.maximum(0, 1-abs(np.arange(n)-t/h))
    return row


def interp(t):
    c = 1/pi + sqrt(1/pi**2 + 1/3)
    return t + c*np.sin(2*pi*t)


def beta(t):
    if t < 0 or t > 2:
        return 0
    return interp(t) if t <= 1 else 1-interp(t-1)


def corr(x):
    x = abs(x)
    if x >= 2:
        return 0.
    return quad(lambda t: beta(t)*beta(t-x), x, 2, epsabs=1e-13,
                points=[k for k in (1, x+1) if x < k < 2])[0]


def trial(n, times, target):
    start, width = -1.5, 4.8
    h = width/n
    row = arithmetic(n, h)
    gram = toeplitz(row.conj())
    least = np.linalg.eigvalsh(gram)[0]
    assert least > 0
    length, fact = remove_taper(row)
    assert np.max(abs(fact.conj().T @ fact - gram /
                      sine(np.subtract.outer(np.arange(n), np.arange(n)), length))) < 1e-9
    def packets(t):
        # Exact projection of U_t f_r, f_r(x)=sqrt(r)/x on [r,2r).
        pos = np.log([1, 2, 3]) + t
        left = start + np.arange(n)[:, None]*h
        a, b = np.maximum(0, left-pos), np.minimum(log(2), left+h-pos)
        cells = 2*np.maximum(np.exp(-a/2)-np.exp(-b/2), 0)/sqrt(h)
        norms = np.sqrt(np.diag(cells.T @ gram @ cells).real)
        return cells/norms
    c = packets(0)
    error, action, leakage = 0., 0., 0.
    # For interior inputs all four neighboring shifts fit. Their projections
    # are exact since the compact interpolation basis is orthonormal.
    for t, goal in zip(times, target):
        j = int(np.floor(t/h))
        terms = np.arange(j-1, j+3)
        weights = np.array([corr(t/h-k) for k in terms])
        assert abs(weights.sum()-1) < 1e-11
        proj = np.zeros_like(c)
        for k, w in zip(terms, weights):
            if k > 0:
                assert not np.any(c[-k:])
            if k < 0:
                assert not np.any(c[:-k])
            proj += w*np.roll(c, k, axis=0)
        pair = gram @ proj
        cross = c.T @ pair
        aligned = np.diag(packets(t).T @ pair).real
        error = max(error, np.max(abs(cross-goal)))
        action = max(action, sqrt(max(0., 2-2*min(aligned))))
        leakage = max(leakage, sqrt(max(0., 1-min(np.diag(proj.T @ pair).real))))
    print(f"{n:4}  {least:.8f}   {length*h:8.2f}     {error:.6f}    {action:.6f}   {leakage:.6f}")
    return error, action, leakage


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    synthetic()
    assert abs(corr(0)-1) < 1e-13 and abs(corr(1)) < 1e-13
    times = np.r_[np.linspace(-log(3), log(3), 49), -log(2), log(2)]
    ref = CLOCK["entry"]
    shifts = np.log([1, 2, 3])
    target = np.array([[[ref("packet", t+b-a, 5, 100) for b in shifts]
                        for a in shifts] for t in times])/ref("packet", 0, 5, 100)
    print("Limiting integral diagnostic, 3 packets and 51 times, before digit projection")
    print("   n  minGram        taper length  entry err   motion     leakage")
    results = [trial(n, times, target) for n in (48, 96, 192, 384, 768)]
    assert np.all(np.array(results[-1]) < results[0])
    print("PASS  motion row, finite factorization, interpolation and three-packet test")
