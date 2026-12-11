The suffix array of a string of length `n` is the permutation of `1, 2, ..., n` that lists the starting positions of the suffixes in lexicographic order. Given a suffix array, reconstruct a string of lowercase letters `a`–`z` that has exactly this suffix array.

**Input**

- The first line contains `n`.
- The second line contains `n` integers: the suffix array.

**Output**

Print a string of letters `a`–`z` whose suffix array is the given one. If there are several, print any of them. If no such string exists, print `-1`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- the input is a permutation of `1, ..., n`
