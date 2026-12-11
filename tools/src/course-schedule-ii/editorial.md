## Approach

Build the schedule from the last position backwards. The course placed last can be any course all of whose successors (courses that must follow it) are already placed; repeatedly removing such a sink, always choosing the largest-numbered one, is optimal for the stated objective: at each backward step the chosen course is the least urgent remaining course, so small-numbered courses are committed to early positions as much as the prerequisites allow. A max-heap maintains the current sinks while predecessor lists decrement successor counts, exactly a reverse Kahn topological sort.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n + m)
