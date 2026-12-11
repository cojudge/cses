A book shop sells `n` different books. Book `i` costs `h[i]`, has `s[i]` pages, and there are `k[i]` copies of it. You may spend at most `x` in total and may buy several copies of the same book, up to the available number. What is the maximum number of pages you can buy?

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `h[1], ..., h[n]`: the prices.
- The third line contains `n` integers `s[1], ..., s[n]`: the numbers of pages.
- The fourth line contains `n` integers `k[1], ..., k[n]`: the numbers of copies.

**Output**

- Print the maximum number of pages.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x ≤ 10^5
- 1 ≤ h[i], s[i], k[i] ≤ 1000
