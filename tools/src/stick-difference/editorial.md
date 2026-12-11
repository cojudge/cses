## Approach

For pieces confined to a window `[L, R]`, stick `x` can be split into any number of pieces between `ceil(x/R)` and `floor(x/L)` (when that interval is nonempty), so achievable cut totals form the interval `[lo(R), hi(L)]` with `lo` depending only on `R` and `hi` only on `L`; feasibility of width `W` for `k` cuts is: some `R` has `lo(R) <= k <= hi(R - W)`. The function `hi(L)` is a decreasing step function: it is capped at `m` for small `L`, and for larger `L` a priority-queue sweep over stick breakpoints enumerates its segments in total `O((n + m) log n)` time after binary-search pruning. Sweeping `R` similarly (skipping `R < total/(n+m)`, where `lo(R) > m`) enumerates states where `lo` and `Lcap(R) = min_i floor(a_i / ceil(a_i/R))` are constant. For each state, small `k` up to `hi(Lcap)` are answered by the constant width `R - Lcap`, and larger `k` by `min_R R - Lhi(k)` where `Lhi(k)` is the largest `L` with `hi(L) >= k`; both regimes are combined by sweeping states in width/threshold order.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n + m)
