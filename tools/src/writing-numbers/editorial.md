## Approach

The last writable number `m` is the largest integer such that every digit `0`–`9` occurs at most `n` times in the writing of `1..m`. It is at most `10n`, since numbers ending in digit `1` alone press key `1` at least once every ten numbers. Occurrences of one digit in `1..m` are counted position by position: for each decimal place, split `m` into higher part, current digit and lower part, and add the full cycles of the place plus the partial cycle, with the usual special case that leading zeros are never written for digit `0`. Feasibility is monotone in `m`, so binary search over `[0, 10n]` finds the threshold; arbitrary-precision integers handle the `10n` bound at `n = 10^18`.

## Complexity Analysis

- **Time Complexity:** O(log(n) · digits^2) — about 64 feasibility checks, each counting 10 digits over at most 19 positions
- **Space Complexity:** O(1)
