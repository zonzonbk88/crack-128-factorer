import os, sys, random, math, subprocess, tempfile, shutil, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.expanduser("~/workspace/makefun/kits/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb-kit")

def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

ours = load(os.path.join(HERE, "main.py"), "ours")
base = load(os.path.join(HERE, "baseline.py"), "base")

def is_prime13(n):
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

def check(x):
    got = ours.factorize(x, {})
    facs = list(map(int, got.split()))
    assert facs == sorted(facs) and math.prod(facs) == x, (x, got)
    assert all(is_prime13(f) for f in facs), (x, got)
    return got

# 1. kit examples byte-exact via subprocess (twice: determinism)
for ex in ("ex1-brief", "ex2-edges", "p1-practice", "p2-full"):
    outs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory() as td:
            os.makedirs(f"{td}/in"); os.makedirs(f"{td}/out")
            shutil.copy(os.path.join(KIT, "examples/input", ex + ".in"), f"{td}/in/case.in")
            env = dict(os.environ, MAKEFUN_INPUT_DIR=f"{td}/in", MAKEFUN_OUTPUT_DIR=f"{td}/out")
            subprocess.run([sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                           env=env, check=True)
            outs.append(open(f"{td}/out/case.out", "rb").read())
    ref = open(os.path.join(KIT, "examples/reference", ex + ".out"), "rb").read()
    assert outs[0] == outs[1], f"nondeterministic on {ex}"
    assert outs[0] == ref, f"mismatch vs reference on {ex}"
    print(f"example {ex}: byte-exact, deterministic")

# 2. named edge cases
edges = [2,3,4,5,6,7,8,9,25,27,49,121,2**62-1,2**62-2,2**62-57,2**61,3**39,
         999999937**2,2047,3215031751,561,1001,4294967297,3825123056546413051,
         341550071728321,2152302898747,3474749660383,1373653,25326001,
         999999937,1000000007*1000000009,2**62-59,10**18,999983**2,1009**3,
         2*3*5*7*11*13*17*19*23*29*31*37, 720720, 999999999999999989]
for x in edges:
    if x <= 2**62 - 1:
        print("edge", x, "->", check(x)[:70])

# 3. exhaustive small range vs baseline
for x in range(2, 5000):
    assert ours.factorize(x, {}) == base.factorize(x), x
print("exhaustive 2..4999 matches baseline")

# 4. random fuzz: uniform, semiprimes, prime powers, smooth, traps-ish
rng = random.Random(99)
def rand_prime(bits):
    while True:
        x = rng.getrandbits(bits) | (1 << (bits-1)) | 1
        if is_prime13(x): return x
count = 0
for _ in range(300):
    kind = rng.randrange(6)
    if kind == 0: x = rng.randrange(2, 2**62 - 1)
    elif kind == 1: x = rand_prime(rng.randint(20,31)) * rand_prime(rng.randint(20,31))
    elif kind == 2: x = rand_prime(rng.randint(11,20)) ** rng.choice((2,3))
    elif kind == 3:
        x = 1
        for p in (2,3,5,7,11,13,17,19,23,29):
            x *= p ** rng.randint(0,8)
    elif kind == 4: x = rand_prime(rng.randint(2,62))
    else: x = rand_prime(rng.randint(10,20)) * rand_prime(rng.randint(30,45))
    if 2 <= x <= 2**62 - 1:
        check(x); count += 1
print(f"fuzz {count} numbers verified (product + 13-base primality + sorted)")

# 5. is_prime agreement with 13-base on randoms incl. spsp traps
traps = [2047,1373653,25326001,3215031751,2152302898747,3474749660383,
         341550071728321,3825123056546413051,561,1105,1729,41041,825265,
         321197185,5394826801,232250619601,9746347772161,1436697831295441]
for x in traps:
    assert ours.is_prime(x) == False, x
for _ in range(2000):
    x = rng.randrange(2, 2**62 - 1) | 1
    assert ours.is_prime(x) == is_prime13(x), x
print("is_prime: traps rejected, 2000 randoms agree with 13-base MR")
print("ALL CORRECTNESS TESTS PASS")
