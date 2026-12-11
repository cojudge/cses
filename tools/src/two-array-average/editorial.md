## Approach

For a candidate average `λ`, a pair of prefixes `(i, j)` achieves average at least `λ` exactly when `(prefixA[i] - λ·i) + (prefixB[j] - λ·j) >= 0`. The two terms depend on `i` and `j` independently, so feasibility is decided by the two separate prefix maxima. Feasibility is monotone in `λ`, so binary search finds the largest feasible `λ` (the optimum average), keeping the argmax pair from feasible steps; 80 iterations bring the interval far below the required `10^-6` tolerance. Prefix sums are 64-bit, and the scan per iteration is linear.

## Complexity Analysis

- **Time Complexity:** O(n log(1/ε)) with ~80 iterations
- **Space Complexity:** O(n)
