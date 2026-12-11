You are given two permutations `a` and `b` of `1, ..., n` with `a[i] != b[i]` for every position `i`. Create a third permutation `c` of `1, ..., n` such that `c[i] != a[i]` and `c[i] != b[i]` for every position `i`. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]`.

**Output**

Print `n` integers `c[1], ..., c[n]`, or `IMPOSSIBLE` if no such permutation exists.

**Constraints:**

- 2 ≤ n ≤ 10^5
- `a` and `b` are permutations of `1, ..., n` with `a[i] != b[i]` for all `i`
