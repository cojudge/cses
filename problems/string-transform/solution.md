## Approach

The sorted rotations form a matrix whose first column is the sorted transformed string and whose last column is the given string. Matching each last-column character with the same occurrence in the first column defines the LF permutation between rows, built here by a stable counting sort of the row indices by their last character (only 27 distinct characters occur). Starting from the row whose last character is `#` and repeatedly applying this permutation emits the original string from left to right followed by `#`, because the character after each row's last character in the cyclic string is the first character of the corresponding row. Dropping the final `#` gives the answer in linear time.

## Complexity Analysis

- **Time Complexity:** O(n) for counting sort and the traversal
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    t = tokens[0]
    n = len(t)
    if n <= 1:
        sys.stdout.write("\n")
        return

    # Codes: '#' -> 0, 'a'..'z' -> 1..26 (the sorted character order).
    codes = [0 if byte == 35 else byte - 96 for byte in t]

    counts = [0] * 27
    for c in codes:
        counts[c] += 1

    # order[pos] for a first-column position pos: the row whose last
    # character is the pos-th character of the sorted column. This is a
    # stable counting sort of the row indices by their last character.
    order = [0] * n
    fill = [0] * 27
    running = 0
    for c in range(27):
        fill[c] = running
        running += counts[c]
    for i, c in enumerate(codes):
        order[fill[c]] = i
        fill[c] += 1

    # The row ending in '#' is where the rotation starting with the
    # original string's first character sits in reverse. Stepping with
    # order through first-column positions emits the original string
    # from left to right, followed by the final '#'.
    row = codes.index(0)
    out = bytearray()
    for _ in range(n - 1):
        row = order[row]
        c = codes[row]
        out.append(35 if c == 0 else c + 96)

    sys.stdout.buffer.write(bytes(out) + b"\n")


main()
```
