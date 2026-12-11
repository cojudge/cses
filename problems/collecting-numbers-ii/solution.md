## Approach

The number of rounds equals one plus the count of values `k` for which `k+1` lies to the left of `k`. Swapping two positions moves only the two values `x` and `y` stored there, so only the pairs `(x-1,x)`, `(x,x+1)`, `(y-1,y)`, `(y,y+1)` can change status. Collect these pairs in a set (they can coincide when `x` and `y` are neighbours in value, and counting a pair twice is the main pitfall), subtract their contribution, perform the swap, and add them back.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    array = [0] + [int(x) for x in data[2:2 + n]]       # 1-indexed
    position = [0] * (n + 2)
    for index in range(1, n + 1):
        position[array[index]] = index

    def is_break(value):
        """True when value + 1 sits left of value (a new round starts there)."""
        return 1 <= value < n and position[value + 1] < position[value]

    rounds = 1 + sum(1 for value in range(1, n) if is_break(value))

    out = []
    ptr = 2 + n
    for _ in range(m):
        a, b = int(data[ptr]), int(data[ptr + 1])
        ptr += 2
        x, y = array[a], array[b]
        # Only the pairs (x-1,x), (x,x+1), (y-1,y), (y,y+1) can change.
        affected = {x - 1, x, y - 1, y}
        rounds -= sum(is_break(v) for v in affected)
        array[a], array[b] = y, x
        position[y], position[x] = a, b
        rounds += sum(is_break(v) for v in affected)
        out.append(rounds)
    sys.stdout.write('\n'.join(map(str, out)) + '\n')


main()
```
