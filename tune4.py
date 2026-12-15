import os, sys, time, statistics, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tune import variant, HERE
from tune2 import NUMS, load
from tune3 import staged_variant
from gen_bench import prime_bits

rng = random.Random(4242)
# extra focused datasets (deterministic given gen_bench rng state is not;
# use own rng + prime_bits uses gen rng -- acceptable, fixed by import order)
hard = []
while len(hard) < 60:
    p = prime_bits(rng.randint(28, 31)); q = prime_bits(rng.randint(28, 31))
    if p * q < (1 << 62): hard.append(p * q)
med = []
while len(med) < 60:
    p = prime_bits(rng.randint(24, 28)); q = prime_bits(rng.randint(28, 34))
    if p * q < (1 << 62): med.append(p * q)
ALL = dict(NUMS)
ALL["hard60"] = hard
ALL["med60"] = med

def time_interleaved(modules, reps=11):
    # modules: list of (name, module); returns {name: {dataset: median ms}}
    results = {name: {} for name, _ in modules}
    for dname, nums in ALL.items():
        times = {name: [] for name, _ in modules}
        for rep in range(reps):
            order = modules[rep % len(modules):] + modules[:rep % len(modules)]
            for name, m in order:
                cache = {}
                t0 = time.process_time()
                for x in nums:
                    m.factorize(x, cache)
                times[name].append(time.process_time() - t0)
        for name, _ in modules:
            results[name][dname] = statistics.median(times[name]) * 1000
    return results

def main():
    base = load(os.path.join(HERE, "baseline.py"), "baseline")
    class Wrap:
        @staticmethod
        def factorize(x, cache):
            if x in cache: return cache[x]
            r = base.factorize(x); cache[x] = r; return r
    modules = [
        ("baseline", Wrap),
        ("single B8000 mb54", load(staged_variant(8000, 8000, 2046, 54, 16382, 54, tag="u0"), "u0")),
        ("single B10000 mb57", load(staged_variant(10000, 10000, 2046, 57, 16382, 54, tag="u1"), "u1")),
        ("staged A2000 B10000", load(staged_variant(2000, 10000, 2046, 50, 16382, 54, tag="u2"), "u2")),
        ("staged A3200 B12800", load(staged_variant(3200, 12800, 2046, 50, 16382, 54, tag="u3"), "u3")),
        ("staged A2000 B16000 cap2=32766", load(staged_variant(2000, 16000, 2046, 50, 32766, 54, tag="u4"), "u4")),
    ]
    rows = time_interleaved(modules)
    dnames = list(ALL.keys())
    print(f"{'config':34s}" + "".join(f"{d:>8s}" for d in dnames) + f"{'WTD':>9s}")
    for name, _ in modules:
        row = rows[name]
        wtd = sum(row[d] * (0.25 if d in ("s3", "s8") else 1.0) for d in dnames)
        print(f"{name:34s}" + "".join(f"{row[d]:8.1f}" for d in dnames) + f"{wtd:9.1f}", flush=True)

if __name__ == "__main__":
    main()
