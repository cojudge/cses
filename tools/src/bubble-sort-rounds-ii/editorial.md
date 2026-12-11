## Approach

In one bubble sort round an element moves left at most once, so after `k` rounds every element is at a position at least `initialPos - k`, and the resulting array is the lexicographically-by-value greedy assignment respecting exactly those bounds: process the elements in increasing value order (ties by initial position, matching bubble sort's stability) and give each the earliest still-free position that is at least `initialPos - k`, maintained with an ordered set of free positions. Elements that need to move left get as far left as the limit allows once smaller elements have taken their places, and larger elements fill the remaining slots, which reproduces the simultaneous effect of the `k` rounds.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting the elements and the balanced-tree assignments
- **Space Complexity:** O(n)
