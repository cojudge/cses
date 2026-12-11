## Approach

Maintain a window `[start, i]` that contains no repeated id. For each new song, if its previous occurrence lies inside the window, move `start` to just after that occurrence; then record the new position and update the best length `i - start + 1`. Checking `previous >= start` matters, because stale entries outside the window must not shrink it. Keys can be kept as raw byte strings, since equal numbers have equal text here.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)
