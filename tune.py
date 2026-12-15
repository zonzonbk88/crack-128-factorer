import os, sys, re, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bench import run_once, KIT, HERE

# primes for chunk generation
_bs = bytearray(b"\x01") * 20001
_bs[0:2] = b"\x00\x00"
for _i in range(2, 142):
    if _bs[_i]:
        _bs[_i * _i :: _i] = b"\x00" * len(_bs[_i * _i :: _i])
PRIMES = [i for i in range(20001) if _bs[i]]

def chunks(B):
    thresholds = []
    t = 100
    while t < B:
        thresholds.append(t)
        t *= 2
    thresholds.append(B)
    out, lo = [], 1
    for hi in thresholds:
        e = 1
        for p in PRIMES:
            if p > hi: break
            pe = p
            while pe * p <= hi: pe *= p
            pp = 1
            while pp * p <= lo: pp *= p
            if pe > pp: e *= pe // pp
        out.append(e); lo = hi
    return out

def variant(B, min_bits, cap, tag):
    src = open(os.path.join(HERE, "main.py")).read()
    ch = chunks(B)
    src = re.sub(r"P1_B = \d+", f"P1_B = {B}", src)
    src = re.sub(r"P1_CHUNKS = \([^)]*\)",
                 "P1_CHUNKS = (" + ", ".join(hex(c) for c in ch) + ")", src)
    src = re.sub(r"CAP_EVALS = \d+", f"CAP_EVALS = {cap}", src)
    src = re.sub(r"P1_MIN_BITS = \d+", f"P1_MIN_BITS = {min_bits}", src)
    path = os.path.join(HERE, f"variant_{tag}.py")
    open(path, "w").write(src)
    return path

DATASETS = [
    ("p1", os.path.join(KIT, "examples/input/p1-practice.in")),
    ("p2", os.path.join(KIT, "examples/input/p2-full.in")),
    ("s2", os.path.join(HERE, "bench_data/s2-fullmix.in")),
    ("s3", os.path.join(HERE, "bench_data/s3-smalllarge.in")),
    ("s4", os.path.join(HERE, "bench_data/s4-mid.in")),
    ("s8", os.path.join(HERE, "bench_data/s8-neartop.in")),
    ("s6", os.path.join(HERE, "bench_data/s6-uniform.in")),
]

def main():
    K = 5
    configs = [
        ("cur B6000 mb50 cap2046", (6000, 50, 2046)),
        ("B6000 mb54", (6000, 54, 2046)),
        ("B6000 mb57", (6000, 57, 2046)),
        ("B3000 mb50", (3000, 50, 2046)),
        ("B10000 mb54", (10000, 54, 2046)),
        ("B6000 mb54 cap4094", (6000, 54, 4094)),
        ("B4000 mb52", (4000, 52, 2046)),
        ("no-p1", (6000, 99, 2046)),
    ]
    progs = [(name, variant(*cfg, tag=str(i))) for i, (name, cfg) in enumerate(configs)]
    results = {name: {} for name, _ in progs}
    for dname, inp in DATASETS:
        times = {name: [] for name, _ in progs}
        for _ in range(K):
            for name, prog in progs:
                t, _ = run_once(prog, inp)
                times[name].append(t)
        for name, _ in progs:
            results[name][dname] = statistics.median(times[name]) * 1000
    print(f"{'config':26s}" + "".join(f"{d:>8s}" for d, _ in DATASETS) + f"{'TOTAL':>9s}")
    for name, _ in progs:
        row = results[name]
        print(f"{name:26s}" + "".join(f"{row[d]:8.1f}" for d, _ in DATASETS) +
              f"{sum(row.values()):9.1f}", flush=True)

if __name__ == "__main__":
    main()
