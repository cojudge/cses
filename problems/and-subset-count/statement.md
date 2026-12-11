You are given an array of `n` integers. For every `k = 0, 1, ..., n`, count the non-empty subsets of the array (subsets of positions, so equal values are distinguished) whose bitwise and equals `k`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`.

**Output**

`n + 1` integers: the counts for `k = 0, 1, ..., n`, each modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a[i] ≤ n
