## Approach

Relabel positions by their `a` value so that `a` becomes the identity and `b` becomes a derangement `d`; we need a permutation `c` with `c[v] != v` and `c[v] != d[v]`. Decompose `d` into cycles and concatenate them (long cycles first), letting `c[v]` be the predecessor of `v` in this grand cycle: inside a long cycle the predecessor is neither `v` nor `d[v]`, and across cycle boundaries it comes from a different cycle. The only failures are 2-cycles `(x, y)`, where the predecessor of `y` is `x = d[y]`; with at least two 2-cycles their `c` values are rotated among themselves, and with exactly one 2-cycle the `c` values of `y` and of the last element of the preceding long cycle are swapped. For `n = 2` the single 2-cycle leaves no allowed value at all, which is the only impossible case.

## Complexity Analysis

- **Time Complexity:** O(n) for the cycle decomposition and relabelling
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    b = [int(x) for x in data[1 + n:1 + 2 * n]]

    if n == 2:
        sys.stdout.write("IMPOSSIBLE\n")
        return

    # Relabel positions by their a value (values are 1-based):
    # pos_of_value[v] is the position where a equals v, and
    # d[v] = b at that position. Now a is the identity and d is a
    # derangement; we need a permutation c (in these labels) with
    # c[v] != v and c[v] != d[v] for all v.
    pos_of_value = [0] * (n + 1)
    for i, v in enumerate(a):
        pos_of_value[v] = i
    d = [0] * (n + 1)
    for v in range(1, n + 1):
        d[v] = b[pos_of_value[v]]

    # Decompose d into cycles following v -> d[v], long cycles first.
    seen = [False] * (n + 1)
    long_cycles = []
    two_cycles = []
    for v in range(1, n + 1):
        if seen[v]:
            continue
        cycle = []
        cur = v
        while not seen[cur]:
            seen[cur] = True
            cycle.append(cur)
            cur = d[cur]
        if len(cycle) == 2:
            two_cycles.append(cycle)
        else:
            long_cycles.append(cycle)

    # Concatenate the cycles and let c[v] be the previous element in
    # this grand cycle. Inside a long cycle the predecessor is neither
    # v nor d[v]; across cycle boundaries it comes from another cycle,
    # so it also differs from both. Only 2-cycles break this: for a
    # pair (x, y) the predecessor of y is x = d[y].
    grand = [v for cycle in long_cycles for v in cycle]
    grand += [v for cycle in two_cycles for v in cycle]
    index_in_grand = {v: i for i, v in enumerate(grand)}
    c = [0] * (n + 1)
    for i, v in enumerate(grand):
        c[v] = grand[i - 1]

    if len(two_cycles) >= 2:
        # Rotate the c values of the second elements of the 2-cycles:
        # each receives the first element of a different pair.
        bad = [cycle[1] for cycle in two_cycles]
        old = [c[v] for v in bad]
        for j, v in enumerate(bad):
            c[v] = old[(j + 1) % len(bad)]
    elif len(two_cycles) == 1:
        # Swap c between the pair's second element y and p, the last
        # element of the preceding long cycle. Afterwards c[y] is an
        # element of that long cycle and c[p] is x, both allowed.
        x, y = two_cycles[0]
        p = grand[index_in_grand[x] - 1]
        c[y], c[p] = c[p], c[y]

    # Translate back: the answer at original position i (whose a value
    # is a[i]) is c[a[i]].
    sys.stdout.write(' '.join(str(c[v]) for v in a) + "\n")


main()
```
