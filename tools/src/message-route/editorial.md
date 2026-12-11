## Approach

All connections cost the same, so a breadth-first search from computer `1` visits computers in order of their distance and gives shortest routes. Record for every computer the one that discovered it; if `n` was reached, follow these parents from `n` back to `1` and reverse the list. The answer `k` is the number of computers on that route, which is the distance plus one.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
