## Approach

Build the answer greedily from left to right: at each position, try the letters from A to Z (skipping the previous letter) and take the first one after which the rest can still be completed. With r letters left and the just-placed letter c unable to come next, completion is possible exactly when no letter appears more than ⌈r/2⌉ times and c itself appears at most ⌊r/2⌋ times. If the counts already fail this check at the start, print -1.

## Complexity Analysis

- **Time Complexity:** O(26 · n) checks, each using a max over 26 counts
- **Space Complexity:** O(n)

## Implementation

```python
import sys

def main():
    s = sys.stdin.readline().strip()
    n = len(s)
    cnt = [0] * 26
    for ch in s:
        cnt[ord(ch) - 65] += 1
    if max(cnt) * 2 > n + 1:
        print(-1)
        return
    out = []
    prev = -1
    for pos in range(n):
        rem = n - pos - 1
        for c in range(26):
            if cnt[c] == 0 or c == prev:
                continue
            cnt[c] -= 1
            if cnt[c] * 2 <= rem and max(cnt) * 2 <= rem + 1:
                break
            cnt[c] += 1
        else:
            print(-1)
            return
        out.append(chr(65 + c))
        prev = c
    print(''.join(out))

main()
```
