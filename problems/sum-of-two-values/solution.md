## Approach

Scan the array once and keep a hash map from each value seen so far to its position. For the current value `v`, look up `x - v` in the map before inserting `v`; a hit gives two different positions, and inserting afterwards guarantees an element is never paired with itself (the usual pitfall when `2v = x`). If the scan ends with no hit, the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    position_of = {}                      # value -> 1-based position seen so far
    for i in range(n):
        value = int(data[2 + i])
        partner = position_of.get(target - value)
        if partner is not None:
            sys.stdout.write(f"{partner} {i + 1}\n")
            return
        position_of[value] = i + 1
    sys.stdout.write("IMPOSSIBLE\n")


main()
```
