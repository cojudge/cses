## Approach

Count frequencies of each apple weight and of each banana weight. The number of pairs with combined weight `w` is the coefficient of `x^w` in the product of the two frequency polynomials, so all answers are one convolution of the two frequency arrays (indexed by weight). Pair counts can reach `n * m`, about 4·10^10, beyond a single NTT prime near 10^9, so the convolution is computed under two NTT primes (`998244353` and `1004535809`) and recombined with CRT; the combined modulus of about 10^18 makes every count exact.

## Complexity Analysis

- **Time Complexity:** O(k log k)
- **Space Complexity:** O(k)
