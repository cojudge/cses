## Approach

For a fixed window, the total cost `Σ|x − t|` is minimised by choosing `t` as a median of the window. With the median `med`, the cost splits into `med·c − s` for the `c` elements of sum `s` that are at most `med`, plus `(windowSum − s) − med·(k − c)` for the rest. Keep the window in two Fenwick trees over compressed values, one for counts and one for sums. Find the `⌈k/2⌉`-th smallest by binary lifting, then read `c` and `s` with a prefix query. Two balanced multisets with running sums work too. Costs reach about `10^5 · 10^9`, so 32-bit integers overflow.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
