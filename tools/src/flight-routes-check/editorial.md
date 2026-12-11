## Approach

All cities reach each other exactly when city 1 reaches every city and every city reaches city 1: then any `a` can go to `b` via city 1. Check the first condition with a DFS from city 1, and the second with a DFS from city 1 in the reversed graph. If city `v` is missed by the first search, the pair `1 v` is a witness; if it is missed by the second, `v 1` is. Checking only the forward direction is a common mistake.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
