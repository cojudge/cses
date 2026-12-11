## Approach

The sliding-mask sums are the convolution of the signal with the *reversed* mask: at each alignment the overlapping products are exactly the terms of one convolution coefficient. A coefficient sums up to 2·10^5 products of values up to 100, reaching 2·10^9, which exceeds a single NTT prime near 10^9, so the convolution is computed under two NTT primes (`998244353` and `1004535809`, both with primitive root 3) and the residues are recombined with CRT; the combined modulus of about 10^18 makes the recovered integers exact.

## Complexity Analysis

- **Time Complexity:** O((n + m) log (n + m))
- **Space Complexity:** O(n + m)
