Consider a subtraction game on a heap of sticks: on a move, a player removes exactly `p` sticks for some allowed move size `p` from the set `P`, and the two players alternate. The player who removes the last stick wins. For each heap size `s = 1, 2, ..., n`, determine whether the player to move wins (`W`) or loses (`L`) under optimal play.

**Input**

- The first line contains integers `n` and `k`: the largest heap size to classify and the number of allowed moves.
- The second line contains `k` distinct integers `p[1], ..., p[k]`, the allowed removals. One of them is `1`.

**Output**

A string of `n` characters: the `s`-th character is `W` if heap size `s` is winning for the player to move, and `L` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^6
- 1 ≤ k ≤ 100
- 1 ≤ p[i] ≤ n
- all `p[i]` are distinct, and one of them equals `1`
