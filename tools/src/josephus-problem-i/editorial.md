## Approach

Simulate the circle with a queue. Move the front child to the back (they are skipped) and then remove the new front child and record it. When only one child remains, the move puts them back at the front and the removal takes them, which is exactly the required behaviour. Each child is moved and removed a bounded number of times, so the simulation is linear.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
