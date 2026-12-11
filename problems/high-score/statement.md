A game has `n` rooms and `m` one-way tunnels. Walking through a tunnel changes your score by some amount `x`, which may be positive or negative. Tunnels can be used any number of times. Your score starts at 0.

Walk from room `1` to room `n`. What is the largest score you can finish with?

**Input**

- The first line contains `n` and `m`. The rooms are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `x`: a tunnel from room `a` to room `b` that adds `x` to your score.

Room `n` can be reached from room `1`.

**Output**

Print the maximum score. If the score can be made arbitrarily large, print `-1`.

**Constraints:**

- 1 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ a, b ≤ n
- -10^9 ≤ x ≤ 10^9
