## Approach

This is Kadane's algorithm. Keep the best sum of a subarray that ends at the current element: if the previous such sum is negative, drop it and start a new subarray here, otherwise extend it. The answer is the maximum of these values over all positions. Initialise from the first element rather than from 0, because the subarray must be non-empty and an all-negative array has a negative answer. Sums reach about 2·10^14, which Python handles natively (use 64-bit integers elsewhere).

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1) beyond the input

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    best = None
    ending_here = 0                       # best sum of a subarray ending at the current element
    for i in range(n):
        value = int(data[1 + i])
        ending_here = value if ending_here < 0 else ending_here + value
        if best is None or ending_here > best:
            best = ending_here
    print(best)


main()
```
