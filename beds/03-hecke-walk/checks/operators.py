"""Finite operator checks, with row-stochastic matrices acting on observables."""
import itertools
import math
import numpy as np
from scipy.linalg import expm

failed = []
def check(label, error, tol=1e-11):
    print(f"{'PASS' if error < tol else 'FAIL'} {label} error={error:.4g} tolerance={tol:.2g}")
    if error >= tol:
        failed.append(label)


def blocks():
    for n in (2, 3, 4):
        p = 3
        # Representatives of nonzero linear forms up to scalar.
        forms = [v for v in itertools.product(range(p), repeat=n) if next((a for a in v if a), 0)==1]
        check(f"hyperplanes n={n}", abs(len(forms)-(p**n-1)//(p-1)))
    for ts, angles in [([3,1],[.3,.9]), ([1,1],[.2,-.2]), ([2,2],[0,math.pi]), ([4],[.7])]:
        n = sum(ts)
        for p in [2., 101., 10007.]:
            beta = np.exp(1j*np.array(angles))
            roots = [b * p**((t-1)/2-j) for b,t in zip(beta,ts) for j in range(t)]
            mu = sum(roots)*p**((n-1)/2)/sum(p**j for j in range(n))
            exact = sum(b*p**(-(n-t)/2)*(1-p**(-t)) for b,t in zip(beta,ts))/(1-p**(-n))
            check(f"blocks {ts} p={p:g}",abs(mu-exact))
            if p>10000:
                leading = sum(b for b,t in zip(beta,ts) if t==max(ts))
                check(f"scaled leading {ts}",abs(mu*p**((n-max(ts))/2)-leading),.025)


def graph():
    # K4, the complete graph on four vertices, is a finite quotient of the 3-regular tree.
    p = 2
    A = np.ones((4,4),dtype=int)-np.eye(4,dtype=int)
    edges = list(itertools.permutations(range(4),2))
    B = np.array([[v==x and y!=u for x,y in edges] for u,v in edges],dtype=int)
    start = np.array([[u==i for u,v in edges] for i in range(4)],dtype=int)
    end = np.array([[v==i for i in range(4)] for u,v in edges],dtype=int)
    lam, V = np.linalg.eigh(A)
    roots = [np.roots([1,-l/math.sqrt(p),1]) for l in lam]
    ident = np.eye(4)
    C0,C1 = 2*ident,A.copy()
    H0,H1 = ident,A.copy()
    for k in range(2,7):
        C0,C1 = C1,A@C1-p*C0
        H0,H1,older = H1,A@H1-p*H0,H0
        sphere = start@np.linalg.matrix_power(B,k-1)@end
        check(f"sphere k={k}",np.max(abs(sphere-(H1-older))))
        check(f"sphere size k={k}",np.max(abs(sphere.sum(axis=1)-(p+1)*p**(k-1))))
        b = np.array([sum(rr**k)*p**(k/2) for rr in roots])
        check(f"power sums k={k}",np.max(abs(C1@V-V*b)))
        check(f"signed shell difference k={k}",np.max(abs(C1-(H1-p*older))))
        edge_trace = np.trace(np.linalg.matrix_power(B,k))
        predicted = sum(b)+(len(edges)//2-4)*(1+(-1)**k)
        check(f"edge trace k={k}",abs(edge_trace-predicted))
    check("negative diagonal of square",abs((A@A-2*p*ident)[0,0]+1))
    u = .08+.04j
    lhs = np.linalg.det(np.eye(len(edges))-u*B)
    rhs = (1-u*u)**(len(edges)//2-4)*np.linalg.det(ident-u*A+p*u*u*ident)
    check("Bass determinant",abs(lhs-rhs))


def quantum():
    G = np.arange(1,7)
    chi = np.array([0,1,1,-1,1,-1,-1])
    tau,x,sigma = .87,13,-.8
    # Finite qubit carries the continuous dilation character on its coherence.
    O = np.kron(np.diag(chi[G]), np.array([[0,1],[0,0]]))
    I = np.eye(len(G))
    gen = np.zeros_like(O,dtype=complex)
    classical = np.zeros_like(I)
    ev = 0j
    for n,p in [(2,2),(3,3),(4,2),(5,5),(8,2),(9,3),(11,11),(13,13)]:
        rate = math.log(p)*n**(-sigma)*(1-n/x)
        P = np.array([[j==i*n%7 for j in G] for i in G],dtype=float)
        U = np.kron(P.T,np.diag([1,n**(-1j*tau)]))
        gen += rate*(U.conj().T@O@U-O)
        ev += rate*(chi[n%7]*n**(-1j*tau)-1)
        classical += rate*(P-I)
    check("unitary jump eigenobservable",np.max(abs(gen-ev*O)))
    M = expm(.4*classical)
    check("compound Poisson stochasticity",max(0,-M.min(),np.max(abs(M.sum(axis=1)-1))))
    # State-picture completely positive map with all ordered transition jumps.
    Ps = [np.array([[1,2],[3,0]])/3,np.array([[2,2],[3,1]])/4]
    R = 1.3+2.1
    superop = np.zeros((4,4))
    jumps = []
    for rate,P in zip([1.3,2.1],Ps):
        for i,j in itertools.product(range(2),repeat=2):
            J = np.zeros((2,2))
            J[j,i] = math.sqrt(rate*P[i,j])
            superop += np.kron(J,J)
            jumps.append(J)
    check("GKLS completeness",np.max(abs(sum(J.T@J for J in jumps)-R*np.eye(2))))
    superop -= R*np.eye(4)
    diag = [0,3]
    check("GKLS diagonal restriction",np.max(abs(superop[np.ix_(diag,diag)]-
          (1.3*Ps[0]+2.1*Ps[1]-R*np.eye(2)).T)))
    check("coherence decay",np.max(abs(superop[:,[1,2]]+R*np.eye(4)[:,[1,2]])))
    comm = jumps[1]@jumps[2]-jumps[2]@jumps[1]
    check("opposite jumps noncommute",abs(np.linalg.norm(comm)-1.3*math.sqrt(4/3)))


if __name__ == "__main__":
    blocks()
    graph()
    quantum()
    raise SystemExit(bool(failed))
