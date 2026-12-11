## Approach

Let `pos[v]` be the index of value `v`. Within one round we can pick `k` and then `k+1` only if `pos[k+1] > pos[k]`. So every `k` with `pos[k+1] < pos[k]` forces a new round, and the number of rounds is one plus the count of such `k`. Only positions of consecutive values matter, not adjacency in the array.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    position = [0] * (n + 2)
    for index in range(n):
        position[int(data[1 + index])] = index

    rounds = 1
    for value in range(1, n):
        if position[value + 1] < position[value]:
            rounds += 1           # value + 1 lies to the left, so it needs a new pass
    print(rounds)


main()
```
