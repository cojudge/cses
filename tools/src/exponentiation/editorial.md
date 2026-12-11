## Approach

Evaluate each power by binary exponentiation: square the base while scanning the bits of the exponent from least to most significant, multiplying into the answer whenever a bit is set, and reduce modulo 1_000_000_007 after every multiplication. Since the modulus is below 2^30, products of two residues fit safely in 64 bits. The empty product gives the convention 0^0 = 1 automatically.

## Complexity Analysis

- **Time Complexity:** O(n log b) for n queries, about 30 multiplications per query
- **Space Complexity:** O(1) besides input and output buffers
