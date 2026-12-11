## Approach

A balanced sequence must have even length `2k` with `k` opening and `k` closing brackets. Choosing the positions of the opening brackets gives `C(2k, k)` sequences, but only a fraction `1/(k+1)` of them never dip below zero in any prefix (the ballot / Catalan's triangle argument). So the answer is the Catalan number `C(2k, k)/(k+1)`, evaluated modulo `1_000_000_007` with precomputed factorials, inverse factorials, and one Fermat inverse. Odd lengths answer `0`.

## Complexity Analysis

- **Time Complexity:** O(n) for factorials up to n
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
    if n % 2 == 1:
        # A balanced sequence needs equally many '(' and ')', so odd
        # lengths are impossible.
        sys.stdout.write("0\n")
        return
    k = n // 2

    # Factorials and inverse factorials up to n modulo MOD.
    fact = [1] * (n + 1)
    for i in range(2, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    # Catalan number C_n = C(2k, k) / (k+1), with k+1 inverted via Fermat.
    answer = fact[n] * inv_fact[k] % MOD * inv_fact[k] % MOD
    answer = answer * pow(k + 1, MOD - 2, MOD) % MOD
    sys.stdout.write(str(answer) + "\n")


main()
```
