There are `n` players, numbered `1, ..., n`. Player `i` wants to play exactly `x[i]` games, and each pair of players can play at most one game (no player plays against themselves). Determine a set of games meeting everyone's request exactly, if one exists. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

First print `k`, the number of games. Then print `k` lines, each with two player numbers forming a game. If no such set of games exists, print `IMPOSSIBLE` instead.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ x[i] (a value larger than `n-1` simply makes the task impossible)
- the sum of all `x[i]` is at most 2·10^5
