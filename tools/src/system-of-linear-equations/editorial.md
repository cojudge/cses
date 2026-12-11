## Approach

Arithmetic modulo the prime `P` forms a field, so Gaussian elimination works exactly as over the reals, with division replaced by multiplication with the modular inverse `a^(P−2)`. Process the columns left to right. For each column, find a row at or below the current one with a non-zero entry, swap it up, scale it so the pivot becomes 1, and eliminate the column from all rows below. Columns without a pivot correspond to free variables. After elimination, any remaining row of the form `0 = c` with `c ≠ 0` means there is no solution. Otherwise set the free variables to 0 and determine the pivot variables by back substitution. Products of two reduced values stay below `2^63`.

## Complexity Analysis

- **Time Complexity:** O(n · m · min(n, m))
- **Space Complexity:** O(n · m)
