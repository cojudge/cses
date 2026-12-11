Syrjälä's network is a tree with `n` computers and `n - 1` connections: every connection is a bridge, so if any single connection breaks, the network splits. Add the minimum possible number of new connections (between any pairs of computers) so that the network remains connected even if any single connection breaks — equivalently, the resulting network has no bridges.

**Input**

- The first line contains `n`.
- Each of the next `n - 1` lines contains two integers `a b`: a connection between computers `a` and `b`. The connections form a tree.

**Output**

First print `k`, the minimum number of new connections. Then print `k` lines, each with two integers `a b` describing a new connection. Any valid minimum solution may be printed.

**Constraints:**

- 3 ≤ n ≤ 10^5
- 1 ≤ a, b ≤ n
