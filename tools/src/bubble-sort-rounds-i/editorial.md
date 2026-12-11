## Approach

In one left-to-right bubble sort round, an element can move left by at most one position (once it swaps left, the scan has already passed it), while it may move right arbitrarily far. An element must eventually cross every greater element that starts before it, so it needs at least as many rounds as that count, and it in fact crosses exactly one such greater element per round (the nearest remaining greater predecessor bubbles right across the intervening smaller elements and swaps with it during that round). Hence the number of rounds is the maximum over all elements of the number of greater predecessors, computed for all elements in O(n log n) with coordinate compression and a Fenwick tree.

## Complexity Analysis

- **Time Complexity:** O(n log n) for compression and Fenwick queries
- **Space Complexity:** O(n)
