## Approach

The requested numbers `x[i]` must be the degree sequence of a simple graph, and the Havel-Hakimi theorem says such a graph exists exactly when the greedy reduction succeeds: repeatedly take a player with the largest remaining degree and connect them to the players with the largest remaining degrees (decreasing those degrees by one). A max-heap maintains the remaining degrees, and each of the at most `10^5` games (the degree sum is at most `2·10^5`) costs a few heap operations. If the chosen player needs more partners than remain, or the degree sum is odd, or some `x[i] > n-1`, no schedule exists and the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O((n + sum x) log n) for building the heap and processing each game endpoint
- **Space Complexity:** O(n + sum x) for the heap and the output edges
