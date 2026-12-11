## Approach

Count the ones bit by bit instead of number by number. Looking at the numbers `0, 1, ..., n`, bit `b` follows a repeating pattern of `2^b` zeros then `2^b` ones, with period `2^(b+1)`. So among the first `m = n + 1` numbers, bit `b` is set `(m div 2^(b+1)) · 2^b + max(0, (m mod 2^(b+1)) − 2^b)` times. Summing over the 50 bit positions that matter for `n ≤ 10^15` gives the answer; the result exceeds 32 bits, so use 64-bit integers in typed languages.

## Complexity Analysis

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)
