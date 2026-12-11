## Approach

Let `dp[i]` be the longest route ending at mountain `i`. A mountain `a` can glide directly to `i` only if `h[a] > h[i]` and every mountain between them is shorter than `h[i]`. Hence on each side the only possible predecessor of `i` is the nearest mountain that is at least as tall as `i`: anything nearer is shorter than `h[i]`, and anything farther has that nearest taller-or-equal mountain (which is not shorter than `h[i]`) in between. Those two neighbours are found for all mountains with monotone stacks in linear time, and processing the mountains from tallest to shortest guarantees both predecessors already have their `dp` values, giving `dp[i] = 1 + max dp` over the taller of those neighbours (or `1` if there is none).

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting by height, O(n) for the stacks and DP
- **Space Complexity:** O(n)
