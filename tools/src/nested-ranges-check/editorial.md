## Approach

Sort the ranges by start ascending and, for equal starts, by end descending. In this order every earlier range has a start no larger than the current one, so it contains the current range exactly when its end is at least ours; a running maximum of ends decides "is contained". Symmetrically, every later range has a start no smaller, so the current range contains one of them exactly when the smallest later end is at most ours; a running minimum from the right decides "contains". The tie rule on equal starts is what makes both cases work.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
