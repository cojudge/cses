## Approach

Reverse the process: instead of cutting the big stick apart, think of building it by joining the given pieces, where joining two sticks costs their total length — exactly the cost of the corresponding cut in reverse. Any sequence of cuts corresponds to a binary merging tree whose internal nodes are the joins, and the minimum total cost is achieved by Huffman's greedy rule of always joining the two shortest available sticks first, maintained with a min-heap. Each join adds the combined length to the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the heap operations
- **Space Complexity:** O(n)

## Implementation

```python
import heapq
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n = int(data[1])
    heap = [int(v) for v in data[2:2 + n]]
    heapq.heapify(heap)

    # Reverse view: building the stick from its pieces by repeatedly
    # joining two sticks costs the joined length. Always joining the
    # two shortest sticks first (Huffman greedy) is optimal.
    cost = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost += a + b
        heapq.heappush(heap, a + b)

    sys.stdout.write(str(cost) + "\n")


main()
```
