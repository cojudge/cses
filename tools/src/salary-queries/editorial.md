## Approach

Compress all values that can ever be a salary (the initial salaries and every update target) into ranks `1..m`. A Fenwick tree over these ranks stores how many employees currently have each salary. Changing a salary moves one count between two ranks; counting salaries in `[a, b]` binary-searches the ranks of the interval ends in the compressed coordinates and subtracts two Fenwick prefix sums.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n + q)
