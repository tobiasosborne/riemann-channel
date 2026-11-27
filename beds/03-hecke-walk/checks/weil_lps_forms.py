"""Use fixed joint subspaces, independent curve point counts, and a twist sum."""
from weil_lps_channels import adj, basis, channel, check, np, math, weil
from itertools import product
from sympy import primerange


def trace_of_curve(p, coeff):
    # y^2 = x^3 + ax^2 + bx + c. Include the point at infinity.
    a,b,c = coeff
    counts = [0]*p
    for y in range(p):
        counts[y*y%p] += 1
    total = 1+sum(counts[(x**3+a*x*x+b*x+c)%p] for x in range(p))
    return p+1-total


def chars(p):
    e4=1 if p%4==1 else -1
    e5=1 if p%5 in (1,4) else -1
    return (1,e4,e5,e4*e5)


def main():
    cutoff=501
    primes=[int(p) for p in primerange(3,cutoff) if p!=5]
    admitted=[p for p in primes if sum(chars(p))==4]
    # Character projector of the five-dimensional line representation at N=5.
    N=5
    B=basis(N,1)
    steinberg=np.zeros((9,9),complex)
    for a,b,c,d in product(range(N),repeat=4):
        if (a*d-b*c)%N!=1:
            continue
        g=np.array([[a,b],[c,d]])
        fixed=int(c==0)+sum((a*x+b-x*(c*x+d))%N==0 for x in range(N))
        steinberg+=(5/120)*(fixed-1)*adj(B.T@weil(N,g)@B)
    check("finite Steinberg character projector",np.linalg.norm(steinberg@steinberg-steinberg)<1e-12
          and abs(np.trace(steinberg)-5)<1e-12,float(np.trace(steinberg).real))
    for sign,a29,curve,name in [(1,6,(1,-41,-116),"20.a"),(1,-2,(0,-107,-426),"40.a"),
                               (1,2,(1,-3,-2),"200.b"), (-1,2,(1,-3,-2),"200.b")]:
        A,_=channel(5,29,sign)
        eig,V=np.linalg.eigh(A)
        E=V[:,abs(eig-a29)<1e-9]
        if sign==1:
            predicted=0 if name=="200.b" else E
            check(f"Steinberg projection {name}",np.linalg.norm(steinberg@E-predicted)<1e-12,
                  np.linalg.norm(steinberg@E-predicted))
        worst=0
        traces=[]
        for p in admitted:
            ap=trace_of_curve(p,curve)
            B,_=channel(5,p,sign)
            worst=max(worst,np.linalg.norm(B@E-ap*E))
            traces.append(ap)
        check(f"same N=5 sign={sign} subspace at all {len(admitted)} primes, curve {name}",
              worst<1e-10 and E.shape[1]==(2 if name=="20.a" else 3),
              f"rank={E.shape[1]} residual={worst:.3g}; first five {traces[:5]}")

    sigma,tau=0.13,0.73
    z=sigma+0.5+1j*tau
    prime_signal=rate=degree=higher=0
    four=np.zeros(4,complex)
    square_weight_error=0
    for p in primes:
        ap=trace_of_curve(p,(1,-3,-2))
        c=p/(p+1)
        weights=np.array(chars(p))
        admit=weights.sum()/4
        taper=lambda P: math.log(p)*(1-P/cutoff)
        prime_signal+=admit*taper(p)*p**(-sigma-1j*tau)*ap/(p+1)
        rate+=admit*taper(p)*p**(-sigma)
        b=ap/math.sqrt(p)
        degree+=admit*taper(p)*p**(-z)*(c-1)*b
        prev,cur=2,b
        k,P=1,p
        while P<cutoff:
            coeff=weights**k
            term=taper(P)*P**(-z)*cur
            four+=coeff*term
            if k>=2:
                higher+=coeff.mean()*term
                if k==2:
                    square_weight_error+=(coeff.mean()-admit)*term
            prev,cur=cur,b*cur-prev
            P*=p
            k+=1
    err=abs(prime_signal-(four.mean()-higher+degree))
    check("four twisted full power sums minus powers plus degree correction",
          err<1e-12 and abs(square_weight_error)>1e-3,
          f"residual={err:.3g}, omitted nonsplit square difference={square_weight_error:.6g}")
    # Forward qubit phase register, on |1><0|, real and imaginary generator parts.
    eigvec=E[:,0]
    Y=np.array([[0.,0.],[1.,0.]])
    gen=np.zeros((4,4),complex)
    for p in admitted:
        A,_=channel(5,p,-1)
        D=np.diag([1,p**(-1j*tau)])
        r=math.log(p)*p**(-sigma)*(1-p/cutoff)
        gen+=r*(np.outer(A@eigvec/(p+1),(D@Y@D.conj().T).ravel())-np.outer(eigvec,Y.ravel()))
    err=np.linalg.norm(gen-(prime_signal-rate)*np.outer(eigvec,Y.ravel()))
    check("GKLS tilted mode",err<1e-10,f"R={rate:.6f}, decay={(rate-prime_signal.real):.6f}, residual={err:.3g}")

    for limit in (200,1000,4000):
        square = baseline = 0
        for p in map(int,primerange(3,limit)):
            if p==5:
                continue
            ap=trace_of_curve(p,(1,-3,-2))
            weight=math.log(p)*(1-(p/limit)**2)/p
            square+=weight*(ap*ap/p-2)
            baseline+=weight
        check(f"critical square background, sqrt(x)={limit}",abs(square+baseline)<0.5,
              f"square={square:.6f}, prime background={baseline:.6f}")


if __name__=="__main__":
    main()
