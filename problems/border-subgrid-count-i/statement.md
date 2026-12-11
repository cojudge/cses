You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the square subgrids whose border (the cells on the outermost rows and columns of the square) consists entirely of that letter. The interior of the square may contain anything. A `1 x 1` square's border is its single cell.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of square subgrids whose border is that letter.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
