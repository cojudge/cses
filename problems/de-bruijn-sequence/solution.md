## Approach

A string of length `L` has `L − n + 1` windows of length `n`, so at least `2^n + n − 1` characters are needed; a de Bruijn sequence reaches this bound. One construction: make the `(n−1)`-bit strings nodes and every `n`-bit string an edge from its first `n−1` bits to its last `n−1` bits. Every node has in-degree and out-degree 2, so an Euler circuit exists (Hierholzer), and writing `n − 1` zeros followed by the last bit of each edge gives the answer. A simpler valid construction, used below, is the greedy "prefer one" rule: start with `n` zeros and repeatedly append `1` if the new window has not appeared yet, otherwise `0`.

## Complexity Analysis

- **Time Complexity:** O(2^n)
- **Space Complexity:** O(2^n)

## Implementation

```python
import sys


def main():
    n = int(sys.stdin.buffer.read())
    # Greedy "prefer one" construction: start with n zeros, then append 1 whenever the
    # resulting n-bit window is new, else 0. It produces a de Bruijn sequence.
    total = 1 << n
    mask = total - 1
    seen = bytearray(total)
    seen[0] = 1
    bits = ['0'] * n
    window = 0
    for _ in range(total - 1):
        one = ((window << 1) | 1) & mask
        if not seen[one]:
            window = one
            bits.append('1')
        else:
            window = (window << 1) & mask
            bits.append('0')
        seen[window] = 1
    sys.stdout.write(''.join(bits) + '\n')


main()
```
