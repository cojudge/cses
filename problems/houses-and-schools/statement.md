There are `n` houses on a street, numbered `1, 2, ..., n`. The distance between houses `a` and `b` is `|a - b|`. House `i` has `c[i]` children living in it.

Build `k` schools, each placed in some house. Every child walks to the nearest school. Find the minimum possible total walking distance (summed over all children) over all choices of the `k` school houses.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `c1, ..., cn`.

**Output**

Print the minimum total walking distance.

**Constraints:**

- 1 ≤ k ≤ n ≤ 3000
- 1 ≤ ci ≤ 10^9
