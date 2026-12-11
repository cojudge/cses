## Approach

Trial division up to `sqrt(n)` would need a million divisions per candidate near `10^12`, so test primality with deterministic Miller-Rabin instead: write `m - 1 = d * 2^s` with `d` odd and check the strong probable-prime condition for the first twelve prime bases. That base set is exact for all numbers below `318,665,857,834,031,151,167,461`, far beyond anything reachable here, and Python's three-argument `pow` performs each modular exponentiation in C. Starting from `n + 1` and stepping over even candidates (above `2`), the first prime found is the answer, since prime gaps near `10^12` are only a few hundred.

## Complexity Analysis

- **Time Complexity:** O(g log^3 n) modular multiplications per test case, where g is the (small) prime gap searched
- **Space Complexity:** O(1)

## Implementation

```python
import sys

# Bases whose Miller-Rabin test is deterministic (exact, not
# probabilistic) for every integer below 3.18e23, far beyond the
# candidates that can occur here (n up to 10^12 plus a prime gap).
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(m):
    if m < 2:
        return False
    for p in BASES:
        if m % p == 0:
            return m == p
    # Write m - 1 = d * 2^s with d odd.
    d = m - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for tok in data[1:t + 1]:
        candidate = int(tok) + 1
        if candidate > 2 and candidate % 2 == 0:
            candidate += 1  # even numbers above 2 are composite
        while not is_prime(candidate):
            candidate += 2
        out.append(str(candidate))
    sys.stdout.write("\n".join(out) + "\n")


main()
```
