A game has `n` levels joined by `m` one-way teleporters, and the teleporters contain no directed cycle. You start at level `1` and win when you reach level `n`. In how many different ways (sequences of teleporters) can you get from level `1` to level `n`?

**Input**

- The first line contains `n` and `m`. The levels are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from level `a` to level `b`.

**Output**

Print the number of ways modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
