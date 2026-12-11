You are given a permutation of `1, ..., n`. A *swap round* consists of choosing any number of pairwise disjoint pairs of positions and swapping the elements in each pair simultaneously. Find the minimum possible number of swap rounds needed to sort the permutation into increasing order, and exhibit a sequence of rounds attaining it.

**Input**

- The first line contains `n`.
- The second line contains `n` integers: the permutation.

**Output**

First print `k`, the minimum number of rounds. Then, for each round, print a line with the number of swaps in that round followed by `2 * swaps` integers: for each swap, the two indices to swap. Indices are 1-based and refer to positions in the current array. Any valid optimal sequence may be printed.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
