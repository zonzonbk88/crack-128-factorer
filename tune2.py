import os, sys, time, statistics, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tune import variant, DATASETS, HERE, KIT

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

EXTRA = [("s1", os.path.join(HERE, "bench_data/s1-primes.in")),
         ("s5", os.path.join(HERE, "bench_data/s5-smooth-powers.in")),
         ("s7", os.path.join(HERE, "bench_data/s7-traps.in"))]
ALL = DATASETS + EXTRA
NUMS = {}
for dname, inp in ALL:
    nums = list(map(int, open(inp).read().split()))
    NUMS[dname] = nums[1:1 + nums[0]]

def time_module(m, reps=9):
    out = {}
    for dname, nums in NUMS.items():
        times = []
        for _ in range(reps):
            cache = {}
            t0 = time.process_time()
            for x in nums:
                m.factorize(x, cache)
            times.append(time.process_time() - t0)
        out[dname] = statistics.median(times) * 1000
    return out

def main():
    configs = [
        ("B3000 mb50", (3000, 50, 2046)),
        ("B4000 mb52", (4000, 52, 2046)),
        ("B6000 mb50", (6000, 50, 2046)),
        ("B6000 mb54", (6000, 54, 2046)),
        ("B6000 mb57", (6000, 57, 2046)),
        ("B8000 mb54", (8000, 54, 2046)),
        ("B10000 mb54", (10000, 54, 2046)),
        ("B14000 mb54", (14000, 54, 2046)),
        ("B10000 mb57", (10000, 57, 2046)),
        ("no-p1", (6000, 99, 2046)),
    ]
    base = load(os.path.join(HERE, "baseline.py"), "baseline")
    # baseline factorize has no cache arg; wrap
    class Wrap:
        @staticmethod
        def factorize(x, cache):
            if x in cache: return cache[x]
            r = base.factorize(x); cache[x] = r; return r
    rows = [("baseline", time_module(Wrap))]
    for i, (name, cfg) in enumerate(configs):
        m = load(variant(*cfg, tag=f"t{i}"), f"var{i}")
        rows.append((name, time_module(m)))
    dnames = [d for d, _ in ALL]
    print(f"{'config':16s}" + "".join(f"{d:>8s}" for d in dnames) + f"{'WTD':>9s}{'TOT':>9s}")
    for name, row in rows:
        wtd = sum(row[d] * (0.25 if d in ("s3", "s8") else 1.0) for d in dnames)
        print(f"{name:16s}" + "".join(f"{row[d]:8.1f}" for d in dnames) +
              f"{wtd:9.1f}{sum(row.values()):9.1f}", flush=True)

if __name__ == "__main__":
    main()
