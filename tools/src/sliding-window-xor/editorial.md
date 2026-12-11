## Approach

Since `v ⊕ v = 0`, the xor of a window can be updated in constant time: xor in the entering element and xor out the element leaving the window (xor it in again). Combine each full window's xor into the answer. The only traps are the generator: compute `a · x + b` in 64-bit arithmetic (it reaches about `10^18`) and do not reduce `x[1]` modulo `c`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) for the stored values (O(k) is possible)
