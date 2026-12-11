## Approach

If a maximum sum `S` is achievable, any larger value is too, so binary search the smallest feasible `S`. To test a candidate, scan the array and cut greedily: extend the current part while its sum stays at most `S`, otherwise start a new part; the candidate works if at most `k` parts are used (extra parts can always be split further because `k ≤ n`). The search range is from the largest element to the total sum (up to 2·10^14, so 64-bit integers are required).

## Complexity Analysis

- **Time Complexity:** O(n log(sum of x))
- **Space Complexity:** O(n)
