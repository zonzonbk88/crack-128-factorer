import os
from math import gcd, isqrt

# ---- primes up to 10000 (sieve) ----
_bs = bytearray(b"\x01") * 10001
_bs[0:2] = b"\x00\x00"
for _i in range(2, 101):
    if _bs[_i]:
        _bs[_i * _i :: _i] = b"\x00" * len(_bs[_i * _i :: _i])
PRIMES = []
_i = _bs.find(1, 2)
while _i != -1:
    PRIMES.append(_i)
    _i = _bs.find(1, _i + 1)
PRIMES_1000 = PRIMES[:168]                             # primes < 1000
del _bs, _i

P1000 = 0xbe0f0c31d0243c3e18b15e7eb8fd4a97f3ae4a5a61753efe596658ed204dbc89152cce4f6d45ff31e75e47af0d9ee0769cc2359ed51b3d07670fa3841bfb1ab25c81a32286bc76a00d1099cda6579441ac501c02fc26f0af5f8cc3be08a0bf94463ca1907448cce8674a9e295c0ae0e69e87c82733ac3152cbb92ef1bcbd031323b19855bf71377f659746fb77fab5061f6f26bf8cac3eb81bfac313af73f48414820594f2bbfa1772ed42696  # product of primes < 1000
PMID = 0x2826cf2c5bcf1dd205c9ec7b5b9360afd8098eeb0220633031dccc23d7e4b24231a20c2dfbd41428fa3d488af20c3293a8bc101ebbf53975cbdafcbd43e246cfa61353f5d6c3071a278f3ebb46efd2dc288ccbbb580e91b870161fbf7a825748e70643b9c157695ff41158b7c1b5b7db2c667d6d9e61c2026a892298ed12443453d902647b87f9196d518cad03abc8428cd6fd66651c4e998be6081db858f136ea15f34c00ad5694b8e50e636a67947e09bbd6935237046f9c1de990c7b7165bea8361e7c0319f5ecb4fb55e31a7590a0210d4def5202e6fcc5a6edcdb219af384f0b43fba0fdedd113f7c8d7e2037b81a22842e4580272de9bc88236062461b5fe66f09e9353650265e098f7a72dc0e1892069f7cb28e8c02f192c8202ca8b8d17b4370d0b5841542c22cdabdffa0828f47830afa7a76e4b54ac13ec3b022cb9851ddb3cf965ccc7fd383a19c9f9d2f1e7db798ae9bd1c3ccfb2f940848313139b8107e2b258545ca52c49647aa706fc2f3d405f4b56ca345851c9cd6813fe708eb7402ca67d925bf5ef7717ddeb3d51149c13b217903e3b81b42fecf98c2733ebace10457ea643ec71a6d00676d3effa88895916dd2b633e971f1fe61c2864b6ca93a1d20b5c0185abb0c0bdbe3f800876c77f88ac2d0be08741f0edaea72c6a38655fe4a000f1848185833a7a62e2aab60a2e8f0d13a2c2a71359d79e4aac779f25f654267d143f56d33521f1e26f139c58d32c3e62fe616e4b4c0e3a76a4a7b3679f19a2df7fc0c8828b460c4ea61d30fbb926a6eac4140bb738c894dac3f6cd1324fd1615e264abab4cfe28783d2ef9a97d33ce8b7e54537ab2e286cd08e6945364112579865f985d0c8d4d30579f33c6d0f1b5e54dd23ecb3424bbc7d8bd1165338d6a6acad3696c73e90ecc7867a7482ca564462830039714d83e31f8b90da9ed4709e325cad9ec7fd67a28235f3998c918d505237e9baf23373bac09df7db3a458632dfeaaeef1b794ea6d8df73499fc84cb771dde43bacbe5b61be658b9eb17846bfac5f7853b372f4c753b8618179bb5410fd790d0f1225056912c0c4b2bad61b98327ef04a50cf0a951e0eb5fe0c05d63b73c3a1b686a1b5189a732cfe0683bdbb9a5e2d3a0c8b7a0f50bf6572c7c2b3b391fbe0030f0a45396985f096f42086360344982af5766cea7d02f7677b570aa9406427f8a707e080b368f5b28e88d0f1c0d53647c9efb3a4e8643e1a35fdce42f3a7a688d7f4d5d848e10b8aa4787cae2790c3945b14ad90d12a59b440911cd342c3a1fff27d723244d9c8d62f0cb123a7fc1fdb9d56bd74f9f08ef4dc46642f847a023dae4f0bd54f144156836507ab4b984b0291e056bab86b2944c27b5a6f226be8c682b7f9affe7ef21034cc9654d0ab95e6419fabf08798d22154a4048900f5a98960ca6b382696867681a1b8adf718234b15bc8a1faff1105f2caa0e50a83090329257b726d6e1a5f4ccc14c16fe28d4ad7efb2556122def1e592d0aad96d1e510ceef55f726379cd37e20ad25a2ffdb116d94522686f32086616a3b5af1a404e131e9a7233b7b660d24ea64be113f49d1a4bb6f6758b92b95b866b6d4ad90fd390bdefaf825e9603bf9a59785b4196de947c0490fe44c907e242f83d292ab381ddfb8cefd72f57cc16f4387eb231cfeb814ac07b83b9549de9184e1317fd2f1769abaf51a5c946c67efd88884a600e268f6cc07931a243b0b66d1cb74230968a10169c58651801244effafac7cd1b246803d4782371d534909bd1aa2159f004b9303276de80195734279f9c625b355613ff0c958a401b167ac9e2d4f087b05d3a7375c00dd7aa811d34bfa905259d0b1a21786890d00c35ed356bbc34561445884c0dd9ea2439825e09f355aff32be24a480cf0f567ad0ef9961b1dddca28401d180c5a10744f721943d509a0384bc1ecd7f81a9c52a89bd4c59f9c0ffcdca3b239c80853ad85dc60feaede11610a96a44e221f73df4c8d7d3aa3f05d9fd9a5f064a788e85198c11b202bb3d5bda158453e23909840cb2322dc0254f1845f7f8b7c36fb52e79d651bc0b1df064ed11c4f6e33b577dc64de08d6a14f7fe77b589e1e8d51227f66ad24b98c62f9ef59f8684e96fc3d53b12e2a397316cd6acdb5e35c19b19404a44178b893b11bbfa36b80b28bb47d41f31f891f1589a5adf2979c4132585f988477a3ecafa92168c5282c63d1372cba05235970d0f21793dd114bf0a1bae18f5d639c6f302845cabc30faf739  # product of primes in [1000, 10000]
# Pollard p-1 exponent chunks: cumulative exponent after each chunk is
# lcm(1..threshold) for thresholds 100,200,400,800,1600,3200,6400,8000.
P1_B = 8000
P1_CHUNKS = (0xcce3c7d6c0f418730ed656fd0b0ed388c0, 0x34f66af48b934cc3dccfc3e5c55d356ebb31c549a, 0x174fcc350d3212e873e882af7740f1964c6809aefd76569480b7834b8f5a45a97a2f06, 0x349fb4017fac278df819470f4e78f41da85b9cda42c2d01aea296ef22c185d31c77c6b6fa4fc65d3c2138238d1cd785f4ad229127e0c1bc1e642aa29d5f4231ebbfb81ac61da4be, 0x1ffbc420eef80f188379f185cd0549a8ebdec6f307c3c5921af8076a1cbba1c274639f34a1822185c70453174b84d348054c27a573159e025ce8286506a8fd318420ebd5dbbfa9b8258736b003a6654092495a530cb8b8300ef8da80748bde944ce30bac137434679424d9b88e64c8925879822c6c2ffd7c28944941f73cd74e2bdac80fc26805d6109f1ca76ce1e5cefa2, 0x560d8e367fb3911a83ee4a5c62bf6ae1c2a7634132443239406b8cc9c19746040cdc1f73c6176bcbcb5139a4fc3957b94c8c28e89710c3d6b4520f3f39957d54d8a3e98de423ce8fef8f423c775cbd5e1ef86d55feb87dffe21d25d4fbb6bcf5f63b5cab1bea889a4c721e27581fc5ded2f3d6ece467899d5c0986e9e436fb4a71091a375531490f2b9af4b329f7a9ffb7816437455310d377b804454927788b2c0feff4c38297b7ea321f8a5479a1a49cfb77294e3ed5e0220de9b9ae92606a456d584821d23a2dd9a496372fde115581544fddff04cbc50595b3201f1da4d34df4d8eaa08e79d00365ad2a4e1e7d4e4c178772bf738c3f34c545a27a8701dedbbfd546cb1c4b7b2f4eb20362fb80775af53d966aa19ca4d286edb606a, 0x1cce381c80b20d71ad83cf4e823391c42b71a653d0ee6d09e8b3d5442b01b1f67b0945f9902994976a30eb345b3b48c2369b973d0e54422c286bcef56a08db1fca5e28119540b80e85b1182a1392c56a62ed5b84161a3db3aa8aa6f05f1602fbd56351296da2952035fc58379ac331487ade651194319588c4743957871f2ca23049e63a02254e890c1d615c0cf08a8d0f780513a4a92c97202c3743c4c838954d7a4931707458b7c29ac90e8c8bcf90e02eebfe193fc318d49dc5e3737606250a4c3330e2f20f23cca26db9024c7dd041dcb3d4251fd90e7b5255baeca2cd4c62fb430998c2bd80a1ca991624ab2d06f87a58f7bbd412cb56c561164892727218563e5fbc9b56b14f2ab82f27bc85b715a051ff2a575f38954bbd6929acaa32ef691c996045ac20a28387b3e4428939b09ae17045c7c16580a1f7b2ed1ce11cfaabadaa6288760c2aee1d153cecc7ab7d4ac0f2b7502d46a9c66edeac371dc9373a69723fa92674f58399156e3859ca528f63b6a78c1e632034d751ec383be558e4a2e2d470d369436e4a9d937ae6c54cd7ee4cea64a7b830172dc67b1bb86a33b1b7de72534cb796f06639f1df447eb112b7b1d7f83c49943dd7d1baf90e670917c56970d2f2eb50a3261f0ab40459824790490b8433126f8839572801ceadf5bb5e899bddc6f29311383d1ae88861bee1cc0d3565230db3a45d2a04a9e8f4eec4c72f11f8666b1466eb9b33262fe3348f0e6ffafc0f834b4e8f1fb318fb2978a0ca3e7f0f0b38403ae1871460543e9bcef74ef9678ec01116c70a2e9cbd9d46fd190619dfa8664718281e, 0x9b60e8e91c6aefce40a00cdbb1fece5a19cf2bbe305ceb348ce91099c362ef9c0fb49e374593176a76ec0a14bd77df786e0c612ed1f390fc8dc77270eab8ad32e43b6e2b93c17828b3847958a5977e10bf651313ef999d9456fc9bd6e802cbbc25b64c1521ca2d7d0fad0b55af4e8749501123ba9e19bd04115541547fe275248b75b226449256efc3d9d2bb1315c089a06386910641a116eae3d52475b9e01f71e172810b9076b6a650b37bcca49b5a07a9cbb8e2869189981260631f478c3f67e46808189d26c201165d4b389fff3f9edca1cea15139ce949e2c0cf54d35b0d36f56aac614cc6477aba834fa3678f62c1b12b1f970879e8e83a7c7b18e9bf0ad31b3aaab1a4f3797a1532e61bf6cba0d03cb86258d799)
CAP_EVALS = 510        # Brent evals before trying Pollard p-1
P1_MIN_BITS = 54        # only try p-1 when n is at least this many bits


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^62 (tiered base sets)."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 2047:
        bases = (2,)
    elif n < 1373653:
        bases = (2, 3)
    elif n < 9080191:
        bases = (31, 73)
    elif n < 25326001:
        bases = (2, 3, 5)
    elif n < 3215031751:
        bases = (2, 3, 5, 7)
    elif n < 4294967296:
        bases = (2, 7, 61)
    elif n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    elif n < 3474749660383:
        bases = (2, 3, 5, 7, 11, 13)
    elif n < 341550071728321:
        bases = (2, 3, 5, 7, 11, 13, 17)
    else:
        bases = (2, 1795265022, 325, 9375, 28178, 450775, 9780504)
    for a in bases:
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


def pollard_p1(n, a, chunks):
    """Apply Pollard p-1 exponent chunks to a (a starts as 2, or as the
    value left by an earlier stage). Returns (a, factor-or-None)."""
    for e in chunks:
        a_prev = a
        a = pow(a, e, n)
        g = gcd(a - 1, n)
        if g == 1:
            continue
        if g < n:
            return a, g
        # g == n: both factors found inside this chunk; replay the
        # chunk's prime powers one at a time to separate them.
        ee = e
        for p in PRIMES:
            if ee == 1:
                break
            if ee % p:
                continue
            pe = p
            while ee % (pe * p) == 0:
                pe *= p
            ee //= pe
            a_prev = pow(a_prev, pe, n)
            g = gcd(a_prev - 1, n)
            if 1 < g < n:
                return a, g
            if g == n:
                return a, None
        if ee > 1:
            a_prev = pow(a_prev, ee, n)
            g = gcd(a_prev - 1, n)
            if 1 < g < n:
                return a, g
        return a, None
    return a, None


def split(n):
    """Return a nontrivial factor of composite odd n (no factor < 1000)."""
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        evals = 0
        bits = n.bit_length()
        p1_done = False
        while g == 1:
            x = y
            for _ in range(r // 4):
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
            for _ in range(r % 4):
                y = (y * y + c) % n
            evals += r
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                batch = r - k
                if batch > 128:
                    batch = 128
                i = 0
                while i + 4 <= batch:
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i += 4
                while i < batch:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i += 1
                evals += batch
                g = gcd(q, n)
                k += batch
            r *= 2
            if g == 1 and not p1_done and evals >= CAP_EVALS:
                p1_done = True
                if bits >= P1_MIN_BITS:
                    _, d = pollard_p1(n, 2, P1_CHUNKS)
                    if d is not None:
                        return d
        if g == n:
            # backtrack the last batch step by step
            while True:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
                if g > 1:
                    break
        if g < n:
            return g
        c += 1  # unlucky polynomial; retry with next c


def factorize(x, cache):
    hit = cache.get(x)
    if hit is not None:
        return hit
    res = []
    m = x
    e = (m & -m).bit_length() - 1
    if e:
        res.extend([2] * e)
        m >>= e
    if m > 1 and gcd(m, P1000) > 1:
        for p in PRIMES_1000[1:]:
            if p * p > m:
                res.append(m)
                m = 1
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
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        if m > 1000000000:
            t = round(m ** (1.0 / 3.0))
            while (t + 1) ** 3 <= m:
                t += 1
            while t ** 3 > m:
                t -= 1
            if t ** 3 == m:
                stack.append(t)
                stack.append(t * t)
                continue
        if is_prime(m):
            res.append(m)
            continue
        if m > 100000000:
            g = gcd(m, PMID)
            if g > 1:
                if g == m:
                    # all prime factors in [1000, 10000]
                    for p in PRIMES[168:]:
                        if p * p > m:
                            res.append(m)
                            m = 1
                            break
                        while m % p == 0:
                            res.append(p)
                            m //= p
                        if m == 1:
                            break
                    if m > 1:
                        stack.append(m)
                    continue
                # factor g (squarefree, prime factors in [1000,10000])
                gg = g
                for p in PRIMES[168:]:
                    if p * p > gg:
                        break
                    if gg % p == 0:
                        while m % p == 0:
                            res.append(p)
                            m //= p
                        gg //= p
                if gg > 1:
                    while m % gg == 0:
                        res.append(gg)
                        m //= gg
                stack.append(m)
                continue
        d = split(m)
        stack.append(d)
        stack.append(m // d)
    res.sort()
    out = " ".join(map(str, res))
    cache[x] = out
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    cache = {}
    lines = [factorize(x, cache) for x in nums[1:1 + nums[0]]]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines))
        f.write("\n")


if __name__ == "__main__":
    main()
