A game has `n` planets and `m` one-way teleporters. Two planets `a` and `b` belong to the same kingdom exactly when you can travel both from `a` to `b` and from `b` to `a`. Determine the kingdom of every planet.

**Input**

- The first line contains `n` and `m`. The planets are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from planet `a` to planet `b`.

**Output**

First print `k`, the number of kingdoms. Then print `n` integers: for each planet, a kingdom label between `1` and `k`. Planets get the same label exactly when they are in the same kingdom. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
