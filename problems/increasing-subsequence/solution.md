## Approach

Maintain `tails[l]`, the smallest possible last element of an increasing subsequence of length `l+1` among the elements processed so far; this array is always sorted. For each new value `x`, binary search for the first tail entry at least `x` and replace it with `x` (a smaller ending value can only help future elements), or append `x` when every tail is smaller, which extends the longest length by one. Using the first entry `>= x` (rather than `> x`) is what makes the subsequence strictly increasing. The final length of `tails` is the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the binary searches
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from bisect import bisect_left


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # tails[l] = the smallest possible last element of an increasing
    # subsequence of length l + 1 using the elements seen so far.
    # tails stays sorted, so each x replaces the first tail >= x
    # (bisect_left enforces strict increase) or extends the best length.
    tails = []
    for token in data[1:1 + n]:
        x = int(token)
        pos = bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x

    sys.stdout.write(str(len(tails)) + "\n")


main()
```
