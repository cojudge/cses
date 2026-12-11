## Approach

Let `pos[v]` be the index of value `v`. Within one round we can pick `k` and then `k+1` only if `pos[k+1] > pos[k]`. So every `k` with `pos[k+1] < pos[k]` forces a new round, and the number of rounds is one plus the count of such `k`. Only positions of consecutive values matter, not adjacency in the array.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
