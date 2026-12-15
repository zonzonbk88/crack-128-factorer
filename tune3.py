import os, sys, re, time, statistics, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tune import DATASETS, HERE, KIT, PRIMES
from tune2 import NUMS, load, time_module

def chunk(lo, hi):
    e = 1
    for p in PRIMES:
        if p > hi: break
        pe = p
        while pe * p <= hi: pe *= p
        pp = 1
        while pp * p <= lo: pp *= p
        if pe > pp: e *= pe // pp
    return e

def staged_variant(B1, B2, cap1, mb1, cap2, mb2, tag):
    ths_a, t = [], 100
    while t < B1:
        ths_a.append(t); t *= 2
    ths_a.append(B1)
    ths_b, t = [], B1 * 2
    while t < B2:
        ths_b.append(t); t *= 2
    if B2 > B1:
        ths_b.append(B2)
    chunks_a, lo = [], 1
    for hi in ths_a:
        chunks_a.append(chunk(lo, hi)); lo = hi
    chunks_b = []
    for hi in ths_b:
        chunks_b.append(chunk(lo, hi)); lo = hi
    src = open(os.path.join(HERE, "main.py")).read()
    src = re.sub(r"P1_B = \d+", f"P1_B = {B2}", src)
    src = re.sub(r"P1_STAGE_A = \([^)]*\)",
                 "P1_STAGE_A = (" + ", ".join(hex(c) for c in chunks_a) + ")", src)
    src = re.sub(r"P1_STAGE_B = \([^)]*\)",
                 "P1_STAGE_B = (" + ", ".join(hex(c) for c in chunks_b) + ")", src)
    src = re.sub(r"CAP1_EVALS = \d+", f"CAP1_EVALS = {cap1}", src)
    src = re.sub(r"CAP1_MIN_BITS = \d+", f"CAP1_MIN_BITS = {mb1}", src)
    src = re.sub(r"CAP2_EVALS = \d+", f"CAP2_EVALS = {cap2}", src)
    src = re.sub(r"CAP2_MIN_BITS = \d+", f"CAP2_MIN_BITS = {mb2}", src)
    path = os.path.join(HERE, f"variant_{tag}.py")
    open(path, "w").write(src)
    return path

def main():
    configs = [
        ("A3200 B12800 c2046/16382", (3200, 12800, 2046, 50, 16382, 54)),
        ("A3200 B12800 cap2=32766", (3200, 12800, 2046, 50, 32766, 54)),
        ("A2000 B10000", (2000, 10000, 2046, 50, 16382, 54)),
        ("A4000 B16000 mb52", (4000, 16000, 2046, 52, 16382, 54)),
        ("A3200 B12800 cap1=1022", (3200, 12800, 1022, 50, 16382, 54)),
        ("A5000 B20000 mb54/57", (5000, 20000, 2046, 54, 16382, 57)),
        ("A3200 only (no B)", (3200, 3200, 2046, 50, 16382, 54)),
        ("A6400 B25600", (6400, 25600, 2046, 50, 16382, 54)),
        ("A3200 B12800 mb54/57", (3200, 12800, 2046, 54, 16382, 57)),
    ]
    rows = []
    for i, (name, cfg) in enumerate(configs):
        m = load(staged_variant(*cfg, tag=f"s{i}"), f"svar{i}")
        rows.append((name, time_module(m)))
    dnames = list(NUMS.keys())
    print(f"{'config':30s}" + "".join(f"{d:>8s}" for d in dnames) + f"{'WTD':>9s}{'TOT':>9s}")
    for name, row in rows:
        wtd = sum(row[d] * (0.25 if d in ("s3", "s8") else 1.0) for d in dnames)
        print(f"{name:30s}" + "".join(f"{row[d]:8.1f}" for d in dnames) +
              f"{wtd:9.1f}{sum(row.values()):9.1f}", flush=True)

if __name__ == "__main__":
    main()
