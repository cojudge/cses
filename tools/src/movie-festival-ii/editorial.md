## Approach

Sort movies by end time and handle them greedily, as in the single-viewer problem. Keep a multiset of the times at which the `k` members become free. For a movie `[start, end]`, pick the member who became free latest but not after `start` (`upper_bound(start)` minus one): they are the least useful for any later movie, so using them wastes nothing. If no member is free by `start`, skip the movie. Choosing the member who was free the longest (a min-heap) is a common but wrong greedy.

## Complexity Analysis

- **Time Complexity:** O(n log n + k log k)
- **Space Complexity:** O(n + k)
