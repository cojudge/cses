A *border* of a string is a proper prefix of the string that is also a suffix of it: it is shorter than the whole string, and the characters match at both ends. For example, the borders of `abcababcab` are `ab` and `abcab`, of lengths 2 and 5.

Find the lengths of all borders of the given string.

**Input**

- The only input line contains a string of length `n`, consisting of lowercase letters `a`–`z`.

**Output**

Print all border lengths in increasing order, separated by spaces. If there are no borders, print an empty line.

**Constraints:**

- 1 ≤ n ≤ 10^6
