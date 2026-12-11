There are `n` cities. You are given `m` requests `(a, b)` meaning that travel from city `a` to city `b` must be possible. You may add one-way flight connections between any ordered pairs of distinct cities. Find the minimum number of flight connections that fulfils all requests. A request from a city to itself needs no flight.

**Input**

- The first line contains `n` and `m`: the number of cities and requests.
- Each of the next `m` lines contains two integers `a` and `b`: a request that there must be a route from `a` to `b`. Every request pair is unique.

**Output**

Print one integer: the minimum number of flight connections.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
