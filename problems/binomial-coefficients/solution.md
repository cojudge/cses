## Approach

Precompute factorials modulo the prime `1_000_000_007` up to the largest `a` occurring in any query, and also inverse factorials (the top one via Fermat's little theorem, the rest by walking downwards). Each binomial coefficient is then `fact[a] * invFact[b] * invFact[a-b] mod MOD`, an O(1) lookup per query instead of recomputing factorials.

## Complexity Analysis

- **Time Complexity:** O(maxA + n) for precomputation and all queries
- **Space Complexity:** O(maxA)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    queries = []
    max_a = 0
    idx = 1
    for _ in range(n):
        a = int(data[idx]); b = int(data[idx + 1]); idx += 2
        queries.append((a, b))
        if a > max_a:
            max_a = a

    # Factorials modulo the prime MOD, up to the largest a in the input.
    fact = [1] * (max_a + 1)
    for i in range(2, max_a + 1):
        fact[i] = fact[i - 1] * i % MOD

    # Inverse factorials via Fermat's little theorem: x^(MOD-2) is the
    # modular inverse of x, then walk downwards using fact[i] = i * fact[i-1].
    inv_fact = [1] * (max_a + 1)
    inv_fact[max_a] = pow(fact[max_a], MOD - 2, MOD)
    for i in range(max_a, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    out = []
    for a, b in queries:
        out.append(str(fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
