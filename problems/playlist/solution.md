## Approach

Maintain a window `[start, i]` that contains no repeated id. For each new song, if its previous occurrence lies inside the window, move `start` to just after that occurrence; then record the new position and update the best length `i - start + 1`. Checking `previous >= start` matters, because stale entries outside the window must not shrink it. Keys can be kept as raw byte strings, since equal numbers have equal text here.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    last_seen = {}                # song id -> index of its latest occurrence
    window_start = 0
    best = 0
    for i in range(n):
        song = data[1 + i]
        previous = last_seen.get(song)
        if previous is not None and previous >= window_start:
            window_start = previous + 1       # drop everything up to the earlier copy
        last_seen[song] = i
        best = max(best, i - window_start + 1)
    print(best)


main()
```
