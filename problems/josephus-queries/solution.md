## Approach

During the first trip around the circle the children `2, 4, ..., 2⌊n/2⌋` are removed, so if `k ≤ ⌊n/2⌋` the answer is `2k`. Otherwise `⌈n/2⌉` children remain and we need the `(k − ⌊n/2⌋)`-th removal of a smaller game, which we solve recursively and translate back. If `n` is even, the survivors `1, 3, ..., n−1` continue exactly like a fresh game, so label `r` becomes `2r − 1`. If `n` is odd, child `n` survives the end of the first pass and is skipped next, so the new circle is `n, 1, 3, ..., n−2`: label 1 maps to `n` and label `r > 1` to `2r − 3`. The size halves at every step, so each query takes O(log n).

## Complexity Analysis

- **Time Complexity:** O(q log n)
- **Space Complexity:** O(log n) per query

## Implementation

```python
import sys


def kth_removed(n, k):
    """k-th removed child when every second child of 1..n is removed."""
    if n == 1:
        return 1
    half = n // 2
    if k <= half:
        return 2 * k  # removed during the first pass: 2, 4, ..., 2*half
    rest = kth_removed((n + 1) // 2, k - half)
    if n % 2 == 0:
        # Survivors are 1, 3, 5, ..., n-1 and child 1 is skipped next, like a fresh game.
        return 2 * rest - 1
    # n is odd: the last removal was n-1, so n is skipped next and 1 is removed.
    # The new game is on n, 1, 3, ..., n-2 (in this order).
    return n if rest == 1 else 2 * rest - 3


def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    out = [kth_removed(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(q)]
    sys.stdout.write('\n'.join(map(str, out)) + '\n')


main()
```
