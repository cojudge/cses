## Approach

Every room is a connected component of floor cells in the 4-neighbour grid graph. Scan the cells; whenever an unvisited floor cell is found, count a new room and flood-fill its whole component, marking cells as visited. Use an explicit stack or queue: a single room can contain 10^6 cells, which overflows a recursive DFS.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n·m)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    # Flatten the grid; True marks an unvisited floor cell.
    free = bytearray(b''.join(data[2:2 + n]).replace(b'#', b'\0').replace(b'.', b'\1'))

    rooms = 0
    for start in range(n * m):
        if not free[start]:
            continue
        rooms += 1
        free[start] = 0
        stack = [start]
        while stack:
            cell = stack.pop()
            col = cell % m
            # Check the four neighbours, staying inside the grid.
            if cell >= m and free[cell - m]:
                free[cell - m] = 0
                stack.append(cell - m)
            if cell + m < n * m and free[cell + m]:
                free[cell + m] = 0
                stack.append(cell + m)
            if col > 0 and free[cell - 1]:
                free[cell - 1] = 0
                stack.append(cell - 1)
            if col < m - 1 and free[cell + 1]:
                free[cell + 1] = 0
                stack.append(cell + 1)
    sys.stdout.write(f'{rooms}\n')


main()
```
