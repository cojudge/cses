## Approach

Sort customers by arrival day and keep a min-heap of `(departure day, room)` for rooms in use. For the next customer, if the room with the earliest departure is free strictly before the arrival (`departure < arrival`, since stays are inclusive), reuse it; otherwise open a new room. Customers are assigned greedily in arrival order, so the number of rooms equals the maximum number of simultaneous stays, which is the minimum possible. The strict comparison is the main pitfall.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
