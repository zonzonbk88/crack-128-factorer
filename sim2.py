import random, time
from math import gcd
rng = random.Random(777)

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
        else: return False
    return True

def rand_prime(bits):
    while True:
        x = rng.getrandbits(bits) | (1 << (bits-1)) | 1
        if is_prime(x): return x

# cost model ns: advance step 266, check step with q 570, check step w/o q 266, gcd 380
def brent(n, stride=1, adv_stride=0, m=128, c=1, y0=2):
    # adv_stride>0: during advance, q-update every adv_stride steps vs old anchor
    y = y0; r = 1; g = 1; cost = 0; x_old = None
    while g == 1:
        x = y
        if adv_stride and x_old is not None:
            q = 1; cnt = 0
            for i in range(r):
                y = (y*y + c) % n; cost += 266
                if i % adv_stride == 0:
                    q = q * (x_old - y) % n; cost += 304; cnt += 1
                    if cnt == m:
                        g = gcd(q, n); cost += 380; q = 1; cnt = 0
                        if g > 1: break
            if g == 1 and cnt:
                g = gcd(q, n); cost += 380
            if g > 1:
                # backtrack not modeled precisely; add penalty
                cost += m * 570
                break
        else:
            for _ in range(r):
                y = (y*y + c) % n; cost += 266
        k = 0
        while k < r and g == 1:
            ys = y; q = 1
            for i in range(min(m, r-k)):
                y = (y*y + c) % n; cost += 266
                if i % stride == 0:
                    q = q * (x - y) % n; cost += 304
            g = gcd(q, n); cost += 380; k += m
        if g == n:
            cost += m * 570  # backtrack approx
            break
        x_old = x
        r *= 2
    return cost

for bits in (25, 29):
    semis = [rand_prime(bits)*rand_prime(bits+rng.choice((0,0,1))) for _ in range(80)]
    print(f"=== p~2^{bits} ===")
    for name, kw in (("brent stride1", {}), ("brent stride2", dict(stride=2)),
                     ("brent stride3", dict(stride=3)), ("brent adv_stride2", dict(adv_stride=2)),
                     ("brent adv_stride3", dict(adv_stride=3)), ("brent m64", dict(m=64)),
                     ("brent m256", dict(m=256))):
        costs = sorted(brent(n, **kw) for n in semis)
        print(f"{name:20s} mean {sum(costs)/len(costs)/1e6:6.2f} ms median {costs[len(costs)//2]/1e6:6.2f} p90 {costs[int(len(costs)*0.9)]/1e6:6.2f}")

# micro: q deferred small batches, pow square
semi = rand_prime(31)*rand_prime(31)
def bench(name, fn, reps=100):
    fn(); best = 1e9
    for _ in range(3):
        t0 = time.process_time()
        for _ in range(reps): fn()
        best = min(best, (time.process_time()-t0)/reps)
    print(f"{name:40s} {best/20000*1e9:7.1f} ns/step")
def v_defer(B):
    def f():
        y=2; x=12345; q=1; cnt=0
        for i in range(20000):
            y=(y*y+1)%semi; q*=(x-y); cnt+=1
            if cnt==B: q%=semi; cnt=0
        return q
    return f
def v_pow():
    y=2
    for i in range(20000):
        y=pow(y,2,semi)+1
        if y>=semi: y-=semi
    return y
def v_while():
    y=2; x=12345; q=1; i=20000
    while i:
        y=(y*y+1)%semi; q=q*(x-y)%semi; i-=1
    return q
def v_for():
    y=2; x=12345; q=1
    for i in range(20000):
        y=(y*y+1)%semi; q=q*(x-y)%semi
    return q
bench("check step for-loop", v_for)
bench("check step while-loop", v_while)
for B in (2,4,8,16):
    bench(f"deferred q batch {B}", v_defer(B))
bench("pow(y,2,n)+1 y-only", v_pow)
