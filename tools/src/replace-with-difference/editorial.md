## Approach

The final value always has the same parity as the total sum (replacing `a, b` by `|a - b|` preserves the sum modulo 2 up to sign), and `0` is attainable exactly when the numbers can be signed `+`/`-` to sum to zero — equivalently, when some subset sums to half the total (checked with a subset-sum DP, n ≤ 1000 and values ≤ 1000). Given such a signing, maintain piles with signed values whose absolute values are the actual numbers present. Merging two piles of opposite signs yields their signed sum, and merging equal signs yields their signed difference; in both cases the resulting unsigned value equals `|a - b|` of the two pile values, as required. Preferring opposite-sign merges (largest resulting magnitude first) keeps the invariant and ends at a single pile of signed value zero, i.e. the number `0`, exactly when a signing exists.

## Complexity Analysis

- **Time Complexity:** O(n · sum) for the subset-sum DP, plus O(n^2 · n) for the naive pile-merging scans
- **Space Complexity:** O(sum)
