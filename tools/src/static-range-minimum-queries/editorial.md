## Approach

Build a sparse table where entry `st[k][i]` stores the minimum of the block of length `2^k` starting at `i`; each level combines two blocks from the previous level. Any interval `[a, b]` of length `len` is covered by two overlapping blocks of length `2^floor(log2(len))`, one starting at `a` and one ending at `b`. Overlap is safe for a minimum, so each query is answered by comparing just those two table entries.

## Complexity Analysis

- **Time Complexity:** O(n log n + q)
- **Space Complexity:** O(n log n)
