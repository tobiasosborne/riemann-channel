"""Evaluate the compact theta wave without using a zeta function or zero list."""

from math import exp, isqrt, log, pi, sqrt

import numpy as np
from scipy.special import digamma, expit


def theta(y, L):
    t = np.abs(y)
    z = pi*(np.arange(1, 6)**2)[:, None]*np.exp(2*t)
    weight = 2*np.exp(t/2-z)
    poly = 4*z*z-6*z
    value = np.sum(weight*poly, axis=0)
    slope = np.sum(weight*(.5*poly+2*z*(8*z-6-poly)), axis=0)*np.sign(y)
    wave = sqrt(25.25)*value-slope
    cut = t-L
    mask = (0 < cut) & (cut < 1)
    wave[cut >= 1] = 0.
    wave[mask] *= expit(1/cut[mask]-1/(1-cut[mask]))
    return wave


def powers(limit):
    for p in range(2, limit+1):
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        r = 1
        while p**r <= limit:
            yield p, r
            r += 1


def read(exponent):
    L = 1
    n = 2**exponent
    h = 128/n
    grid = (np.arange(n)-n//2)*h
    inside = abs(grid) < L+1
    y = grid[inside]
    w = theta(y, L)
    full = np.zeros(n)
    full[inside] = w
    freq = 2*pi*np.fft.rfftfreq(n, h)
    energy = abs(np.fft.rfft(full))**2*h/n
    energy[1:-1] *= 2
    real = energy @ (digamma(.25+.5j*freq).real-log(pi))
    norm = h*(w @ w)
    pole = 2*h**2*(np.exp(y/2) @ w)*(np.exp(-y/2) @ w)
    values = {}
    for p, r in powers(int(exp(2*(L+1)))):
        shift = r*log(p)
        values[p, r] = 2*log(p)*h*(w @ theta(y+shift, L))/sqrt(p**r)
    return norm, real, pole, values


def ramp(depth, norm, real, pole, values):
    # Synthetic boxes with the same length at each active prime.
    primes = {p for p, r in values}
    drift = sum(log(p)*(1-p**(-depth))/(depth*(p-1)) for p in sorted(primes))
    def entry(rot):
        result = real+drift*norm
        for (p, r), signed in values.items():
            coef = 1-(r+(1-p**(r-depth))/(p-1))/depth
            if rot and p == 2:
                coef *= np.cos(2*pi*r/depth)
            result -= signed*coef
        return result if rot else result+pole
    motion = sqrt((1+4*(depth-1)*np.sin(pi/depth)**2)/depth)
    print(f"{depth:9}   {motion:.7f}   {entry(False):12.7f}   {entry(True):12.7f}")
    return entry(True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    first = read(15)
    out = read(17)
    assert max(abs(a-b) for a, b in zip(first[:3], out[:3])) < 1e-9
    norm, real, pole, vals = out
    prime = sum(vals.values())
    print("Compact wave L=1, gamma multiplier by FFT, prime shifts in log position")
    print(f"norm squared {norm:.9f}   real {real:.9f}   prime sum {prime:.9f}   pole {pole:.9f}")
    print(f"ordinary signed reading {real+pole-prime:.10f}")
    assert abs(pole-50) < 1e-9 and abs(real+pole-prime) < 1e-9
    assert abs(norm-45.35048231069) < 1e-9
    print("Synthetic boxes, exact coherent cancellation of the winding state")
    print("   layers   motion(2)      flat reading    winding reading")
    for d in (16, 64, 1024, 16384, 1048576):
        score = ramp(d, *out)
    assert -50 < score < -49.999
    print("PASS  compact pole, direct gamma and prime contributions, winding defect")
