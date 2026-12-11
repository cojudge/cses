## Approach

Abstract the position as the letter sequence plus the gap index `g` (letters before the two empty boxes). A move extracts an adjacent letter pair (not straddling the gap) and inserts it at the gap; moving the pair immediately beside the gap leaves the sequence unchanged and shifts `g` by two, so the gap can be walked by steps of two for free. Fix letters from the left: walk the gap to the first unfixed position `p` (flipping its parity with one dummy extraction in the unfixed suffix when needed), then extract a pair starting with the needed letter into the gap. When at most ten letters remain unfixed, finish with a BFS over abstract states (solvability for `n <= 3` is also decided by BFS, since larger instances with the same parity obstruction do not arise—the prefix procedure then always succeeds). Output stops as soon as the letter sequence is sorted.

## Complexity Analysis

- **Time Complexity:** O(n^2) moves in the worst case from gap walks, each move O(n)
- **Space Complexity:** O(n) besides the BFS endgame on at most ten letters
