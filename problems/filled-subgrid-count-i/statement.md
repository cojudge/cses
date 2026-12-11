You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the square subgrids (of any size) whose cells all contain that letter.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of monochromatic square subgrids of that letter.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
