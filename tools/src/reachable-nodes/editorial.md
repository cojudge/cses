## Approach

Process the DAG in reverse topological order (Kahn's algorithm): when a node is handled, all its successors already have their reachable sets computed, and its own set is itself plus the union of the successors' sets. Reachable sets are stored as bitsets of `n` bits, so merging a successor is a word-by-word OR. A bitset is kept only while an unprocessed predecessor still needs it — a remaining-predecessor counter frees each bitset once its last predecessor has merged it, which keeps memory proportional to the live frontier rather than all sets at once. The answer for a node is the popcount of its bitset.

## Complexity Analysis

- **Time Complexity:** O(n + m · n / 64)
- **Space Complexity:** O(n^2 / 64) worst case for live bitsets
