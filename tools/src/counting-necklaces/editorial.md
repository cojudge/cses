## Approach

By Burnside's lemma, the number of distinct necklaces is the average number of colourings fixed by each of the `n` rotations. Rotating by `i` positions splits the pearls into `gcd(i, n)` cycles, and a colouring is fixed exactly when every cycle is single-coloured, giving `m^gcd(i, n)` fixed colourings. Grouping the rotations by `d = n / gcd(i, n)` (there are `φ(d)` of each), the sum is `Σ_{d | n} φ(d) · m^{n/d}`. Divide by `n` with the modular inverse `n^(p−2)`, since `10^9+7` is prime and larger than `n`. Plain integer division of the reduced sum is wrong.

## Complexity Analysis

- **Time Complexity:** O(n log log n) for the totient sieve, plus O(√n log n) for the divisor sum
- **Space Complexity:** O(n)
