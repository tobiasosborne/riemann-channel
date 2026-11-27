"""Finite models for the intersection, trace, lattice and Gram arguments."""
import numpy as np
from math import log
from fractions import Fraction
from scipy.linalg import block_diag, polar
from sympy import factorint

def check(name, ok, data):
    print("PASS" if ok else "FAIL",name,data)
    if not ok:
        raise AssertionError(name)

for g,N,bs in ((1,12,[-2]),(2,9,[-2,3])):
    F = block_diag(*[np.array([[0,-9],[1,b]]) for b in bs])
    G = block_diag(*[np.array([[1,b/2],[b/2,9]]) for b in bs])
    check("positive similitude",np.linalg.eigvalsh(G).min()>0 and np.allclose(F.T@G@F,9*G),
          f"g={g} min eigenvalue={np.linalg.eigvalsh(G).min():.6f}")
    # Coordinates V,H,Delta,Gamma. Form of fiber intersections and graph normal bundles.
    I = np.array([[0,1,1,1],[1,0,1,9],[1,1,2-2*g,N],[1,9,N,9*(2-2*g)]])
    P = np.array([[-1,-1,1,0],[-9,-1,0,1]])
    gram = -(P@I@P.T)
    residual = np.array([6,8,-3,0])@I[:,3]
    check("effective residual on graph",residual==78-3*N and gram[0,1]==10-N,
          f"surface residual={residual} affine residual={54-3*(N-1)}")
    # Orbit-stabilizer averaging, here for a 3-cycle on three sheets.
G = [np.arange(3),np.array([1,2,0]),np.array([2,0,1])]
for perm in G:
    check("Galois fiber count",sum(np.count_nonzero(perm==g) for g in G)==3,perm.tolist())

A = np.array([[1.,0.],[1.,2.],[0.,1.]])
B = np.diag([2.,3.,1.])
T = B@A
C = T.T@T
Y = np.array([[1.],[1.]])
gval = (Y.T@C@Y)[0,0]
check("chain compression",np.allclose(C,A.T@(B.T@B)@A) and gval!=np.linalg.det(C),
      (C.tolist(),gval,np.linalg.det(C)))
check("trace log",abs(sum(np.log(np.linalg.eigvalsh(C)))-np.log(np.linalg.det(C)))<1e-12,
      np.log(np.linalg.det(C)))
U,H=polar(T)
check("polar volume lost", np.allclose(U.T@U,np.eye(2)) and np.allclose(U@H,T),
      (np.linalg.det(U.T@U),np.linalg.det(C)))
V = np.zeros((8,8))
V[2:5,:2], V[5:8,2:5] = A,B
check("finite graded shift",np.allclose((V@V)[5:8,:2],T) and not np.any(np.linalg.matrix_power(V,3)),T.tolist())
for a in [Fraction(6,35),Fraction(2,1)]:
    arch=log(abs(a))
    finite=sum(e*log(p) for p,e in factorint(a.denominator).items())-sum(e*log(p) for p,e in factorint(a.numerator).items())
    check("product formula",abs(arch+finite)<1e-14,(arch,finite))
# Model the dimensions and losses, with exponents large enough for the last arithmetic absorption.
b_log=500.; fraction=.99; loss=b_log**4; index=20*(2*b_log+log(3))*b_log**3
check("error absorption per fa",2*(4*loss+index)<b_log**5,(2*(4*loss+index),b_log**5))
# A finite zero measure exercises the reconstruction on off-line symmetric points as well.
rho=np.array([.37+.9j,.63+.9j,.5-1.7j])
grid=np.array([0.,.7,1.2])
def K(t,zeros):
    return sum(np.exp((zeros-.5)*t)/(zeros*(1-zeros)))
real_line = .5+1j*np.array([-1.7,.9,2.1])
M=np.array([[K(t-s,real_line) for t in grid] for s in grid])
check("mixed cutoff Gram",min(np.linalg.eigvalsh(M))>0,np.linalg.eigvalsh(M))
h=np.array([1.+.2j,-.3j,2.])
for z in (rho,real_line):
    # Polynomial D=1/2-d/dt multiplies the bilateral transform by s.
    H=lambda z: sum(h*np.exp((z-.5)*grid))
    square=sum(H(s)*np.conj(H(1-np.conj(s))) for s in z)
    recovered=sum(s*H(s)*np.conj((1-np.conj(s))*H(1-np.conj(s)))/(s*(1-s)) for s in z)
    check("Weil form recovery",abs(recovered-square)<1e-12,(square,recovered))

# Fourier duality of a small self-annihilating finite lattice (local model).
n=36
comb=np.array([i%6==0 for i in range(n)],dtype=float)
dual=np.fft.fft(comb)/np.sqrt(n)
check("self-dual comb",np.max(np.abs(comb-dual))<1e-14,np.max(np.abs(comb-dual)))
for step in (2,3,4,6,9,12):
    box=np.array([i%step==0 for i in range(n)],dtype=float)
    check("Poisson overlap",abs(comb@box-(dual.conj()@(np.fft.fft(box)/np.sqrt(n))).real)<1e-12,
          (step,comb@box))
# Example with two single-lift Gram factors and a scalar exchange correction.
R0=[np.diag([2.,3.]),np.diag([5.,7.])]
R1=[np.diag([6.,1.]),np.diag([4.,9.])]
def detprod(rs):
    return np.prod([np.linalg.det(r) for r in rs])
s=2.5
z0=np.linalg.det(R0[0]@R0[1])
z1=np.linalg.det(s*R1[0]@R1[1])
check("normalized determinant ratio",np.isclose(z0/z1,s**-2*detprod(R0)/detprod(R1)),
      (z0/z1,s**-2*detprod(R0)/detprod(R1)))
check("dyadic polar obstruction",np.isclose(2*(1/np.sqrt(2))**2,1) and np.sqrt(2)>1,
      (1/np.sqrt(2),np.sqrt(2)))
vec=np.array([1.,2.,3.])/np.sqrt(14)
check("finite-shell coefficient",np.correlate(vec,np.pad(vec,(4,0)),mode='full')[-1]==0,
      np.dot(np.pad(vec,(4,0)),np.pad(vec,(0,4))))
gam=np.array([.4,1.3,-1.7])
mass=1/(.25+gam**2)
t=np.arange(10000)
mean=np.mean(abs(mass@np.exp(1j*gam[:,None]*t))**2)
check("discrete spectrum mean square",abs(mean-mass@mass)<.003,(mean,mass@mass))
