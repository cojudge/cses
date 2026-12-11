There are `n` hotels. Hotel `i` currently has `h[i]` free rooms. Groups of tourists arrive one after another; group `j` needs `r[j]` rooms and all its members must stay in the same hotel.

Each group is assigned to the first (smallest-numbered) hotel that has at least as many free rooms as the group needs. The group's rooms are then taken, reducing that hotel's free rooms. If no hotel can accommodate a group, nothing is assigned to it.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `h[1], ..., h[n]`.
- The third line contains `m` integers `r[1], ..., r[m]`.

**Output**

The hotel assigned to each group, separated by spaces. Print `0` for a group that cannot be assigned.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ h[i], r[i] ≤ 10^9
