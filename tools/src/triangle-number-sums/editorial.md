## Approach

Gauss's Eureka theorem says every positive integer is a sum of three triangle numbers, so the answer is 1, 2 or 3. `n` is a triangle number iff `8n + 1` is a perfect square. For two terms, `T(a) + T(b) = n` rearranges to `(a + b + 1)² + (a − b)² = 4n + 1`. Conversely, any way of writing `4n + 1` as a sum of two squares (one odd, one even) gives valid `a ≥ b ≥ 0`, and when `n` is not itself triangular both parts are positive. By the sum of two squares theorem, `4n + 1` is such a sum iff every prime `≡ 3 (mod 4)` divides it to an even power. Trial division by primes up to `√(4·10^12 + 1) ≈ 2·10^6` settles it. Otherwise the answer is 3. (Directly trying every triangle number below `n` also works in a compiled language, about `1.4·10^6` checks per test.)

## Complexity Analysis

- **Time Complexity:** O(√N / log N) per test after an O(√N) sieve, with N = 4·10^12
- **Space Complexity:** O(√N)
