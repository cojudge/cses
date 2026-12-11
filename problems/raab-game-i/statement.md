Two players each hold the cards `1, 2, ..., n`. The game has `n` rounds. In each round both players reveal one of their remaining cards; whoever shows the higher card scores a point, and nobody scores on a tie. Every card is played exactly once.

Given the final scores `a` (first player) and `b` (second player), construct a game that ends with these scores, or report that none exists. Answer `t` independent tests.

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains three integers `n`, `a` and `b`.

**Output**

For each test, print `YES` followed by two lines: the order in which the first player plays their cards, and the order in which the second player plays theirs. If there are several games, print any of them. If no game is possible, print `NO`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ n ≤ 100
- 0 ≤ a, b ≤ n
