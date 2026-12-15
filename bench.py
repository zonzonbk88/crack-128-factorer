import os, sys, subprocess, resource, statistics, tempfile, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.expanduser("~/workspace/makefun/kits/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb-kit")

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

def verify(inp_path, out_text):
    nums = list(map(int, open(inp_path).read().split()))
    lines = out_text.strip().split("\n")
    assert len(lines) == nums[0], (inp_path, len(lines), nums[0])
    for x, line in zip(nums[1:], lines):
        facs = list(map(int, line.split()))
        assert facs == sorted(facs), (x, line)
        assert math.prod(facs) == x, (x, line)
        for f in facs:
            assert is_prime13(f), (x, f)

def run_once(prog, inp_path):
    with tempfile.TemporaryDirectory() as td:
        in_dir = os.path.join(td, "in"); out_dir = os.path.join(td, "out")
        os.makedirs(in_dir); os.makedirs(out_dir)
        shutil.copy(inp_path, os.path.join(in_dir, "case.in"))
        env = dict(os.environ, MAKEFUN_INPUT_DIR=in_dir, MAKEFUN_OUTPUT_DIR=out_dir)
        before = resource.getrusage(resource.RUSAGE_CHILDREN)
        subprocess.run([sys.executable, "-P", "-s", prog], env=env, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
        cpu = (after.ru_utime + after.ru_stime) - (before.ru_utime + before.ru_stime)
        out = open(os.path.join(out_dir, "case.out")).read()
    return cpu, out

def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    datasets = []
    for ex in ("ex1-brief", "ex2-edges", "p1-practice", "p2-full"):
        datasets.append((ex, os.path.join(KIT, "examples/input", ex + ".in"),
                         os.path.join(KIT, "examples/reference", ex + ".out")))
    bd = os.path.join(HERE, "bench_data")
    for fn in sorted(os.listdir(bd)):
        if fn.endswith(".in"):
            datasets.append((fn[:-3], os.path.join(bd, fn), None))
    ours_prog = os.path.join(HERE, "main.py")
    base_prog = os.path.join(HERE, "baseline.py")
    tot_o = tot_b = 0.0
    print(f"{'dataset':18s} {'ours ms':>9s} {'base ms':>9s} {'faster':>8s}")
    for name, inp, ref in datasets:
        o_times, b_times = [], []
        o_out = b_out = None
        for _ in range(K):
            t, o_out = run_once(ours_prog, inp); o_times.append(t)
            t, b_out = run_once(base_prog, inp); b_times.append(t)
        assert o_out == b_out, f"output mismatch ours vs baseline on {name}"
        verify(inp, o_out)
        if ref:
            ref_text = open(ref).read()
            assert o_out == ref_text, f"output mismatch vs reference on {name}"
        om, bm = statistics.median(o_times), statistics.median(b_times)
        if name != "s0-tiny":
            tot_o += om; tot_b += bm
        print(f"{name:18s} {om*1000:9.2f} {bm*1000:9.2f} {(1-om/bm)*100:7.1f}%", flush=True)
    print(f"{'TOTAL (excl tiny)':18s} {tot_o*1000:9.2f} {tot_b*1000:9.2f} {(1-tot_o/tot_b)*100:7.1f}%")

if __name__ == "__main__":
    main()
