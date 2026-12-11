## Approach

Generate the values one by one and keep the sum of the current window: add the element that enters and subtract the element that leaves (the one `k` positions earlier, so keep the last `k` values). Xor the sum into the answer once the window is full. Window sums reach `10^7 · 10^9`, and `a · x` reaches `10^18` in the generator, so everything must be 64-bit. Remember that `x[1]` itself is not reduced modulo `c`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(k) (the code below simply stores all n values)
