A bracket sequence is built from opening brackets `(` and closing brackets `)`. It is valid when every prefix contains at least as many opening brackets as closing brackets, and the whole sequence contains equally many of both. You are given the length `n` of a valid sequence and a fixed prefix of it. Count how many valid bracket sequences of length `n` begin with exactly that prefix, modulo `1\,000\,000\,007`.

**Input**

- The first line contains `n`.
- The second line contains the given prefix, a string of `k` brackets.

**Output**

Print the number of completions modulo `1\,000\,000\,007`. If the prefix can never be extended to a valid sequence, print `0`.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^6
