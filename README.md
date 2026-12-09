# Count Primes, Fast

Fastest correct Python program counting primes in ranges below one trillion
(make.fun bounty `u-kin-count-primes-fast-fastest-python-program-35bb596d`).

`main.py` reads the batch from `/input/<id>.in` (one `a b` range per line)
and writes one prime count per line, in input order, to `/output/<id>.out`.
Standard library only.

Method: odd-only segmented sieve for wide ranges; for narrow ranges a
sieve by the small primes followed by deterministic Miller-Rabin
(bases 2, 3, 5, 7, 11, 13, 17 — exact for n < 3,474,749,660,383, hence
for every n < 1e12) on the survivors. Duplicate ranges are cached.

Local check: all 3 public examples pass; cross-checked segmented sieve
against the narrow path on 24 ranges (0 mismatches).
