## Approach

The numbers 1..n sum to n(n+1)/2. Subtracting the sum of the n − 1 given numbers leaves exactly the missing one. (XOR-ing everything works too and avoids large sums in fixed-width languages.)

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) for reading the input (O(1) extra)

## Implementation

```python
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    print(n * (n + 1) // 2 - sum(map(int, data[1:n])))

main()
```
