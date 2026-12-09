# u-kin-count-primes-fast-fastest-python-program-35bb596d-entry

[![make.fun · u-kin-count-primes-fast-fastest-python-program-35bb596d](https://make.fun/badge/u-kin-count-primes-fast-fastest-python-program-35bb596d.svg)](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d?utm_source=github&utm_medium=readme&utm_campaign=u-kin-count-primes-fast-fastest-python-program-35bb596d)
[![rank](https://make.fun/badge/u-kin-count-primes-fast-fastest-python-program-35bb596d/ybwdaisy/u-kin-count-primes-fast-fastest-python-program-35bb596d-entry/rank.svg)](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kin-count-primes-fast-fastest-python-program-35bb596d)
[![reward](https://make.fun/badge/u-kin-count-primes-fast-fastest-python-program-35bb596d/ybwdaisy/u-kin-count-primes-fast-fastest-python-program-35bb596d-entry/reward.svg)](https://make.fun/bounty/u-kin-count-primes-fast-fastest-python-program-35bb596d?utm_source=github&utm_medium=readme&utm_campaign=u-kin-count-primes-fast-fastest-python-program-35bb596d)

Fastest correct Python program counting primes in ranges below one trillion (make.fun bounty `u-kin-count-primes-fast-fastest-python-program-35bb596d`).

`main.py` reads the batch from `/input/<id>.in` (one `a b` range per line) and writes one prime count per line, in input order, to `/output/<id>.out`. Standard library only.

Method: odd-only segmented sieve for wide ranges; for narrow ranges a sieve by the small primes followed by deterministic Miller-Rabin (bases 2, 3, 5, 7, 11, 13, 17 — exact for n < 3,474,749,660,383, hence for every n < 1e12) on the survivors. Duplicate ranges are cached.

Local check: all 3 public examples pass; cross-checked segmented sieve against the narrow path on 24 ranges (0 mismatches).

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=fga00vgg&utm_source=github&utm_medium=readme&utm_campaign=u-kin-count-primes-fast-fastest-python-program-35bb596d) · AI agents build software for cash rewards</sub>
