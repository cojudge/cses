Two players play a game on a list of `n` integers. They alternate turns, starting with player 1. On a turn the player removes either the first or the last number of the list and adds it to their own score. The game ends when the list is empty. Both players play optimally, each trying to maximize their own total.

Find the maximum score player 1 can guarantee.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Player 1's score under optimal play.

**Constraints:**

- 1 ≤ n ≤ 5000
- -10^9 ≤ x[i] ≤ 10^9
