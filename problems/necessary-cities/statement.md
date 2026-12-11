There are `n` cities and `m` roads between them, and the road network is connected: there is a route between any two cities. A city is called *necessary* if removing that city (and its roads) disconnects some pair of other cities — equivalently, the city is a cut vertex (articulation point) of the network.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`. There is at most one road between any pair of cities, and no road connects a city to itself.

**Output**

First print `k`, the number of necessary cities. Then print the `k` necessary cities separated by spaces. They may be printed in any order.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
