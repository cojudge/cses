A game has `n` rooms and `m` one-way tunnels. Room `i` contains `k[i]` coins. You may start in any room, walk through tunnels as long as you like and stop in any room; the coins of a room are collected the first time you enter it. What is the maximum number of coins you can collect?

**Input**

- The first line contains `n` and `m`. The rooms are numbered `1, 2, ..., n`.
- The second line contains `n` integers `k[1], ..., k[n]`.
- Each of the next `m` lines contains two integers `a` and `b`: a tunnel from room `a` to room `b`.

**Output**

Print the maximum number of coins.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ k[i] ≤ 10^9
- 1 ≤ a, b ≤ n
