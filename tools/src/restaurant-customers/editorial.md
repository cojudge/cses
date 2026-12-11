## Approach

Every customer produces two events: +1 at the arrival time and -1 at the leaving time. Sort all events by time and sweep through them, keeping the number of customers currently present; the maximum value seen is the answer. Because all times are distinct there are no ties to order.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
