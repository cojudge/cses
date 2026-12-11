## Approach

Every leaf edge of the original tree must lie on a cycle in the augmented network, and the only way to cover a leaf edge is with an added connection whose tree path starts at that leaf; with `L` leaves this gives the lower bound `ceil(L / 2)` on the number of added connections. It is attainable: list the leaves in DFS preorder, which is their circular order around the tree, and pair leaf `i` with leaf `i + L/2` (modulo `L`) for `i = 0 .. ceil(L/2) - 1`. Removing any tree edge splits the leaves into a contiguous arc and its complement; no such arc is a union of these opposite pairs, so some added connection's tree path crosses that edge, putting it on a cycle. Added connections lie on the cycles formed with their own tree paths, so the whole augmented network is bridgeless and connected.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
