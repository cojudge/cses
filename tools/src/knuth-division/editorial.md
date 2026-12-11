## Approach

Let `cost(i, j)` be the minimum cost of cutting the piece `x[i..j]` into single elements. The first cut of that piece costs `sum(i..j)` regardless of where it happens, so `cost(i, j) = sum(i..j) + min_k (cost(i, k) + cost(k+1, j))`, with `cost(i, i) = 0`. Evaluating this directly is O(n³), too slow for `n = 5000`. The weights satisfy the quadrangle inequality, so Knuth's optimisation applies: the best split point satisfies `opt(i, j−1) ≤ opt(i, j) ≤ opt(i+1, j)`. Scanning only that window for every interval (processed by increasing length) makes the total work O(n²), because the windows of one diagonal telescope. (Equivalently, the answer is the cost of an optimal alphabetic binary tree, which the Garsia–Wachs algorithm also computes.) Costs reach about `5000 · 5000 · 10^9`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n²)
