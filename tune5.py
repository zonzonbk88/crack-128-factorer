import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tune import HERE
from tune2 import load
from tune4 import ALL, time_interleaved

def variant(tag, transform):
    src = open(os.path.join(HERE, "main.py")).read()
    src = transform(src)
    path = os.path.join(HERE, f"variant_{tag}.py")
    open(path, "w").write(src)
    return load(path, tag)

def unroll_advance(src):
    return src.replace("""            x = y
            for _ in range(r):
                y = (y * y + c) % n""",
"""            x = y
            for _ in range(r // 4):
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
            for _ in range(r % 4):
                y = (y * y + c) % n""")

def batch64(src):
    return src.replace("if batch > 128:\n                    batch = 128",
                       "if batch > 64:\n                    batch = 64")

def defer8(src):
    return src.replace("""                while i + 4 <= batch:
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i += 4""",
"""                while i + 8 <= batch:
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i += 8""")

def main():
    modules = [
        ("current", load(os.path.join(HERE, "main.py"), "cur")),
        ("unroll-advance", variant("v_adv", unroll_advance)),
        ("batch64", variant("v_b64", batch64)),
        ("defer8", variant("v_d8", defer8)),
        ("cap1022", variant("v_c1", lambda s: s.replace("CAP_EVALS = 2046", "CAP_EVALS = 1022"))),
        ("cap4094", variant("v_c4", lambda s: s.replace("CAP_EVALS = 2046", "CAP_EVALS = 4094"))),
        ("mb52", variant("v_m52", lambda s: s.replace("P1_MIN_BITS = 54", "P1_MIN_BITS = 52"))),
        ("mb56", variant("v_m56", lambda s: s.replace("P1_MIN_BITS = 54", "P1_MIN_BITS = 56"))),
    ]
    rows = time_interleaved(modules, reps=11)
    dnames = list(ALL.keys())
    print(f"{'config':20s}" + "".join(f"{d:>8s}" for d in dnames) + f"{'WTD':>9s}")
    for name, _ in modules:
        row = rows[name]
        wtd = sum(row[d] * (0.25 if d in ("s3", "s8") else 1.0) for d in dnames)
        print(f"{name:20s}" + "".join(f"{row[d]:8.1f}" for d in dnames) + f"{wtd:9.1f}", flush=True)

if __name__ == "__main__":
    main()
