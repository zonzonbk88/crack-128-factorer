import random, math
from math import gcd
rng = random.Random(20261215)

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n-1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

def rand_prime(bits):
    while True:
        x = rng.getrandbits(bits) | (1 << (bits-1)) | 1
        if is_prime(x): return x

# rho variants: return (evals_advance, evals_check) ; q updates = check steps
def brent_std(n, growth=2.0, m=128, c=1, y0=2):
    y = y0; r = 1; g = 1; adv = 0; chk = 0
    while g == 1:
        x = y
        for _ in range(r):
            y = (y*y + c) % n; adv += 1
        k = 0
        while k < r and g == 1:
            ys = y; q = 1
            for _ in range(min(m, r-k)):
                y = (y*y + c) % n; chk += 1
                q = q * (x - y) % n
            g = gcd(q, n); k += m
        r = int(r * growth) + (1 if growth < 2 else 0)
    if g == n:  # backtrack (count roughly)
        while True:
            ys = (ys*ys + c) % n; chk += 1
            g = gcd(x - ys, n)
            if g > 1: break
    return adv, chk, g

def anchor(n, growth=2.0, m=128, c=1, y0=2):
    y = y0; r = 1; g = 1; chk = 0
    while g == 1:
        x = y; k = 0
        while k < r and g == 1:
            ys = y; q = 1
            for _ in range(min(m, r-k)):
                y = (y*y + c) % n; chk += 1
                q = q * (x - y) % n
            g = gcd(q, n); k += m
        r = int(r * growth) + (1 if growth < 2 else 0)
    if g == n:
        while True:
            ys = (ys*ys + c) % n; chk += 1
            g = gcd(x - ys, n)
            if g > 1: break
    return 0, chk, g

def floyd(n, m=128, c=1, y0=2):
    x = y0; y = y0; g = 1; chk = 0; adv = 0
    while g == 1:
        q = 1
        for _ in range(m):
            x = (x*x + c) % n; adv += 1
            y = (y*y + c) % n; y = (y*y + c) % n; chk += 2
            q = q * (x - y) % n
        g = gcd(q, n)
    return adv, chk, g

for bits in (25, 29, 31):
    semis = []
    for _ in range(60):
        p = rand_prime(bits); q = rand_prime(bits + rng.choice((0,0,1,2)))
        semis.append((p*q, min(p,q)))
    print(f"\n=== semiprime smaller factor ~2^{bits} (sqrt={int(2**(bits/2))}) ===")
    for name, fn in (("brent_std g2", lambda n: brent_std(n,2.0)),
                     ("brent_std g1.5", lambda n: brent_std(n,1.5)),
                     ("anchor g2", lambda n: anchor(n,2.0)),
                     ("anchor g1.5", lambda n: anchor(n,1.5)),
                     ("brent_std g2.5", lambda n: brent_std(n,2.5)),
                     ("brent_std g3", lambda n: brent_std(n,3.0)),
                     ("anchor g2 c7", lambda n: anchor(n,2.0,c=7,y0=3))):
        costs = []; evs = []
        for n, p in semis:
            adv, chk, g = fn(n)
            assert 1 < g < n and n % g == 0
            costs.append(adv*266 + chk*570)  # ns model
            evs.append(adv+chk)
        costs.sort(); evs.sort()
        print(f"{name:16s} mean cost {sum(costs)/len(costs)/1e6:7.2f} ms  median {costs[len(costs)//2]/1e6:7.2f}  mean evals {sum(evs)/len(evs):8.0f}  evals/sqrt(p) {sum(evs)/len(evs)/2**(bits/2):.3f}")

# Pollard p-1 success rates
def sieve(B):
    bs = bytearray(b"\x01")*(B+1); bs[0:2] = b"\x00\x00"
    for i in range(2, int(B**0.5)+1):
        if bs[i]: bs[i*i::i] = b"\x00"*len(bs[i*i::i])
    return [i for i in range(B+1) if bs[i]]
def lcm_exp(B):
    L = 1
    for pr in sieve(B):
        pe = pr
        while pe*pr <= B: pe *= pr
        L *= pe
    return L
Ls = {B: lcm_exp(B) for B in (1000,2000,3000,5000,8000,12000,20000)}
for label, gen in (("p,q in 2^28..2^31", lambda: (rand_prime(rng.randint(28,31)), rand_prime(rng.randint(28,31)))),
                   ("p 2^24..2^28, q 2^28..2^34", lambda: (rand_prime(rng.randint(24,28)), rand_prime(rng.randint(28,34)))),
                   ("p 2^20..2^30, q bigger", lambda: (rand_prime(rng.randint(20,30)), rand_prime(rng.randint(31,40))))):
    pairs = [gen() for _ in range(200)]
    print(f"\n=== p-1 {label} ===")
    for B, L in Ls.items():
        ok = both = 0
        for p, q in pairs:
            n = p*q
            g = gcd(pow(2, L, n) - 1, n)
            if 1 < g < n: ok += 1
            elif g == n: both += 1
        print(f"B={B:6d} Lbits={L.bit_length():6d} pow~{L.bit_length()*0.215/1000:5.2f}ms  success {ok/2:.1f}%  g==n {both/2:.1f}%")
