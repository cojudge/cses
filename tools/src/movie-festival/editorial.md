## Approach

Sort the movies by end time and pick greedily: take a movie whenever it starts at or after the end of the last chosen one. Finishing as early as possible leaves the maximum room for later movies, so by an exchange argument no schedule can beat the greedy one. Sorting by start time instead is a classic mistake (one long movie blocks many short ones).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
