An array of length `n` has every value between 1 and `m`, and any two adjacent values differ by at most 1. You only know part of it: a value `0` means that position is unknown, any other value is known.

Count the arrays that are consistent with the description, modulo 10^9+7.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `x[1], ..., x[n]`, where `0` marks an unknown value.

**Output**

The number of matching arrays modulo 10^9+7.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 100
- 0 ≤ x[i] ≤ m
