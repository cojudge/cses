## Approach

Fix the top and bottom rows of a subgrid: any two columns that are black in both rows form a beautiful subgrid with those rows as its top and bottom. So for each pair of rows, count the columns black in both — call the count `c` — and add `c * (c - 1) / 2` pairs of columns. Storing each row as a bitset makes a row pair cost only `n / 64` AND and popcount operations instead of a column-by-column scan. The answer can reach about 2.5·10^11 for an all-black 3000×3000 grid, so a 64-bit counter is used.

## Complexity Analysis

- **Time Complexity:** O(n^3 / 64)
- **Space Complexity:** O(n^2 / 64)
