## Approach

Maintain the components with a union-find structure that stores each component's size at its root. Initially there are `n` components of size 1. For each new road, find the roots of its endpoints; if they differ, merge the smaller tree into the larger, add the sizes, decrease the component count and update the largest size (it can only grow). A road inside one component changes nothing, which a naive solution that always adds sizes gets wrong.

## Complexity Analysis

- **Time Complexity:** O((n + m) α(n))
- **Space Complexity:** O(n)
