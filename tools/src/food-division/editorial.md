## Approach

Let `d[i] = a[i] - b[i]` be child `i`'s surplus (negative means the child still needs food), whose total is zero. Let `C` be the net flow of food across the edge from child `n` to child `1`. Conservation at each child then forces the net flow across the edge after child `i` to be `C` plus the prefix sum of `d` up to `i`, and the total number of steps equals the sum of absolute values of these flows (each unit crossing an edge is one step). Minimising that sum over the integer `C` is achieved by choosing `-C` as a median of the prefix sums, giving the sum of absolute deviations from the median.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting the prefix sums
- **Space Complexity:** O(n)
