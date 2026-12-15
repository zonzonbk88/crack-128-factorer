# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/zonzonbk88/crack-128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/zonzonbk88/crack-128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun `u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb` bounty: factor up to 128 integers below 2^62 as fast as possible in Python.

## Approach

- Strip factors of 2 by trailing-zero count, then one gcd against the primorial of primes below 1000 instead of 168 trial divisions; trial-divide only when that gcd shows a small factor exists.
- Perfect-square and perfect-cube shortcuts (exact integer verification).
- Deterministic Miller-Rabin with size-tiered base sets (exact below 2^62; the seven-base set for large n), so strong-pseudoprime traps are judged correctly.
- For composites, one gcd against the product of primes in [1000, 10000] to strip mid-small factors.
- Pollard-Brent rho with deferred-modulus batch gcd; after a bounded number of rho evaluations on a large composite, a chunked Pollard p-1 stage (exponent lcm(1..8000), applied in doubling chunks with early exit, exploiting C-implemented modular exponentiation) is tried before resuming rho.
- Results cached per distinct input value; deterministic fixed polynomial/start.

## Run it

```sh
python3 -P -s main.py
```

Reads the single file in `$MAKEFUN_INPUT_DIR` (fallback `/input`), writes the corresponding `.out` in `$MAKEFUN_OUTPUT_DIR` (fallback `/output`). Python 3.13, standard library only.

MIT licensed — see `LICENSE`.
