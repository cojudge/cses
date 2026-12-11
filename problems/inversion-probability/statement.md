An array `x[1], ..., x[n]` is formed by choosing each `x[i]` independently and uniformly at random from the integers `1, ..., r[i]`. An inversion is a pair of indices `(a, b)` with `a < b` and `x[a] > x[b]`. What is the expected number of inversions in the array?

**Input**

- The first input line contains `n`.
- The second line contains `n` integers `r[1], ..., r[n]`.

**Output**

Print the expected number of inversions rounded to six decimal places.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ r[i] ≤ 100
