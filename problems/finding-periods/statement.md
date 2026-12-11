A *period* of a string is a prefix that generates the whole string by repeating it; the last repetition may be partial, so a period of length `p` means every character equals the character `p` positions earlier. For example, `abc` is a period of `abcabca`, as are `abcabc` and the whole string. Find the lengths of all periods of the given string.

**Input**

- The only input line contains a string of length `n` consisting of lowercase letters `a`–`z`.

**Output**

Print all period lengths in increasing order, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^6
