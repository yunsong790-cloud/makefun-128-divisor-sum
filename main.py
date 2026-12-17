#!/usr/bin/env python3
"""Sum of positive divisors for up to 128 62-bit integers."""
import math
import sys
from pathlib import Path

# These bases decide primality for every unsigned integer below 2**64.
_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while not d & 1:
        s += 1
        d >>= 1
    for a in _MR_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    # Deterministic sequence of polynomials and starts: no random output.
    for c in range(1, 128):
        x = 2 + c
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    # This path is practically unreachable for the stated range, but retry
    # with a different deterministic family if a cycle degenerates.
    c = 129
    while True:
        x, y, d = 2, 2, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


def factor(n: int, out: list[int]) -> None:
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = pollard_rho(n)
    factor(d, out)
    factor(n // d, out)


def divisor_sum(n: int) -> int:
    factors: list[int] = []
    factor(n, factors)
    factors.sort()
    total = 1
    i = 0
    while i < len(factors):
        p = factors[i]
        power = 1
        while i < len(factors) and factors[i] == p:
            power *= p
            i += 1
        total *= (power * p - 1) // (p - 1)
    return total


def main() -> None:
    inputs = sorted(Path('/input').glob('*.in'))
    if inputs:
        for source in inputs:
            data = [int(x) for x in source.read_text().split()]
            values = data[1:1 + data[0]]
            Path('/output').mkdir(parents=True, exist_ok=True)
            (Path('/output') / (source.stem + '.out')).write_text(
                "\n".join(str(divisor_sum(x)) for x in values) + "\n"
            )
        return
    data = sys.stdin.buffer.read().split()
    if data:
        count = int(data[0])
        nums = (int(x) for x in data[1:1 + count])
        sys.stdout.write("\n".join(str(divisor_sum(x)) for x in nums))


if __name__ == "__main__":
    main()
