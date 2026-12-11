## Approach

The distributions are exactly the derangements of `n` gifts: permutations with no fixed point. Let `D[k]` be their number. Gift `k` can go to any of `k-1` other children; either that child does not receive gift `k` in return, leaving a derangement of the remaining `k-1` gifts, or the two children swap gifts, leaving a derangement of the remaining `k-2` gifts. Hence `D[k] = (k-1) * (D[k-1] + D[k-2])` with `D[0] = 1` and `D[1] = 0`, computed iteratively modulo `1_000_000_007` keeping only the last two values.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    if n == 0:
        sys.stdout.write("1\n")
        return
    # D[k] = number of derangements of k gifts. D[0] = 1, D[1] = 0, and
    # D[k] = (k-1) * (D[k-1] + D[k-2]): gift k goes to one of k-1 children,
    # and the remaining gifts either also avoid their owner, or the two
    # children swap gifts. Only the last two values are needed.
    prev2, prev1 = 1, 0  # D[0], D[1]
    if n == 1:
        sys.stdout.write("0\n")
        return
    for k in range(2, n + 1):
        cur = (k - 1) * (prev1 + prev2) % MOD
        prev2, prev1 = prev1, cur
    sys.stdout.write(str(prev1) + "\n")


main()
```
