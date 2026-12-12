"""Independent local additive transforms and a synthetic full P-array action at 13."""

from math import gcd, isqrt, log, sqrt

import numpy as np


CHI = np.array([0, 1, 1j, -1j, -1])


def local(p):
    # Finite quotient p^-2 Z_p / p^2 Z_p. Build the angular residue
    # height on the actual grid, with its finite value at the zero class.
    x = np.arange(p**4)
    a = np.log(p*p/np.gcd(x, p**4))
    shell = np.zeros((len(x), 3), complex)
    for i in range(3):
        q = p**(2-i)
        take = (x % q == 0) & (x % (p*q) != 0)
        shell[take, i] = CHI[(x[take]//q) % 5] if p == 5 else 1
        shell[:, i] /= np.linalg.norm(shell[:, i])
    freq = np.fft.fft(shell, axis=0, norm="ortho")
    # Sum each entry along a contiguous axis to avoid loss on large shells.
    measured = np.array([[sum(np.sum(a*g[:, i].conj()*g[:, j]) for g in (shell, freq))
                          for j in range(3)] for i in range(3)])
    answer = np.eye(3)*log(p)
    if p != 5:
        for i in range(3):
            for j in range(3):
                answer[i, j] = log(p)*(p**(i-3) if i == j else
                                      -p**(-abs(i-j)/2)*(1-p**(max(i, j)-3)))
    err = np.max(abs(measured-answer))
    assert err < 2e-12
    print(f"  p={p:2d}  {len(x):5d} residues, full 3x3 error < 2e-12")
    return measured


def local_probes():
    print("Finite additive transforms at exponent 2")
    local(5)
    diag = np.eye(3)
    joint = np.kron(local(13), diag)+np.kron(diag, local(17))
    phases = np.array([CHI[pow(13, i, 5)*pow(17, j, 5) % 5]
                       for i in range(3) for j in range(3)])
    matrix = phases.conj()[:, None]*joint*phases[None, :]
    print("  shift    mixed prime term at exponent 2       infinite-side target")
    for step, a, b in ((13, 1, 0), (17, 0, 1), (169, 2, 0), (221, 1, 1), (289, 0, 2)):
        # At a matching real dilation the real pairing is one.
        z = sum(matrix[3*i+j, 3*(i+a)+j+b] for i in range(3-a) for j in range(3-b))/9
        target = 0j
        if not (a and b):
            p = 13 if a else 17
            target = -CHI[step % 5]*log(p)/sqrt(step)
            tau = 1-(a+b+(1-p**(a+b-3))/(p-1))/3
            assert abs(z-tau*target) < 1e-12
        else:
            assert abs(z) < 1e-12
        z = complex(0 if abs(z.real) < 1e-14 else z.real, 0 if abs(z.imag) < 1e-14 else z.imag)
        print(f"  {step:4d}     {z.real:+.9f}{z.imag:+.9f}i       "
              f"{target.real:+.9f}{target.imag:+.9f}i")


def angular(b, p):
    # Z(1/B) eigenangles, nearest B^2-th root in cycles, and its order.
    labels = np.arange(p, dtype=np.int64)
    num = labels*pow(b, -1, p) % p
    near = (num*b*b+p//2)//p
    distance = abs(num*b*b-near*p)/(p*b*b)
    order = b*b//np.gcd(near, b*b)
    a = np.zeros(p)
    a[1:] = np.log(sqrt(p)*order[1:]*distance[1:])
    assert max(abs(a)) <= log(p)/2+1e-12
    return a


def action(b, p):
    assert (p-1) % (b*b) == 0 and all(p % j for j in range(2, isqrt(p)+1))
    assert (28*b)**2 < 25*p
    div = [a for a in range(1, b+1) if b % a == 0]
    unit = [m for m in range(1, isqrt(196*p)//5+1) if p <= (5*m)**2 < 196*p and gcd(b, m) == 1]
    mu = sum(gcd(m, b) == 1 for m in range(b))/b
    mass = p**(-.25)/sqrt(2*len(div)*mu)
    labels = {(a, m, s): (s*m*pow(a, -1, p)) % p for a in div for m in unit for s in (-1, 1)}
    assert len(set(labels.values())) == len(labels)
    height = angular(b, p)
    f = np.zeros(p, complex)
    uf = np.zeros_like(f)
    out = np.zeros_like(f)
    # Ordinary unit reciprocal packet on [1/5,21/100), W = [1/5,14/5).
    for (a, m, s), row in labels.items():
        assert abs(height[row]-log(m/sqrt(p))) < 1e-12
        for n, vec in ((1, f), (13, uf)):
            if n*n*p <= (5*m)**2 and (100*m)**2 < (21*n)**2*p:
                vec[row] = mass*s*CHI[(s*m) % 5]*sqrt(21*n*p/5)/m
    for (a, m, s), row in labels.items():
        l = (m+b-1)//b
        for q in range(13):
            child = labels.get((13*a, m+b*(12*l-q), s))
            if child is not None:
                out[child] += f[row]/sqrt(13)
    for (a, m, s), row in labels.items():
        l = (m+b-1)//b
        parent = labels.get((a//13, m-b*(l-(l+12)//13), s)) if a % 13 == 0 else None
        assert abs(out[row]-(0 if parent is None else f[parent]/sqrt(13))) < 1e-14
    assert (np.linalg.norm(out) == 0) == (b == 5)
    err = out-uf
    der = height*err+np.fft.fft(height*np.fft.ifft(err))
    n2, q, d2 = np.vdot(err, err).real, np.vdot(err, der).real, np.vdot(der, der).real
    lower = sqrt(n2+max(abs(q), d2/log(p)))
    upper = sqrt(n2+sqrt(n2*d2))
    assert sqrt(n2) <= lower <= upper+1e-12
    print(f"  {b:2d} {p:8d}    {np.linalg.norm(out):.8f}   {sqrt(n2):.8f}"
          f"     [{lower:.8f}, {upper:.8f}]")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    local_probes()
    print("Synthetic angular levels, single packet, full FFT derivative on residual")
    print("   B        P    ||S13 J||0   ||error||0       positive error bounds")
    for data in ((5, 1601), (65, 380251), (65, 828101)):
        action(*data)
    print("PASS  local entries, nearest roots, two directions of the action and enclosures")
