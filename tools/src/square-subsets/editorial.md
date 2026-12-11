## Approach

Replace each number by the parity vector of its prime exponents over GF(2) (primes up to 5000, via a smallest-prime-factor sieve). A subset's product is a perfect square exactly when the xor (sum over GF(2)) of its parity vectors is the zero vector. The subsets summing to zero are the kernel of the linear map given by the vectors, an affine subspace of dimension `n - rank`, so there are exactly `2^(n - rank)` of them including the empty subset. Gaussian elimination on the parity masks (stored as Python-integer bitsets, or `BitSet`s in Java) computes the rank.

## Complexity Analysis

- **Time Complexity:** O(n · (log x + rank)) for factorisation and elimination, easily fast for n = 5000
- **Space Complexity:** O(n · primes / wordsize) for the basis, in practice O(primes^2 / wordsize)
