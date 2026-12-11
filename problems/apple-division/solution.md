## Approach

With n ≤ 20 we can try every way to choose the first group. Build the list of all subset sums by doubling: start from [0] and, for each weight, append every existing sum plus that weight. The answer is the minimum of |total − 2·s| over all subset sums s.

## Complexity Analysis

- **Time Complexity:** O(2^n)
- **Space Complexity:** O(2^n)

## Implementation

```python
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    w = list(map(int, data[1:n + 1]))
    total = sum(w)
    sums = [0]
    for x in w[:-1]:  # the last apple can stay in the second group (symmetry)
        sums += [s + x for s in sums]
    print(min(abs(total - 2 * s) for s in sums))

main()
```
