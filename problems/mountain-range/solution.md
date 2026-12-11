## Approach

Let `dp[i]` be the longest route ending at mountain `i`. A mountain `a` can glide directly to `i` only if `h[a] > h[i]` and every mountain between them is shorter than `h[i]`. Hence on each side the only possible predecessor of `i` is the nearest mountain that is at least as tall as `i`: anything nearer is shorter than `h[i]`, and anything farther has that nearest taller-or-equal mountain (which is not shorter than `h[i]`) in between. Those two neighbours are found for all mountains with monotone stacks in linear time, and processing the mountains from tallest to shortest guarantees both predecessors already have their `dp` values, giving `dp[i] = 1 + max dp` over the taller of those neighbours (or `1` if there is none).

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting by height, O(n) for the stacks and DP
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    h = [int(x) for x in data[1:1 + n]]
    if n == 0:
        sys.stdout.write("0\n")
        return

    # prev_ge[i]: nearest mountain to the left at least as tall as i.
    prev_ge = [-1] * n
    stack = []
    for i in range(n):
        while stack and h[stack[-1]] < h[i]:
            stack.pop()
        prev_ge[i] = stack[-1] if stack else -1
        stack.append(i)

    # next_ge[i]: nearest mountain to the right at least as tall as i.
    next_ge = [-1] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and h[stack[-1]] < h[i]:
            stack.pop()
        next_ge[i] = stack[-1] if stack else -1
        stack.append(i)

    # dp[i] = maximum number of mountains on a route ending at i.
    # A mountain a can glide straight to i only when every mountain
    # between them is shorter than h[i]; therefore the only possible
    # predecessors of i are prev_ge[i] and next_ge[i] (any taller
    # mountain farther away has one of those at least as tall as h[i]
    # strictly between them, and anything nearer is shorter than h[i]).
    # Processing mountains from tallest to shortest fills dp in order.
    dp = [1] * n
    answer = 1
    for i in sorted(range(n), key=lambda i: -h[i]):
        best = 1
        for a in (prev_ge[i], next_ge[i]):
            if a != -1 and h[a] > h[i]:
                best = max(best, dp[a] + 1)
        dp[i] = best
        if best > answer:
            answer = best

    sys.stdout.write(str(answer) + "\n")


main()
```
