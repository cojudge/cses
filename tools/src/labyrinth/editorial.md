## Approach

Breadth-first search from `A` reaches cells in increasing distance, so the first time `B` is dequeued or discovered its distance is the shortest. For every cell, remember the move (`U`, `D`, `L`, `R`) that first reached it; after the search, start at `B` and repeatedly undo the stored move until you are back at `A`, then reverse the collected letters. Rebuilding by stored moves avoids keeping whole paths in the queue.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n·m)
