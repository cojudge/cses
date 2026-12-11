Two players each have cards numbered `1, ..., n`. The game lasts `n` turns; on each turn both players play one remaining card, the player who played the higher card scores a point, and equal cards score nothing. Given `n` and the final scores `a` (first player) and `b` (second player), count the number of possible games (sequences of turns) with that outcome, modulo `1\,000\,000\,007`.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains `n`, `a` and `b`.

**Output**

For each test case print the count modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ n ≤ 5000
- 0 ≤ a, b ≤ n
