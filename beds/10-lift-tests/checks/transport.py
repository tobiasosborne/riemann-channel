"""Score a two-record residual in the target norm without diagonalizing D."""

from math import sqrt

import numpy as np
from scipy.fft import fft, ifft
from scipy.linalg import eigh, eigvalsh


def apply_d(columns, b):
    """Bed 14 (2) on every translate, with one column per source input."""
    p = len(columns)
    if p % 2 == 0 or (p-1) % (b*b):
        raise ValueError("Expected an odd level prime P with B^2 dividing P-1")
    d = abs((b*np.arange(p) + p//2) % p - p//2)
    height = np.zeros((p, 1))
    height[1:, 0] = np.log(d[1:] / np.gcd(d[1:], b*b) / sqrt(p))
    freq = ifft(columns, axis=0, norm="ortho")
    return height*columns + fft(height*freq, axis=0, norm="ortho")


def norm_bounds(columns, derivative, reference):
    """Bound the worst positive-norm error over reference-unit combinations.

    columns and derivative have matching rows on the FULL target translate
    span, with derivative = D @ columns. Input columns may be dependent.
    Only the reference basis must be independent.
    """
    if columns.ndim != 2 or columns.shape != derivative.shape:
        raise ValueError("Expected equal residual and derivative array shapes")
    p, dim = columns.shape
    if reference.shape != (dim, dim) or not np.allclose(reference, reference.conj().T):
        raise ValueError("Expected a Hermitian reference Gram on the source inputs")
    if eigvalsh(reference)[0] <= 0:
        raise ValueError("The reference Gram must be positive definite")
    h = columns.conj().T @ columns
    q = columns.conj().T @ derivative
    m = derivative.conj().T @ derivative
    if not np.allclose(q, q.conj().T, atol=1e-10):
        raise ValueError("The derivative pairing must be Hermitian")

    def top(matrix):
        sym = (matrix+matrix.conj().T)/2
        return max(0., eigvalsh(sym, reference)[-1])

    lo = max(top(h+q), top(h-q), top(h+m/np.log(p)))
    hi = top(h) + sqrt(top(h)*top(m))
    return sqrt(lo), sqrt(hi)


def check():
    # Small synthetic level. Direct diagonalization is used here as an oracle.
    b, p = 5, 401
    labels = np.arange(p)
    angles = labels * pow(b, -1, p) % p
    near = (b*b*angles + p//2)//p
    order = b*b//np.gcd(near, b*b)
    distance = abs(b*b*angles - near*p)/(b*b*p)
    a = np.zeros(p)
    a[1:] = np.log(sqrt(p)*order[1:]*distance[1:])
    f = np.exp(2j*np.pi*(np.outer(labels, labels) % p)/p)/sqrt(p)
    d = np.diag(a) + f.conj().T @ (a[:, None]*f)
    values, vectors = eigh(d)
    assert values[0] < 0 < values[-1]

    def compare(x, g):
        dx = apply_d(x, b)
        assert np.max(abs(dx-d @ x)) < 1e-11
        low, high = norm_bounds(x, dx, g)
        y = vectors.conj().T @ x
        true_gram = y.conj().T @ ((1+abs(values[:, None]))*y)
        exact = sqrt(eigvalsh(true_gram, g)[-1])
        assert low-1e-11 <= exact <= high+1e-11
        return exact

    # Cancel the signed variation while retaining both spectral contributions.
    neg, pos = -values[0], values[-1]
    x = (sqrt(pos)*vectors[:, 0] + sqrt(neg)*vectors[:, -1])/sqrt(pos+neg)
    assert abs(x.conj() @ d @ x) < 1e-11
    exact = compare(x[:, None], np.eye(1))
    assert abs(exact**2 - (1+2*neg*pos/(neg+pos))) < 1e-11
    print(f"PASS  unit vector with zero signed variation has positive norm {exact:.8f}")

    rng = np.random.default_rng(1501)
    z = rng.normal(size=(p, 3)) + 1j*rng.normal(size=(p, 3))
    z /= sqrt(2*p)
    z[:, 2] = z[:, 0]+1j*z[:, 1]
    g = np.array([[2, .5j, 0], [-.5j, 1, .2], [0, .2, 1]])
    exact = compare(z, g)
    mixing = np.array([[1, 0, .5j], [.3, 1, 0], [0, .25j, 1]])
    assert abs(compare(z @ mixing, mixing.conj().T @ g @ mixing)-exact) < 1e-11
    assert norm_bounds(0*z, 0*z, g) == (0., 0.)
    print("PASS  full Fourier derivative and bounds agree with dense spectral tests")
    print("PASS  dependent residuals, complex basis change and zero residual")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check()
