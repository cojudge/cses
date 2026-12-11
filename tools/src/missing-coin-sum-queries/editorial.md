## Approach

For a fixed set of coins, sort them: if every sum `0..s` is payable and the next coin `c` satisfies `c ≤ s + 1`, then every sum `0..s + c` is payable; otherwise `s + 1` is the answer. Doing this per query costs O(n log n). Group the coins by bit length (group `g` holds values in `[2^g, 2^(g+1))`) and process groups in increasing order. If the smallest coin `m` of group `g` in the range satisfies `m ≤ s + 1`, then `s ≥ 2^g − 1`. After adding `m`, `s ≥ 2^(g+1) − 1`, so every other coin of the group (each below `2^(g+1)`) can also be added, and the whole group's sum is added at once. If `m > s + 1`, all remaining coins are too large and the answer is `s + 1`. Each query therefore needs, for 30 groups, a range minimum and a range sum over that group's coins inside `[a, b]`. Keep each group's coin positions sorted with prefix sums and a minimum structure.

## Complexity Analysis

- **Time Complexity:** O(n log n + q · 30 · log n)
- **Space Complexity:** O(n)
