## Approach

Sort the given pair sums. In the sorted reconstruction `a0 ≤ a1 ≤ …`, the two smallest sums are `a0+a1` and `a0+a2`, and `a1+a2` is some element `v` of the list. Trying each distinct candidate `v` (parities and positivity included) determines `a0 = (b0+b1−v)/2`, `a1 = b0−a0` and `a2 = b1−a0`. With those found and their three pair sums removed from the multiset, the smallest remaining sum must be `a0` plus the next element, so each subsequent element is read off directly and its pair sums with all elements found so far are removed; a wrong candidate quickly demands a missing sum. The candidate coming from any valid original list always completes the reconstruction, and the multiset is empty exactly when all pair sums are matched.

## Complexity Analysis

- **Time Complexity:** O(attempts · n² log n) worst case for the candidate trials, each reconstruction removing O(n²) pair sums from an ordered multiset; in practice only a few candidates are tried
- **Space Complexity:** O(n²) for the pair-sum multiset
