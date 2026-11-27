"""Two curves over F9. Polynomial coordinates and matrices are exact modulo 3."""
import itertools
from collections import Counter
import numpy as np
import sympy as sp

x, y = sp.symbols("x y")

def check(name, ok, details):
    print("PASS" if ok else "FAIL", name, details)
    if not ok:
        raise AssertionError(name)

def field_tables(n):
    # Encode a polynomial basis in base 3. Find an irreducible modulus.
    q = 3**n
    modulus = next(t for t in itertools.product(range(3), repeat=n)
                   if sp.Poly(x**n + sum(a*x**i for i, a in enumerate(t)), x,
                              modulus=3).is_irreducible)
    digs = [[(a//3**i) % 3 for i in range(n)] for a in range(q)]
    def encode(row):
        return sum((v % 3)*3**i for i, v in enumerate(row[:n]))
    plus = [[encode([i+j for i, j in zip(a, b)]) for b in digs] for a in digs]
    def multiply(a, b):
        prod = [0]*(2*n-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                prod[i+j] += u*v
        for k in reversed(range(n, 2*n-1)):
            for j, v in enumerate(modulus):
                prod[k-n+j] -= prod[k]*v
        return encode(prod)
    times = [[multiply(a,b) for b in digs] for a in digs]
    return plus, times

fields = [field_tables(n) for n in (2,4)]
def counts(f):
    ans = []
    for plus, times in fields:
        squares = Counter(times[b][b] for b in range(len(times)))
        count = 1
        for a in range(len(times)):
            c = 0
            for coeff in sp.Poly(f, x).all_coeffs():
                c = plus[times[c][a]][int(coeff)%3]
            count += squares[c]
        ans.append(count)
    return ans

def basis(m, g):
    return sorted(((i,j) for j in [0,1] for i in range(m//2+1)
                   if 2*i+(2*g+1)*j <= m), key=lambda t: 2*t[0]+(2*g+1)*t[1])

def matrix(cols, rows, f):
    mat = np.zeros((len(rows),len(cols)), dtype=int)
    for k,(i,j) in enumerate(cols):
        pol = sp.Poly(x**i*f**(j//2),x,modulus=3)
        for (e,),c in pol.terms():
            mat[rows.index((e,j%2)),k] = int(c)%3
    return mat

def rank(a):
    a = a.copy()
    r = 0
    for k in range(a.shape[1]):
        pivots = np.flatnonzero(a[r:,k])
        if not len(pivots):
            continue
        p = r+pivots[0]
        a[[r,p]] = a[[p,r]]
        a[r] = a[r] * pow(int(a[r,k]),-1,3) % 3
        factors = a[:,k].copy()
        factors[r] = 0
        a = (a-factors[:,None]*a[r]) % 3
        r += 1
    return r

for g, f in [(1,x**3+x**2+1), (2,x**5+x**2+2)]:
    check("squarefree", sp.gcd(sp.Poly(f,x,modulus=3),sp.Poly(f.diff(x),x,modulus=3)).degree()==0,f)
    n1,n2 = counts(f)
    u, v = basis(2,g), basis(8,g)
    fr = matrix([(9*i,9*j) for i,j in v], basis(72,g), f)
    mats = [matrix([(3*i+h*k,3*j+h*l) for i,j in u for k,l in v],
                   basis(6+8*h,g), f) for h in (1,9)]
    a,b = mats
    check("Frobenius and restrictions", rank(fr)==len(v) and rank(b)==len(u)*len(v)>rank(a),
          (fr.shape, a.shape, b.shape, rank(a),rank(b)))
    # Print sparse columns as pole order: coefficient, including the full Frobenius map.
    for label, mat, orders in [("F",fr,basis(72,g)),("diagonal",a,basis(14,g)),("graph",b,basis(78,g))]:
        print(label, [[(2*orders[r][0]+(2*g+1)*orders[r][1],int(col[r])) for r in np.flatnonzero(col)] for col in mat.T])
    z = np.zeros(b.shape[1],dtype=int)
    z[v.index((3,0))] = 1
    z[len(v)] = -1
    out = (b@z)%3
    check("kernel -> function", not np.any(a@z%3) and list(out[np.flatnonzero(out)])==[2,1]
          and [basis(78,g)[r] for r in np.flatnonzero(out)]==[(3,0),(27,0)],
          f"vector={z.tolist()}  pole=54  bound=19  actual={n1}")
    t = 10-n1
    c = (t*t-(82-n2))//2
    poly = [1,-t,9] if g==1 else [1,-t,c,-9*t,81]
    roots = np.roots(poly)
    gram = np.array([[2*g,t],[t,18*g]])
    check("point counts and root circle", max(abs(abs(roots)-3))<1e-6 and
          abs(sum(roots**2).real-(82-n2))<1e-6 and n1<=19, (n1,n2,poly,roots))
    check("intersection Gram and squared slack", min(np.linalg.eigvalsh(gram))>=-1e-9 and
          abs(sum(abs(roots+3)**2)/6-(10+6*g-n1))<1e-7, gram.tolist())
    ell = lambda m: len(basis(m,g)) if m>=0 else 0
    check("adelic Riemann-Roch", all(ell(m)-ell(2*g-2-m)==m+1-g for m in range(-5,25)),
          f"g={g}, ell(2),ell(8),ell(14)={ell(2),ell(8),ell(14)}")
for g in (1,2,5):
    R=3**4
    l=(g*R)//(g+1)+g+1
    m=R+2*g
    check("asymptotic RR surplus", R*l<R**2 and (l+1-g)*(m+1-g)>R*l+m+1-g,
          (g,R,l,m,(l+1-g)*(m+1-g)-(R*l+m+1-g)))
