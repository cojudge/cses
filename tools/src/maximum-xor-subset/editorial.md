## Approach

The set of all subset xors is a vector space over GF(2), so it can be described by a basis of at most 30 numbers, one per leading bit. Insert each number by repeatedly xoring away its highest set bit with the basis vector that has the same leading bit; if no such vector exists, the number becomes a new basis vector. To maximise, start from 0 and go through the basis from the highest leading bit down, xoring in a vector whenever that makes the value larger: deciding the high bits first is optimal because a higher bit outweighs all lower ones.

## Complexity Analysis

- **Time Complexity:** O(n · log C), with C = 10^9
- **Space Complexity:** O(log C)
