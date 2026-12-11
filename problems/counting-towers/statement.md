You are building a tower that is 2 units wide and `n` units tall out of rectangular blocks with integer sizes, with an unlimited supply of blocks. The finished tower must be a solid 2 × n rectangle with no gaps, and blocks may not be cut (a block can be 1 × 1, 1 × 2, 2 × 1, 2 × 3 and so on, and every block must be axis aligned). Two towers are different if their layouts of blocks differ; mirrored or rotated layouts that look different count separately.

For each test, count the possible towers modulo 10^9+7.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains one integer `n`: the height of the tower.

**Output**

For each test print the number of towers modulo 10^9+7.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n ≤ 10^6
