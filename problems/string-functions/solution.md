## Approach

Both functions take linear time. For the Z-function, keep the segment `[left, right)` with the largest `right` found so far that matches a prefix. For a new position `i < right`, the character block `s[i..right)` equals `s[i−left..right−left)`, so `z(i)` is at least `min(right − i, z(i − left))`. Extend it by direct comparison and update the segment. Every comparison that succeeds moves `right` forward, so the total work is O(n). For the prefix function, `π(i)` is at most `π(i−1) + 1`: try to extend the border `j = π(i−1)`, and while the next character does not match, fall back to the next shorter border `π(j−1)`. A potential argument bounds the fall-backs by O(n). Note that `z(1) = 0` by definition.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def z_function(s):
    n = len(s)
    z = [0] * n
    left = right = 0  # s[left:right] matches the prefix s[0:right-left]
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left, right = i, i + z[i]
    return z


def prefix_function(s):
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]  # fall back to the next shorter border
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    return pi


def main():
    s = sys.stdin.buffer.readline().strip()
    sys.stdout.write(' '.join(map(str, z_function(s))) + '\n' + ' '.join(map(str, prefix_function(s))) + '\n')


main()
```
