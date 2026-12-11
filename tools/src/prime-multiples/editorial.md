## Approach

For a nonempty subset `S` of the primes, exactly `floor(n / prod(S))` integers up to `n` are divisible by every prime in `S`. Inclusion-exclusion over all subsets therefore counts the integers divisible by at least one prime: subsets of odd size add their term, even-sized subsets subtract it. Sorting the primes and checking `product > n / p` before multiplying prunes every subset whose product exceeds `n`, so no intermediate product can overflow 64 bits and the huge majority of the `2^k` subsets (for large primes) are never visited.

## Complexity Analysis

- **Time Complexity:** O(number of subsets whose product is at most n), at most O(2^k) for k ≤ 20
- **Space Complexity:** O(k) recursion depth
