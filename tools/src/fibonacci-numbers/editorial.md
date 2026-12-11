## Approach

Iterating the recurrence `n` times is impossible for `n` up to 10^18, so use fast doubling. From the pair `(F[k], F[k+1])` the identities `F[2k] = F[k] * (2*F[k+1] - F[k])` and `F[2k+1] = F[k]^2 + F[k+1]^2` give the pair for `2k`, and one extra addition gives `2k+1`. Scanning the bits of `n` from the most significant bit therefore reaches `(F[n], F[n+1])` in O(log n) modular multiplications, all operations reduced modulo `1_000_000_007`.

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)
