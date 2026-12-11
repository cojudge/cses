## Approach

The reflected binary Gray code works: the i-th code word is i XOR (i >> 1). Going from i to i + 1 flips the lowest zero bit of i and all ones below it, and XOR-ing with the shifted value cancels all of those flips but one, so consecutive words differ in exactly one bit, and the map is a bijection on n-bit numbers.

## Complexity Analysis

- **Time Complexity:** O(n · 2^n)
- **Space Complexity:** O(n · 2^n) for the output

## Implementation

```python
import sys

def main():
    n = int(input())
    fmt = '0%db' % n
    sys.stdout.write('\n'.join(format(i ^ (i >> 1), fmt) for i in range(1 << n)) + '\n')

main()
```
