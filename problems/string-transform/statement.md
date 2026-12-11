Consider this transformation of a string: first append the character `#` to it (`#` is smaller than every letter `a`–`z`). Then form all rotations of the resulting string, sort them in increasing lexicographic order, and read off the last character of each rotation in that order, producing a new string of the same length. For example, `babc` first becomes `babc#`; its sorted rotations are `#babc`, `abc#b`, `babc#`, `bc#ba` and `c#bab`, whose last characters give `cb#ab`.

You are given the transformed string (over `a`–`z` plus exactly one `#`). Recover the original string.

**Input**

- The only input line contains the transformed string, of length `n+1`, consisting of lowercase letters `a`–`z` and one `#`.

**Output**

Print the original string, of length `n`.

**Constraints:**

- 1 ≤ n ≤ 10^6
