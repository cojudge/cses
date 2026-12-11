There are `n` cities and `m` roads between them, and the road network is connected: there is a route between any two cities. A road is called *necessary* if removing it disconnects some pair of cities — equivalently, the road is a bridge of the network.

Find all necessary roads.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`. There is at most one road between any pair of cities, and no road connects a city to itself.

**Output**

First print `k`, the number of necessary roads. Then print `k` lines, each with two cities `a` and `b` joined by a necessary road. The roads may be printed in any order, and each road's endpoints may be given in either order.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
