You are given `n` queries. Each query asks for the binomial coefficient `C(a, b) = a! / (b! (a-b)!)` modulo `1\,000\,000\,007`, where `0 ≤ b ≤ a` always holds in the input.

**Input**

- The first line contains `n`, the number of queries.
- After that, there are `n` lines, each containing integers `a` and `b`.

**Output**

For every query, print `C(a, b)` modulo `1\,000\,000\,007` on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ b ≤ a ≤ 10^6
