## Approach

Count all `k^n` sequences and use inclusion-exclusion over the set of values that do not appear: forcing a specific set of `j` values to be absent leaves `(k-j)^n` sequences, there are `C(k, j)` such sets, and the sign is `(-1)^j`. Summing this over all `j` counts exactly the sequences in which every value `1, ..., k` appears at least once, with binomials obtained from factorials and inverse factorials modulo `1\,000\,000\,007` and each power computed by fast modular exponentiation.

## Complexity Analysis

- **Time Complexity:** O(k log n) for the `k+1` inclusion-exclusion terms
- **Space Complexity:** O(k)
