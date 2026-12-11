## Approach

Scan the string once, keeping the length of the current run of equal characters and the longest run seen so far. A run resets to 1 whenever the character changes. In Python, `itertools.groupby` does the run splitting in C, which keeps it fast for 10^6 characters.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) for the input string

## Implementation

```python
import sys
from itertools import groupby

def main():
    s = sys.stdin.readline().strip()
    print(max(sum(1 for _ in g) for _, g in groupby(s)))

main()
```
