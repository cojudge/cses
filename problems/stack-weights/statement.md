There are `n` coins with distinct weights, where coin `i` is heavier than coin `i-1` (for `i > 1`), but the exact weights are unknown (only that they are positive and strictly increasing with the coin number). Coins are moved one by one onto two stacks (left and right), each coin moved exactly once, in the given order. After each move, determine whether the left stack is certainly heavier (`>`), the right stack is certainly heavier (`<`), or whether either outcome is possible consistent with the ordering (`?`).

**Input**

- The first line contains `n`.
- Then there are `n` lines, each with `c s`: move coin `c` to stack `s` (`1` = left, `2` = right). Each coin is moved exactly once.

**Output**

After each move, print one character on its own line: `>` if the left stack is certainly heavier, `<` if the right stack is certainly heavier, and `?` otherwise.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
