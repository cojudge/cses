## Approach

Cell (y, x) lies on layer z = max(y, x), which contains the numbers (z−1)²+1 through z². On an even layer the numbers run down the column x = z from the top and then left along row y = z, ending at z² in the corner (z, 1); on an odd layer the direction is reversed. So for even z: if y = z the answer is z² − x + 1, otherwise (z−1)² + y; for odd z: if x = z it is z² − y + 1, otherwise (z−1)² + x.

## Complexity Analysis

- **Time Complexity:** O(t)
- **Space Complexity:** O(t) for the output

## Implementation

```python
import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        y = int(data[1 + 2 * i])
        x = int(data[2 + 2 * i])
        z = max(y, x)
        if z % 2 == 0:
            v = z * z - x + 1 if y == z else (z - 1) * (z - 1) + y
        else:
            v = z * z - y + 1 if x == z else (z - 1) * (z - 1) + x
        out.append(v)
    sys.stdout.write('\n'.join(map(str, out)) + '\n')

main()
```
