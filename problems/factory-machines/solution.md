## Approach

The function "products made within `T` seconds" is `sum(floor(T / k[i]))`, and it is non-decreasing in `T`, so binary search for the smallest `T` that makes at least `t` products. An upper bound is `min(k) * t` (the fastest machine alone), up to 10^18; Python has no overflow, but in 64-bit languages stop summing once the total reaches `t`. Machines can be scheduled freely, so only the total count matters.

## Complexity Analysis

- **Time Complexity:** O(n log(t · min k))
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, wanted = int(data[0]), int(data[1])
    times = list(map(int, data[2:2 + n]))

    low, high = 1, min(times) * wanted       # the fastest machine alone needs this long
    while low < high:
        mid = (low + high) // 2
        produced = sum(mid // k for k in times)
        if produced >= wanted:
            high = mid
        else:
            low = mid + 1
    print(low)


main()
```
