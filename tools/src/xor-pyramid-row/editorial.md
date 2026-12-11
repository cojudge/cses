## Approach

Going up `d` rows turns a row `r` into the row whose `t`-th value is the xor of `r[t + i]` over all `i` with `C(d, i)` odd. When `d = 2^b`, Lucas's theorem says only `i = 0` and `i = 2^b` qualify, so a jump of `2^b` rows is just `r'[t] = r[t] xor r[t + 2^b]`, computed in linear time. Climbing `d` rows and then `e` rows equals climbing `d + e` rows, so write the distance `n − k` in binary and apply one such jump per set bit. After that the row has length `k` and is the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
