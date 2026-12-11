## Approach

Call a position *even* when every heap size is even; the empty position is even and losing. From an even position any move decrements a nonempty set of heaps, turning each of them odd, so every move leaves an even position. From a position that is not even, decrementing exactly the odd-sized heaps — a legal nonempty selection — restores an even position with fewer coins. By induction on the total number of coins, the even positions are precisely the losing ones, so the first player wins exactly when at least one heap size is odd.

## Complexity Analysis

- **Time Complexity:** O(sum of n) over all test cases
- **Space Complexity:** O(1) besides input and output buffers
