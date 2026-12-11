## Approach

Suppose we do x moves of type (1, 2) and y moves of type (2, 1). Then a = x + 2y and b = 2x + y, so a + b = 3(x + y) must be divisible by 3, and x, y ≥ 0 means neither pile may exceed twice the other (2a ≥ b and 2b ≥ a). These conditions are also sufficient.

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
        a = int(data[1 + 2 * i])
        b = int(data[2 + 2 * i])
        ok = (a + b) % 3 == 0 and 2 * a >= b and 2 * b >= a
        out.append("YES" if ok else "NO")
    sys.stdout.write('\n'.join(out) + '\n')

main()
```
