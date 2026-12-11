## Approach

Apply inclusion-exclusion over the adjacencies `{i, i+1}` that appear as neighbours in the permutation. Forcing a specific set of `k` adjacencies glues the values into `n-k` blocks; if the forced adjacencies form `t` blocks, there are `C(k-1, t-1) * C(n-k, t)` such sets (choose the block lengths and place the blocks with at least one unforced adjacency between them), each non-singleton block — an interval of consecutive values — can appear in increasing or decreasing order (`2^t` orientations), and the blocks permute in `(n-k)!` ways. Summing with sign `(-1)^k` over all `k` and `t`, with factorials and inverse factorials for the binomials, gives the count of permutations with no bad adjacency.

## Complexity Analysis

- **Time Complexity:** O(n^2) for the double sum (each term O(1) via factorials)
- **Space Complexity:** O(n)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    if n:
        inv_fact[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

    def choose(nn, kk):
        if kk < 0 or kk > nn:
            return 0
        return fact[nn] * inv_fact[kk] % MOD * inv_fact[nn - kk] % MOD

    pow2 = [1] * (n + 1)
    for i in range(1, n + 1):
        pow2[i] = pow2[i - 1] * 2 % MOD

    # Inclusion-exclusion: force a set of k adjacencies |i, i+1| to
    # appear as neighbours in the permutation. Such a set forming t
    # blocks (runs of consecutive forced adjacencies) can be chosen in
    # C(k-1, t-1) * C(n-k, t) ways; each non-singleton block (an interval
    # of consecutive values) can run in increasing or decreasing order
    # (2^t orientations), and the resulting n-k blocks permute freely.
    answer = 0
    for k in range(n):
        if k == 0:
            ways = 1
        else:
            ways = 0
            for t in range(1, min(k, n - k) + 1):
                ways = (ways + choose(k - 1, t - 1) * choose(n - k, t) % MOD * pow2[t]) % MOD
        term = fact[n - k] * ways % MOD
        if k % 2 == 0:
            answer = (answer + term) % MOD
        else:
            answer = (answer - term) % MOD

    sys.stdout.write(str(answer % MOD) + "\n")


main()
```
