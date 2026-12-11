Given a permutation of `1, ..., n`, sort it in increasing order by reversing subarrays. You may use at most `n` reversals: each reversal chooses positions `a ≤ b` and reverses the subarray from `a` to `b`. Print a sequence of reversals that sorts the array. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains a permutation of `1, ..., n`.

**Output**

First print `k`, the number of reversals (`k ≤ n`). Then print `k` lines, each with two integers `a b` describing a reversal of positions `a..b` (1-based).

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- the input is a permutation of `1, ..., n`
