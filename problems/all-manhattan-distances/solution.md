## Approach

`|x1 − x2| + |y1 − y2|` splits into an x-part and a y-part, and the sum over pairs splits the same way, so solve the one-dimensional problem twice. After sorting the values `v[0] ≤ … ≤ v[n−1]`, each pair contributes `v[j] − v[i]` for `i < j`. So `v[i]` is added `i` times and subtracted `n − 1 − i` times. Equivalently, keep a running prefix sum and add `i·v[i] − (v[0] + … + v[i−1])`. The result can reach about `8·10^19`, which overflows a signed 64-bit integer. Use arbitrary precision (Python integers, `BigInteger`) or a 128-bit integer.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def pairwise_distance_sum(values):
    """Sum of |a - b| over all pairs, using sorted order and a running prefix sum."""
    values.sort()
    total = 0
    prefix = 0  # sum of the values before index i
    for i, v in enumerate(values):
        total += v * i - prefix
        prefix += v
    return total


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    xs = data[1:2 * n + 1:2]
    ys = data[2:2 * n + 1:2]
    # Python integers are unbounded, so the ~8e19 result needs no special care.
    sys.stdout.write(f'{pairwise_distance_sum(xs) + pairwise_distance_sum(ys)}\n')


main()
```
