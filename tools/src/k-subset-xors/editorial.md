## Approach

Build a xor basis of the numbers; let its size be `r`. The map from subsets to xors is linear, and every value of the span is hit by the same number of subsets, namely `2^(n−r)` (the size of the kernel). Next bring the basis to reduced form, so that each vector's leading bit appears in no other vector, and sort the vectors by leading bit. Then the xor of a selection of vectors is ordered exactly like the binary number describing the selection, so the `j`-th smallest span value (0-indexed) is the xor of the vectors chosen by the bits of `j`. The `i`-th output is therefore the span value with index `i >> (n−r)`. When `n − r` is large, every printed value is 0; cap the shift to avoid overflow.

## Complexity Analysis

- **Time Complexity:** O((n + k) · log C), with C = 10^9
- **Space Complexity:** O(log C) besides the output
