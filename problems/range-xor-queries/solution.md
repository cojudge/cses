## Approach

Precompute prefix xors so that `pref[i]` is the xor of the first `i` elements. Xor is its own inverse (`v ^ v = 0`), so xoring the prefix up to `b` with the prefix up to `a-1` cancels everything before `a` and leaves exactly `x[a] ^ ... ^ x[b]`. Each query is then O(1).

## Complexity Analysis

- **Time Complexity:** O(n + q)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]

    # pref[i] = xor of the first i values (pref[0] = 0).
    pref = [0]
    for value in data[2:2 + n]:
        pref.append(pref[-1] ^ value)

    out = []
    idx = 2 + n
    for _ in range(q):
        a, b = data[idx], data[idx + 1]
        idx += 2
        # pref[a - 1] xored twice with the prefix cancels, leaving [a, b].
        out.append(str(pref[b] ^ pref[a - 1]))
    sys.stdout.write('\n'.join(out) + '\n')


main()
```
