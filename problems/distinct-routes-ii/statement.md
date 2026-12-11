A game has `n` rooms and `m` one-way teleporters. On each of `k` days you start in room `1` and must reach room `n`. Every teleporter can be used at most once during the whole game, and each use costs one coin.

What is the minimum total number of coins needed to play exactly `k` days, and which routes achieve it?

**Input**

- The first line contains `n`, `m` and `k`. The rooms are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from room `a` to room `b`.

No two teleporters have the same start and end rooms.

**Output**

First print the minimum number of coins. Then, for each day, print the number of rooms on that day's route and, on the next line, the rooms in order (starting with `1` and ending with `n`). If there are several answers, print any of them.

If it is impossible to play `k` days, print only `-1`.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ k ≤ n − 1
- 1 ≤ a, b ≤ n
