There are `n` cities and `m` one-way flights. Check whether every city can be reached from every other city using the flights.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

Print `YES` if every city can reach every other city. Otherwise print `NO` and, on the next line, two cities `a` and `b` such that `b` cannot be reached from `a`. If there are several such pairs, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
