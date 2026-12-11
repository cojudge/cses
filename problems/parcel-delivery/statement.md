There are `n` cities and `m` one-way routes. A route from city `a` to city `b` can carry at most `r` parcels, and carrying one parcel along it costs `c`. You must send `k` parcels from city `1` to city `n`; parcels may travel along different paths.

What is the minimum total cost?

**Input**

- The first line contains `n`, `m` and `k`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains four integers `a`, `b`, `r`, `c`: a route from `a` to `b` with capacity `r` and cost `c` per parcel.

**Output**

Print the minimum total cost, or `-1` if `k` parcels cannot be delivered.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ k ≤ 100
- 1 ≤ a, b ≤ n
- 1 ≤ r, c ≤ 1000
