## Approach

Number the rows from the bottom starting at 0 and the elements of the bottom row from 0. The leftmost number of row `j` equals the xor over `i` of `C(j, i) · a[i]`, and only the parity of the binomial coefficient matters. By Lucas's theorem `C(j, i)` is odd exactly when `i` is a bitwise subset of `j`. So the answer for row `j` is the xor of `a[i]` over all subsets `i` of `j`, which is the sum-over-subsets transform with xor as the addition. Pad the array with zeros to a power of two and, for each bit, xor `f[m without bit]` into `f[m]` for every `m` that has the bit; afterwards `f[j]` is the answer for row `j`.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
