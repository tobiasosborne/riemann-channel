"""Dyadic split on the arithmetic diagnostic and on complex scalar tap sequences."""

from math import ceil, log, pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import toeplitz

ROW = run_path(str(Path(__file__).with_name("window.py")))["arithmetic"]
C = 1/pi + sqrt(1/pi**2 + 1/3)
A_PRIME_SQ = 1 + 2*pi*pi*C*C


def right(x, k):
    out = np.zeros_like(x)
    out[k:] = x[:-k]
    return out


def split(x, steps):
    v, parts = x, []
    for j in range(steps):
        shifted = right(v, 2**j)
        parts.append((v-shifted)/2)
        v = (v+shifted)/2
    return parts + [v]


def scalar():
    rng = np.random.default_rng(42)
    taps = rng.normal(size=(64, 2)) + 1j*rng.normal(size=(64, 2))
    seq = np.pad(taps, ((0, 256), (0, 0)))
    parts = split(seq, 7)
    for lag in (1, 7, 51):
        shifted = split(right(seq, lag), 7)
        assert all(np.max(abs(right(z, lag)-w)) < 1e-13 for z, w in zip(parts, shifted))
        inner = sum(z.conj().T @ w for z, w in zip(parts, shifted))
        assert np.max(abs(seq.conj().T @ right(seq, lag)-inner)) < 1e-11
    print("All autocorrelations and cross terms at 3 lags preserved on complex taps")


def observed(n):
    # The translated differences fit, so their waveform norms can be found
    # directly from the measured inner products without factoring the taper.
    W = 4.8
    h = W/n
    steps = ceil(log(1/h, 2))
    row = ROW(n, h)
    gram = toeplitz(row.conj())
    x = np.arange(n)*h-1.5
    left, end = np.maximum(0, x), np.minimum(log(2), x+h)
    unit = 2*np.maximum(np.exp(-left/2)-np.exp(-end/2), 0)/sqrt(h)
    def sq(z):
        return (z.conj() @ gram @ z).real
    unit /= sqrt(sq(unit))
    mass, scale, slope = [], [], []
    for j, v in enumerate(split(unit, steps)):
        assert abs(v[-1]) < 1e-15
        q = h * 2**j
        dv = v - right(v, 1)
        mass.append(sq(v))
        scale.append(q)
        slope.append(sq(dv)*A_PRIME_SQ/h**2)
    assert abs(sum(mass)-1) < 1e-10
    assert abs(sum(slope)-sq(unit-right(unit, 1))*A_PRIME_SQ/h**2) < 1e-8
    # The shift derivative cost fixes the common multiplier on R_j^2.
    # Compare equal derivative budgets for equal and scale-dependent radii.
    # Ignore the common fixed real support factor and the transverse derivative.
    energy = np.array(mass)
    q = np.array(scale)
    deriv = np.array(slope)
    flat = deriv.sum()*energy.sum()
    split_cost = (q @ deriv)*((1/q) @ energy)
    optimum = np.sqrt(energy*deriv).sum()**2
    assert optimum <= min(flat, split_cost) + 1e-8
    c_mass = max(energy/(q*np.log(4/q)))
    c_deriv = max(deriv*q/np.log(4/q))
    print(f"{n:4} {steps+1:6}  {flat:12.3f} {split_cost:12.3f} {optimum:12.3f}"
          f"  {c_mass:9.4f}  {c_deriv:9.4f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scalar()
    print("At equal translation derivative budget, relative position costs only")
    print("   n  parts   equal radii  scaled radii per-band min   mass/(q log)  slope*q/log")
    for n in (48, 96, 192, 384, 768):
        observed(n)
    print("PASS  correlations, exact grid differences, mass and derivative decomposition")
