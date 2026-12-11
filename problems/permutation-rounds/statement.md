Start with the sorted array `[1, 2, ..., n]` and a permutation `p[1], ..., p[n]`. In each round every element moves at the same time: the element at position `i` moves to position `p[i]`.

After how many rounds is the array sorted again for the first time?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `p[1], ..., p[n]`.

**Output**

Print the number of rounds modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- `p` is a permutation of `1, ..., n`
