"""Reference-only checks for tests 4a and 4b, before testing a lifted operator."""

import numpy as np
from scipy.linalg import eigvalsh

from targets import reference, relative_error, transfer


def check(resolution):
    start, stop = resolution, 7*resolution
    g = reference(start, stop, 5)
    smallest = eigvalsh(g)[0]
    assert smallest > 0
    print(f"N={resolution}  {len(g)} cells  minimum reference eigenvalue {smallest:.10f}")
    # Reconstruct the coefficients of U_log(n) b_j from its two endpoints.
    j = np.arange(start, stop)
    images = {}
    for n in (2, 3, 6):
        parent = j//n
        t = np.zeros_like(g.real)
        keep = parent >= start
        t[j[keep]-start, parent[keep]-start] = np.sqrt(
            n*parent[keep]*(parent[keep]+1)/(j[keep]*(j[keep]+1)))
        assert np.max(abs(t-np.sqrt(n)*transfer(n, start, stop).T)) < 1e-14
        images[n] = t
        # The last partially visible cell cannot be used to test an isometry.
        count = int((n*(j+1) <= stop).sum())
        fitting = t[:, :count]
        err = relative_error(fitting.T @ g @ fitting, g[:count, :count])
        assert err < 1e-10
        print(f"  index {n}  {count:2d} complete source cells  relative error < 1e-10")

    common = int((6*(j+1) <= stop).sum())
    assert common == resolution//6
    for a, b in ((2, 3), (3, 2)):
        assert np.max(abs(images[a] @ images[b]-images[6])) < 1e-14
    print(f"  PASS  both products agree with index 6 on the shared {common}-cell input")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    for resolution in (6, 12):
        check(resolution)
