## Approach

Count each letter. A palindrome is possible only if at most one letter has an odd count. Build the left half by writing each letter count // 2 times, put the odd letter (if any) in the middle, and mirror the left half on the right.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import Counter

def main():
    s = sys.stdin.readline().strip()
    cnt = Counter(s)
    odd = [ch for ch, c in cnt.items() if c % 2]
    if len(odd) > 1:
        print("NO SOLUTION")
        return
    half = ''.join(ch * (cnt[ch] // 2) for ch in sorted(cnt))
    print(half + (odd[0] if odd else '') + half[::-1])

main()
```
