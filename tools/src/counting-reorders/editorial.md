## Approach

Use inclusion-exclusion over gluings of equal letters. For a letter occurring `c` times, merging it into `c-j` blocks (that is, `j` merges) can be done in `C(c-1, j)` ways, and for a total of `J` merges over all letters the resulting `n-J` blocks can be permuted in `(n-J)! / prod(c-j)!` ways, with sign `(-1)^J`. A DP over the letters accumulates, for each total merge count `J`, the product of `C(c-1, j) / (c-j)!` over the letters (the sum of the `c` over letters is `n`, so the table costs O(n^2) overall); multiplying each entry by `(n-J)!` with its sign and summing gives the number of rearrangements with no equal neighbours, including `0` when some letter occurs more than `(n+1)/2` times.

## Complexity Analysis

- **Time Complexity:** O(n^2) — for each letter, `n` existing merge totals times up to `c` merges, and the counts sum to `n`
- **Space Complexity:** O(n)
