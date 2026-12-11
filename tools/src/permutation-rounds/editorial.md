## Approach

Decompose the permutation into cycles. The elements of a cycle of length `L` are back in place exactly after multiples of `L` rounds, so the whole array is sorted again first after `lcm` of all cycle lengths rounds. This LCM can have hundreds of digits (for example, cycles of distinct prime lengths), so it cannot be computed with ordinary `lcm` on 64-bit integers and reduced afterwards. Instead factorise each cycle length (a smallest-prime-factor sieve up to `n` makes this fast), keep the highest exponent of every prime, and multiply the prime powers modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(n log log n)
- **Space Complexity:** O(n)
