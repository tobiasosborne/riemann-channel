"""Independent finite-field kernel construction. Run from checks/."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import math
import itertools
import numpy as np


def check(label, condition, value):
    print(f"{'PASS' if condition else 'FAIL'} {label}: {value}", flush=True)
    if not condition:
        raise AssertionError(label)


def primary(n):
    """One of +/- per primary quaternion, including the three-odd convention."""
    limit = math.isqrt(n)
    parity = int(n % 4 == 3)
    options = range(-limit + (limit + parity) % 2, limit + 1, 2)
    for v in itertools.product(options, repeat=3):
        rem = n - sum(c*c for c in v)
        if rem < 0:
            continue
        a = math.isqrt(rem)
        q = (a,) + v
        if a*a == rem and a % 2 != parity and next(c for c in q if c) > 0:
            yield q


def images(N, p):
    x,y = next((x,y) for x in range(N) for y in range(N)
               if (1+x*x+y*y) % N == 0)
    eye = np.eye(2, dtype=int)
    i = np.array([[x,y],[y,-x]])
    j = np.array([[0,1],[-1,0]])
    root = next(s for s in range(1,N) if s*s % N == p % N)
    return [(a*eye+b*i+c*j+d*i@j)*pow(root,-1,N) % N
            for a,b,c,d in primary(p)]


def weil(N, g):
    a,b,c,d = (int(i) for i in g.flat)
    x,y = np.indices((N,N))
    if b:
        phase = (d*x*x-2*x*y+a*y*y)*pow(2*b,-1,N) % N
        return np.exp(2j*np.pi*phase/N)/math.sqrt(N)
    phase = c*a*y*y*pow(2,-1,N) % N
    return (x == a*y % N)*np.exp(2j*np.pi*phase/N)


def basis(N, sign):
    eye = np.eye(N)
    cols = [eye[0]] if sign == 1 else []
    cols.extend((eye[k]+sign*eye[-k])/math.sqrt(2) for k in range(1,(N+1)//2))
    return np.column_stack(cols)


def adj(U):
    return np.kron(U, U.conj())  # row-major matrix coordinates


def channel(N, p, sign):
    B = basis(N,sign)
    unitaries = [B.T @ weil(N,g) @ B for g in images(N,p)]
    return sum(adj(U) for U in unitaries), unitaries


def displacement(N,u,v):
    j = np.arange(N)
    phase = (v*j + u*v*pow(2,-1,N)) % N
    return np.roll(np.eye(N), u, axis=0)*np.exp(2j*np.pi*phase/N)


def choi(superop):
    d = math.isqrt(len(superop))
    return superop.reshape(d,d,d,d).transpose(2,0,3,1).reshape(d*d,d*d)


def main():
    references = {(5,29):(6,-2,2,2), (7,29):(6,-6,2,-6),
                  (11,5):(3.562,-4.024,3.406,-4.024),
                  (13,17):(6,-6.685,5.555,-5.555), (13,29):(9,-9,9,-9),
                  (17,13):(6,-6.828,6,-6.828), (19,5):(4.243,-4,4.243,-4),
                  (19,17):(7.128,-7.638,7.128,-7.638),
                  (29,5):(4.442,-4.049,4.442,-4.049),
                  (29,13):(6.765,-6.912,6.579,-6.912)}
    for (N,p), ref in references.items():
        residual = 0
        gs = images(N,p)
        for g in gs:
            U = weil(N,g)
            for v in np.eye(2,dtype=int):
                residual = max(residual, np.linalg.norm(U@displacement(N,*v)@U.conj().T
                                             -displacement(N,*(g@v % N))))
        check(f"degree, exact Weyl covariance N={N} p={p}", len(gs)==p+1 and residual<1e-12,
              f"{len(gs)}, {residual:.2g}")
        for index, sign in enumerate((1,-1)):
            A, Us = channel(N,p,sign)
            vals = np.linalg.eigvalsh(A)
            high,low = vals[-2],vals[0]
            error = max(abs(high-ref[2*index]),abs(low-ref[2*index+1]))
            check(f"adjacency max/min nonconstant N={N} p={p} sign={sign}",
                  error<0.00051 and max(abs(high),abs(low))<=2*math.sqrt(p)+1e-10
                  and abs(vals[-1]-p-1)<1e-10 and np.linalg.norm(A-A.conj().T)<1e-10,
                  f"{high:.9f} {low:.9f}")
    for sign in (1,-1):
        A, Us = channel(13,17,sign)
        B, Vs = channel(13,29,sign)
        residual = np.linalg.norm(A@B-B@A,2)/(18*30)
        F,H = adj(Us[0]),adj(Vs[1])
        micro = np.linalg.norm(F@H-H@F,2)
        check(f"commutators N=13 sign={sign}", residual<3e-15 and micro>1,
              f"channels={residual:.3g}, individual conjugations={micro:.6f}")


if __name__ == "__main__":
    main()
