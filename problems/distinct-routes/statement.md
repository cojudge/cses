A game has `n` rooms and `m` one-way teleporters. Every day you start in room `1` and must reach room `n`. Each teleporter can be used at most once during the whole game. How many days can you play, and which routes should you take?

**Input**

- The first line contains `n` and `m`. The rooms are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from room `a` to room `b`.

No two teleporters have the same start and end rooms.

**Output**

First print `k`, the maximum number of days. Then, for each day, print the number of rooms on that day's route and, on the next line, the rooms in order (starting with `1` and ending with `n`). If there are several answers, print any of them.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ a, b ≤ n
