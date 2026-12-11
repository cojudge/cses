On an `n x n` grid, move from the top-left square `(1, 1)` to the bottom-right square `(n, n)` by steps right or down, never stepping on a trap square. There are `m` traps, none on the start or target square. Count the paths modulo `1\,000\,000\,007`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains `y x`, the row and column of a trap.

**Output**

Print the number of paths modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ n ≤ 10^6
- 1 ≤ m ≤ 1000
- 1 ≤ y, x ≤ n
- no trap lies on `(1, 1)` or `(n, n)`, and each square has at most one trap
