## Approach

Manacher's algorithm computes for every centre the radius of its longest palindrome in linear time: `d1[c]` for odd palindromes centred at `c` and `d2[c]` for even palindromes centred between `c-1` and `c`, reusing the mirror palindrome inside the rightmost range already covered instead of re-expanding. A palindrome ending at `r` is longest when its centre is as far left as possible while still reaching `r`, so one left-to-right sweep maintaining the earliest active odd centre (length `2*(r-c)+1`) and earliest active even centre (length `2*(r-c+1)`) yields the answer for every position; both pointers only move forward.

## Complexity Analysis

- **Time Complexity:** O(n) for Manacher's algorithm and the sweep
- **Space Complexity:** O(n)
