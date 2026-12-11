## Approach

`|x1 − x2| + |y1 − y2|` splits into an x-part and a y-part, and the sum over pairs splits the same way, so solve the one-dimensional problem twice. After sorting the values `v[0] ≤ … ≤ v[n−1]`, each pair contributes `v[j] − v[i]` for `i < j`. So `v[i]` is added `i` times and subtracted `n − 1 − i` times. Equivalently, keep a running prefix sum and add `i·v[i] − (v[0] + … + v[i−1])`. The result can reach about `8·10^19`, which overflows a signed 64-bit integer. Use arbitrary precision (Python integers, `BigInteger`) or a 128-bit integer.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
