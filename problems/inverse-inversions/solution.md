## Approach

Build the permutation from left to right, keeping the unused numbers as a range `low..high`. Putting the largest unused number `high` at the current position creates exactly one inversion with each of the `r − 1` numbers that come after it (`r` = numbers still unused), and putting the smallest `low` creates none. So if `k ≥ r − 1`, place `high` and subtract `r − 1` from `k`; otherwise place `low`. While we place `low`, `r` shrinks until `r − 1 ≤ k`, and `k ≤ n(n−1)/2` guarantees that the total `(n−1) + (n−2) + …` never runs out, so `k` reaches exactly 0. `k` can be about `5·10^11`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) for the output

## Implementation

```python
import sys


def main():
    n, k = map(int, sys.stdin.buffer.read().split())
    low, high = 1, n
    result = []
    for _ in range(n):
        remaining = high - low + 1
        if k >= remaining - 1:
            # the largest unused number forms an inversion with every later number
            result.append(high)
            high -= 1
            k -= remaining - 1
        else:
            result.append(low)
            low += 1
    sys.stdout.write(' '.join(map(str, result)) + '\n')


main()
```
