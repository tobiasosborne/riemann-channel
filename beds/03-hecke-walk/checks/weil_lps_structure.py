"""Characters on every group element and prime reordering before reduction."""
from weil_lps_channels import basis, check, math, np, primary, weil
from collections import Counter
from itertools import product
from sympy import primitive_root


def quaternion_product(q,r):
    a, v = q[0], np.array(q[1:])
    b, w = r[0], np.array(r[1:])
    out = (a*b-v@w, *(a*w+b*v+np.cross(v,w)))
    return out if next(x for x in out if x)>0 else tuple(-x for x in out)


def characters(N):
    logs = {pow(int(primitive_root(N)), k, N):k for k in range(N-1)}
    def chi(k,a):
        return np.exp(2j*np.pi*k*logs[a]/(N-1))
    generic = range(2,(N-1)//2,2)
    signs = (1,-1)
    bases = [basis(N,s) for s in signs]
    worst = 0
    group_size = 0
    for a,b,c,d in product(range(N), repeat=4):
        if (a*d-b*c)%N != 1 or (a,b,c,d)>tuple(-i%N for i in (a,b,c,d)):
            continue
        group_size += 1
        g = np.array([[a,b],[c,d]])
        U = weil(N,g)
        t = (a+d)%N
        roots = [j for j in range(1,N) if (j*j-t*j+1)%N==0]
        central = b==c==0 and a==d
        def induced(k):
            if central:
                return N+1
            return sum(chi(k,j) for j in roots)
        for sign,B in zip(signs,bases):
            expected = 1+sum(induced(k) for k in generic)
            if sign==1:
                expected += induced(0)-1
            if N%4==1:
                exceptional = induced((N-1)//2)/2
                if len(roots)==1 and not central:
                    orient = 1 if t==2 else -1
                    value = (orient*(c or -b)*pow(2,-1,N))%N
                    exceptional += sign*(-1)**logs[value]*math.sqrt(N)/2
                expected += exceptional
            actual = abs(np.trace(B.T@U@B))**2
            worst = max(worst, abs(actual-expected))
    check(f"all parity characters N={N}", worst<2e-12 and group_size==N*(N*N-1)//2,
          f"{group_size} group elements; max residual {worst:.3g}")


if __name__ == "__main__":
    for prime in (3,5,7,11,13,17):
        characters(prime)
    for p,q in ((3,5),(3,7),(5,13),(17,29)):
        pq = Counter(quaternion_product(a,b) for a in primary(p) for b in primary(q))
        qp = Counter(quaternion_product(b,a) for a in primary(p) for b in primary(q))
        check(f"coprime norm factorizations {p}*{q}",
              pq==qp==Counter(primary(p*q)) and len(pq)==(p+1)*(q+1), len(pq))
    # Double the coordinates so half-integral Hurwitz units are integral.
    units = [v for v in product(range(-2,3),repeat=4) if sum(x*x for x in v)==4]
    def congruent(v,w):
        diffs = {(x-y)%4 for x,y in zip(v,w)}
        return diffs=={0} or diffs=={2}
    distinct = []
    for u in units:
        if not any(congruent(u,v) for v in distinct):
            distinct.append(u)
    check("Hurwitz units and residues mod 2O", (len(units),len(distinct))==(24,12),
          (len(units),len(distinct)))
