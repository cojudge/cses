You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, compute the bitwise xor of its elements. To keep the output small, print only the bitwise xor of all these window results.

The array is too large to be given directly. It is produced by a generator from four parameters `x`, `a`, `b`, `c`:

- `x[1] = x`
- `x[i] = (a · x[i−1] + b) mod c` for `i = 2, 3, ..., n`

Note that `x[1]` is not reduced modulo `c`.

**Input**

- The first line contains `n` and `k`.
- The second line contains `x`, `a`, `b` and `c`.

**Output**

Print the xor of the window xors over all `n − k + 1` windows.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^7
- 0 ≤ x, a, b ≤ 10^9
- 1 ≤ c ≤ 10^9
