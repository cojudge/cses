Given two arrays `a` and `b`, which are permutations, find a longest common subsequence of them: a sequence that appears as a subsequence (not necessarily contiguous) in both arrays. Print its length and one example attaining it. If there are several longest common subsequences, print any of them.

**Input**

- The first line contains `n` and `m`: the sizes of the arrays.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `m` integers `b[1], ..., b[m]`.

**Output**

- First print the length of a longest common subsequence.
- Then print one such subsequence. If the length is `0`, the second line is empty.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a[i] ≤ n
- 1 ≤ b[i] ≤ m
- `a` is a permutation and `b` is a permutation
