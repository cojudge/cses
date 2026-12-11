You are given an `n` by `n` grid of uppercase letters. The letters are the first `k` uppercase letters. A *subgrid* is determined by two distinct rows and two distinct columns; its four corners are the cells at the intersections.

For each letter separately, determine whether there is a subgrid (of height and width at least 2) whose four corners all contain that letter.

**Input**

- The first line contains `n` and `k`.
- Each of the next `n` lines contains a string of length `n`.

**Output**

Print `k` lines: for each of the first `k` letters, `YES` if a valid subgrid has all four corners equal to that letter, otherwise `NO`.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
