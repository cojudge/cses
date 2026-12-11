## Approach

Switch to zero-based coordinates `i = y - 1` and `j = x - 1`. The cell then contains `i XOR j`: the entries to its left are `i XOR j'` for smaller `j'`, those above are `i' XOR j` for smaller `i'`, the value `i XOR j` itself would require the excluded indices `j' = j` or `i' = i`, and an induction on the highest differing bit shows every smaller nonnegative integer already occurs on the left or above. So the answer is a single XOR.

## Complexity Analysis

- **Time Complexity:** O(1) for the single XOR
- **Space Complexity:** O(1)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    y, x = int(data[0]), int(data[1])

    # Switching to zero-based coordinates i = y - 1, j = x - 1, the
    # entry of the grid is i XOR j. Indeed, the entries to the left
    # are the values i XOR j' for j' < j and the entries above are
    # i' XOR j for i' < i; the value i XOR j is absent from both sets
    # (it would require j' = j or i' = i), and every smaller value is
    # forced by considering the highest bit where such a value and
    # i XOR j differ.
    sys.stdout.write(str((y - 1) ^ (x - 1)) + "\n")


main()
```
