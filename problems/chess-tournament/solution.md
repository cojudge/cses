## Approach

The requested numbers `x[i]` must be the degree sequence of a simple graph, and the Havel-Hakimi theorem says such a graph exists exactly when the greedy reduction succeeds: repeatedly take a player with the largest remaining degree and connect them to the players with the largest remaining degrees (decreasing those degrees by one). A max-heap maintains the remaining degrees, and each of the at most `10^5` games (the degree sum is at most `2·10^5`) costs a few heap operations. If the chosen player needs more partners than remain, or the degree sum is odd, or some `x[i] > n-1`, no schedule exists and the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O((n + sum x) log n) for building the heap and processing each game endpoint
- **Space Complexity:** O(n + sum x) for the heap and the output edges

## Implementation

```python
import sys
from heapq import heapify, heappop, heappush


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    x = [int(v) for v in data[1:1 + n]]

    if sum(x) % 2 == 1 or any(v > n - 1 for v in x):
        sys.stdout.write("IMPOSSIBLE\n")
        return

    # Max-heap (stored as negative remaining degrees) of players who
    # still need games. Havel-Hakimi step: take a player with the
    # largest remaining degree and connect them to the players with
    # the largest remaining degrees, decreasing those degrees.
    heap = [(-v, i + 1) for i, v in enumerate(x) if v > 0]
    heapify(heap)

    games = []
    while heap:
        neg_need, player = heappop(heap)
        need = -neg_need
        if need > len(heap):
            sys.stdout.write("IMPOSSIBLE\n")
            return
        partners = []
        for _ in range(need):
            neg_deg, other = heappop(heap)
            games.append(f"{player} {other}")
            if neg_deg + 1 < 0:  # remaining degree after this game, still positive
                partners.append((neg_deg + 1, other))
        for entry in partners:
            heappush(heap, entry)

    out = [str(len(games))] + games
    sys.stdout.write("\n".join(out) + "\n")


main()
```
