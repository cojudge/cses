## Approach

First contract strongly connected components: nodes in the same component reach each other, and the condensation is a DAG, so a query becomes "does component `A` reach component `B`?" In a DAG, the set reached from `A` is `A` itself plus the union of the sets of its successors, computable in reverse topological order with bitsets. Storing a full bitset per component would need `n²` bits (over 300 MB). So handle the target components in blocks of `B` (here 512). For one block, keep a `B`-bit set per component, recompute all of them with one sweep over the DAG, and answer every query whose target lies in this block. That costs `(n/B)` sweeps of O((n + m) · B / 64) word operations, about 10^8 simple operations in total, with only O(n · B) bits of memory.

## Complexity Analysis

- **Time Complexity:** O((n + m) · n / 64 + q)
- **Space Complexity:** O(n · B / 64 + m + q)
