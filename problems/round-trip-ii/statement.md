A country has `n` cities and `m` one-way flights. Plan a round trip that starts in some city, flies through at least one other city and returns to the start, using only flights in their given direction. All cities on the trip except the repeated start/end city must be distinct.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

Every flight goes between two different cities.

**Output**

Print `k`, the number of cities on the trip counting the start city twice, followed by the `k` cities in the order they are visited. If there are several answers, print any of them.

If no round trip exists, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
