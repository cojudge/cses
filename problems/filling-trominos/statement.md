Fill an `n x m` grid with L-trominoes: pieces covering exactly three squares in an L shape (three squares of some `2 x 2` block). Every square must be covered by exactly one tromino. In the output, squares belonging to the same tromino must have the same letter, and squares belonging to different trominoes must have different letters whenever they are adjacent (so the trominoes are exactly the connected components of equal letters). If there are several answers, print any of them.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains `n` and `m`.

**Output**

For each test case print `YES` if a tiling exists, otherwise `NO`. If the answer is `YES`, also print `n` lines of `m` letters `A`–`Z` describing the tiling.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n, m ≤ 100
