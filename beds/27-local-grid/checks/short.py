"""Choose compact tapers by packet errors on the measured row at grid lags."""

from math import ceil, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import toeplitz

DATA = run_path(str(Path(__file__).with_name("window.py")))
CORR = DATA["corr"]
CLOCK = DATA["CLOCK"]
T = log(3)


def inputs(n, h, t):
    x = -1.5 + np.arange(n)[:, None]*h
    pos = np.log([1, 2, 3]) + t
    a = np.maximum(0, x-pos)
    b = np.minimum(log(2), x+h-pos)
    return 2*np.maximum(np.exp(-a/2)-np.exp(-b/2), 0)/sqrt(h)


def choose(row, h, u):
    n = len(row)
    mat = toeplitz(row.conj())
    norms = np.sqrt(np.diag(u.T @ mat @ u).real)
    c = u/norms
    # Every grid time needed for the complete displacement horizon, plus
    # the interpolation padding. Compare against the input row only.
    lag = ceil(T/h)+2
    assert np.max(abs(c[:lag])) + np.max(abs(c[-lag:])) == 0
    shifts = np.stack([np.roll(c, k, axis=0).T for k in range(-lag, lag+1)])
    tol = min(.1, h*log(2/h))
    for scale in range(2, 129):
        length = n*scale
        trial = row * DATA["sine"](np.arange(n), length)
        delta = toeplitz((trial-row).conj()) @ c
        err = np.max(abs(shifts @ delta))
        if err <= tol:
            return trial, length, err, tol
    return row, None, 0., tol


def run(n, times, targets):
    h = 4.8/n
    row = DATA["arithmetic"](n, h)
    c = inputs(n, h, 0)
    trial, length, err, tol = choose(row, h, c)
    assert length is not None
    mat = toeplitz(trial.conj())
    def unit(t):
        u = inputs(n, h, t)
        return u/np.sqrt(np.diag(u.T @ mat @ u).real)
    u = unit(0)
    error, action, leakage = 0., 0., 0.
    for t, goal in zip(times, targets):
        k = int(np.floor(t/h))
        proj = sum(CORR(t/h-j)*np.roll(u, j, axis=0) for j in range(k-1, k+3))
        pair = mat @ proj
        cross = u.T @ pair
        aligned = np.diag(unit(t).T @ pair).real
        error = max(error, np.max(abs(cross-goal)))
        action = max(action, sqrt(max(0., 2-2*min(aligned))))
        leakage = max(leakage, sqrt(max(0., 1-min(np.diag(proj.T @ pair).real))))
    print(f"{n:4}   {length*h:6.1f}  {tol:.6f}    {err:.6f}   {error:.6f}   "
          f"{action:.6f}   {leakage:.6f}")
    return length*h, err, error


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ref = CLOCK["entry"]
    times = np.r_[np.linspace(-T, T, 49), -log(2), log(2)]
    shifts = np.log([1, 2, 3])
    goals = np.array([[[ref("packet", t+b-a, 5, 100) for b in shifts]
                       for a in shifts] for t in times])/ref("packet", 0, 5, 100)
    print("Limiting integral diagnostic. Taper decisions use only the cell row.")
    print("   n   length  tolerance   grid loss  entry err  motion     leakage")
    for n in (48, 96, 192, 384, 768):
        length, loss, error = run(n, times, goals)
    assert error < .1 and length < 100
    print("PASS  all padded grid lags and held-out comparisons before digit projection")
