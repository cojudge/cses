## Approach

The outcome for heap size `s` depends only on smaller sizes, so compute it bottom-up: size `0` is losing because no move exists, and for `s ≥ 1` the position is winning exactly when removing some allowed `p ≤ s` sticks hands the opponent the losing size `s - p`, and losing when every legal removal hands over a winning size. Filling the table from `1` to `n` therefore classifies every heap size under optimal play.

## Complexity Analysis

- **Time Complexity:** O(nk) worst case for n heap sizes and k moves (the inner search usually stops at the first move to a losing heap)
- **Space Complexity:** O(n)
