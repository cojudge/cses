## Approach

Colour the grid like a chessboard: cells where row + column is even use letters from {A, B} and the other cells use {C, D}. Neighbouring cells then always come from different pairs, so they can never match, and each cell can pick whichever letter of its pair differs from its original letter. So an answer always exists.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(n · m)

## Implementation

```python
import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    out = []
    for i in range(n):
        row = data[2 + i]
        line = []
        for j in range(m):
            pair = 'AB' if (i + j) % 2 == 0 else 'CD'
            line.append(pair[0] if row[j] != pair[0] else pair[1])
        out.append(''.join(line))
    sys.stdout.write('\n'.join(out) + '\n')

main()
```
