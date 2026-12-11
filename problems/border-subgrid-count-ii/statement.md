You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the rectangular subgrids (of any positive height and width) whose border (the cells on the outermost rows and columns of the rectangle) consists entirely of that letter. The interior may contain anything. A rectangle of height `1` or width `1` has its whole cells as its border.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of rectangular subgrids whose border is that letter.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ k ≤ 26
