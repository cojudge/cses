## Approach

Precompute divisor counts for every value up to the largest query with a sieve: for each candidate divisor `d`, increment the counter of every multiple of `d`. This costs `maxX * (1 + 1/2 + ... ) = maxX log maxX` operations, easily fast enough for `maxX` up to 10^6, and each query is then answered with a single array lookup. Factoring each query separately would repeat the same work many times.

## Complexity Analysis

- **Time Complexity:** O(M log M) sieve time for maximum query M, plus O(n) to answer queries
- **Space Complexity:** O(M)
