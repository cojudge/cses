You are given a binary string of length `n`. For every distance `k` from `1` to `n - 1`, count the pairs of positions `(i, j)` with `i - j = k` such that both positions contain `1`. Positions are counted with the larger index first, so each unordered pair of `1`s at distance `k` contributes exactly one to the answer for that `k`.

**Input**

- The only input line contains a binary string of length `n` consisting of characters `0` and `1`.

**Output**

Print `n - 1` integers: for every distance `k = 1, ..., n - 1` in order, the number of pairs at that distance.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
