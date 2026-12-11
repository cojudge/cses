## Approach

Solve it offline. Every edge exists during one or more contiguous time intervals of the moments `0..k` (moment 0 is before the first event). Insert each interval into a segment tree over time: it is stored in the O(log k) nodes that exactly cover it. Then traverse the segment tree depth-first while maintaining a union-find. On entering a node, union the endpoints of all its edges; at a leaf, the current number of components is the answer for that moment; on leaving, undo exactly the unions made at that node. Undoing is possible because the union-find uses union by size without path compression, so each union changes one parent pointer, recorded on a history stack. Every edge interval is applied O(log k) times, each union or find costs O(log n).

## Complexity Analysis

- **Time Complexity:** O((m + k) log k log n)
- **Space Complexity:** O((m + k) log k + n)
