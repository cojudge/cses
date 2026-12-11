## Approach

This is Kadane's algorithm. Keep the best sum of a subarray that ends at the current element: if the previous such sum is negative, drop it and start a new subarray here, otherwise extend it. The answer is the maximum of these values over all positions. Initialise from the first element rather than from 0, because the subarray must be non-empty and an all-negative array has a negative answer. Sums reach about 2·10^14, which Python handles natively (use 64-bit integers elsewhere).

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1) beyond the input
