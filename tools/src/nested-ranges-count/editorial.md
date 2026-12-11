## Approach

Sort ranges by start ascending, ties by end descending. Scanning from the right, every range already seen has start at least ours (and for equal starts a smaller end), so the ranges we contain are exactly those seen with end at most ours: a Fenwick tree over compressed ends answers this prefix count. Scanning from the left, every seen range has start at most ours, so the ranges containing us are those seen with end at least ours, i.e. `seen - (count with end < ours)`. The tie rule on equal starts makes both scans correct.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
