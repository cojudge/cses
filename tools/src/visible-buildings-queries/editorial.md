## Approach

If the row starts at `a`, the visible buildings are `a`, then the first building after `a` that is strictly taller, then the first one after that which is strictly taller still, and so on. So the answer is the length of this chain restricted to indices `≤ b`. Process the queries offline by decreasing `a` while keeping a monotonic stack. When adding building `a`, pop every building that is not taller than it; the stack then holds exactly this chain, with indices increasing from the top. A query `(a, b)` binary-searches how many stack entries have index `≤ b`. (Binary lifting along the "next strictly taller" links also works online.)

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n + q)
