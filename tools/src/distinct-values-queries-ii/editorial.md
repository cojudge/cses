## Approach

For every position keep `nextSame[i]`, the next position holding the same value (or `n + 1`). The range `[a, b]` contains a repeated value exactly when some `i` in it has `nextSame[i] ≤ b`, so the answer is `YES` iff the minimum of `nextSame[a..b]` exceeds `b`; a segment tree answers this in O(log n). For updates, store for every value the sorted set of its positions. Changing `x[k]` removes `k` from the old value's set (its predecessor must now point to `k`'s old successor) and inserts it into the new value's set (`k` points to its new successor, and the new predecessor points to `k`). That is at most three point updates. Forgetting to repair the old predecessor is the classic bug.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
