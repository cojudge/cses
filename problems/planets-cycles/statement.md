A game has `n` planets, and each planet has a teleporter leading to some planet (possibly itself). You start on a planet and keep teleporting until you arrive at a planet you have already visited.

For every starting planet, find how many teleports you make.

**Input**

- The first line contains `n`. The planets are numbered `1, 2, ..., n`.
- The second line contains `n` integers `t[1], ..., t[n]`: the teleporter of planet `i` leads to planet `t[i]`.

**Output**

Print `n` integers: the answer for starting planets `1, 2, ..., n`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ t[i] ≤ n
