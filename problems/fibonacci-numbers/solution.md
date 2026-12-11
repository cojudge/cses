## Approach

Iterating the recurrence `n` times is impossible for `n` up to 10^18, so use fast doubling. From the pair `(F[k], F[k+1])` the identities `F[2k] = F[k] * (2*F[k+1] - F[k])` and `F[2k+1] = F[k]^2 + F[k+1]^2` give the pair for `2k`, and one extra addition gives `2k+1`. Scanning the bits of `n` from the most significant bit therefore reaches `(F[n], F[n+1])` in O(log n) modular multiplications, all operations reduced modulo `1_000_000_007`.

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # Fast doubling, scanning the bits of n from most to least significant.
    # Invariant: (a, b) = (F[k], F[k+1]) for the prefix k built so far.
    a, b = 0, 1  # (F[0], F[1])
    for bit in bin(n)[2:]:
        # Double k -> 2k using
        #   F[2k]   = F[k] * (2*F[k+1] - F[k])
        #   F[2k+1] = F[k]^2 + F[k+1]^2
        c = a * ((2 * b - a) % MOD) % MOD
        d = (a * a + b * b) % MOD
        if bit == "0":
            a, b = c, d
        else:
            # Advance to 2k+1: (F[2k+1], F[2k+2]) and F[2k+2] = F[2k] + F[2k+1].
            a, b = d, (c + d) % MOD
    sys.stdout.write(str(a) + "\n")


main()
```
