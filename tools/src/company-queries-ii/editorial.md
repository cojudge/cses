## Approach

Precompute binary lifting ancestors `up[v][j]` (the employee `2^j` levels above `v`) and depths with one iterative walk from the general director. To find the lowest common boss of `a` and `b`, first lift the deeper employee up to the other's depth. If they now coincide, that employee is the answer; otherwise lift both together by the largest jumps that keep their ancestors different, leaving them just below the lowest common boss, whose direct-boss jump finishes the query.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)
