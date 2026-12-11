You are given an array of `n` integers. Each of its `2^n` subsets has a xor value (the empty subset has xor `0`). Write down all `2^n` values, counting a value once for every subset that produces it, and sort them.

Print the first `k` values of this sorted list.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

`k` integers: the `k` smallest subset xors in increasing order (with repetitions).

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k ≤ min(2^n, 2·10^5)
- 0 ≤ x[i] ≤ 10^9
