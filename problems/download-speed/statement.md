A network has `n` computers and `m` one-way connections. Each connection sends data from computer `a` to computer `b` at a speed of at most `c`. Data may be split and routed along many paths at once. Computer `1` is a server and computer `n` wants to download from it.

What is the maximum total download speed?

**Input**

- The first line contains `n` and `m`. The computers are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a connection from `a` to `b` with capacity `c`.

**Output**

Print the maximum download speed.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
