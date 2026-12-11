## Approach

Put all values into a set and print its size. Alternatively, sort the values and count the positions where a value differs from its predecessor; that avoids hashing and is what the Java reference does.

## Complexity Analysis

- **Time Complexity:** O(n) expected with a hash set (O(n log n) with sorting)
- **Space Complexity:** O(n)

## Implementation

```python
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    print(len(set(data[1:n + 1])))

main()
```
