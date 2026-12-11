## Approach

The number of rounds equals one plus the count of values `k` for which `k+1` lies to the left of `k`. Swapping two positions moves only the two values `x` and `y` stored there, so only the pairs `(x-1,x)`, `(x,x+1)`, `(y-1,y)`, `(y,y+1)` can change status. Collect these pairs in a set (they can coincide when `x` and `y` are neighbours in value, and counting a pair twice is the main pitfall), subtract their contribution, perform the swap, and add them back.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n)
