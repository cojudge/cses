## Approach

Duplicate the array and build prefix sums over the `2n` elements. Since all values are positive, a two-pointer sweep gives for every start `i` the farthest exclusive end `nxt[i]` whose segment sum is at most `k`. For a fixed starting point, greedily taking the longest possible segments is optimal, and binary lifting over the `nxt` jumps counts those segments needed to cover `n` consecutive elements in O(log n) per start. Trying every start in `0..n-1` (every segment boundary of an optimal circular division can be rotated to a start) and taking the minimum gives the answer. The guarantee that each value is at most `k` ensures each jump advances at least one position.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the two-pointer sweep, binary-lifting table, and all start queries
- **Space Complexity:** O(n log n)
