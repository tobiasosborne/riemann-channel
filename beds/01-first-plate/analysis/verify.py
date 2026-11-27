#!/usr/bin/env python3
"""Exact checks and independent finite enumeration for derivations.md.
Run: python3 beds/01-first-plate/analysis/verify.py
No file is written. Only Python's standard library and sympy are used.
"""
from collections import Counter
from itertools import combinations, product, permutations
import sympy as s

x, u = s.symbols('x u')

def passed(key, message):
    print(f'PASS {key}: {message}', flush=True)

def matrices(v, edges, signs=None):
    signs = signs or [1] * len(edges)
    arcs = [(a,b) for a,b in edges for a,b in ((a,b),(b,a))]
    sign = {arc: signs[k//2] for k,arc in enumerate(arcs)}
    A = s.zeros(v)
    for (a,b),w in zip(edges,signs): A[a,b] = A[b,a] = w
    B = s.Matrix([[sign[(c,d)] if b == c and a != d else 0
                   for c,d in arcs] for a,b in arcs])
    return A,B,arcs

def cp(M): return M.charpoly(x).as_expr().expand()

def bridge_check(v, edges, signs=None):
    A,B,_ = matrices(v,edges,signs)
    degree = [sum(a == k or b == k for a,b in edges) for k in range(v)]
    small = x*x*s.eye(v)-x*A+s.diag(*[d-1 for d in degree])
    # Multiply on each side instead of dividing: also valid when edges < corners.
    assert s.expand((x*x-1)**v * cp(B) - (x*x-1)**len(edges)*small.det(method='domain-ge')) == 0
    return A,B

K4 = list(combinations(range(4),2))
A,B,arcs = matrices(4,K4)
assert len(K4)==6 and len(arcs)==12 and set(map(sum,B.tolist()))=={2}
expected_R = [0,0,24,24,0,96,168,168,528,1200,1848,3960]
expected_P = [0,0,8,6,0,12,24,18,56,120,168,320]
edge_number = {arc:k//2 for k,arc in enumerate(arcs)}
next_arcs = [[j for j,(c,d) in enumerate(arcs) if b==c and a!=d] for a,b in arcs]

def rotations(word):
    return [word[j:]+word[:j] for j in range(len(word))]

def period(word):
    return next(d for d in range(1,len(word)+1)
                if len(word)%d==0 and word==word[:d]*(len(word)//d))

# Enumerate actual words of places, with the final-to-first move checked.
# Each is visited once for its specified starting place, not inferred from a power.
words = {n:[] for n in range(1,13)}
for start in range(12):
    def walk(word, mask):
        n = len(word)
        if start in next_arcs[word[-1]]:
            words[n].append((tuple(word),mask))
        if n < 12:
            for j in next_arcs[word[-1]]:
                walk(word+[j], mask ^ (1 << edge_number[arcs[j]]))
    walk([start],1 << edge_number[arcs[start]])
R = [len(words[n]) for n in range(1,13)]
assert R == expected_R
assert sum(s.eye(12)[i,i] for i in range(12)) == 12
assert [sum((B**n)[i,i] for i in range(12)) for n in range(1,13)] == R
passed('a', '12 places, 2 choices; enumerated round trips 1..12 = '+str(R)+'; length 0 = 12')
J = s.Matrix([[2,1,0],[0,2,1],[0,0,2]])
assert all(sum((J**n)[i,i] for i in range(3))==3*2**n for n in range(13))
passed('a', 'non-diagonalisable 3 by 3 example agrees through length 12')
A,B = bridge_check(4,K4)
assert cp(A)==s.expand((x-3)*(x+1)**3)
assert cp(B)==s.expand((x-2)*(x-1)**3*(x+1)**2*(x*x+x+2)**3)
assert s.simplify(((-1+s.I*s.sqrt(7))/2)*((-1-s.I*s.sqrt(7))/2))==2
bridge_check(4,[(0,1),(1,2),(2,0),(2,3)])
bridge_check(2,[(0,1)])
# Exact radical values printed in the prose, independent of the determinant bridge.
for q,lam,r in [(2,-1,(-1+s.I*s.sqrt(7))/2),
                (2,1,(1+s.I*s.sqrt(7))/2),
                (3,-1,(-1+s.I*s.sqrt(11))/2),
                (2,-2,-1+s.I),
                (2,s.sqrt(5),(s.sqrt(5)+s.I*s.sqrt(3))/2),
                (2,-s.sqrt(5),(-s.sqrt(5)+s.I*s.sqrt(3))/2)]:
    assert s.expand(r*r-lam*r+q)==0
    assert s.simplify(r*s.conjugate(r))==q
passed('b', 'tetrahedron corner and place polynomials; unequal-degree and single-edge identities')
c = [2,-1]
for n in range(2,13): c.append(-c[-1]-2*c[-2])
assert R == [2**n+3*c[n]+3+2*(-1)**n for n in range(1,13)]
assert all(abs(R[n-1]-2**n)<=6*s.sqrt(2)**n+5 for n in range(1,13))
assert all(abs(R[n-1]-2**n-(3+2*(-1)**n))<=6*s.sqrt(2)**n for n in range(1,13))
assert c[3]==5 and c[5]==-11
passed('c', 'exact power recurrence, constants 6 and 5, and bounds through length 12')
loops, P, block_lengths = [], [], []
for n in range(1,13):
    canon = {min(rotations(w)) for w,mask in words[n]}
    loops.append(len(canon))
    P.append(sum(period(w)==n for w in canon))
    block_lengths.extend(n for w in canon if period(w)==n)
    for w in canon:
        assert len(set(rotations(w)))==period(w)
    assert all(min(rotations(tuple((j^1) for j in reversed(w)))) != w for w in canon)
assert P==expected_P
assert loops==[0,0,8,6,0,20,24,24,64,120,168,346]
weights = {1:1}
for n in range(2,13): weights[n]=-sum(weights[d] for d in range(1,n) if n%d==0)
assert list(weights.values()) == [1,-1,-1,0,-1,1,-1,0,0,1,-1,0]
for n in range(1,13):
    assert R[n-1]==sum(d*P[d-1] for d in range(1,n+1) if n%d==0)
    assert P[n-1]==s.Rational(sum(weights[d]*R[n//d-1] for d in range(1,n+1) if n%d==0),n)
    assert loops[n-1]==sum(P[d-1] for d in range(1,n+1) if n%d==0)
    bound = (6*s.sqrt(2)**n+5+24*(2**(n//2)-1))/n
    assert abs(s.Rational(P[n-1])-s.Rational(2**n,n))<=bound
    assert bound<30*s.sqrt(2)**n/n
passed('d', 'enumerated building blocks 1..12 = '+str(P))
passed('d', 'enumerated all loops 1..12 = '+str(loops)+'; repetition and inversion checks')
# Direct finite multiplication of geometric series, not logarithmic identities.
coeff=[1]+[0]*12
for n,count in enumerate(P,1):
    for _ in range(count):
        for k in range(n,13): coeff[k]+=coeff[k-n]
den=(1-2*u)*(1-u)**3*(1+u)**2*(1+u+2*u*u)**3
den_coeff=[s.expand(den).coeff(u,k) for k in range(13)]
rational_coeff=[s.Integer(1)]
for k in range(1,13):
    rational_coeff.append(-sum(den_coeff[j]*rational_coeff[k-j] for j in range(1,k+1)))
assert coeff==rational_coeff
assert coeff==[1,0,0,8,6,0,48,72,39,272,600,624,1772]
# Brute-force collections of actual building-block identities, repetitions allowed.
collection_counts=[0]*13
def collect(first,total):
    collection_counts[total]+=1
    for j in range(first,len(block_lengths)):
        if total+block_lengths[j]>12: break
        collect(j,total+block_lengths[j])
collect(0,0)
assert collection_counts==coeff
assert s.expand(den)==s.expand((s.eye(12)-u*B).det(method='domain-ge'))
passed('d', 'loop product coefficients 0..12 = '+str(coeff)+'; exact denominator; count error bounds')

# Small specimens: every characteristic polynomial computed directly from tables.
cube=[(a,b) for a in range(8) for b in range(a+1,8) if (a^b) in (1,2,4)]
five=list(combinations(range(5),2))
pairs=list(combinations(range(5),2))
petersen=[(i,j) for i in range(10) for j in range(i+1,10) if set(pairs[i]).isdisjoint(pairs[j])]
specimens=[('cube',8,cube,2,(x-3)*(x+3)*(x-1)**3*(x+1)**3),
           ('complete five',5,five,3,(x-4)*(x+1)**4),
           ('Petersen',10,petersen,2,(x-3)*(x-1)**5*(x+2)**4)]
for name,v,edges,q,polynomial in specimens:
    AA,BB,_=matrices(v,edges)
    assert cp(AA)==s.expand(polynomial)
    expected=s.cancel((x*x-1)**(len(edges)-v)*x**v*polynomial.subs(x,(x*x+q)/x)).expand()
    assert cp(BB)==expected
    assert all(l*l<=4*q for l in AA.eigenvals() if abs(l)!=q+1)
    passed('e', f'{name}: corners {v}, edges {len(edges)}, exact corner and place tones; circle test')
# Twelve corners: join complete 3-against-3 to a triangular prism by an edge exchange.
prism=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
bad=[(a,b) for a in range(3) for b in range(3,6) if (a,b)!=(0,3)]
bad += [(a+6,b+6) for a,b in prism if (a,b)!=(0,3)]+[(0,6),(3,9)]
AA,BB,_=matrices(12,bad)
f=x**4+2*x**3-5*x*x-6*x+4
bad_poly=x**4*(x-3)*(x+2)*(x*x-x-4)*f
assert len(bad)==18 and set(map(sum,AA.tolist()))=={3}
assert cp(AA)==s.expand(bad_poly)
expected=s.cancel((x*x-1)**6*x**12*bad_poly.subs(x,(x*x+2)/x)).expand()
assert cp(BB)==expected
assert f.subs(x,-2*s.sqrt(2)).simplify()==28-20*s.sqrt(2)<0
assert f.subs(x,-3)==4>0
roots=[(-1+a*s.sqrt(13+b*4*s.sqrt(5)))/2 for a in (-1,1) for b in (-1,1)]
assert s.simplify(s.prod(x-r for r in roots).expand()-f)==0
for parity in (1,-1):
    small=s.Matrix([[0,2*parity,1,0],[parity,2*parity,0,0],[1,0,0,2],[0,0,1,1+parity]])
    assert cp(small)==s.expand(x*(x-3)*(x*x-x-4) if parity==1 else f)
assert s.expand(s.Matrix([[-1,1],[1,-1]]).charpoly(x).as_expr()-x*(x+2))==0
passed('e', '12-corner, 18-edge example: exact 36-tone equation and radicals; a corner tone strictly between -3 and -2 sqrt(2)')

# Signs: enumerate all 64 paintings, all closed words, and all corner flips.
char_by_class={}; class_sizes=Counter(); patterns=Counter(); signed_counts=[]; polys=[]
triangles=list(combinations(range(4),3))
for bits in range(64):
    signs=[-1 if bits>>j&1 else 1 for j in range(6)]
    sig={edge:signs[j] for j,edge in enumerate(K4)}
    tri=tuple(s.prod(sig[e] for e in combinations(t,2)) for t in triangles)
    negative=tri.count(-1); class_sizes[negative]+=1; patterns[tri]+=1
    AA,BB,_=matrices(4,K4,signs)
    ca=cp(AA); cb=cp(BB); polys.append(cb)
    expected={0:(x-3)*(x+1)**3,2:(x*x-1)*(x*x-5),4:(x+3)*(x-1)**3}[negative]
    assert ca==s.expand(expected)
    assert cb==s.cancel((x*x-1)**2*x**4*expected.subs(x,(x*x+2)/x)).expand()
    if negative in char_by_class: assert char_by_class[negative]==cb
    char_by_class[negative]=cb
    rr=[sum(-1 if (mask&bits).bit_count()%2 else 1 for w,mask in words[n]) for n in range(1,13)]
    signed_counts.append(rr)
    # Powers of the actual signed table, independent of word enumeration.
    power=s.eye(12)
    for n in range(1,13):
        power=power*BB
        assert sum(power[i,i] for i in range(12))==rr[n-1]
    # Normalize every edge incident with 0 to plain, by corner flips.
    flips=[1]+[sig[(0,j)] for j in range(1,4)]
    normalized=[w*flips[a]*flips[b] for (a,b),w in zip(K4,signs)]
    assert normalized[:3]==[1,1,1]
    assert cp(matrices(4,K4,normalized)[1])==cb
assert dict(class_sizes)=={0:8,2:48,4:8}
assert len(patterns)==8 and set(patterns.values())=={8}
assert len(set(char_by_class.values()))==3
for negative in (0,2,4):
    subset=[signed_counts[b] for b in range(64) if cp(matrices(4,K4,[-1 if b>>j&1 else 1 for j in range(6)])[1])==char_by_class[negative]]
    assert len({tuple(r) for r in subset})==1
    assert subset[0][2]=={0:24,2:0,4:-24}[negative]
passed('f', '64 paintings: 8 corner-flip classes, 3 distinct answers with sizes 8, 48, 8; triangle returns 24, 0, -24')
passed('f', 'all signed round-trip counts 1..12 independently enumerated; all exact signed tone equations verified')
# Explicit circle arithmetic for mixed class and average roots.
for lam2 in (s.Integer(1),s.Integer(5),3+s.sqrt(6),3-s.sqrt(6)):
    assert 0<lam2<8
    lam=s.sqrt(lam2)
    z=(lam+s.I*s.sqrt(8-lam2))/2
    assert s.simplify(z*s.conjugate(z))==2
assert s.sqrt(2)!=1
passed('f', 'mixed painting: eight tones on circle, four at +/-1; no painting has all twelve on circle')
matchings=Counter()
for bits in range(64):
    chosen=[K4[j] for j in range(6) if bits>>j&1]
    used=[a for edge in chosen for a in edge]
    if len(used)==len(set(used)): matchings[len(chosen)]+=1
assert dict(matchings)=={0:1,1:6,2:3}
match_poly=x**4-6*x*x+3
assert s.expand(s.prod(x-r for r in [s.sqrt(3+s.sqrt(6)),-s.sqrt(3+s.sqrt(6)),s.sqrt(3-s.sqrt(6)),-s.sqrt(3-s.sqrt(6))]))==match_poly
average=s.expand(sum(polys)/64)
avg_expected=(x*x-1)**2*((x*x+2)**4-6*x*x*(x*x+2)**2+3*x**4)
assert average==s.expand(avg_expected)
assert s.expand(avg_expected)==s.expand((x*x-1)**2*(x**8+2*x**6+3*x**4+8*x*x+16))
even_edges=[sum(mask==0 for w,mask in words[n]) for n in range(1,13)]
assert even_edges==[0,0,0,0,0,24,0,24,0,480,0,912]
assert even_edges==[sum(row[n-1] for row in signed_counts)//64 for n in range(1,13)]
assert all(sum(row[n-1] for row in signed_counts)%64==0 for n in range(1,13))
assert s.expand(average).coeff(x,9)==0
assert sum(row[2] for row in signed_counts)//64==0
# The average polynomial roots do NOT encode the average count sequence.
# Newton power-sum recurrence computed directly from the averaged polynomial.
poly=s.Poly(average,x); power_sums=[]
for k in range(1,13):
    coeffs=poly.all_coeffs()
    pk=-sum(coeffs[j]*power_sums[k-j-1] for j in range(1,k))-k*coeffs[k]
    power_sums.append(pk)
assert power_sums[5]==-24 and even_edges[5]==24
squared_y=[3+s.sqrt(6),3-s.sqrt(6)]
assert [s.expand(2*sum(z**k for z in squared_y)) for k in (1,2,3)]==[12,60,324]
assert 324-12*60+36*12-4*16==-28
assert -28+4==-24
assert len(words[3])==4*2*3==24
assert R[11]//12==330 and loops[11]==346 and P[11]==320
passed('f', 'enumerated disjoint-edge choices 1, 6, 3; averaged polynomial and exact circle roots')
passed('f', 'edge-even round trips 1..12 = '+str(even_edges)+'; average polynomial power sum at 6 = -24, average count = 24')
assert R[4]==0 and P[5]==12 and R[5]==96 and 6*12+3*8==96
assert R[6]==R[7]==168 and P[6]==24 and P[7]==18
assert R[11]==12*320+6*12+4*6+3*8
passed('g', 'no length-5 returns; lengths 7 and 8 tie; length-6 and length-12 decompositions; all reference values match')
print('PASS ALL: every finite assertion succeeded; general statements are proved in derivations.md')
