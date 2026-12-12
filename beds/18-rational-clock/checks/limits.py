"""Separate clock, divisor and real-time diagnostics. No finite lift or zeros."""

from math import ceil, exp, log, log10, pi

import numpy as np
from scipy.signal import lfilter

from spectrum import step


def inspect(n):
    # Independent nearest-power enumeration, comparing in logarithms.
    t, r, s = min((abs(i*log(2)-j*log(3)), i, j)
                  for i in range(1, n+1)
                  for j in [max(1, round(i*log(2)/log(3)))])
    assert abs(t-step(n)) < 2e-13
    t = step(n)
    # Choose the first depth of the form 22l+6 >= 3^(8N).
    # This tests the arithmetic of the schedule, not existence there.
    k = (3**(8*n)-6+21)//22*22+6
    assert 3**(8*n) <= k < 3**(8*n+8)
    assert 1/max(2**r, 3**s) <= t <= log(3)/n
    # Number of lost layers over one unit of log time for the base
    # 18480*9239, with valuations 4 and 1 at 2 and 3.
    m = round(1/t)
    total = (4*k+1)*(k+1)
    lost = total-(4*k+1-m*r)*(k+1-m*s)
    assert 0 < lost < total and (k+1)*lost <= m*(r+s)*total
    log_loss = log10(lost)-log10(total)

    # 64 interleaved meshes with step t, zero input before y=0.
    # A geometric filter sums the entire past in (11).
    w, length = 2*pi/log(2), log(2)
    a = exp(-t/2)
    y = (np.arange(-1, ceil(2/t)+2)[:, None]+np.arange(64)/64)*t

    def compare(v, g):
        past = lfilter([0., 1.], [1., -a], v, axis=0)
        cv = a*v-(1-a**2)*past
        return np.linalg.norm(cv-v+g)/np.linalg.norm(v)

    amp = np.exp(-y/2)
    mask = (y >= 0) & (y < length)
    g = amp*(1-np.cos(w*y))*mask/w
    v = amp*np.sin(w*y)*mask
    smooth = compare(v, g)
    triangle = amp*np.maximum(0, length-abs(y-length))
    sharp = amp*(mask.astype(int)-((y >= length) & (y < 2*length)))
    jump = compare(sharp, triangle)
    # Separate test for the exact finite Cayley pair's input and output.
    x = (g[1:]-a*g[:-1])/t
    image = (a*g[1:]-g[:-1])/t
    pair = max(np.linalg.norm(x-v[1:]), np.linalg.norm(image-v[1:]+g[1:]))/np.linalg.norm(v)

    # Smooth core for (10), sine to the sixth vanishes to order six.
    f = np.sin(w*y/2)**6*mask
    df = 3*w*np.sin(w*y/2)**5*np.cos(w*y/2)*mask
    diff = (f[:-2]-f[2:])/(2j*t)-1j*df[1:-1]
    generator = np.linalg.norm(diff)/np.linalg.norm(df)
    print(f"{n:4}  {r:3} {s:3}  {t:.8f}  {log10(k):7.1f}  {log_loss:8.1f}  "
          f"{smooth:.3e}  {jump:.3e}  {pair:.3e}  {generator:.3e}")
    return np.array([smooth, jump, pair, generator])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    print("Sampled ordinary relative errors in log coordinates, no lift sampling")
    print("   N   r   s     step      log10 k  log10 rho  smooth C   sharp C    pair       generator")
    rows = np.stack([inspect(n) for n in (2, 8, 19, 84, 485)])
    assert np.all(np.diff(rows, axis=0) < 0)
    assert np.all(rows[-1] < [1e-5, .002, .01, .0002])
    print("PASS  exact step selection, one-time layer count and sampled log actions")
