## Approach

With prefix xors `p[0] = 0` and `p[i] = p[i−1] xor x[i]`, the xor of subarray `x[l..r]` is `p[r] xor p[l−1]`, so the task is to find the maximum xor of two prefix values. Insert the prefixes one by one into a binary trie keyed by their 30 bits, from the highest bit down. Before inserting `p[r]`, walk the trie and at every level move to the child with the opposite bit if it exists; this greedily maximises the high bits of `p[r] xor p[l−1]` over all earlier prefixes. The answer is the best value found.

## Complexity Analysis

- **Time Complexity:** O(n · log C), with C = 10^9
- **Space Complexity:** O(n · log C) for the trie
