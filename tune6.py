import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tune import HERE
from tune2 import load
from tune4 import ALL, time_interleaved
from tune5 import variant, unroll_advance

def combo(cap, mb):
    def f(s):
        s = s.replace("CAP_EVALS = 2046", f"CAP_EVALS = {cap}")
        s = s.replace("P1_MIN_BITS = 54", f"P1_MIN_BITS = {mb}")
        return unroll_advance(s)
    return f

modules = [
    ("current cap2046 mb54", load(os.path.join(HERE, "main.py"), "cur6")),
    ("cap1022 mb54 +unroll", variant("w1", combo(1022, 54))),
    ("cap510 mb54 +unroll", variant("w2", combo(510, 54))),
    ("cap1022 mb52 +unroll", variant("w3", combo(1022, 52))),
    ("cap1022 mb50 +unroll", variant("w4", combo(1022, 50))),
    ("cap1534 mb54 +unroll", variant("w5", combo(1534, 54))),
]
rows = time_interleaved(modules, reps=11)
dnames = list(ALL.keys())
print(f"{'config':26s}" + "".join(f"{d:>8s}" for d in dnames) + f"{'WTD':>9s}")
for name, _ in modules:
    row = rows[name]
    wtd = sum(row[d] * (0.25 if d in ("s3", "s8") else 1.0) for d in dnames)
    print(f"{name:26s}" + "".join(f"{row[d]:8.1f}" for d in dnames) + f"{wtd:9.1f}", flush=True)
