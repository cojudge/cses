## Approach

The total n(n+1)/2 must be even, otherwise print `NO`. If it is even, let the target be half the total and go from n down to 1, putting each number into the first set while it still fits under the remaining target. Because every value from 1 up to the remainder is still available, the greedy always lands exactly on the target.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys

def main():
    n = int(input())
    total = n * (n + 1) // 2
    if total % 2:
        print("NO")
        return
    target = total // 2
    first, second = [], []
    for x in range(n, 0, -1):
        if x <= target:
            first.append(x)
            target -= x
        else:
            second.append(x)
    sys.stdout.write("YES\n%d\n%s\n%d\n%s\n" % (
        len(first), ' '.join(map(str, first)), len(second), ' '.join(map(str, second))))

main()
```
