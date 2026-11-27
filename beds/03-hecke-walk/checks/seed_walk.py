# Prime walk on Gal(Q(sqrt(-7))/Q) = Z/2: jump by Frobenius of n at rate Lambda(n)(1/n - 1/x), n <= x.
# Odd-sector eigenvalue: -sum Lambda(n)(1/n-1/x)(1-chi(n)).  Claim (explicit formula + GRH):
#   S_chi(x) := sum_{n<=x} Lambda(n) chi(n) (1/n - 1/x) = -L'/L(1,chi) - sum_rho x^(rho-1)/(rho(rho-1)) + O(1/x)
#   B bounds the zero sum after scaling; the kernel and trivial-zero terms give a further O(1/sqrt(x)).
import math, mpmath as mp
mp.mp.dps = 25
q = 7
chi = [0, 1, 1, -1, 1, -1, -1]          # Kronecker symbol (-7/n), odd character (a = 1)
L1 = -sum(chi[a]*mp.digamma(mp.mpf(a)/q) for a in range(1,q))/q
def hurwitz(s):
    return sum(chi[a]*mp.zeta(s,mp.mpf(a)/q) for a in range(1,q))/q**s
with mp.workdps(45):
    h = mp.mpf('1e-12')
    dL1 = (hurwitz(1+h)-hurwitz(1-h))/(2*h)
ld  = dL1 / L1
B   = mp.log(q/mp.pi) + mp.digamma(1) + 2*ld
print("L(1,chi) =", mp.nstr(L1, 12), " expected pi/sqrt(7) =", mp.nstr(mp.pi/mp.sqrt(7), 12))
print("L'/L(1,chi) =", mp.nstr(ld, 12), "  bound constant B =", mp.nstr(B, 8))
N = 3_000_000
lam = [0.0]*(N+1)
sieve = bytearray([1])*(N+1)
for p in range(2, N+1):
    if sieve[p]:
        for m in range(p*p, N+1, p): sieve[m] = 0
        lp = math.log(p); pk = p
        while pk <= N:
            lam[pk] = lp; pk *= p
# running sums A(x)=sum Lambda chi / n, P(x)=sum Lambda chi ; also the same for chi = 1
A = P = A0 = P0 = 0.0
ldf = float(ld); gam = float(mp.euler)
marks = {10**k for k in range(2, 7)} | {3*10**k for k in range(2, 7)}
worst = 0.0; worst0 = 0.0
print(f"{'x':>9} {'S_chi(x)':>12} {'sqrt(x)*(S+L\'/L)':>18} {'q=1 rate':>11} {'log x-g-1':>10} {'sqrt(x)*diff':>13}")
for n in range(1, N+1):
    if lam[n]:
        c = chi[n % q]
        A += lam[n]*c/n; P += lam[n]*c
        A0 += lam[n]/n;  P0 += lam[n]
    if n >= 50:
        s = A - P/n; e = math.sqrt(n)*(s + ldf); worst = max(worst, abs(e))
        s0 = A0 - P0/n; e0 = math.sqrt(n)*(s0 - (math.log(n) - gam - 1)); worst0 = max(worst0, abs(e0))
        if n in marks:
            print(f"{n:>9} {s:>12.7f} {e:>18.5f} {s0:>11.6f} {math.log(n)-gam-1:>10.6f} {e0:>13.5f}")
print("max over 50<=x<=3e6 of sqrt(x)*|S_chi(x)+L'/L(1,chi)| =", round(worst, 5), "  vs B =", mp.nstr(B, 6))
print("max over 50<=x<=3e6 of sqrt(x)*|q=1 rate-(log x-gamma-1)| =", round(worst0, 5))

passed = abs(worst-.18131)<.00001 and abs(float(B)-.255236)<.000001
print("PASS" if passed else "FAIL", "seed maximum and zero mass", round(worst, 6), mp.nstr(B, 8))
raise SystemExit(not passed)
