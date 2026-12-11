## Approach

To move k disks from stack a to stack c, first move the top k − 1 disks to the spare stack b, then move the largest disk to c, then move the k − 1 disks from b onto it. This takes 2^k − 1 moves, which is optimal: the largest disk must move at least once, and before that everything else has to be out of the way.

## Complexity Analysis

- **Time Complexity:** O(2^n)
- **Space Complexity:** O(2^n) for the output (recursion depth n)

## Implementation

```python
import sys

def main():
    n = int(input())
    moves = []

    def solve(k, a, b, c):
        if k == 0:
            return
        solve(k - 1, a, c, b)
        moves.append("%d %d" % (a, c))
        solve(k - 1, b, a, c)

    solve(n, 1, 2, 3)
    sys.stdout.write("%d\n%s\n" % (len(moves), '\n'.join(moves)))

main()
```
