## Approach

After sorting, an optimal pairing matches neighbours. For an interval we keep four min-cost arrays indexed by pair count: unrestricted, first element unused, last element unused, and both unused; each is concave. Combining two adjacent intervals uses min-plus convolution of concave sequences (merge of their sorted marginal gains) for matchings not using the crossing pair, and the analogous convolution plus the crossing gap for matchings that do, taking pointwise minima. A divide-and-conquer merge over the sorted array computes the root's unrestricted array in O(n log n).

## Complexity Analysis

- **Time Complexity:** O(n log n) for the divide-and-conquer merges (each level costs O(n))
- **Space Complexity:** O(n log n) worst case for retained merge arrays, O(n) per level if freed promptly
