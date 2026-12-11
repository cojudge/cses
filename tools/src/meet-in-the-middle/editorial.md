## Approach

Split the array into two halves of at most 20 elements each and enumerate all subset sums of both halves (at most about 10^6 sums per half, including 0 for the empty choice). Every subset of the whole array is the union of a subset of the left half and a subset of the right half, so it hits the target exactly when its two half-sums add to `x`. Sorting the right-half sums lets each left sum be matched with the number of right sums equal to its complement via binary search. The count can be as large as C(40, 20), about 1.4·10^11, so a 64-bit answer is used.

## Complexity Analysis

- **Time Complexity:** O(2^(n/2) · n)
- **Space Complexity:** O(2^(n/2))
