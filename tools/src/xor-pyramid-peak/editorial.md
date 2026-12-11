## Approach

Expanding the pyramid, the top equals the sum over `i` of `C(n−1, i) · a[i]` (0-indexed), taken over xor. Since `x xor x = 0`, only the parity of each binomial coefficient matters. By Lucas's theorem `C(m, i)` is odd exactly when every set bit of `i` is also set in `m`, i.e. `i & m == i`. So the answer is the xor of all `a[i]` with `i & (n−1) == i`; no simulation of the `O(n²)` pyramid is needed.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
