import time, math
from math import gcd, prod

def bench(name, fn, reps=2000):
    fn()  # warm
    best = 1e9
    for _ in range(3):
        t0 = time.process_time()
        for _ in range(reps):
            fn()
        dt = (time.process_time() - t0) / reps
        best = min(best, dt)
    print(f"{name:55s} {best*1e6:9.2f} us", flush=True)
    return best

n = 4611686018427387847  # prime near 2^62
p = 1278673163; q = 2608983107; semi = p*q
print("semi bits", semi.bit_length())

# Miller-Rabin pow
d = n - 1; s = 0
while d % 2 == 0:
    d //= 2; s += 1
bench("pow(2,d,n) 62-bit", lambda: pow(2, d, n), 20000)
bench("pow(1795265022,d,n)", lambda: pow(1795265022, d, n), 20000)
bench("7 MR pows", lambda: [pow(a, d, n) for a in (2,325,9375,28178,450775,9780504,1795265022)], 5000)

# trial division primes < 1000
def sieve(B):
    bs = bytearray(b"\x01")*(B+1); bs[0:2] = b"\x00\x00"
    for i in range(2, int(B**0.5)+1):
        if bs[i]:
            bs[i*i::i] = b"\x00"*len(bs[i*i::i])
    return [i for i in range(B+1) if bs[i]]
primes1000 = sieve(1000)
primes100k = sieve(100000)
print("pi(1000)", len(primes1000), "pi(100k)", len(primes100k))
def td168():
    m = n
    for pr in primes1000:
        if m % pr == 0:
            pass
    return m
bench("TD 168 primes on 62-bit prime", td168, 20000)

# primorial gcd
for B, prs in ((100, sieve(100)), (1000, primes1000), (10000, sieve(10000)), (100000, primes100k)):
    P = prod(prs)
    print(f"primorial {B}: {P.bit_length()} bits")
    bench(f"gcd(n, primorial {B})", lambda P=P: gcd(n, P), 20000)
    bench(f"P{B} mod n", lambda P=P: P % n, 20000)

# Pollard p-1 pow cost: L = lcm(1..B) approx via product of prime powers
def lcm_exponent(B):
    L = 1
    for pr in sieve(B):
        pe = pr
        while pe * pr <= B:
            pe *= pr
        L *= pe
    return L
for B in (2000, 5000, 10000, 30000, 100000):
    L = lcm_exponent(B)
    print(f"B={B}: L bits {L.bit_length()}")
    bench(f"pow(2,L,semi) B={B}", lambda L=L: pow(2, L, semi), 30)
    g = gcd(pow(2, L, semi) - 1, semi)
    print("   gcd result factor?", g if 1 < g < semi else ("n" if g == semi else 1))

# rho step variants: simulate fixed steps on semi
def rho_v1(steps=20000):
    y = 2; c = 1; x = y; qq = 1
    for i in range(steps):
        y = (y*y + c) % semi
        qq = qq * (x - y) % semi
    return qq
def rho_v2(steps=20000):  # append diffs, prod per 128
    y = 2; c = 1; x = y; diffs = []
    for i in range(steps):
        y = (y*y + c) % semi
        diffs.append(x - y)
        if len(diffs) == 128:
            qq = prod(diffs) % semi
            diffs = []
    return y
def rho_v3(steps=20000):  # deferred mod batch 128
    y = 2; c = 1; x = y; qq = 1; cnt = 0
    for i in range(steps):
        y = (y*y + c) % semi
        qq *= (x - y)
        cnt += 1
        if cnt == 128:
            qq %= semi; cnt = 0
    return qq
def rho_v3b(steps=20000):  # deferred mod batch 32
    y = 2; c = 1; x = y; qq = 1; cnt = 0
    for i in range(steps):
        y = (y*y + c) % semi
        qq *= (x - y)
        cnt += 1
        if cnt == 32:
            qq %= semi; cnt = 0
    return qq
def rho_v4(steps=20000):  # no q at all (floor)
    y = 2; c = 1
    for i in range(steps):
        y = (y*y + c) % semi
    return y
def rho_v5(steps=20000):  # unrolled x4 v1
    y = 2; c = 1; x = y; qq = 1
    for i in range(steps//4):
        y = (y*y + c) % semi; qq = qq * (x - y) % semi
        y = (y*y + c) % semi; qq = qq * (x - y) % semi
        y = (y*y + c) % semi; qq = qq * (x - y) % semi
        y = (y*y + c) % semi; qq = qq * (x - y) % semi
    return qq
for name, fn in (("rho v1 q mulmod/step", rho_v1), ("rho v2 append+prod128", rho_v2),
                 ("rho v3 deferred128", rho_v3), ("rho v3b deferred32", rho_v3b),
                 ("rho v4 y only (floor)", rho_v4), ("rho v5 unroll4 v1", rho_v5)):
    t = bench(name+" 20000 steps", fn, 200)
    print(f"   -> {t/20000*1e9:.1f} ns/step")

bench("gcd 62-bit", lambda: gcd(semi, 1234567890123456789), 50000)
bench("isqrt 62-bit", lambda: math.isqrt(semi), 50000)
bench("int parse 19-digit", lambda: int(b"4611686018427387847"), 50000)
data = b"\n".join(str(4000000000000000000+i).encode() for i in range(128))
bench("map int split 128", lambda: list(map(int, data.split())), 20000)
