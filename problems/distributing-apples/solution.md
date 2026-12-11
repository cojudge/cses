## Approach

A distribution is a sequence of `n` nonnegative counts summing to `m`. By the stars-and-bars argument, such a sequence is determined by choosing which of the `n+m-1` positions (apples plus separators between children) hold the `m` apples, giving `C(n+m-1, m)` distributions. Evaluate this binomial coefficient modulo `1_000_000_007` from factorials and Fermat inverses of the denominator factorials.

## Complexity Analysis

- **Time Complexity:** O(n + m) for the three factorial loops
- **Space Complexity:** O(1)

## Implementation

```python
import sys

MOD = 1_000_000_007


def factorial_mod(k):
    result = 1
    for i in range(2, k + 1):
        result = result * i % MOD
    return result


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0]); m = int(data[1])

    # Stars and bars: a distribution is determined by the positions of
    # m identical apples among n-1 separators, i.e. C(n+m-1, m) ways.
    # Compute the three factorials directly and invert the denominators
    # with Fermat's little theorem (two fast built-in exponentiations).
    total = n + m - 1
    answer = factorial_mod(total)
    answer = answer * pow(factorial_mod(m), MOD - 2, MOD) % MOD
    answer = answer * pow(factorial_mod(n - 1), MOD - 2, MOD) % MOD
    sys.stdout.write(str(answer) + "\n")


main()
```
