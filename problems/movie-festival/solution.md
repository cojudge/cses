## Approach

Sort the movies by end time and pick greedily: take a movie whenever it starts at or after the end of the last chosen one. Finishing as early as possible leaves the maximum room for later movies, so by an exchange argument no schedule can beat the greedy one. Sorting by start time instead is a classic mistake (one long movie blocks many short ones).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    movies = [(int(data[2 + 2 * i]), int(data[1 + 2 * i])) for i in range(n)]  # (end, start)
    movies.sort()

    watched = 0
    free_at = 0
    for end, start in movies:
        if start >= free_at:        # fits after the previously chosen movie
            watched += 1
            free_at = end
    print(watched)


main()
```
