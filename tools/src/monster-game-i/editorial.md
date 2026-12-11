## Approach

Let `best[i]` be the minimum total time of a play that kills monster `i` (and possibly others before it). The previously killed monster, say `j`, determines the skill factor paid for monster `i`, so `best[i] = min_j (best[j] + s[i] * f[j])`, with the initial skill `x` as a virtual `j = 0` term; escaping is free, so only the last kill mattering makes this recurrence exact, and the answer is `best[n]`. Each candidate `j` is a line `y = f[j] * X + best[j]` evaluated at `X = s[i]`. Because strengths are nondecreasing (queries arrive in nondecreasing `X`) and factors are nonincreasing (slopes arrive nonincreasing), a deque-based convex hull trick answers each query in amortized constant time, discarding lines that can never be minimal and merging equal slopes by keeping the smaller intercept. Costs fit in 64 bits, while hull comparisons use 128-bit cross-multiplication.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
