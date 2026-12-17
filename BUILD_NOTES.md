# Build notes

The submitted `main.py` is readable UTF-8 Python source, as required by the competition. It uses deterministic Miller–Rabin bases valid below 2^64 and Pollard rho factorization.

The program supports make.fun's `/input/*.in` to `/output/*.out` protocol and keeps a stdin/stdout fallback for local tests. Duplicate inputs are cached so repeated hard values are factored once.

Validation completed: compilation, exhaustive values 2 through 999, the published boundary cases, and a clean Git commit pushed to the public repository.
