## Approach

Place queens row by row with backtracking. Keep three sets of used lines: columns, "/" diagonals (r + c) and "\" diagonals (r − c). In each row try every free, unreserved square whose column and diagonals are unused, recurse, and undo. Count the placements that reach row 8.

## Complexity Analysis

- **Time Complexity:** O(8!) in the worst case (small in practice)
- **Space Complexity:** O(1)

## Implementation

```python
import sys

def main():
    board = sys.stdin.read().split()
    cols = [False] * 8
    d1 = [False] * 15
    d2 = [False] * 15
    count = 0

    def place(r):
        nonlocal count
        if r == 8:
            count += 1
            return
        row = board[r]
        for c in range(8):
            if row[c] == '.' and not cols[c] and not d1[r + c] and not d2[r - c + 7]:
                cols[c] = d1[r + c] = d2[r - c + 7] = True
                place(r + 1)
                cols[c] = d1[r + c] = d2[r - c + 7] = False

    place(0)
    print(count)

main()
```
