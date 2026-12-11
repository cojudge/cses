## Approach

Sort customers by arrival day and keep a min-heap of `(departure day, room)` for rooms in use. For the next customer, if the room with the earliest departure is free strictly before the arrival (`departure < arrival`, since stays are inclusive), reuse it; otherwise open a new room. Customers are assigned greedily in arrival order, so the number of rooms equals the maximum number of simultaneous stays, which is the minimum possible. The strict comparison is the main pitfall.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    arrive = [int(v) for v in data[1:1 + 2 * n:2]]
    leave = [int(v) for v in data[2:2 + 2 * n:2]]

    order = sorted(range(n), key=lambda i: arrive[i])
    busy = []                       # min-heap of (departure day, room number)
    room_of = [0] * n
    rooms = 0
    for i in order:
        if busy and busy[0][0] < arrive[i]:
            _, room = heapq.heappop(busy)    # that room is free before this guest arrives
        else:
            rooms += 1
            room = rooms
        room_of[i] = room
        heapq.heappush(busy, (leave[i], room))
    sys.stdout.write(f"{rooms}\n" + ' '.join(map(str, room_of)) + '\n')


main()
```
