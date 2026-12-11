## Approach

Precompute prefix sums so that `pref[i]` is the sum of the first `i` elements. The elements before `a` are exactly the prefix sum up to `a-1`, so the sum on `[a, b]` is `pref[b] - pref[a-1]` in O(1) per query. Sums can reach 2·10^14, so 64-bit integers are needed.

## Complexity Analysis

- **Time Complexity:** O(n + q)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]

    # pref[i] = sum of the first i values (pref[0] = 0).
    pref = [0]
    for value in data[2:2 + n]:
        pref.append(pref[-1] + value)

    out = []
    idx = 2 + n
    for _ in range(q):
        a, b = data[idx], data[idx + 1]
        idx += 2
        out.append(str(pref[b] - pref[a - 1]))
    sys.stdout.write('\n'.join(out) + '\n')


main()
```
