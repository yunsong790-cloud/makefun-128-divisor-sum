# 128 Big Numbers Divisor Sum

A deterministic Python 3.13 solution for the make.fun competition `u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063`.

`main.py` reads `N` followed by `N` integers and prints the sum of positive divisors for each integer. It uses deterministic Miller–Rabin primality testing and Pollard's rho factorization for the full 62-bit input range, with only the Python standard library.

## Local test

```sh
python3 main.py < sample.in
```
