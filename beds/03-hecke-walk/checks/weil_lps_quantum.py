"""Classical convolution, directed edge memory, entanglement and Choi powers."""
from weil_lps_channels import (np, math, check, images, weil, basis, adj, channel,
                               choi, primary)


def exp_hermitian(A):
    v,V = np.linalg.eigh(A)
    return (V*np.exp(v))@V.conj().T


def key(g,N):
    v = tuple(g.flat)
    return min(v,tuple(-x % N for x in v))


def compression():
    N,p = 5,29
    gs = images(N,p)
    A,us = channel(N,p,-1)
    B = basis(N,-1)
    elements = [np.eye(2,dtype=int)]
    lookup = {key(elements[0],N):0}
    columns = []
    for g in elements:
        col = []
        for h in gs:
            dest = h@g % N
            k = key(dest,N)
            if k not in lookup:
                lookup[k] = len(elements)
                elements.append(dest)
            col.append(lookup[k])
        columns.append(col)
    K = np.zeros((len(elements),)*2)
    for j,col in enumerate(columns):
        np.add.at(K[:,j],col,1/(p+1))
    time = 0.61
    law = exp_hermitian(time*(K-np.eye(len(K))))[:,0]
    actual = exp_hermitian(time*(A/(p+1)-np.eye(len(A))))
    vand = np.linalg.eigvalsh(K)
    specerr = max(min(abs(vand-x)) for x in np.linalg.eigvalsh(A)/(p+1))
    reconstructed = sum(w*adj(B.T@weil(N,g)@B) for g,w in zip(elements,law))
    err = np.linalg.norm(actual-reconstructed)
    check("group compression and Harrow eigenvalues",len(elements)==60 and err<1e-12
          and specerr<1e-12,(len(elements),err,specerr))
    ident = np.eye(4)
    vec = np.eye(2).ravel()
    dep = np.outer(vec,vec)/2
    err = np.linalg.norm(A-(2*ident+28*dep))
    U = us[0]
    exact = -np.diag(np.exp(2j*np.pi*np.array([4,1])/5))
    check("worked example adjacency and first unitary", err<1e-12 and np.linalg.norm(U-exact)<1e-12,
          (err,np.linalg.norm(U-exact)))
    for t in (0.2,15*math.log(3)/14,2):
        e = math.exp(-14*t/15)
        C = choi(exp_hermitian(t*(A/30-ident)))/2
        pt = C.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        smallest = np.linalg.eigvalsh(pt)[0]
        check(f"reference partial transpose t={t:.7f}",abs(smallest-(1-3*e)/4)<1e-12,
              f"{smallest:.9f}")


def basis_sensitive_entanglement():
    I=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    rho=(np.eye(4)+0.8*np.kron(X,X)-0.3*np.kron(Y,Y)+0.4*np.kron(Z,Z))/4
    assert np.linalg.eigvalsh(rho)[0]>0
    for P,target in ((Z,0.04),(X,-0.02)):
        U=np.kron(P,I)
        out=0.7*rho+0.3*U@rho@U
        low=np.linalg.eigvalsh(out.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))[0]
        check("isospectral dephasings, fixed input",abs(low-target)<1e-12,low)


def edges():
    N,p,sign=11,5,-1
    gs=images(N,p)
    A,us=channel(N,p,sign)
    words=list(primary(p))
    rev=[words.index((a,-b,-c,-d)) for a,b,c,d in words]
    m=len(A)
    T=np.zeros(((p+1)*m,)*2,complex)
    for j,U in enumerate(us):
        for k in range(p+1):
            if k!=rev[j]:
                T[j*m:(j+1)*m,k*m:(k+1)*m]=adj(U)
    u=0.08+0.11j
    lhs=np.linalg.det(np.eye(len(T))-u*T)
    rhs=(1-u*u)**((p-1)*m//2)*np.linalg.det((1+p*u*u)*np.eye(m)-u*A)
    check("edge memory determinant",abs(lhs/rhs-1)<1e-12,abs(lhs/rhs-1))


def powers():
    for N,p in ((5,29),(11,5),(13,17),(19,5)):
        for sign in (1,-1):
            A,us=channel(N,p,sign)
            d=len(us[0])
            eye=np.eye(d*d)
            v=np.eye(d).ravel()
            dep=np.outer(v,v)/d
            H,C=2*eye,A
            passed=0
            sq=None
            for k in range(1,11):
                P=p**k
                M=C/(P+1)
                Cj=choi(M)
                low=np.linalg.eigvalsh(Cj)[0]
                bound=2*math.sqrt(P)*math.sqrt(d*d-1)/(P+1)
                err=np.linalg.norm(Cj-choi(dep))
                assert err<bound+1e-9 and np.linalg.norm(M@v-v)<1e-10
                if bound<=1/d:
                    assert low>=-1e-12
                    passed+=1
                if k==2:
                    sq=low
                    witness=(v@Cj@v/d).real
                H,C=C,A@C-p*H
            check(f"power square and eventual CP N={N} p={p} sign={sign}",
                  (sq>0)==(N==5) and passed>0,
                  f"min={sq:.9f}, identity witness={witness:.9f}, certified among k<=10: {passed}")
            if N==19:
                target=(6*d*d+(0 if sign==1 else 30)-2*p*d*d)/(26*d)
                check("exact Choi witness",abs(witness-target)<1e-12,target)


if __name__=="__main__":
    compression()
    basis_sensitive_entanglement()
    edges()
    powers()
