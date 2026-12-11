You are given a string of length `n` and a dictionary of `k` distinct words. In how many ways can the string be written as a concatenation of dictionary words? Each word may be used any number of times.

**Input**

- The first line contains the string (lowercase letters `a`–`z`).
- The second line contains `k`.
- Each of the next `k` lines contains a word (lowercase letters).

**Output**

Print the number of ways modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 5000
- 1 ≤ k ≤ 10^5
- all words are distinct
- the total length of the words is at most 10^6
