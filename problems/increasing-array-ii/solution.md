## Approach

Let `f(b)` be the minimum cost of a non-decreasing prefix ending with value `b`; it is convex and piecewise linear. Passing to the next element replaces `f` by its prefix minimum (the best previous value at most `b`) and then adds `|b - x|` for the new element's adjustment cost. The slope trick maintains such a function with two heaps of breakpoints (a max-heap below the minimum interval and a min-heap above it) plus the minimum value: adding `|b - x|` inserts `x` into both heaps and rebalances their tops, while the prefix minimum simply discards the right heap. After processing all elements, the accumulated minimum is the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the heap operations over all elements
- **Space Complexity:** O(n)

## Implementation

```python
import heapq
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]

    # Slope trick for f(b) = minimum cost of a non-decreasing prefix
    # ending with value b. low (max-heap, stored negated) and high
    # (min-heap) hold the breakpoints of the convex piecewise-linear
    # f, and best is its minimum value. For each new element x:
    #   1. take the prefix minimum of f (clear high), enforcing that
    #      the previous value is at most the new one;
    #   2. add |b - x| by inserting x into both heaps and rebalancing
    #      their tops, accumulating any crossed amount into best.
    low = []
    high = []
    best = 0
    for x in xs:
        high.clear()
        heapq.heappush(low, -x)
        heapq.heappush(high, x)
        mx = -heapq.heappop(low)
        mn = heapq.heappop(high)
        if mx > mn:
            best += mx - mn
            heapq.heappush(low, -mn)
            heapq.heappush(high, mx)
        else:
            heapq.heappush(low, -mx)
            heapq.heappush(high, mn)

    sys.stdout.write(str(best) + "\n")


main()
```
