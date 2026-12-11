A network of `n` computers is connected by `n − 1` connections so that every pair of computers can communicate (the network is a tree). Each connection has a transfer speed. The transfer speed `d(a, b)` between two computers is the speed of the slowest connection on the route between them.

Compute the sum of `d(a, b)` over all pairs of computers `a < b`.

**Input**

- The first line contains `n`. The computers are numbered `1, 2, ..., n`.
- Each of the next `n − 1` lines contains three integers `a`, `b`, `x`: a connection between `a` and `b` with speed `x`.

**Output**

Print the sum of transfer speeds.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x ≤ 10^6
