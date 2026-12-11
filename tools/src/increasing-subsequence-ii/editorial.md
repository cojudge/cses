## Approach

Process the array from left to right and let `cur` be the number of increasing subsequences ending at the current element `x[i]`: the singleton `[x[i]]` itself, plus every increasing subsequence ending with an earlier element strictly smaller than `x[i]`. A Fenwick tree over coordinate-compressed values stores, for each value, the total number of subsequences ending with that value for elements already processed, so `cur` is one plus the prefix sum over smaller values and the tree is then updated at `x[i]`'s index; the answer accumulates all `cur` values modulo `1\,000\,000\,007`. Querying only strictly smaller values is what keeps the subsequences strictly increasing while still counting equal values at different positions separately.

## Complexity Analysis

- **Time Complexity:** O(n log n) for compression and the Fenwick operations
- **Space Complexity:** O(n)
