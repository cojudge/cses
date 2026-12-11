## Approach

Let `ways[v]` be the number of valid prefixes ending with value `v`. For the first position it is 1 for every allowed value (all of 1..m if unknown, only the given value otherwise). Each next position takes `ways'[v] = ways[v-1] + ways[v] + ways[v+1]` if `v` is allowed there, and 0 otherwise. The answer is the sum over all `v` of the last row, modulo 10^9+7. Index 0 and m+1 are padding that stay 0.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(m)
