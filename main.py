"""Count primes in each range of a batch (make.fun: Count Primes, Fast).

Reads the batch from /input/<id>.in (one "a b" range per line) and writes
one prime count per line, in input order, to /output/<id>.out.
Standard library only. Bounds: 1 <= a <= b < 1e12, each range at most
1,000,000 wide, at most 3,000,000 numbers per test, at most 10 ranges.

Method: odd-only segmented sieve for wide ranges; for narrow ranges a
sieve by the small primes followed by deterministic Miller-Rabin
(bases 2,3,5,7,11,13,17 -- exact for n < 3,474,749,660,383, hence for
every n < 1e12) on the survivors. Duplicate ranges are cached.
"""

import os
from itertools import compress

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Sieve primes up to 1000 once for the narrow-range path.
_SMALL_LIMIT = 1000
# Ranges at least this wide use the segmented sieve.
_WIDE = 50000


def _simple_sieve(limit):
    # Odd-only sieve; returns all primes <= limit.
    size = (limit + 1) // 2
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0
    for i in range(3, int(limit ** 0.5) + 1, 2):
        if sieve[i // 2]:
            sieve[i * i // 2::i] = b"\x00" * ((limit - i * i) // (2 * i) + 1)
    return [2] + list(compress(range(3, limit + 1, 2), sieve[1:]))


_PRIMES = _simple_sieve(1000000)          # all primes up to 1e6 = sqrt(1e12)
_SMALL_PRIMES = [p for p in _PRIMES if p <= _SMALL_LIMIT]
_SMALL_ODD_PRIMES = [p for p in _SMALL_PRIMES if p > 2]
_ODD_PRIMES = [p for p in _PRIMES if p > 2]


def _is_prime_mr(n):
    """Deterministic Miller-Rabin, exact for n < 3,474,749,660,383."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _count_segmented(a, b):
    """Odd-only segmented sieve count of primes in [a, b]."""
    if b < 2:
        return 0
    cnt = 1 if a <= 2 <= b else 0
    lo = a if a & 1 else a + 1
    if lo < 3:
        lo = 3
    if lo > b:
        return cnt
    n = (b - lo) // 2 + 1
    sieve = bytearray(b"\x01") * n
    if lo == 1:
        sieve[0] = 0
    for p in _ODD_PRIMES:
        pp = p * p
        if pp > b:
            break
        rem = lo % p
        start = lo if rem == 0 else lo + p - rem
        if start < pp:
            start = pp
        if start & 1 == 0:
            start += p
        if start > b:
            continue
        idx = (start - lo) // 2
        c = (n - 1 - idx) // p + 1
        if c == 1:
            sieve[idx] = 0
        elif c <= 8:
            j = idx
            for _ in range(c):
                sieve[j] = 0
                j += p
        else:
            sieve[idx::p] = bytes(c)
    return cnt + sum(sieve)


def _count_narrow(a, b):
    """Small-prime sieve + deterministic Miller-Rabin on survivors."""
    if b < 2:
        return 0
    cnt = 1 if a <= 2 <= b else 0
    lo = a if a & 1 else a + 1
    if lo < 3:
        lo = 3
    if lo > b:
        return cnt
    n = (b - lo) // 2 + 1
    sieve = bytearray(b"\x01") * n
    if lo == 1:
        sieve[0] = 0
    # Sieve by the small ODD primes (2 is handled by cnt; the array
    # holds odd numbers only, so p=2 must not mark here).
    covered = False
    for p in _SMALL_ODD_PRIMES:
        pp = p * p
        if pp > b:
            covered = True
            break
        rem = lo % p
        start = lo if rem == 0 else lo + p - rem
        if start < pp:
            start = pp
        if start & 1 == 0:
            start += p
        if start > b:
            continue
        idx = (start - lo) // 2
        c = (n - 1 - idx) // p + 1
        if c == 1:
            sieve[idx] = 0
        elif c <= 8:
            j = idx
            for _ in range(c):
                sieve[j] = 0
                j += p
        else:
            sieve[idx::p] = bytes(c)
    if covered:
        return cnt + sum(sieve)
    for i, v in enumerate(sieve):
        if v and _is_prime_mr(lo + 2 * i):
            cnt += 1
    return cnt


def count_range(a, b, cache):
    key = (a, b)
    c = cache.get(key)
    if c is None:
        if b - a + 1 >= _WIDE:
            c = _count_segmented(a, b)
        else:
            c = _count_narrow(a, b)
        cache[key] = c
    return c


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    ranges = [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
    cache = {}
    out = "\n".join(str(count_range(a, b, cache)) for a, b in ranges) + "\n"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = os.path.splitext(names[0])[0] + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
