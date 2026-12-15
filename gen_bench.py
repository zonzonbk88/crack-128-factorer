import random, os, math
rng = random.Random(20261215)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bench_data")
os.makedirs(OUT, exist_ok=True)
MAX = (1 << 62) - 1

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n-1; s = (d & -d).bit_length()-1; d >>= s
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        if a % n == 0: continue
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def prime_bits(bits):
    while True:
        x = rng.getrandbits(bits) | (1 << (bits-1)) | 1
        if is_prime(x): return x

def prime_loguniform(lo_bits, hi_bits):
    return prime_bits(max(2, int(rng.uniform(lo_bits, hi_bits))))

def prime_in(lo, hi):
    while True:
        x = rng.randrange(lo, hi) | 1
        if is_prime(x): return x

def semi(pbits_lo, pbits_hi, qbits_lo=None, qbits_hi=None):
    while True:
        p = prime_bits(rng.randint(pbits_lo, pbits_hi))
        q = prime_bits(rng.randint(qbits_lo or pbits_lo, qbits_hi or pbits_hi))
        if p*q <= MAX: return p*q

def smooth():
    n = 1
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        for _ in range(rng.randint(0, 12)):
            if n*p > MAX: break
            n *= p
    return max(n, 2)

def small_large():
    while True:
        p = prime_in(1000, 10**9)
        qbits = rng.randint(31, 62 - p.bit_length())
        q = prime_bits(qbits)
        if p*q <= MAX: return p*q

def prod34():
    while True:
        n = 1
        for _ in range(rng.choice((3,3,4))):
            n *= prime_bits(rng.randint(12, 20))
        if n <= MAX: return n

def write(name, nums):
    nums = [n for n in nums if 2 <= n <= MAX]
    with open(os.path.join(OUT, name + ".in"), "w") as f:
        f.write(str(len(nums)) + "\n")
        for n in nums: f.write(str(n) + "\n")
    print(name, len(nums))

# s1 mostly primes
write("s1-primes", [prime_loguniform(10, 62) for _ in range(120)] +
      [semi(26, 31) for _ in range(8)])
# s2 full mix
write("s2-fullmix",
      [semi(28, 31) for _ in range(5)] + [semi(24, 28, 28, 34) for _ in range(6)] +
      [rng.randrange(2, MAX) for _ in range(30)] + [smooth() for _ in range(20)] +
      [small_large() for _ in range(20)] + [prod34() for _ in range(20)] +
      [prime_loguniform(10, 62) for _ in range(27)])
# s3 small x large
write("s3-smalllarge", [small_large() for _ in range(90)] + [prod34() for _ in range(38)])
# s4 mid products
write("s4-mid", [semi(19, 28, 21, 30) for _ in range(55)] + [prod34() for _ in range(35)])
# s5 smooth + prime powers
pp = []
for _ in range(30): pp.append(smooth())
for _ in range(20):
    p = prime_bits(rng.randint(11, 30)); pp.append(p*p)
pp.append(prime_bits(30)**2)
for _ in range(15):
    p = prime_bits(rng.randint(11, 20)); pp.append(p**3)
for _ in range(25):
    while True:
        p = prime_bits(rng.randint(11, 20)); q = prime_bits(rng.randint(11, 30))
        if p*p*q <= MAX: pp.append(p*p*q); break
pp += [semi(26, 31) for _ in range(8)] + [prime_loguniform(20, 62) for _ in range(11)]
write("s5-smooth-powers", pp)
# s6 uniform
write("s6-uniform", [rng.randrange(2, MAX) for _ in range(128)])
# s7 traps: strong pseudoprimes + Carmichael + primes + small
traps = [2047,1373653,25326001,3215031751,2152302898747,3474749660383,
         341550071728321,3825123056546413051,561,1105,1729,2465,2821,6601,
         8911,10585,15841,29341,41041,46657,52633,62745,63973,75361,
         101101,115921,126217,162401,172081,188461,252601,278545,294409,
         314821,334153,340561,399001,410041,449065,488881,512461,825265,
         321197185,5394826801,232250619601,9746347772161,1436697831295441,
         60977817398996785,2,3,4,1001,4294967297]
write("s7-traps", traps + [prime_loguniform(10, 62) for _ in range(50)])
# s8 near top
nt = [(1<<62)-1, (1<<62)-57]
while len(nt) < 128:
    kind = rng.random()
    if kind < 0.45:
        # prime near top: search downward from random offset
        x = MAX - rng.randrange(0, 1 << 40) | 1
        while not is_prime(x): x -= 2
        nt.append(x)
    elif kind < 0.8:
        p = prime_in(3, 100000)
        q = prime_bits(62 - p.bit_length())
        if p*q <= MAX and p*q >= (1<<62) - (1<<42): nt.append(p*q)
    else:
        nt.append(semi(28, 31))
write("s8-neartop", nt[:128])
# tiny startup probe
write("s0-tiny", [2])
print("done")
