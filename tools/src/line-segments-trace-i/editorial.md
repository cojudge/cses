## Approach

Each segment spans the whole range `[0, m]` with integer slope `s = (y2 − y1) / m`, so it is the line `y = y1 + s·x`, and we need the upper envelope of `n` lines at the integer points `0..m`. Sort the lines by slope and keep only the highest intercept for each slope. Then build the upper hull with a stack: the middle line of three consecutive lines is useless if the first and third intersect no further right than the first and second. Compare the intersection points by cross-multiplying, so everything stays in exact integers. Finally walk `x = 0, 1, …, m` with a pointer that moves forward whenever the next hull line is at least as high. Values stay below `10^9 + 10^9·m`, well inside 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n + m)
- **Space Complexity:** O(n + m)
