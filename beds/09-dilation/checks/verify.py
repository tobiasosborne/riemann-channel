"""Independent checks for the finite arithmetic matrices. Compare only after assembly."""

import cmath
from math import cos, exp, log, sin, sqrt

import mpmath as mp
import numpy as np
from scipy.integrate import quad

# isort: split
from clock import CHARACTERS, L, entry, mass_per_zero, omega, profile, run


def check_correlations():
    # Direct integration of the three packet pairs independently of the closed forms.
    def v(x):
        return exp(-x / 2) * sin(omega * x)

    def g(x):
        return exp(-x / 2) * (1 - cos(omega * x)) / omega

    def raw(x):
        return exp(-x / 2)

    for name, p, r in [("gram", v, v), ("mixed", v, g), ("packet", raw, raw)]:
        for t in [-L, -0.45, -0.08, 0, 0.1, 0.4, L]:
            computed = quad(
                lambda x, p=p, r=r, t=t: p(x) * r(x - t), max(t, 0), min(L, t + L)
            )[0]
            assert abs(computed - profile(name, t, cmath)) < 1e-12
            assert abs(computed - profile(name, np.array([t]), np)[0]) < 1e-12
    z = sqrt(3) / 12 * (43 * log(2) - 10 * log(5) - 7 * log(7) + 1j * log(4.5))
    assert abs(entry("packet", log(3), 5, 20) - z) < 1e-11
    print("PASS  Ordinary correlations and Bed 07's oriented mod-5 entry")


def critical_line_scan(q):
    """Locate sign changes of the phase-corrected L-function independently of the matrix."""
    chi = CHARACTERS[q]
    odd = int(chi[-1] == -1)
    gauss = sum(c * mp.exp(2j * mp.pi * n / q) for n, c in enumerate(chi))
    phase = mp.arg((-1j) ** odd * gauss / mp.sqrt(q)) / 2

    def value(t):
        s = mp.mpf(".5") + 1j * t
        return mp.zeta(s) if q == 1 else mp.dirichlet(s, chi)

    def real_part(t):
        theta = (
            mp.im(mp.loggamma((mp.mpf(".5") + odd + 1j * t) / 2))
            + t * mp.log(q / mp.pi) / 2
            - phase
        )
        w = mp.exp(1j * theta) * value(t)
        assert abs(mp.im(w)) < mp.mpf("1e-20")
        return mp.re(w)

    roots = []
    for direction in [-1, 1]:
        last = real_part(0)
        found = 0
        for j in range(1, 151):
            t = direction * mp.mpf(j) / 5
            new = real_part(t)
            if last * new < 0:
                root = mp.findroot(real_part, (t - direction * mp.mpf(1) / 5, t))
                assert abs(value(root)) < mp.mpf("1e-20")
                assert 0 < direction * root and j - 1 < 5 * direction * root < j
                roots.append(float(root))
                found += 1
                if found == 3:
                    break
            last = new
        assert found == 3
    return np.array(sorted(roots))


if __name__ == "__main__":
    check_correlations()
    results = run()
    mp.mp.dps = 28
    for q, model in results.items():
        ref = critical_line_scan(q)
        y = model.energies
        indices = np.r_[np.flatnonzero(y < 0)[-3:], np.flatnonzero(y > 0)[:3]]
        if q in (1, 7):
            assert np.max(abs(y[indices] + y[indices[::-1]])) < 1e-7
        print(
            f"q={q}   frequency       reference      abs error    mass / unit    Cayley residual"
        )
        for j, exact in zip(indices, ref, strict=True):
            ratio = model.weights[j] / mass_per_zero(y[j])
            print(
                f"    {y[j]:13.7f}   {exact:13.7f}   {abs(y[j] - exact):10.3g}    {ratio:10.5f}     {model.residuals[j]:10.3g}"
            )
        assert max(abs(ref - y[indices])) < 0.005
        assert max(abs(model.weights[indices] / mass_per_zero(y[indices]) - 1)) < 0.005
    print("PASS  Sampled sign changes only. No completeness or interval certificate.")
