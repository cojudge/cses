There are `2n` boxes in a line. Exactly two adjacent boxes are empty, and every other box contains a letter `A` or `B`, with each letter appearing exactly `n - 1` times. In one turn, choose any two adjacent boxes that both contain letters and move those two letters into the two (adjacent) empty boxes, preserving their order; the boxes they came from become empty. Goal: reach a position where all `A`s appear before all `B`s (the empty boxes may be anywhere). It is guaranteed that a solution with at most `10n` turns exists whenever any solution exists.

**Input**

- The first line contains `n`.
- The second line contains a string of length `2n` over `A`, `B`, `.` (exactly two adjacent dots).

**Output**

If unsolvable, print only `-1`. Otherwise print `k`, the number of turns (`k <= 1000`), followed by `k` lines, each giving the whole string after that turn. Any valid sequence may be printed.

**Constraints:**

- 1 ≤ n ≤ 100
