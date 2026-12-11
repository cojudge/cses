For a string of `n` characters indexed `1, 2, ..., n`, compute two functions:

- `z(i)`: the length of the longest substring starting at position `i` that is also a prefix of the string; by definition `z(1) = 0`.
- `π(i)`: the length of the longest substring ending at position `i` that is also a prefix of the string and has length at most `i − 1`.

These are the functions used by the Z-algorithm and by the Knuth–Morris–Pratt algorithm.

**Input**

The only line contains a string of length `n` consisting of letters `a`–`z`.

**Output**

Print two lines: the values `z(1), ..., z(n)`, then the values `π(1), ..., π(n)`.

**Constraints:**

- 1 ≤ n ≤ 10^6
