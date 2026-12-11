## Approach

Filling, emptying, and pouring only ever move multiples of `gcd(a, b)` of water, so a reachable amount in container A must be such a multiple and at most `a`. Conversely, Bézout's identity expresses `gcd(a, b)` as an integer combination of `a` and `b`, and the standard pouring routine realizes every multiple of the gcd up to the capacity of A, so both conditions together are also sufficient.

## Complexity Analysis

- **Time Complexity:** O(log min(a, b)) per test case for the gcd
- **Space Complexity:** O(1)
