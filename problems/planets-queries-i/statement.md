A game has `n` planets, and each planet has a teleporter leading to some planet (possibly itself). Answer `q` queries: if you start on planet `x` and use teleporters `k` times in a row, on which planet do you end?

**Input**

- The first line contains `n` and `q`. The planets are numbered `1, 2, ..., n`.
- The second line contains `n` integers `t[1], ..., t[n]`: the teleporter of planet `i` leads to planet `t[i]`.
- Each of the next `q` lines contains two integers `x` and `k`.

**Output**

For each query print the planet you end on.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i] ≤ n
- 1 ≤ x ≤ n
- 0 ≤ k ≤ 10^9
