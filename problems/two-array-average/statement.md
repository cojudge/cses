You are given two arrays `a` and `b` of length `n`. Select a non-empty prefix of each array (prefix sizes `i` and `j`, both at least 1). The value of the selection is the average of all selected numbers, `(a[1] + ... + a[i] + b[1] + ... + b[j]) / (i + j)`. Find prefix sizes maximizing this average.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a1, ..., an`.
- The third line contains `n` integers `b1, ..., bn`.

**Output**

Print two integers: the chosen prefix sizes `i j`. Any optimal pair may be printed; the achieved average is compared with the optimum within an absolute or relative tolerance of `10^-6`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ ai, bi ≤ 10^9
