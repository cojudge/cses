There are `n` apples and `m` bananas, and every fruit has an integer weight between `1` and `k`. For each combined weight `w` from `2` to `2k`, count how many ways there are to choose one apple and one banana whose weights sum to `w`. Fruits of equal weight are still distinct choices: if there are `x` apples and `y` bananas of suitable weights, they contribute `x * y` ways.

**Input**

- The first line contains `k`, `n` and `m`.
- The second line contains `n` integers: the apple weights.
- The third line contains `m` integers: the banana weights.

**Output**

Print `2k - 1` integers: for each `w = 2, ..., 2k` in order, the number of pairs with combined weight `w`, separated by spaces.

**Constraints:**

- 1 ≤ k, n, m ≤ 2·10^5
- 1 ≤ ai, bi ≤ k
