## Approach

Use polynomial rolling hashes with position weights. For a range `[l, r]`, the forward-normalised hash `sum v[i] * B^(i-l)` reads the substring left to right, while `sum v[i] * B^(r-i)` reads it right to left; the range is a palindrome exactly when the two agree. Two Fenwick trees per modulus store `v[i] * B^i` and `v[i] * B^(-i)`, so both quantities are range sums (rescaled by powers of `B` or its modular inverse), point changes are delta updates, and using two independent mod primes makes hash collisions negligible.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)
