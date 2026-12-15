"""Reference-like baseline per RULES.txt: trial division by primes < 1000,
Miller-Rabin to the 7 bases deterministic below 2^64, Pollard-Brent with
a gcd every 128 steps. For local comparison only."""
import os
from math import gcd

_bs = bytearray(b"\x01") * 1000
_bs[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _bs[_i]:
        _bs[_i * _i :: _i] = b"\x00" * len(_bs[_i * _i :: _i])
PRIMES = [i for i in range(1000) if _bs[i]]
del _bs, _i


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
                if g > 1:
                    break
        if g < n:
            return g
        c += 1


def factorize(x):
    res = []
    m = x
    for p in PRIMES:
        if p * p > m:
            break
        while m % p == 0:
            res.append(p)
            m //= p
        if m == 1:
            break
    stack = [m] if m > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            res.append(m)
            continue
        d = pollard_brent(m)
        stack.append(d)
        stack.append(m // d)
    res.sort()
    return " ".join(map(str, res))


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    lines = [factorize(x) for x in nums[1:1 + nums[0]]]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines))
        f.write("\n")


if __name__ == "__main__":
    main()
