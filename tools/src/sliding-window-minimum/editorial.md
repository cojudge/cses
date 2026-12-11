## Approach

Maintain a deque of indices whose values strictly increase from front to back. When a new element arrives, pop from the back every index whose value is at least the new one (they can never be a minimum again while the new element is in the window), then push the new index. Pop the front if it has left the window. The front is then the minimum of the current window. Each index is pushed and popped at most once, so the whole pass is linear, which matters with `n = 10^7`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) in the worst case
