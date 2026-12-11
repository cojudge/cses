## Approach

If all characters were different there would be `n!` rearrangements. Rearrangements that only swap identical letters are the same string, so divide `n!` by `cnt[c]!` for every letter `c` occurring `cnt[c]` times. Compute factorials and inverse factorials modulo `1_000_000_007` up to `n` once, then multiply `fact[n]` by the inverse factorial of each letter count.

## Complexity Analysis

- **Time Complexity:** O(n + alphabet) for counting, factorials, and the final product
- **Space Complexity:** O(n)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    s = data[0]
    n = len(s)

    # How often does each letter occur? bytes.count runs in C.
    counts = [s.count(bytes((97 + c,))) for c in range(26)]

    # Factorials up to n, and inverse factorials from Fermat's theorem.
    fact = [1] * (n + 1)
    for i in range(2, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    # Distinct rearrangements: n! / prod_c (count_c!)
    answer = fact[n]
    for c in counts:
        if c:
            answer = answer * inv_fact[c] % MOD
    sys.stdout.write(str(answer) + "\n")


main()
```
