You are given an array of `n` integers and a window size `k`. You may change any element by any amount; changing an element by `d` (up or down) costs `d`. For every window of `k` consecutive elements, from left to right, find the minimum total cost to make all elements of that window equal. Each window is considered on its own (the changes are not actually applied).

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the minimum cost for each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
