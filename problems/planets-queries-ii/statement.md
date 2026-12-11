A game has `n` planets, and each planet has a teleporter leading to some planet (possibly itself). Answer `q` queries: you are on planet `a` and want to reach planet `b`. What is the minimum number of teleports needed?

**Input**

- The first line contains `n` and `q`. The planets are numbered `1, 2, ..., n`.
- The second line contains `n` integers `t[1], ..., t[n]`: the teleporter of planet `i` leads to planet `t[i]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query print the minimum number of teleports, or `-1` if `b` cannot be reached from `a`.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i] ≤ n
- 1 ≤ a, b ≤ n
