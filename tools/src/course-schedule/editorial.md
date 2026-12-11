## Approach

The requirements form a directed graph and we need a topological order. Kahn's algorithm counts the unfinished prerequisites of every course, starts with all courses that have none, and each time a course is taken decrements the counters of the courses that depend on it, enqueueing those that reach zero. The order in which courses leave the queue is valid. If fewer than `n` courses are ever taken, the remaining ones lie on or depend on a cycle, so the answer is `IMPOSSIBLE`. A requirement `a → a` is a cycle by itself.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
