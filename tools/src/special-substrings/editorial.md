## Approach

Let `d` be the number of distinct characters in the whole string; a special substring is one in which each of these `d` characters occurs the same positive number of times. For a prefix, form the difference vector of character counts relative to one fixed reference character. The substring between two prefixes has all non-reference counts equal exactly when the two difference vectors agree, and it is special exactly when additionally its length is a multiple of `d` (which forces the reference character's count to match and be positive). Hashing the difference vector with random 64-bit coefficients maintained in O(1) per character (a non-reference letter adds its coefficient, the reference subtracts their sum) and counting equal hashes per index modulo `d` therefore counts all special substrings.

## Complexity Analysis

- **Time Complexity:** O(n) expected time for the hash-map counting
- **Space Complexity:** O(n)
