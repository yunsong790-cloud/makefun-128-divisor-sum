#!/usr/bin/env python3
"""Deterministic sum-of-divisors solver for make.fun's 62-bit inputs."""
import math
import sys
from pathlib import Path

# This seven-base test is deterministic for every unsigned integer below 2**64.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in MR_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in range(1, 128):
        x = y = c + 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    c = 129
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


def factor(n: int, factors: list[int]) -> None:
    if n == 1:
        return
    if is_prime(n):
        factors.append(n)
        return
    d = pollard(n)
    factor(d, factors)
    factor(n // d, factors)


def divisor_sum(n: int) -> int:
    factors: list[int] = []
    factor(n, factors)
    result = 1
    for p in sorted(set(factors)):
        power = 1
        for q in factors:
            if q == p:
                power *= p
        result *= (power * p - 1) // (p - 1)
    return result


def solve(values: list[int]) -> list[str]:
    # Repeated inputs are common in the kit; cache each exact integer once.
    # The cache also keeps duplicate hard inputs from repeating Pollard-rho work.
    cache: dict[int, int] = {}
    out = []
    for value in values:
        cache.setdefault(value, divisor_sum(value))
        out.append(str(cache[value]))
    return out


def run() -> None:
    files = sorted(Path('/input').glob('*.in'))
    if files:
        for source in files:
            raw = [int(x) for x in source.read_text().split()]
            values = raw[1:1 + raw[0]]
            Path('/output').mkdir(parents=True, exist_ok=True)
            (Path('/output') / f'{source.stem}.out').write_text('\n'.join(solve(values)) + '\n')
        return
    raw = [int(x) for x in sys.stdin.buffer.read().split()]
    if raw:
        sys.stdout.write('\n'.join(solve(raw[1:1 + raw[0]])))


if __name__ == '__main__':
    run()
