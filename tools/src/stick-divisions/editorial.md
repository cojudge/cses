## Approach

Reverse the process: instead of cutting the big stick apart, think of building it by joining the given pieces, where joining two sticks costs their total length — exactly the cost of the corresponding cut in reverse. Any sequence of cuts corresponds to a binary merging tree whose internal nodes are the joins, and the minimum total cost is achieved by Huffman's greedy rule of always joining the two shortest available sticks first, maintained with a min-heap. Each join adds the combined length to the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the heap operations
- **Space Complexity:** O(n)
