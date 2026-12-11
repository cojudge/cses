## Approach

There is no beautiful permutation for `n = 2` or `n = 3` (every permutation has adjacent consecutive values), and one exists for every other `n`. Build the lexicographically smallest one greedily: repeatedly take the smallest unused number that does not differ by 1 from the previous number, maintained with a disjoint-set "next free" structure. This greedy walk produces blocks of five consecutive same-parity numbers and either completes the permutation — which happens exactly for `n % 5` in `{0, 1}` (and `n = 1`) — or gets stuck at the very end with only neighbours of the last number remaining. For `n % 5 = 2` the last two greedy entries are swapped and the final remaining number appended; for `n % 5 = 3` the last three are rotated and the remaining number appended; for `n % 5 = 4` the two remaining numbers are placed before the last two greedy entries. Each repair keeps adjacent differences different from 1 and only touches the constant-size tail, so the result is lexicographically minimal.

## Complexity Analysis

- **Time Complexity:** O(n α(n)) for the greedy walk with the disjoint-set structure
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    if n == 2 or n == 3:
        sys.stdout.write("NO SOLUTION\n")
        return

    # parent[x] = smallest unused number >= x (disjoint-set "next free"
    # structure with path compression), with n+1 as a sentinel.
    parent = list(range(n + 2))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    used = bytearray(n + 1)
    path = []
    prev = 0
    while len(path) < n:
        cand = find(1)
        while cand <= n and path and abs(cand - prev) == 1:
            cand = find(cand + 1)
        if cand > n:
            break
        path.append(cand)
        used[cand] = 1
        prev = cand
        parent[cand] = find(cand + 1)

    if len(path) < n:
        # Greedy chose the smallest admissible number everywhere, but
        # gets stuck at the very end (only the previous number's
        # neighbours remain). Repair the last few entries according
        # to n modulo 5; the remaining values are appended in the
        # rearranged tail.
        remaining = [v for v in range(1, n + 1) if not used[v]]
        if n % 5 == 2:
            path[-2], path[-1] = path[-1], path[-2]
            path.append(remaining[0])
        elif n % 5 == 3:
            a, b, c = path[-3], path[-2], path[-1]
            path[-3:] = [b, c, a, remaining[0]]
        elif n % 5 == 4:
            a, b = path[-2], path[-1]
            path[-2:] = [remaining[0], remaining[1], a, b]

    sys.stdout.write(' '.join(map(str, path)) + "\n")


main()
```
