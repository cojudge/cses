## Approach

Sort the ranges by start ascending and, for equal starts, by end descending. In this order every earlier range has a start no larger than the current one, so it contains the current range exactly when its end is at least ours; a running maximum of ends decides "is contained". Symmetrically, every later range has a start no smaller, so the current range contains one of them exactly when the smallest later end is at most ours; a running minimum from the right decides "contains". The tie rule on equal starts is what makes both cases work.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    starts = [int(v) for v in data[1:1 + 2 * n:2]]
    ends = [int(v) for v in data[2:2 + 2 * n:2]]

    # Start ascending; among equal starts the longer range (larger end) comes first.
    order = sorted(range(n), key=lambda i: (starts[i], -ends[i]))

    contained = [0] * n
    contains = [0] * n

    # An earlier range has start <= ours, so it contains us iff its end >= our end.
    largest_end = 0
    for i in order:
        if largest_end >= ends[i]:
            contained[i] = 1
        largest_end = max(largest_end, ends[i])

    # A later range has start >= ours, so we contain it iff its end <= our end.
    smallest_end = float('inf')
    for i in reversed(order):
        if smallest_end <= ends[i]:
            contains[i] = 1
        smallest_end = min(smallest_end, ends[i])

    sys.stdout.write(' '.join(map(str, contains)) + '\n' + ' '.join(map(str, contained)) + '\n')


main()
```
