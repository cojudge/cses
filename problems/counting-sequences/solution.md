## Approach

Count all `k^n` sequences and use inclusion-exclusion over the set of values that do not appear: forcing a specific set of `j` values to be absent leaves `(k-j)^n` sequences, there are `C(k, j)` such sets, and the sign is `(-1)^j`. Summing this over all `j` counts exactly the sequences in which every value `1, ..., k` appears at least once, with binomials obtained from factorials and inverse factorials modulo `1\,000\,000\,007` and each power computed by fast modular exponentiation.

## Complexity Analysis

- **Time Complexity:** O(k log n) for the `k+1` inclusion-exclusion terms
- **Space Complexity:** O(k)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n, k = int(data[0]), int(data[1])

    fact = [1] * (k + 1)
    for i in range(1, k + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (k + 1)
    if k:
        inv_fact[k] = pow(fact[k], MOD - 2, MOD)
        for i in range(k, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

    # Inclusion-exclusion over the set of values absent from the
    # sequence: forcing j specific values to be absent leaves
    # (k-j)^n sequences, with sign (-1)^j and C(k, j) choices.
    answer = 0
    for j in range(k + 1):
        choose = fact[k] * inv_fact[j] % MOD * inv_fact[k - j] % MOD
        term = choose * pow(k - j, n, MOD) % MOD
        if j % 2 == 0:
            answer = (answer + term) % MOD
        else:
            answer = (answer - term) % MOD

    sys.stdout.write(str(answer % MOD) + "\n")


main()
```
