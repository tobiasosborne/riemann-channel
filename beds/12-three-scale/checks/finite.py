"""Check the three-packet variation. No automorphic chain is run here."""

from math import exp, expm1, gcd, isqrt, log, log2, pi, sqrt

import numpy as np
from scipy.fft import fft, ifft
from scipy.integrate import quad
from scipy.special import digamma


def character(value_at_two=1j):
    table = np.zeros(5, dtype=complex)
    for j in range(4):
        table[2**j % 5] = value_at_two**j
    return table


def divisors(b):
    return [a for a in range(1, b+1) if b % a == 0]


def angular_heights(b, p):
    """Apply the nearest-root rule in cycles with integer rounding."""
    heights = np.zeros(p)
    for start in range(1, p, 100000):
        stop = min(start+100000, p)
        labels = np.arange(start, stop, dtype=np.int64)
        phase = labels * pow(b, -1, p) % p  # Z(1/B), in units of 1/P
        nearest = (b*b*phase + p//2)//p
        distance = abs(b*b*phase - p*nearest)  # in units of 1/(P B^2)
        assert np.all((0 < 2*distance) & (2*distance < p))
        order = b*b // np.gcd(nearest, b*b)
        heights[start:stop] = np.log(order*distance/(b*b*sqrt(p)))
    assert np.array_equal(heights[1:], heights[:0:-1])
    return heights


def columns(b, p, scales, value_at_two):
    """Encode the packets by (1), with a separate array for each row."""
    units = sum(gcd(n, b) == 1 for n in range(b))
    divs = divisors(b)
    factor = p**0.25 / sqrt(2*len(divs)*units/b)
    chi = character(value_at_two)
    cols = np.zeros((3, p), dtype=complex)
    for row, r in zip(cols, scales):
        pos = np.arange(isqrt(r*r*p)+1, isqrt(4*r*r*p)+1)
        n = np.concatenate((pos, -pos))
        n = n[np.gcd(n, b) == 1]
        assert max(abs(n))*b*2 < p
        for a in divs:
            labels = n*pow(a, -1, p) % p
            assert not np.any(row[labels])
            row[labels] = factor * sqrt(r) * chi[n % 5] / n
    # Check the unvaried metric including the common numerator range on 23.
    original = cols.conj() @ cols.T
    for i, r in enumerate(scales):
        for j, s in enumerate(scales):
            low, high = isqrt(max(r, s)**2*p), isqrt(4*min(r, s)**2*p)
            shared = sum(1/n**2 for n in range(low+1, high+1) if gcd(n, b) == 1)
            assert abs(original[i, j] - sqrt(r*s*p)*b/units*shared) < 1e-12
    assert original[0, 1] == original[0, 2] == 0 and original[1, 2].real > 0
    return cols


EDGES = [(0, 1), (1, 2), (2, 0)]


def measure(b, p, heights, rho=1, value_at_two=1j):
    """Nine real measurements of (2), compared to direct sesquilinear entries."""
    cols = columns(b, p, [rho, 2*rho, 3*rho], value_at_two)
    measured = np.zeros(9)
    direct = np.zeros((3, 3), dtype=complex)

    def energy(vector):
        return heights @ (vector.real**2 + vector.imag**2)

    def accumulate():
        for j, v in enumerate(cols):
            measured[j] += energy(v)
            direct[j] += cols @ (heights * v.conj())
        for j, (r, s) in enumerate(EDGES):
            measured[3+2*j] += energy(cols[r] + cols[s])
            measured[4+2*j] += energy(cols[r] + 1j*cols[s])

    accumulate()
    assert direct[0, 1] == direct[0, 2] == 0
    for v in cols:
        # Spot-check the actual positive exponential in (G4) by direct summation.
        nz = np.flatnonzero(v)
        probes = [0, 1, p//11, p//2]
        samples = [np.exp(2j*pi*((t*nz) % p)/p) @ v[nz] / sqrt(p) for t in probes]
        v[:] = ifft(v, norm="ortho", overwrite_x=True)
        assert np.max(abs(v[probes] - samples)) < 1e-12
    accumulate()
    gram = np.diag(measured[:3]).astype(complex)
    for j, (r, s) in enumerate(EDGES):
        total = measured[r] + measured[s]
        real = (measured[3+2*j] - total) / 2
        imag = (total - measured[4+2*j]) / 2
        gram[r, s] = real + 1j*imag
        gram[s, r] = real - 1j*imag
    assert np.max(abs(gram-direct)) < 2e-11
    return gram


def integral(b):
    """Evaluate (S2) at finite orders without any local log-coefficient formulas."""
    divs = divisors(b)
    residues = np.arange(b*b)
    phi = np.count_nonzero(np.gcd(np.arange(b), b) == 1)
    # Finite tensor for divisor a, with sqrt(a) transferred to the real side.
    # Include the square root of the coset mass 1/B in each coordinate.
    shell = np.zeros((len(divs), b*b), dtype=complex)
    for row, a in zip(shell, divs):
        n = np.arange(a*b)
        n = n[np.gcd(n, b) == 1]
        row[(b//a)*n] = character()[n % 5] / sqrt(a*phi)
    assert np.max(abs(shell.conj() @ shell.T - np.eye(len(divs)))) < 1e-12
    weight = np.log(b / np.gcd(residues, b*b))
    frequency = fft(shell, axis=1, norm="ortho")
    kernel = (shell.conj()*weight) @ shell.T + (frequency.conj()*weight) @ frequency.T

    # Bed 07 (10) in log coordinates for the real place. This uses neither
    # the interval formula for the real entries nor the scorer's cell integrals.
    width = log(2)

    def overlap(t):
        return exp(-abs(t)/2) - exp(abs(t)/2)/2 if abs(t) < width else 0.0

    def real_place(lag):
        def integrand(t):
            diff = 2*overlap(lag) - overlap(lag+t) - overlap(lag-t)
            return exp(-1.5*t)*diff / (-expm1(-2*t))

        cuts = sorted({0, lag, abs(width-lag), width+lag, np.inf})
        value = (digamma(0.75) - log(pi))*overlap(lag)
        for left, right in zip(cuts, cuts[1:]):
            value += quad(integrand, left, right, epsabs=1e-12, epsrel=1e-12)[0]
        return value

    gram = np.zeros((3, 3), dtype=complex)
    for r in (1, 2, 3):
        for s in (1, 2, 3):
            # Real scales r/a and s/c for each finite matrix element.
            products = np.array([[overlap(log(s*a/(r*c))) for c in divs] for a in divs])
            gram[r-1, s-1] = real_place(abs(log(s/r))) + (kernel*products).sum()/len(divs)
    return gram


def prediction(exponents):
    """Evaluate entries (9) only for comparison. None denotes the limit."""
    l2, l3, l5, l7 = map(log, [2, 3, 5, 7])
    c0 = log(5/(2*pi)) - np.euler_gamma
    d = (log(320/(27*pi)) - np.euler_gamma)/2
    correction = 0.0
    t = v = w = 1.0
    if exponents is not None:
        def tau(p, j):
            ell = exponents[p] + 1
            if j >= ell:
                return 0
            return 1 - (j + (1 - p**(j-ell))/(p-1))/ell

        t, v, w = tau(2, 1), tau(3, 1), tau(2, 2)
        for p, m in exponents.items():
            if p != 5:
                correction += log(p)*(1-p**(-m-1))/(2*(p-1)*(m+1))

    z12 = sqrt(2)*(3*l3/4 - 5*l5/8 - 1j*(t*l2/4 - v*l3/12))
    z23 = sqrt(6)*(c0/12 - l2/6 - l3/4 - 7*l7/24 + 5*l5/8 + (2*correction - 1j*t*l2)/12)
    z31 = sqrt(3)*(7*l2/2 - 5*l5/6 - 7*l7/12 + (w*l2 + 1j*(t*l2 - 2*v*l3))/12)
    gram = (d+correction)*np.eye(3, dtype=complex)
    for (r, s), z in zip(EDGES, (z12, z23, z31)):
        gram[r, s] = z
        gram[s, r] = z.conjugate()
    return gram


def loop(g):
    return g[0, 1]*g[1, 2]*g[2, 0] / np.prod(np.diag(g))


def factors(b):
    out = {}
    divisor = 2
    while b > 1:
        while b % divisor == 0:
            b //= divisor
            out[divisor] = out.get(divisor, 0) + 1
        divisor += 1
    return out


def check_finite():
    print("Small congruent levels, nine real measurements per triple")
    print(" B       P  rho  min eigen       Re W       Im W    max entry error   loop error")
    conjugate_errors, doubling_errors, entry_errors, loop_errors = [], [], [], []
    for b, p in [(30, 921601), (30, 1843201), (60, 3686401)]:
        assert all(p % i for i in range(2, isqrt(p)+1))
        assert (p-1) % (b*b) == 0 and b % 30 == 0 and b/sqrt(p) <= 1/32
        heights = angular_heights(b, p)
        first = measure(b, p, heights)
        doubled = measure(b, p, heights, rho=2)
        conjugate = measure(b, p, heights, value_at_two=-1j)
        # Compare only after all three measurements are complete.
        comparison = prediction(factors(b))
        conjugate_errors.append(np.max(abs(conjugate - first.conj())))
        doubling_errors.append(abs(loop(doubled) - loop(first)))
        for rho, g in enumerate((first, doubled), 1):
            eigen = np.linalg.eigvalsh(g)[0]
            assert eigen > 0
            z = loop(g)
            entry_errors.append(np.max(abs(g-comparison)))
            loop_errors.append(abs(z-loop(comparison)))
            print(f"{b:2} {p:7} {rho:4} {eigen:10.6f} {z.real:10.6f} {z.imag:+10.6f} "
                  f"{entry_errors[-1]:17.6f} {loop_errors[-1]:12.6f}")
    assert max(conjugate_errors) < 2e-11
    print("PASS  unvaried entries vs shared numerator sums within 1e-12")
    print("PASS  polarization vs direct entries and character conjugation within 2e-11")
    print(f"Maximum common-doubling loop difference {max(doubling_errors):.6f}")
    print(f"Maximum errors vs (9)  entries {max(entry_errors):.6f}  loops {max(loop_errors):.6f}")


def check_integrals():
    moduli = [30, 60, 90, 120, 150, 210]
    for b in moduli:
        got = integral(b)
        assert np.max(abs(got-prediction(factors(b)))) < 1e-11
        if b in (30, 60, 120):
            z = loop(got)
            print(f"B = {b:3}  comparison integral loop  {z.real:.9f} {z.imag:+.9f}i")
    print("PASS  all-residue integral vs (9) within 1e-11 for B =", *moduli)


def check_exponents():
    target = loop(prediction(None))
    print("Analytic terms (9) for the record exponent pattern, before sampling error")
    print("   k            Re W            Im W    absolute error    rate")
    previous = None
    for k in (28, 50, 94, 182, 358, 710, 1414):
        g = prediction({2: 4*k, 3: k, 5: k, 7: k, 11: k, 9239: k})
        z = loop(g)
        error = abs(z-target)
        assert np.linalg.eigvalsh(g)[0] > 0.04 and z.imag > 0.014 and error < 5/(k+1)
        rate = f"{log2(previous/error):.4f}" if previous else "     -"
        print(f"{k:4} {z.real:15.12f} {z.imag:15.12f} {error:17.12f}  {rate}")
        previous = error
    print(f"lim  {target.real:15.12f} {target.imag:15.12f}")


def score_limit():
    """Only now load the five-cell scorer for test 2."""
    from pathlib import Path
    from runpy import run_path

    derived = prediction(None)
    scorer = run_path(str(Path(__file__).resolve().parents[2] / "10-lift-tests/checks/targets.py"))
    packets = scorer["packet_columns"](1, 6, (1, 2, 3))
    target = packets.T @ scorer["reference"](1, 6, 5) @ packets
    assert np.max(abs(derived-target)) < 1e-12
    assert abs(loop(derived) - scorer["loop"](target)) < 1e-12
    print("PASS  limiting entries and loop vs the Bed 10 scorer within 1e-12")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check_finite()
    check_integrals()
    check_exponents()
    score_limit()
